#!/usr/bin/env bash
set -euo pipefail

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

mkdir -p "$HOME/.kaggle"
chmod 700 "$HOME/.kaggle"

if [[ ! -f "$HOME/.kaggle/kaggle.json" ]]; then
  echo "Place your Kaggle API token at: $HOME/.kaggle/kaggle.json"
  echo "Download it from https://www.kaggle.com/settings"
  exit 1
fi

chmod 600 "$HOME/.kaggle/kaggle.json"
echo "Setup complete. Run: source .venv/bin/activate && python scripts/sync_kaggle.py"
