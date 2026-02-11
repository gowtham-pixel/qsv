import streamlit as st
from google_auth import handle_google_callback, logout_user
from login_page import render_login_page
from ibm_app import run_ibm_app

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Quantum State Visualizer",
    layout="wide",
)

# ---------------- Session Defaults ----------------
if "is_authenticated" not in st.session_state:
    st.session_state.is_authenticated = False

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = None  # "google" | "guest"

if "user_info" not in st.session_state:
    st.session_state.user_info = None

# ---------------- OAuth Callback (MUST BE FIRST) ----------------
handle_google_callback()

# ---------------- Logout Handler ----------------
if st.session_state.get("logout_requested"):
    logout_user()          # logout_user() already clears session
    st.rerun()

# ---------------- Router ----------------
if not st.session_state.is_authenticated:
    render_login_page()
    st.stop()

# ---------------- Protected App ----------------
run_ibm_app()
