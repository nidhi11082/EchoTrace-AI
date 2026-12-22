"""Shared look and layout helpers for all pages."""
from html import escape

import streamlit as st

from utils.config import ROOT_DIR


def load_css() -> None:
    css = (ROOT_DIR / "assets" / "style.css").read_text(encoding="utf-8")
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def page_header(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="et-header"><h1>{escape(title)}</h1>'
        f"<p>{escape(subtitle)}</p></div>",
        unsafe_allow_html=True,
    )


def card(title: str, body: str) -> None:
    st.markdown(
        f'<div class="et-card"><h3>{escape(title)}</h3><p>{escape(body)}</p></div>',
        unsafe_allow_html=True,
    )


def planned(phase: int, features: list[str]) -> None:
    """Honest placeholder for a page whose logic is not built yet."""
    st.info(f"Not implemented yet. This page is built in Phase {phase}.")
    for feature in features:
        st.markdown(f"- {feature}")
