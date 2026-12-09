"""Compatibility entry point.

The maintained application lives in streamlit_app.py.
This file remains so existing Streamlit deployments configured to
run dashboard.py continue to load the upgraded dashboard.
"""
import streamlit_app  # noqa: F401
