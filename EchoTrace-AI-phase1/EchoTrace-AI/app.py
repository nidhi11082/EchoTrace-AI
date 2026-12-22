"""EchoTrace AI entry point. Run with:  streamlit run app.py"""
import streamlit as st

from utils.config import DISCLAIMER
from utils.ui import load_css

st.set_page_config(page_title="EchoTrace AI", page_icon="🎙️", layout="wide")
load_css()

# st.navigation replaces Streamlit's automatic pages/ discovery
navigation = st.navigation(
    [
        st.Page("pages/dashboard.py", title="Overview Dashboard", default=True),
        st.Page("pages/audio_analysis.py", title="Audio Analysis"),
        st.Page("pages/segment_detection.py", title="Segment Detection"),
        st.Page("pages/feature_explorer.py", title="Feature Explorer"),
        st.Page("pages/model_performance.py", title="Model Performance"),
        st.Page("pages/reports.py", title="Forensic Reports"),
        st.Page("pages/about.py", title="About the Project"),
    ]
)
st.sidebar.caption(DISCLAIMER)
navigation.run()
