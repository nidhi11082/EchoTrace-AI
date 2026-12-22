"""Checks what is actually installed and available on this machine."""
from importlib import metadata
from pathlib import Path

from utils.config import MODEL_FILES, RAW_DATA_DIR

REQUIRED_PACKAGES = (
    "numpy", "pandas", "scipy", "librosa", "soundfile", "scikit-learn",
    "xgboost", "shap", "torch", "streamlit", "plotly", "matplotlib",
    "reportlab", "joblib",
)


def package_versions(packages=REQUIRED_PACKAGES) -> dict[str, str | None]:
    """Return {package: version}, with None for packages not installed."""
    versions: dict[str, str | None] = {}
    for name in packages:
        try:
            versions[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            versions[name] = None
    return versions


def model_status(model_files: dict[str, Path] = MODEL_FILES) -> dict[str, bool]:
    """Return {model name: whether its trained file exists}."""
    return {name: path.is_file() for name, path in model_files.items()}


def dataset_folders(raw_dir: Path = RAW_DATA_DIR) -> list[str]:
    """Return the names of dataset folders placed in data/raw."""
    if not raw_dir.is_dir():
        return []
    return sorted(p.name for p in raw_dir.iterdir() if p.is_dir())
