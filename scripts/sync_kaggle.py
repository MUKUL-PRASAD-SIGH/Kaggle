#!/usr/bin/env python3
"""Mirror public Kaggle notebooks into a GitHub portfolio repository.

Discovery is paginated. Only kernels whose pulled kernel-metadata.json
explicitly says is_private=false are published. Pull failures or unknown
visibility abort the run before stale-folder cleanup or catalog generation.
"""
from __future__ import annotations

import csv
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS_DIR = ROOT / "notebooks"
CATALOG_DIR = ROOT / "catalog"
README = ROOT / "README.md"
STATE_FILE = ROOT / ".sync-state.json"
PAGE_SIZE = int(os.environ.get("KAGGLE_PAGE_SIZE", "100"))
INDEX_START = "<!-- KAGGLE_PORTFOLIO_INDEX_START -->"
INDEX_END = "<!-- KAGGLE_PORTFOLIO_INDEX_END -->"


def run_cli(args: list[str], *, cwd: Path | None = None) -> str:
    command = ["kaggle", *args]
    print("$ " + " ".join(command), flush=True)
    proc = subprocess.run(
        command,
        cwd=str(cwd) if cwd else None,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"Kaggle CLI command failed ({proc.returncode}): "
            f"{' '.join(command)}\n{proc.stdout}"
        )
    return proc.stdout.strip()


def as_bool(value: Any) -> bool | None:
    if isinstance(value, bool):
        return value
    if value is None:
        return None
    normalized = str(value).strip().lower()
    if normalized in {"true", "1", "yes", "private"}:
        return True
    if normalized in {"false", "0", "no", "public"}:
        return False
    return None


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "untitled"


def parse_kernel_listing(raw: str, output_format: str) -> list[dict[str, Any]]:
    if output_format == "json":
        payload = json.loads(raw)
        if isinstance(payload, list):
            return [item for item in payload if isinstance(item, dict)]
        if isinstance(payload, dict):
            for key in ("kernels", "data", "results", "items"):
                if isinstance(payload.get(key), list):
                    return [item for item in payload[key] if isinstance(item, dict)]
        raise ValueError("Unexpected JSON structure from Kaggle kernels list.")
    return list(csv.DictReader(io.StringIO(raw)))


def list_one_page(page: int) -> list[dict[str, Any]]:
    base = [
        "kernels", "list", "--mine", "--kernel-type", "notebook",
        "--page", str(page), "--page-size", str(PAGE_SIZE),
    ]
    try:
        return parse_kernel_listing(run_cli(base + ["--format", "json"]), "json")
    except (RuntimeError, json.JSONDecodeError, ValueError):
        # Compatibility path for Kaggle CLI releases that only support CSV.
        return parse_kernel_listing(run_cli(base + ["--csv"]), "csv")


def kernel_ref(row: dict[str, Any]) -> str | None:
    ref = row.get("ref") or row.get("Ref") or row.get("kernel") or row.get("Kernel")
    if not ref:
        owner = row.get("author") or row.get("Author") or row.get("owner")
        slug = row.get("slug") or row.get("Slug")
        if owner and slug:
            ref = f"{owner}/{slug}"
    if not ref or "/" not in str(ref):
        return None
    return str(ref).strip()


def discover_kernels() -> list[dict[str, Any]]:
    normalized: dict[str, dict[str, Any]] = {}
    page = 1
    while True:
        rows = list_one_page(page)
        print(f"Kaggle notebook page {page}: {len(rows)} row(s)")
        for row in rows:
            ref = kernel_ref(row)
            if ref:
                normalized[ref] = row
        if len(rows) < PAGE_SIZE:
            break
        page += 1
        if page > 1000:
            raise RuntimeError("Pagination safety limit reached; refusing partial sync.")
    if not normalized:
        raise RuntimeError(
            "Kaggle returned zero owned notebooks. Refusing to treat this as a valid "
            "empty inventory; check the Kaggle account/API token before retrying."
        )
    return [{"ref": ref, "row": row} for ref, row in sorted(normalized.items())]


def metadata_public_status(metadata: dict[str, Any]) -> bool | None:
    # Do not use list output as a visibility fallback: pulled metadata is required.
    for key in ("is_private", "isPrivate", "private"):
        if key in metadata:
            value = as_bool(metadata[key])
            if value is not None:
                return not value
    return None


def extract_sources(metadata: dict[str, Any], field: str) -> list[str]:
    sources = metadata.get(field) or []
    if isinstance(sources, str):
        sources = [sources]
    result: list[str] = []
    for source in sources:
        if isinstance(source, str) and source.strip():
            result.append(source.strip())
    return sorted(set(result))


def extract_competitions(metadata: dict[str, Any]) -> list[str]:
    competitions = []
    for source in extract_sources(metadata, "competition_sources"):
        slug = source.rstrip("/").split("/")[-1]
        if slug:
            competitions.append(slugify(slug))
    return sorted(set(competitions))


def read_json(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def load_state() -> dict[str, Any]:
    try:
        value = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def strip_notebook_outputs(folder: Path) -> None:
    """Remove saved cell outputs from ipynb files before public mirroring."""
    for notebook_path in folder.rglob("*.ipynb"):
        try:
            notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"Could not parse notebook {notebook_path}: {exc}") from exc
        for cell in notebook.get("cells", []):
            if isinstance(cell, dict) and cell.get("cell_type") == "code":
                cell["outputs"] = []
                cell["execution_count"] = None
        notebook_path.write_text(
            json.dumps(notebook, indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )


def copy_kernel(ref: str, row: dict[str, Any], temp_root: Path) -> dict[str, Any] | None:
    owner, kernel_slug = ref.split("/", 1)
    slug = slugify(kernel_slug)
    pull_dir = temp_root / slug
    pull_dir.mkdir(parents=True, exist_ok=True)
    run_cli(["kernels", "pull", ref, "--path", str(pull_dir), "--metadata"])

    metadata_path = pull_dir / "kernel-metadata.json"
    metadata = read_json(metadata_path)
    if not metadata:
        raise RuntimeError(f"Pulled metadata missing or invalid for {ref}; aborting safely.")

    public = metadata_public_status(metadata)
    if public is None:
        raise RuntimeError(
            f"Cannot verify visibility for {ref} from kernel-metadata.json; "
            "aborting without publishing or deleting previously mirrored files."
        )
    if not public:
        print(f"SKIP {ref}: private notebook.")
        return None

    competitions = extract_competitions(metadata)
    relative = (
        Path("notebooks") / "competitions" / competitions[0] / slug
        if competitions else Path("notebooks") / "personal" / slug
    )
    destination = ROOT / relative
    if destination.exists():
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(pull_dir, destination)
    strip_notebook_outputs(destination)

    title = str(metadata.get("title") or row.get("title") or slug)
    language = str(metadata.get("language") or row.get("language") or "unknown")
    return {
        "ref": ref,
        "owner": owner,
        "slug": slug,
        "title": title,
        "language": language,
        "competition_slugs": competitions,
        "dataset_sources": extract_sources(metadata, "dataset_sources"),
        "model_sources": extract_sources(metadata, "model_sources"),
        "path": relative.as_posix(),
        "url": f"https://www.kaggle.com/code/{owner}/{slug}",
        "visibility": "public",
    }


def make_readme_index(entries: list[dict[str, Any]], synced_at: str) -> str:
    if not entries:
        body = "_No public notebooks were synchronized._"
    else:
        groups: dict[str, list[dict[str, Any]]] = {}
        for item in entries:
            group = item["competition_slugs"][0] if item["competition_slugs"] else "personal"
            groups.setdefault(group, []).append(item)
        chunks = [
            f"**Last synchronized:** {synced_at} UTC  ",
            f"**Public notebooks mirrored:** {len(entries)}",
            "",
        ]
        for group in sorted(groups):
            heading = "Personal notebooks" if group == "personal" else f"Competition: `{group}`"
            chunks.extend([f"### {heading}", ""])
            for item in sorted(groups[group], key=lambda x: x["title"].lower()):
                title = item["title"].replace("[", "\\[").replace("]", "\\]")
                chunks.append(
                    f"- [{title}]({item['url']}) — `{item['path']}` · {item['language']}"
                )
            chunks.append("")
        body = "\n".join(chunks).rstrip()

    original = README.read_text(encoding="utf-8")
    if INDEX_START not in original or INDEX_END not in original:
        raise RuntimeError("README index markers are missing; refusing to overwrite README.")
    before, rest = original.split(INDEX_START, 1)
    _, after = rest.split(INDEX_END, 1)
    return before + INDEX_START + "\n" + body + "\n" + INDEX_END + after


def main() -> int:
    NOTEBOOKS_DIR.mkdir(parents=True, exist_ok=True)
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    kernels = discover_kernels()
    print(f"Discovered {len(kernels)} notebook(s) owned by the authenticated Kaggle account.")

    # Pull all notebooks first. Any failed pull or unverifiable visibility aborts
    # before cleanup/catalog changes so an incomplete listing cannot erase data.
    entries: list[dict[str, Any]] = []
    with tempfile.TemporaryDirectory(prefix="kaggle-portfolio-") as tmp:
        temp_root = Path(tmp)
        for index, item in enumerate(kernels, start=1):
            print(f"[{index}/{len(kernels)}] Processing {item['ref']}", flush=True)
            entry = copy_kernel(item["ref"], item["row"], temp_root)
            if entry:
                entries.append(entry)

    entries.sort(key=lambda item: (item["competition_slugs"], item["title"].lower()))
    new_managed = sorted({item["path"] for item in entries})
    old_managed = set(load_state().get("managed_paths", []))

    for stale in sorted(old_managed - set(new_managed)):
        stale_path = (ROOT / stale).resolve()
        notebooks_root = NOTEBOOKS_DIR.resolve()
        if notebooks_root in stale_path.parents and stale_path.exists():
            print(f"Removing stale managed notebook folder: {stale}")
            shutil.rmtree(stale_path)

    for path in sorted(NOTEBOOKS_DIR.rglob("*"), reverse=True):
        if path.is_dir():
            try:
                path.rmdir()
            except OSError:
                pass

    synced_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    catalog = {"generated_at_utc": synced_at, "count": len(entries), "notebooks": entries}
    (CATALOG_DIR / "notebooks.json").write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    README.write_text(make_readme_index(entries, synced_at), encoding="utf-8")
    STATE_FILE.write_text(
        json.dumps({"managed_paths": new_managed, "last_sync_utc": synced_at}, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Completed: {len(entries)} public notebook(s) synchronized.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
