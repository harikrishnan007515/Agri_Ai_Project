"""
Global CSS Styles for AgriAI Streamlit Application
"""

import streamlit as st


def load_css():
    st.markdown("""
    <style>
    /* ── Google Fonts ── */
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=DM+Sans:wght@300;400;500;600&display=swap');

    /* ── Root Variables ── */
    :root {
        --green-900: #173404; --green-800: #27500A; --green-600: #3B6D11;
        --green-400: #639922; --green-200: #97C459; --green-100: #C0DD97; --green-50: #EAF3DE;
        --amber-800: #633806; --amber-400: #BA7517; --amber-100: #FAC775; --amber-50: #FAEEDA;
        --teal-800: #085041;  --teal-400: #1D9E75;  --teal-100: #9FE1CB;  --teal-50: #E1F5EE;
        --coral-800: #712B13; --coral-400: #D85A30; --coral-100: #F5C4B3; --coral-50: #FAECE7;
        --blue-50: #E6F1FB; --blue-800: #0C447C;
        --bg: #f5f3ee; --card: #ffffff;
        --border: rgba(60,50,20,0.12);
        --text: #1a1a0e; --muted: #6b6550;
    }

    /* ── Global ── */
    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif !important;
    }
    .main .block-container { padding: 1.5rem 2rem; max-width: 1400px; }
    .stApp { background: var(--bg); }

    /* ── Hide default Streamlit UI ── */
    #MainMenu, footer, header { visibility: hidden; }
    .stDeployButton { display: none; }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: #ffffff !important;
        border-right: 1px solid var(--border);
    }
    [data-testid="stSidebar"] > div { padding-top: 1rem; }

    /* ── Sidebar Brand ── */
    .sidebar-brand {
        display: flex; align-items: center; gap: 10px;
        padding: 0.5rem 0 1rem;
    }
    .sidebar-logo {
        width: 42px; height: 42px; background: var(--green-50);
        border-radius: 12px; display: flex; align-items: center;
        justify-content: center; font-size: 22px;
        border: 1px solid var(--green-100);
    }
    .brand-title {
        font-family: 'Playfair Display', serif !important;
        font-size: 20px; font-weight: 700; color: var(--green-800);
    }
    .brand-sub { font-size: 11px; color: var(--muted); }

    /* ── Status Card ── */
    .status-card {
        display: flex; align-items: center; gap: 10px;
        padding: 10px 12px; border-radius: 12px; margin: 0.5rem 0;
        border: 1px solid var(--border);
    }
    .status-card.online  { background: var(--green-50); border-color: var(--green-100); }
    .status-card.offline { background: var(--coral-50); border-color: var(--coral-100); }
    .dot {
        width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0;
    }
    .dot.green { background: #22c55e; box-shadow: 0 0 0 3px rgba(34,197,94,0.2); }
    .dot.red   { background: #ef4444; box-shadow: 0 0 0 3px rgba(239,68,68,0.2); }
    .status-title { font-size: 13px; font-weight: 600; color: var(--text); }
    .status-sub   { font-size: 11px; color: var(--muted); }

    /* ── Page Header ── */
    .page-header {
        background: linear-gradient(135deg, var(--green-800) 0%, var(--green-600) 100%);
        border-radius: 18px; padding: 2rem 2.5rem;
        margin-bottom: 1.5rem; color: white;
        position: relative; overflow: hidden;
    }
    .page-header::after {
        content: '🌾'; position: absolute; right: 2rem; top: 50%;
        transform: translateY(-50%); font-size: 80px; opacity: 0.15;
    }
    .page-header h1 {
        font-family: 'Playfair Display', serif !important;
        font-size: 28px; font-weight: 700; margin-bottom: 6px; color: white !important;
    }
    .page-header p { font-size: 14px; opacity: 0.85; margin: 0; }

    /* ── Chat Messages ── */
    .chat-container {
        max-height: 520px; overflow-y: auto;
        padding: 1rem; border-radius: 16px;
        background: var(--bg); border: 1px solid var(--border);
        margin-bottom: 1rem;
    }
    .msg-row { display: flex; gap: 12px; margin-bottom: 1.2rem; align-items: flex-start; }
    .msg-row.user { flex-direction: row-reverse; }

    .msg-avatar {
        width: 38px; height: 38px; border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-size: 18px; flex-shrink: 0;
    }
    .msg-avatar.bot  { background: var(--green-50); border: 1px solid var(--green-100); }
    .msg-avatar.user { background: var(--amber-50); border: 1px solid var(--amber-100); }

    .msg-bubble {
        max-width: 75%; padding: 12px 16px;
        border-radius: 16px; font-size: 14px; line-height: 1.65;
    }
    .msg-bubble.bot  {
        background: var(--card); border: 1px solid var(--border);
        border-top-left-radius: 4px; color: var(--text);
    }
    .msg-bubble.user {
        background: var(--green-800); color: white;
        border-top-right-radius: 4px;
    }

    .msg-meta {
        display: flex; gap: 8px; align-items: center;
        margin-top: 6px; flex-wrap: wrap;
    }
    .tag {
        font-size: 10px; font-weight: 600; padding: 2px 8px;
        border-radius: 6px; white-space: nowrap;
    }
    .tag-category { background: var(--teal-50); color: var(--teal-800); }
    .tag-language { background: var(--blue-50); color: var(--blue-800); }
    .tag-urgency  { background: var(--coral-50); color: var(--coral-800); }
    .tag-time     { background: var(--green-50); color: var(--green-800); font-size: 10px; }

    .conf-row {
        display: flex; align-items: center; gap: 8px;
        margin-top: 4px;
    }
    .conf-label { font-size: 10px; color: var(--muted); }
    .conf-bar {
        flex: 1; height: 4px; background: var(--border);
        border-radius: 2px; max-width: 120px;
    }
    .conf-fill { height: 100%; border-radius: 2px; background: var(--green-400); }

    /* ── Typing Indicator ── */
    .typing-dots { display: flex; gap: 4px; align-items: center; padding: 4px 0; }
    .typing-dot {
        width: 7px; height: 7px; border-radius: 50%;
        background: var(--green-400); animation: bounce 1.2s infinite;
    }
    .typing-dot:nth-child(2) { animation-delay: 0.2s; }
    .typing-dot:nth-child(3) { animation-delay: 0.4s; }
    @keyframes bounce { 0%,80%,100%{transform:translateY(0)} 40%{transform:translateY(-6px)} }

    /* ── Language Selector ── */
    .lang-grid {
        display: grid; grid-template-columns: repeat(4, 1fr);
        gap: 6px; margin-bottom: 1rem;
    }
    .lang-btn {
        padding: 8px 4px; border-radius: 10px;
        border: 1.5px solid var(--border);
        background: white; cursor: pointer; text-align: center;
        font-size: 12px; font-weight: 500; color: var(--text);
        transition: all 0.2s;
    }
    .lang-btn:hover  { background: var(--green-50); border-color: var(--green-200); }
    .lang-btn.active { background: var(--green-800); color: white; border-color: var(--green-800); }

    /* ── Cards ── */
    .info-card {
        background: white; border-radius: 14px;
        border: 1px solid var(--border);
        padding: 1.2rem 1.4rem; margin-bottom: 1rem;
    }
    .info-card h4 {
        font-size: 13px; text-transform: uppercase; letter-spacing: 0.8px;
        color: var(--muted); font-weight: 600; margin-bottom: 10px;
    }

    .metric-card {
        background: white; border-radius: 12px;
        border: 1px solid var(--border);
        padding: 1rem 1.2rem; text-align: center;
    }
    .metric-val {
        font-size: 28px; font-weight: 700;
        color: var(--green-800); line-height: 1;
    }
    .metric-label { font-size: 12px; color: var(--muted); margin-top: 4px; }

    /* ── Category Badge ── */
    .cat-badge {
        display: inline-flex; align-items: center; gap: 6px;
        padding: 6px 12px; border-radius: 20px;
        font-size: 12px; font-weight: 600;
        background: var(--teal-50); color: var(--teal-800);
        border: 1px solid var(--teal-100);
    }

    /* ── Welcome Card ── */
    .welcome-card {
        background: linear-gradient(135deg, var(--green-900) 0%, var(--green-700, #2d5a0f) 100%);
        border-radius: 18px; padding: 2.5rem;
        text-align: center; color: white; margin-bottom: 1.5rem;
    }
    .welcome-card h2 {
        font-family: 'Playfair Display', serif !important;
        font-size: 26px; font-weight: 700; color: white !important; margin-bottom: 8px;
    }
    .welcome-card p { font-size: 14px; opacity: 0.85; margin: 0; }
    .welcome-emoji { font-size: 52px; margin-bottom: 12px; }

    /* ── Quick Chips ── */
    .chips-row { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin-top: 16px; }
    .chip {
        background: rgba(255,255,255,0.15);
        border: 1px solid rgba(255,255,255,0.3);
        color: white; font-size: 12px; padding: 6px 14px;
        border-radius: 20px; cursor: pointer; font-family: 'DM Sans', sans-serif;
    }

    /* ── Strimlit Overrides ── */
    .stButton > button {
        background: var(--green-800) !important;
        color: white !important; border: none !important;
        border-radius: 12px !important; font-weight: 500 !important;
        font-family: 'DM Sans', sans-serif !important;
        transition: all 0.2s !important;
    }
    .stButton > button:hover {
        background: var(--green-600) !important;
        transform: translateY(-1px);
    }
    .stTextArea textarea {
        border-radius: 12px !important;
        border: 1.5px solid var(--border) !important;
        font-family: 'DM Sans', sans-serif !important;
        font-size: 14px !important;
        background: white !important;
    }
    .stTextArea textarea:focus {
        border-color: var(--green-400) !important;
        box-shadow: 0 0 0 2px rgba(99,153,34,0.15) !important;
    }
    .stSelectbox > div > div {
        border-radius: 12px !important;
        border: 1.5px solid var(--border) !important;
    }
    div[data-testid="stMetric"] {
        background: white; border-radius: 12px;
        padding: 1rem; border: 1px solid var(--border);
    }
    .stRadio > label { font-size: 14px !important; }
    .stExpander { border-radius: 12px !important; border: 1px solid var(--border) !important; }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 4px; height: 4px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 2px; }

    /* ── Dashboard Chart Containers ── */
    .chart-card {
        background: white; border-radius: 14px;
        border: 1px solid var(--border); padding: 1.2rem;
    }

    /* ── History Table ── */
    .history-row {
        background: white; border-radius: 12px;
        border: 1px solid var(--border); padding: 12px 16px;
        margin-bottom: 8px; transition: border-color 0.2s;
    }
    .history-row:hover { border-color: var(--green-200); }
    .history-q { font-size: 14px; font-weight: 500; color: var(--text); }
    .history-meta { font-size: 12px; color: var(--muted); margin-top: 4px; }

    /* ── Settings ── */
    .settings-section {
        background: white; border-radius: 14px;
        border: 1px solid var(--border); padding: 1.5rem;
        margin-bottom: 1rem;
    }
    .settings-section h3 {
        font-size: 16px; font-weight: 600; color: var(--text);
        margin-bottom: 1rem; padding-bottom: 8px;
        border-bottom: 1px solid var(--border);
    }
    </style>
    """, unsafe_allow_html=True)
