import streamlit as st
from google_auth import start_google_login


def render_login_page():


    st.markdown("<div style='margin-top:20px'></div>", unsafe_allow_html=True)

    # -------------------------------------------------
    # App logo
    # -------------------------------------------------
    st.image("logo.png", width=160)

    # -------------------------------------------------
    # Title card (same as main app)
    # -------------------------------------------------
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
            padding:22px;
            border-radius:16px;
            text-align:center;
            margin-top:15px;
            margin-bottom:30px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.4);
        ">
            <h1 style="color:#00f7ff; margin:0;">
                Quantum State Visualizer
            </h1>
            <p style="color:#b8e9ff; margin-top:8px; font-size:14px;">
                Manual Gate Palette · Live QASM · Visualization · IBM Backends
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # -------------------------------------------------
    # Centered auth controls (NOT compressed)
    # -------------------------------------------------
    left, center, right = st.columns([1, 1.4, 1])

    with center:
        # -------- Google Sign-In (logo + button) --------
        gcol1, gcol2 = st.columns([1, 5])

        with gcol1:
            st.image(
                "https://www.gstatic.com/firebasejs/ui/2.0.0/images/auth/google.svg",
                width=24
            )

        with gcol2:
            if st.button(
                "Sign in with Google",
                use_container_width=True,
                type="primary",
            ):
                start_google_login()

        # -------- Guest mode --------
        if st.button(
            "🔓 Continue without login (Guest)",
            use_container_width=True
        ):
            st.session_state.is_authenticated = True
            st.session_state.auth_mode = "guest"
            st.rerun()

        st.caption(
            "Guest mode runs locally. IBM Real Hardware requires Google login."
        )
