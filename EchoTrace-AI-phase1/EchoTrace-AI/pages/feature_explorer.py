from utils.ui import page_header, planned

page_header("Feature Explorer", "Inspect what is measured from the audio.")
planned(
    3,
    [
        "MFCC, Mel spectrogram and chroma",
        "Spectral centroid, bandwidth and rolloff",
        "Zero crossing rate",
    ],
)
