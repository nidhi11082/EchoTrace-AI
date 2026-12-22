# Architecture

```mermaid
flowchart TD
    U[WAV / MP3 / FLAC upload] --> V[Validate: type, size, duration]
    V --> P[Preprocess: mono, 16 kHz, trim, normalise]
    P --> F[Handcrafted features]
    P --> M[Log-Mel spectrogram]
    F --> B[Baseline: Random Forest / XGBoost]
    M --> C[CNN: PyTorch]
    P --> S[Overlapping windows]
    S --> B
    S --> C
    B --> E[SHAP explanations]
    B --> D[Streamlit dashboard]
    C --> D
    S --> D
    E --> D
    D --> R[PDF report]
```

## Training flow (offline)

```mermaid
flowchart LR
    A[data/raw] --> B[prepare_dataset: manifest and speaker-disjoint splits]
    B --> C[train_baseline]
    B --> D[train_cnn]
    C --> E[evaluate]
    D --> E
    E --> F[models/ and metrics files]
```

## Design decisions

1. **One preprocessing path** for training and inference, to avoid mismatch.
2. **Binary labels** (bona fide vs spoof), matching what the datasets contain.
3. **No denoising before the model by default.** It can remove synthesis artefacts.
4. **Leakage control:** speaker-disjoint splits; scalers and thresholds are fitted
   on train and validation data only, never on test data.
5. **Shortcut checks:** silence length, loudness and file format can differ by class
   and let a model cheat.
6. **Metrics:** equal error rate (EER) in addition to the usual classification metrics.
