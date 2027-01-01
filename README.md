# Kaggle Portfolio & Research Lab

<p align="center">
  <img src="https://img.shields.io/badge/Kaggle-Competition%20%7C%20Research-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white" alt="Kaggle" />
  <img src="https://img.shields.io/badge/Python-Research%20%26%20Engineering-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/GitHub-Automated%20Portfolio-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
</p>

<p align="center">
  <b>Experiments. Algorithms. Optimization. Competition Research.</b>
  <br />
  A continuously maintained collection of Kaggle notebooks, machine learning experiments, algorithmic implementations, and computational research.
</p>

<p align="center">
  <a href="https://www.kaggle.com/mukulprasad958">Kaggle Profile</a> •
  <a href="https://github.com/MUKUL-PRASAD-SIGH">GitHub</a> •
  <a href="https://github.com/MUKUL-PRASAD-SIGH/Kaggle/actions">GitHub Actions</a>
</p>

---

## About This Repository

Welcome to my Kaggle research and experimentation repository.

I'm **Mukul Prasad**, a Computer Science and Engineering student specializing in Artificial Intelligence and Machine Learning at M. S. Ramaiah Institute of Technology, Bengaluru.

This repository is my centralized archive of work across Kaggle competitions, machine learning research, optimization challenges, computational experiments, and data science projects.

It combines practical experimentation with an automated Kaggle-to-GitHub synchronization pipeline, making my published notebook source code organized, accessible, and version-controlled.

### Areas of Interest

- **Artificial Intelligence:** Generative AI, intelligent agents, and autonomous systems.
- **Machine Learning:** Predictive modeling, ensemble methods, and statistical learning.
- **Deep Learning:** Neural architectures, representation learning, and model optimization.
- **Large Language Models:** Inference engines, token scheduling, batching, and KV-cache optimization.
- **Reinforcement Learning:** Policy optimization, Q-learning, and intelligent decision-making.
- **Quantum Computing:** Quantum circuits, compilation, and computational optimization.
- **Algorithm Engineering:** Efficient algorithms, mathematical optimization, and experimental analysis.
- **Data Science:** Feature engineering, exploratory analysis, and predictive analytics.

## Portfolio Overview

| Category | Description |
|---|---|
| Kaggle Notebooks | Public notebooks automatically synchronized |
| Competitions | Competition-associated experiments and solutions |
| Personal Research | Independent machine learning and AI experiments |
| Notebook Catalog | Automatically generated JSON inventory |
| Automation | Scheduled Kaggle-to-GitHub synchronization |

The notebook index and catalog are generated automatically after successful synchronization.

---

## Kaggle Notebook Portfolio

<!-- KAGGLE_PORTFOLIO_INDEX_START -->
**Last synchronized:** 2027-01-01 06:54:30 UTC  
**Public notebooks mirrored:** 3

### Competition: `google-verifiable-quantum-circuit-compilation`

- [VQCC verified submit](https://www.kaggle.com/code/mukulprasad958/vqcc-verified-submit) — `notebooks/competitions/google-verifiable-quantum-circuit-compilation/vqcc-verified-submit` · python

### Competition: `novartis-breastcancer`

- [notebookae7d9491d3](https://www.kaggle.com/code/mukulprasad958/notebookae7d9491d3) — `notebooks/competitions/novartis-breastcancer/notebookae7d9491d3` · python

### Competition: `rogii-wellbore-geology-prediction`

- [rogii-w15-dual-nompkg](https://www.kaggle.com/code/mukulprasad958/rogii-w15-dual-nompkg) — `notebooks/competitions/rogii-wellbore-geology-prediction/rogii-w15-dual-nompkg` · python
<!-- KAGGLE_PORTFOLIO_INDEX_END -->

> Only publicly accessible notebooks are mirrored. Private notebooks are intentionally excluded.

---

## Repository Architecture

```text
Kaggle/
│
├── .github/
│   └── workflows/
│       └── sync-kaggle.yml
│
├── notebooks/
│   ├── competitions/
│   │   ├── competition-name/
│   │   │   └── notebook-name/
│   │   └── ...
│   │
│   └── personal/
│       └── notebook-name/
│
├── catalog/
│   └── notebooks.json
│
├── scripts/
│   ├── sync_kaggle.py
│   ├── test_sync.py
│   └── setup_local.sh
│
├── .gitignore
├── .sync-state.json
├── requirements.txt
├── SECURITY.md
└── README.md
```

### Directory Guide

| Directory | Purpose |
|---|---|
| `notebooks/competitions/` | Notebooks associated with Kaggle competitions |
| `notebooks/personal/` | Independent experiments and research |
| `catalog/` | Machine-readable notebook metadata |
| `scripts/` | Synchronization logic and automated tests |
| `.github/workflows/` | GitHub Actions automation |

---

## Automated Kaggle → GitHub Synchronization

This repository uses the Kaggle API, Python, and GitHub Actions to maintain an automatically updated mirror of my publicly accessible Kaggle notebook source code.

### Synchronization Pipeline

```text
                KAGGLE ACCOUNT
                      |
                      v
             Discover owned notebooks
                      |
                      v
              Retrieve notebook source
                      |
                      v
             Verify public visibility
                      |
                      v
             Extract notebook metadata
                      |
                      v
             Organize notebooks
                /           \
               v             v
         Competitions      Personal
          Notebooks        Research
               \             /
                \           /
                      |
                      v
              Generate JSON Catalog
                      |
                      v
              Update README Index
                      |
                      v
               Git Change Detection
                      |
                      v
              Commit Changes to GitHub
```

### Automation Features

| Feature | Implementation |
|---|---|
| Notebook discovery | Kaggle CLI |
| Existing notebook synchronization | Automated |
| New owned notebook discovery | Scheduled polling |
| Public visibility verification | Kaggle notebook metadata |
| Competition-based organization | Metadata-driven |
| Notebook source retrieval | Kaggle CLI |
| Notebook metadata extraction | JSON |
| Execution output removal | Automated |
| README index generation | Automated |
| JSON catalog generation | Automated |
| Change detection | Git |
| Automatic commits | GitHub Actions |

### Synchronization Schedule

The workflow runs every six hours and can also be triggered manually.

- **Frequency:** Every 6 hours.
- **Trigger:** GitHub Actions scheduled workflow.
- **Manual execution:** Available through the Actions tab.
- **Updates:** New eligible notebooks and changed notebook source are synchronized on the next successful run.

[View GitHub Actions Workflow](https://github.com/MUKUL-PRASAD-SIGH/Kaggle/actions/workflows/sync-kaggle.yml)

[View Workflow Execution History](https://github.com/MUKUL-PRASAD-SIGH/Kaggle/actions)

> Synchronization is periodic rather than instantaneous. GitHub Actions scheduled executions may occasionally be delayed.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Notebook development and synchronization |
| Kaggle API / CLI | Notebook discovery and retrieval |
| Jupyter Notebook | Interactive experimentation |
| Machine Learning | Predictive modeling and experiments |
| Deep Learning | Neural network research |
| Git | Version control |
| GitHub Actions | Continuous synchronization |
| JSON | Structured metadata and catalog |

---

## Running Locally

Clone the repository:

```bash
git clone https://github.com/MUKUL-PRASAD-SIGH/Kaggle.git
cd Kaggle
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Configure Kaggle Authentication

The automation uses the modern Kaggle API token through the `KAGGLE_API_TOKEN` environment variable.

Configure the token securely in your local environment. Never commit API credentials to this repository.

### Run Tests

```bash
python -m unittest discover -s scripts -p "test_*.py"
```

### Run Synchronization

```bash
python scripts/sync_kaggle.py
```

---

## Security & Publishing Policy

Since this is a public repository, synchronization follows a conservative publishing policy:

- Only notebooks verified as public are eligible for synchronization.
- Private notebooks are excluded.
- Notebook metadata must be available and valid.
- Saved Jupyter code-cell outputs are removed before publishing.
- API credentials are stored in GitHub Actions Secrets.
- Dataset files and model weights are not downloaded.
- Failed retrievals and incomplete notebook discovery abort synchronization before stale-folder cleanup.
- Previously synchronized notebook folders are managed through `.sync-state.json`.

Public notebook source code should still be reviewed for embedded API keys, sensitive information, and third-party licensing restrictions.

See [SECURITY.md](SECURITY.md).

---

## Long-Term Goals

This portfolio is intended to evolve beyond a static collection of notebooks.

My objectives are to:

- Explore challenging machine learning and artificial intelligence problems.
- Develop competitive solutions for research and coding competitions.
- Experiment with novel architectures and optimization techniques.
- Investigate efficient computational and algorithmic approaches.
- Improve the performance and reliability of machine learning systems.
- Maintain reproducible experiments and well-documented research.
- Build a comprehensive, accessible record of technical progress.

---

## Connect

<p align="center">
  <b>Mukul Prasad</b>
  <br />
  Computer Science & Engineering — Artificial Intelligence & Machine Learning
  <br />
  M. S. Ramaiah Institute of Technology, Bengaluru
</p>

<p align="center">
  <a href="https://github.com/MUKUL-PRASAD-SIGH">GitHub Profile</a> •
  <a href="https://www.kaggle.com/mukulprasad958">Kaggle Profile</a> •
  <a href="https://github.com/MUKUL-PRASAD-SIGH/Kaggle">Research Repository</a>
</p>

<p align="center">
  <i>Research. Experiment. Optimize. Repeat.</i>
</p>
