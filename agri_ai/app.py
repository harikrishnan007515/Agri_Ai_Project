"""
AgriAI - Multilingual Farmer Query Classification and Response System
Main Streamlit Application Entry Point
"""

import streamlit as st
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

from utils.session_manager import init_session
from utils.styles import load_css
from pages.chat_page import render_chat_page
from pages.dashboard_page import render_dashboard_page
from pages.history_page import render_history_page
from pages.settings_page import render_settings_page
from pages.about_page import render_about_page

# ── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AgriAI - Farmer Query System",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://kisan.gov.in",
        "About": "AI-Based Multilingual Farmer Query Classification and Response System"
    }
)

# ── Load CSS ───────────────────────────────────────────────────────────────
load_css()

# ── Initialize Session ─────────────────────────────────────────────────────
init_session()

# ── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-logo">🌾</div>
        <div>
            <div class="brand-title">AgriAI</div>
            <div class="brand-sub">Farmer Query System</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Navigation
    st.markdown("### 📌 Navigation")
    page = st.radio(
        label="Navigation",
        options=["💬 Chat", "📊 Dashboard", "📜 History", "⚙️ Settings", "ℹ️ About"],
        index=0,
        label_visibility="collapsed"
    )

    st.markdown("---")

    # Ollama Status
    from utils.ollama_client import check_ollama_status
    status = check_ollama_status()
    if status["online"]:
        st.markdown(f"""
        <div class="status-card online">
            <span class="dot green"></span>
            <div>
                <div class="status-title">Ollama phi3 Online</div>
                <div class="status-sub">Model: {status.get('model','phi3')}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="status-card offline">
            <span class="dot red"></span>
            <div>
                <div class="status-title">Ollama Offline</div>
                <div class="status-sub">Using fallback responses</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Session Stats
    st.markdown("### 📈 Session Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Queries", st.session_state.get("query_count", 0))
        st.metric("Languages", len(st.session_state.get("used_languages", set())))
    with col2:
        st.metric("Categories", len(st.session_state.get("used_categories", set())))
        avg_conf = st.session_state.get("avg_confidence", 0)
        st.metric("Avg Conf.", f"{avg_conf:.0%}" if avg_conf else "—")

    st.markdown("---")

    # Quick Ollama Setup
    with st.expander("🛠️ Ollama Setup"):
        st.code("# 1. Install Ollama\ncurl -fsSL https://ollama.ai/install.sh | sh", language="bash")
        st.code("# 2. Pull phi3 model\nollama pull phi3", language="bash")
        st.code("# 3. Start server\nOLLAMA_ORIGINS='*' ollama serve", language="bash")

# ── Page Routing ───────────────────────────────────────────────────────────
if page == "💬 Chat":
    render_chat_page()
elif page == "📊 Dashboard":
    render_dashboard_page()
elif page == "📜 History":
    render_history_page()
elif page == "⚙️ Settings":
    render_settings_page()
elif page == "ℹ️ About":
    render_about_page()
