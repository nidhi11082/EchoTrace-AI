# EchoTrace AI

Audio deepfake detection and voice forensics platform (work in progress).

> Results are probabilistic assessments, not proof of authenticity.

## Status

| Phase | Content | State |
|---|---|---|
| 1 | Structure, environment, app shell | Done |
| 2 | Upload, preprocessing, visualisation | Planned |
| 3 | Features and baseline model | Planned |
| 4 | CNN training and inference | Planned |
| 5 | Segment analysis | Planned |
| 6 | Explainability and evaluation | Planned |
| 7 | Full dashboard | Planned |
| 8 | PDF reports | Planned |
| 9 | Documentation, tests, deployment | Planned |

## Setup (Windows, PowerShell)

Requires 64-bit Python 3.12 and Git.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
pytest
streamlit run app.py
```

If activation is blocked, run this once in the same window, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

In VS Code: `Ctrl+Shift+P` > **Python: Select Interpreter** > choose `.venv`.

## Datasets (needed from Phase 3; not included)

| Dataset | Use here | Source |
|---|---|---|
| ASVspoof 2019 LA | Primary: training and evaluation | https://datashare.ed.ac.uk/handle/10283/3336 |
| Fake-or-Real | Cross-dataset test | https://bil.eecs.yorku.ca/datasets/ |
| WaveFake | Optional extra test | https://zenodo.org/record/5642694 |

Check each licence before use. Datasets go in `data/raw/` and are git-ignored.

See [docs/architecture.md](docs/architecture.md).
