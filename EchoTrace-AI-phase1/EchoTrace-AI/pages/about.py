import streamlit as st

from utils.config import DISCLAIMER
from utils.ui import page_header

page_header("About the Project", "Scope, method and limits.")
st.markdown(
    """
EchoTrace AI is a student research and portfolio project on audio
anti-spoofing. It compares a feature-based baseline with a CNN, scores audio
in overlapping windows and explains predictions.

**Scope.** The target is binary: *bona fide* (genuine) against *spoof*
(text-to-speech and voice conversion). Splicing and other editing are not
reliably covered by these labels.
"""
)
st.warning(DISCLAIMER)
