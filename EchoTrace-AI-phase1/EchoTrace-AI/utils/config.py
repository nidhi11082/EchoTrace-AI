"""Central configuration. Change settings here, not inside modules."""
from dataclasses import dataclass
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
MODELS_DIR = ROOT_DIR / "models"
REPORTS_DIR = ROOT_DIR / "reports"


@dataclass(frozen=True)
class AudioConfig:
    """Audio settings shared by training and inference.

    Both paths must use identical values, otherwise the model sees data at
    inference time that does not match what it learned from.
    """

    sample_rate: int = 16_000        # ASVspoof audio is 16 kHz
    min_duration_s: float = 1.0
    max_duration_s: float = 300.0
    max_file_mb: int = 25
    allowed_extensions: tuple[str, ...] = (".wav", ".mp3", ".flac")
    # Segment analysis
    window_s: float = 4.0
    hop_s: float = 2.0
    # Spectral features
    n_fft: int = 512                 # 32 ms at 16 kHz
    hop_length: int = 160            # 10 ms at 16 kHz
    n_mels: int = 80
    n_mfcc: int = 20


AUDIO = AudioConfig()

# Expected model files, produced by the training scripts in later phases
MODEL_FILES = {
    "Baseline (Random Forest / XGBoost)": MODELS_DIR / "baseline.joblib",
    "CNN (log-Mel)": MODELS_DIR / "cnn_best.pt",
}

DISCLAIMER = (
    "EchoTrace AI gives probabilistic assessments, not proof. A model can be "
    "wrong, especially on voices, codecs or synthesis methods unlike its "
    "training data. Do not use a result as the sole basis for any accusation "
    "or decision."
)
