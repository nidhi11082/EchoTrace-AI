from utils.ui import page_header, planned

page_header("Model Performance", "Compare models on held-out data.")
planned(
    6,
    [
        "Accuracy, precision, recall and F1",
        "ROC-AUC, equal error rate and confusion matrix",
        "Results computed by evaluation scripts only",
    ],
)
