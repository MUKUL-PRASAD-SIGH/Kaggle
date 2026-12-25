# Kaggle Portfolio

Automated, public-only mirror of my Kaggle notebook portfolio.

- **Owner:** [MUKUL-PRASAD-SIGH](https://github.com/MUKUL-PRASAD-SIGH)
- **Repository:** [MUKUL-PRASAD-SIGH/Kaggle](https://github.com/MUKUL-PRASAD-SIGH/Kaggle)
- **Sync:** Every 6 hours with GitHub Actions, plus manual runs.
- **Organization:** Competition-linked notebooks are grouped by competition; other notebooks go under `notebooks/personal/`.
- **Privacy:** Only notebooks explicitly marked public in pulled Kaggle metadata are mirrored. Saved notebook outputs are stripped before publishing. Datasets and model files are not downloaded.

## Setup

1. Generate `kaggle.json` from [Kaggle Settings](https://www.kaggle.com/settings).
2. Base64-encode it locally: `base64 -w 0 ~/.kaggle/kaggle.json` (Linux/WSL). On macOS use `base64 < ~/.kaggle/kaggle.json | tr -d '\n'`.
3. In this repository, open **Settings → Secrets and variables → Actions → New repository secret**.
4. Add secret `KAGGLE_JSON_BASE64` with the encoded token value. Never commit `kaggle.json` or paste the token into source files.
5. Open **Actions → Sync Kaggle portfolio → Run workflow** to perform the first sync.

## Local setup

```bash
bash scripts/setup_local.sh
source .venv/bin/activate
python -m unittest discover -s scripts -p 'test_*.py'
python scripts/sync_kaggle.py
```

Windows users can create a virtual environment with `py -m venv .venv`, activate it, then run `pip install -r requirements.txt`. Store the Kaggle token at `%USERPROFILE%\\.kaggle\\kaggle.json`.

## Repository structure

```text
.github/workflows/sync-kaggle.yml  # Six-hour schedule + manual trigger
scripts/sync_kaggle.py             # Paginated discovery, pull, privacy check, catalog generation
scripts/test_sync.py               # Offline helper tests
catalog/notebooks.json             # Machine-readable notebook inventory
notebooks/competitions/            # Competition-linked notebook source
notebooks/personal/                # Other public notebook source
SECURITY.md                        # Publishing and credential guidance
```

## Notes and safeguards

- Uses `kaggle kernels list --mine --kernel-type notebook` with pagination, then `kaggle kernels pull --metadata` to retrieve source and metadata.
- Pull failures, missing metadata, unknown visibility, or an empty notebook inventory abort the run before stale cleanup. This prevents a transient Kaggle API problem from wiping the portfolio.
- Private notebooks are skipped. Folders previously managed by this sync are removed only after a successful full inventory/pull pass when the notebook is now private or no longer present.
- `.ipynb` cell outputs are removed before publishing; code and markdown cells are retained.
- Public source may still contain API keys, personal data, or material you are not licensed to redistribute. Review notebooks before the first public sync.
- This package mirrors notebooks, not Kaggle profile statistics, discussions, course progress, datasets, submissions, leaderboard results, or execution outputs.
- The workflow can only be fully activated after the `KAGGLE_JSON_BASE64` secret is configured.

## References

- [Kaggle kernels CLI reference](https://github.com/Kaggle/kaggle-cli/blob/main/skills/references/kernels.md)
- [Kaggle kernel metadata reference](https://github.com/Kaggle/kaggle-cli/blob/main/docs/kernels_metadata.md)
- [Kaggle API settings](https://www.kaggle.com/settings)

---

<!-- KAGGLE_PORTFOLIO_INDEX_START -->
**Last synchronized:** 2026-12-25 10:22:42 UTC  
**Public notebooks mirrored:** 1

### Competition: `rogii-wellbore-geology-prediction`

- [rogii-w15-dual-nompkg](https://www.kaggle.com/code/mukulprasad958/rogii-w15-dual-nompkg) — `notebooks/competitions/rogii-wellbore-geology-prediction/rogii-w15-dual-nompkg` · python
<!-- KAGGLE_PORTFOLIO_INDEX_END -->
