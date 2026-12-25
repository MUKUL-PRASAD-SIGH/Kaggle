# Kaggle Portfolio & Research Lab

\<p align="center">   \<img src="[https://img.shields.io/badge/Kaggle-Competition%20%7C%20Research-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white](https://img.shields.io/badge/Kaggle-Competition%20%7C%20Research-20BEFF?style=for-the-badge\&logo=kaggle\&logoColor=white)" alt="Kaggle"/>   \<img src="[https://img.shields.io/badge/Python-Research%20%26%20Engineering-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-Research%20%26%20Engineering-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>   \<img src="[https://img.shields.io/badge/GitHub-Automated%20Portfolio-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-Automated%20Portfolio-181717?style=for-the-badge\&logo=github)" alt="GitHub"/> \</p>

\<p align="center">   \<b>Experiments. Algorithms. Optimization. Competition Research.\</b>   \<br/>   A continuously maintained collection of my Kaggle notebooks, machine learning experiments, algorithmic implementations, and computational research. \</p>

\<p align="center">
&#x20; \<a href="[https://www.kaggle.com/](https://www.kaggle.com/)">Kaggle\</a> •
&#x20; \<a href="[https://github.com/MUKUL-PRASAD-SIGH](https://github.com/MUKUL-PRASAD-SIGH)">GitHub\</a> •
&#x20; \<a href="[https://github.com/MUKUL-PRASAD-SIGH/Kaggle/actions](https://github.com/MUKUL-PRASAD-SIGH/Kaggle/actions)">Automation\</a>
\</p>

---

## About This Repository

Welcome to my Kaggle research and experimentation repository.

I'm **Mukul Prasad**, a Computer Science and Engineering student specializing in Artificial Intelligence and Machine Learning at M. S. Ramaiah Institute of Technology, Bengaluru.

This repository serves as a centralized archive of my work across Kaggle competitions, machine learning research, optimization challenges, computational experiments, and data science projects.

Rather than maintaining isolated notebooks, I use an automated Kaggle-to-GitHub pipeline to maintain a continuously updated, organized, and publicly accessible record of my work.

My focus areas include:

- Machine Learning and Deep Learning
- Artificial Intelligence and Generative AI
- Large Language Models and Inference Optimization
- Reinforcement Learning and Intelligent Agents
- Quantum Computing and Circuit Optimization
- Computational Optimization and Algorithm Design
- Data Science, Predictive Modeling, and Statistical Analysis
- Kaggle competitions and experimental research

## Portfolio at a Glance

| Category          | Description                                 |
| ----------------- | ------------------------------------------- |
| Kaggle Notebooks  | Public notebooks automatically synchronized |
| Competitions      | Competition-linked research and experiments |
| Personal Projects | Independent ML and AI experiments           |
| Catalog           | Machine-readable notebook inventory         |
| Automation        | Scheduled Kaggle-to-GitHub synchronization  |

**The portfolio is updated automatically as new public notebooks are discovered and existing notebook source changes are detected.**

## Repository Structure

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
│   │   │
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

| Directory                 | Purpose                                       |
| ------------------------- | --------------------------------------------- |
| `notebooks/competitions/` | Notebooks associated with Kaggle competitions |
| `notebooks/personal/`     | Independent notebooks and experiments         |
| `catalog/`                | Generated notebook metadata and inventory     |
| `scripts/`                | Synchronization logic and automated tests     |
| `.github/workflows/`      | GitHub Actions automation                     |

## Kaggle Notebook Index

\<!-- KAGGLE_PORTFOLIO_INDEX_START -->

## Kaggle notebook portfolio

*No public notebooks have been synchronized yet. Run the workflow to populate this section.*

\<!-- KAGGLE_PORTFOLIO_INDEX_END -->

---

## Automated Kaggle → GitHub Synchronization

This repository uses GitHub Actions and the Kaggle API to maintain an automatically updated mirror of my public Kaggle notebook source code.

### How It Works

```text
          KAGGLE ACCOUNT
                 |
                 v
       Discover owned notebooks
                 |
                 v
        Verify notebook visibility
                 |
                 v
       Pull notebook source + metadata
                 |
                 v
       Organize notebooks by category
                 |
          +------+------+
          |             |
          v             v
     Competition     Personal
      Notebooks      Notebooks
          |             |
          +------+------+
                 |
                 v
       Generate JSON catalog
                 |
                 v
       Update portfolio README
                 |
                 v
       Commit changes to GitHub
```

### Synchronization Features

| Feature                           | Implementation          |
| --------------------------------- | ----------------------- |
| Automatic notebook discovery      | Kaggle CLI              |
| Existing notebook synchronization | Automated               |
| New public notebook discovery     | Automated               |
| Source-code update detection      | Git version control     |
| Competition-based organization    | Automated               |
| Notebook metadata extraction      | Automated               |
| README index generation           | Automated               |
| JSON inventory generation         | Automated               |
| Private notebook protection       | Visibility verification |
| Saved execution-output removal    | Automated               |
| Change detection                  | Git                     |
| Repository updates                | GitHub Actions          |

### Synchronization Schedule

The workflow runs every six hours using GitHub Actions.

It can also be triggered manually whenever needed.

**Scheduled workflow:** `.github/workflows/sync-kaggle.yml`

[View synchronization workflow](https://github.com/MUKUL-PRASAD-SIGH/Kaggle/actions/workflows/sync-kaggle.yml)

### Security and Publishing

This repository is public, so synchronization follows a conservative publishing policy:

- Only notebooks explicitly verified as public are mirrored.
- Private notebooks are excluded.
- Notebook metadata must be available and valid.
- Saved cell outputs are stripped from Jupyter notebooks before publishing.
- API credentials are stored in GitHub Actions Secrets.
- Dataset files and model weights are not downloaded.
- Incomplete discovery or failed notebook retrieval aborts synchronization before stale-file cleanup.

Public source code should still be reviewed for credentials, personal information, and third-party licensing restrictions.

See [SECURITY.md](SECURITY.md).

---

## Technology Stack

| Technology        | Usage                                   |
| ----------------- | --------------------------------------- |
| Python            | Notebook development and automation     |
| Kaggle API / CLI  | Notebook discovery and retrieval        |
| Jupyter Notebooks | Experimentation and research            |
| Machine Learning  | Predictive modeling and experimentation |
| Deep Learning     | Neural network research                 |
| Git               | Version control                         |
| GitHub Actions    | Continuous synchronization              |
| JSON              | Structured notebook metadata            |

## Running the Synchronization Locally

Clone the repository:

```bash
git clone https://github.com/MUKUL-PRASAD-SIGH/Kaggle.git
cd Kaggle
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure Kaggle authentication using a supported Kaggle API token or credentials file.

Run the offline tests:

```bash
python -m unittest discover -s scripts -p "test_*.py"
```

Run synchronization:

```bash
python scripts/sync_kaggle.py
```

## Goals

This portfolio is intended to be more than an archive.

My long-term goals are to:

- Explore challenging machine learning and AI problems.
- Develop competitive solutions for research and coding competitions.
- Experiment with novel model architectures and optimization strategies.
- Study reproducible computational approaches.
- Improve the efficiency of machine learning systems.
- Maintain an accessible and verifiable record of my technical work.

---

## Connect

\<p align="center">
&#x20; \<b>Mukul Prasad\</b>
&#x20; \<br/>
&#x20; Computer Science & Engineering — AI & ML
&#x20; \<br/>
&#x20; M. S. Ramaiah Institute of Technology, Bengaluru
\</p>

\<p align="center">
&#x20; \<a href="[https://github.com/MUKUL-PRASAD-SIGH](https://github.com/MUKUL-PRASAD-SIGH)">GitHub\</a> •
&#x20; \<a href="[https://github.com/MUKUL-PRASAD-SIGH/Kaggle](https://github.com/MUKUL-PRASAD-SIGH/Kaggle)">Kaggle Portfolio Repository\</a>
\</p>

---

\<p align="center">
&#x20; \<i>Research. Experiment. Optimize. Repeat.\</i>
\</p>
