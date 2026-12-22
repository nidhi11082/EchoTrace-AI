import streamlit as st

from utils.environment import dataset_folders, model_status, package_versions
from utils.ui import card, page_header

page_header(
    "EchoTrace AI",
    "Estimate whether a voice recording is genuine or spoofed, see which "
    "parts look suspicious, and understand why.",
)

columns = st.columns(3)
with columns[0]:
    card("Detect", "Score speech with a feature-based model and a CNN trained on log-Mel spectrograms.")
with columns[1]:
    card("Localise", "Score overlapping windows to estimate which regions deserve a closer listen.")
with columns[2]:
    card("Explain", "Show which measured features pushed a prediction, and export a forensic report.")

st.subheader("System status")
st.caption("Read live from this machine.")

left, middle, right = st.columns(3)
versions = package_versions()
installed = sum(v is not None for v in versions.values())
left.metric("Dependencies installed", f"{installed} / {len(versions)}")

models = model_status()
middle.metric("Trained models", f"{sum(models.values())} / {len(models)}")

datasets = dataset_folders()
right.metric("Dataset folders", len(datasets))

if not any(models.values()):
    st.warning("No trained model yet, so no predictions can be made. Training starts in Phase 3.")

with st.expander("Details"):
    st.table(
        [{"Package": n, "Version": v or "NOT INSTALLED"} for n, v in versions.items()]
    )
    for name, ready in models.items():
        st.write(f"{name}: {'available' if ready else 'not trained'}")
    st.write("Datasets in data/raw:", ", ".join(datasets) if datasets else "none")
