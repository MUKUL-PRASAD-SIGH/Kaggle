# Security notes

- Never commit `kaggle.json`, API keys, `.env` files, or credentials.
- Store the base64-encoded Kaggle token only as the repository Actions secret `KAGGLE_JSON_BASE64`.
- Rotate the Kaggle token immediately if it is exposed.
- Review notebook source before publishing. The workflow filters private notebooks and removes saved `.ipynb` outputs, but it cannot reliably detect secrets embedded in source code or markdown.
- This repository is public. Any synced notebook source is publicly readable.
- Dataset files, model weights, and notebook execution output artifacts are not downloaded.
