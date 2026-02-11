import os
import streamlit as st
from google_auth_oauthlib.flow import Flow
from google.oauth2 import id_token
from google.auth.transport import requests

# ---------------- Environment ----------------
CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID")
CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET")
REDIRECT_URI = os.environ.get("REDIRECT_URI")

SCOPES = ["openid", "email", "profile"]


# ---------------- OAuth Flow ----------------
def _get_flow(state=None):
    return Flow.from_client_config(
        {
            "web": {
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [REDIRECT_URI],
            }
        },
        scopes=SCOPES,
        redirect_uri=REDIRECT_URI,
        state=state,
    )


# ---------------- Start Google Login ----------------
def start_google_login():
    flow = _get_flow()

    auth_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent",
    )

    st.session_state.oauth_state = state

    # Hard redirect (Streamlit + Railway safe)
    st.markdown(
        f'<meta http-equiv="refresh" content="0; url={auth_url}">',
        unsafe_allow_html=True,
    )


# ---------------- Handle OAuth Callback ----------------
def handle_google_callback():
    params = st.query_params

    code = params.get("code")
    returned_state = params.get("state")

    if not code or not returned_state:
        return

    stored_state = st.session_state.get("oauth_state")

    if returned_state != stored_state:
        st.error("OAuth state mismatch")
        return

    try:
        flow = _get_flow(state=returned_state)
        flow.fetch_token(code=code)

        info = id_token.verify_oauth2_token(
            flow.credentials.id_token,
            requests.Request(),
            CLIENT_ID,
        )

        st.session_state.is_authenticated = True
        st.session_state.auth_mode = "google"
        st.session_state.user_info = {
            "name": info.get("name"),
            "email": info.get("email"),
            "picture": info.get("picture")
        }

        st.session_state.pop("oauth_state", None)
        st.query_params.clear()

        st.rerun()

    except Exception as e:
        st.error(f"Google login failed: {e}")



# ---------------- Logout ----------------
def logout_user():
    st.session_state.clear()
