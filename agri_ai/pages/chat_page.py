"""
Chat Page — Main Farmer Query Interface
FIXED: Uses st.chat_message for reliable rendering of both user and bot messages
"""

import streamlit as st
import time
from datetime import datetime

from utils.ollama_client import (
    detect_language, classify_query, detect_urgency,
    query_ollama, LANGUAGES, CATEGORIES, check_ollama_status
)
from utils.session_manager import save_query, update_session_stats
from utils.fallback_responses import get_fallback_response


def render_chat_page():
    st.markdown("""
    <div class="page-header">
        <h1>🌾 Farmer Query Assistant</h1>
        <p>Ask any farming question in your language — powered by Ollama phi3 AI</p>
    </div>
    """, unsafe_allow_html=True)

    col_chat, col_ctrl = st.columns([2, 1], gap="large")

    with col_ctrl:
        render_controls()

    with col_chat:
        render_chat_area()


# ── Controls Panel ─────────────────────────────────────────────────────────
def render_controls():
    st.markdown("### 🌐 Select Language")
    lang_list = list(LANGUAGES.keys())
    flags = [f"{LANGUAGES[l]['flag']} {l}" for l in lang_list]
    sel_idx = lang_list.index(st.session_state.get("selected_language", "English"))
    choice = st.selectbox("Language", flags, index=sel_idx, label_visibility="collapsed")
    st.session_state.selected_language = lang_list[flags.index(choice)]

    st.markdown("---")

    st.markdown("### ⚡ Quick Queries")
    quick = {
        "🍅 Tomato yellow leaves":  "My tomato leaves are turning yellow and falling. What disease is it?",
        "🌾 Paddy fertilizer":      "What is the best fertilizer schedule for paddy/rice crop?",
        "💧 Drip irrigation":       "How to set up drip irrigation for cotton? What is the PMKSY subsidy?",
        "📈 Wheat MSP price":       "What is the current MSP for wheat? Where to sell at the best price?",
        "🐛 Bollworm control":      "Heavy bollworm attack on my cotton crop. What pesticide should I use?",
        "🏛️ PM-Kisan scheme":       "How do I apply for PM-Kisan scheme? What documents are needed?",
        "🌧 Pre-monsoon tips":      "What should I do before monsoon to protect my crops?",
        "🌱 Soil fertility":        "How to improve my soil fertility? Where to get free soil testing?",
    }
    for label, query_text in quick.items():
        if st.button(label, key=f"quick_{label}", use_container_width=True):
            st.session_state["pending_query"] = query_text
            st.session_state["pending_lang"]  = st.session_state.selected_language
            st.rerun()

    st.markdown("---")

    st.markdown("### 🗣️ Multilingual Samples")
    ml_samples = {
        "தமிழ்: நெல் நோய்":       ("என் நெல் பயிரில் இலைகள் மஞ்சள் நிறமாக மாறுகின்றன. என்ன நோய்?", "Tamil"),
        "हिन्दी: गेहूं उर्वरक":    ("गेहूं की फसल के लिए सबसे अच्छा खाद कौन सा है?", "Hindi"),
        "తెలుగు: పత్తి తెగులు":   ("నా పత్తి పంటలో తెగులు వచ్చింది. ఏం చేయాలి?", "Telugu"),
    }
    for label, (q, lang) in ml_samples.items():
        if st.button(label, key=f"ml_{label}", use_container_width=True):
            st.session_state.selected_language = lang
            st.session_state["pending_query"] = q
            st.session_state["pending_lang"]  = lang
            st.rerun()

    st.markdown("---")

    status = check_ollama_status()
    if status["online"]:
        st.success(f"🤖 **Ollama Online**\nModel: `{status.get('model', 'phi3')}`")
    else:
        st.warning("📚 **Fallback Mode**\nOllama offline — using expert responses")

    if st.button("🗑️ Clear Chat", use_container_width=True, key="clear_btn"):
        st.session_state.messages = []
        st.rerun()


# ── Chat Display + Input ───────────────────────────────────────────────────
def render_chat_area():
    msgs = st.session_state.get("messages", [])

    if not msgs:
        st.markdown("""
        <div class="welcome-card">
            <div class="welcome-emoji">🌾</div>
            <h2>Welcome, Farmer!</h2>
            <p>Ask any farming question in your language.<br>
            Supports Tamil, Hindi, Telugu, Kannada, Malayalam, Bengali and more!</p>
        </div>
        """, unsafe_allow_html=True)

    # Render ALL saved messages
    for msg in msgs:
        if msg["role"] == "user":
            with st.chat_message("user", avatar="👨‍🌾"):
                st.markdown(msg["content"])
                st.caption(f"🌐 {msg.get('language','English')}  ·  🕐 {msg.get('time','')}")
        else:
            with st.chat_message("assistant", avatar="🤖"):
                cat      = msg.get("category", "General Query")
                cat_info = CATEGORIES.get(cat, {"icon": "📋"})
                conf     = msg.get("confidence", 0)
                conf_pct = int(conf * 100)
                is_fb    = msg.get("is_fallback", False)
                latency  = msg.get("latency_ms", 0)
                source   = "📚 Expert response" if is_fb else f"🤖 phi3  ·  {latency}ms"
                st.markdown(msg["content"])
                c1, c2, c3 = st.columns([2, 2, 1.5])
                with c1: st.markdown(f"**{cat_info['icon']} {cat}**")
                with c2: st.progress(conf, text=f"Confidence: {conf_pct}%")
                with c3: st.caption(source)

    # Handle pending query from quick buttons
    if "pending_query" in st.session_state:
        pq   = st.session_state.pop("pending_query")
        lang = st.session_state.pop("pending_lang", st.session_state.get("selected_language", "English"))
        _process_and_display(pq, lang)

    # ── Input row ─────────────────────────────────────────────────────────
    st.markdown("---")
    lang      = st.session_state.get("selected_language", "English")
    lang_info = LANGUAGES.get(lang, LANGUAGES["English"])

    placeholder_map = {
        "English":   "Type your farming question here...",
        "Tamil":     "உங்கள் வேளாண் கேள்வியை இங்கே தட்டச்சு செய்யுங்கள்...",
        "Hindi":     "यहाँ अपना कृषि प्रश्न टाइप करें...",
        "Telugu":    "మీ వ్యవసాయ ప్రశ్నను ఇక్కడ టైప్ చేయండి...",
        "Kannada":   "ನಿಮ್ಮ ಕೃಷಿ ಪ್ರಶ್ನೆಯನ್ನು ಇಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ...",
        "Malayalam": "നിങ്ങളുടെ കൃഷി ചോദ്യം ഇവിടെ ടൈപ്പ് ചെയ്യൂ...",
        "Bengali":   "আপনার কৃষি প্রশ্নটি এখানে টাইপ করুন...",
        "Marathi":   "तुमचा शेतीविषयक प्रश्न येथे टाइप करा...",
    }
    placeholder = placeholder_map.get(lang, "Type your farming question here...")

    col_inp, col_btn = st.columns([5, 1])
    with col_inp:
        user_input = st.text_area(
            label="query",
            placeholder=placeholder,
            height=80,
            key="chat_input",
            label_visibility="collapsed",
        )
    with col_btn:
        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
        send_clicked = st.button("➤ Send", type="primary",
                                 use_container_width=True, key="send_btn")

    # Quick hint chips
    hint_cols = st.columns(5)
    hints = [("🦠", "Crop disease"), ("🧪", "Fertilizer"),
             ("💧", "Irrigation"),   ("📈", "Market price"), ("🏛️", "Govt scheme")]
    for i, (icon, topic) in enumerate(hints):
        with hint_cols[i]:
            if st.button(f"{icon} {topic}", key=f"chip_{i}", use_container_width=True):
                st.session_state["pending_query"] = f"Tell me about {topic.lower()} for my crops"
                st.session_state["pending_lang"]  = lang
                st.rerun()

    if send_clicked and user_input and user_input.strip():
        query_text = user_input.strip()
        if st.session_state.get("auto_detect_lang", True):
            detected = detect_language(query_text)
            if detected != "English":
                st.session_state.selected_language = detected
                lang = detected
        _process_and_display(query_text, lang)


# ── Core: Process + Display Response ──────────────────────────────────────
def _process_and_display(query: str, language: str):
    """
    Display user message immediately, get AI/fallback response,
    display bot message immediately — THEN save to session state.
    This is the key fix: we render BEFORE saving to state.
    """
    now = datetime.now().strftime("%H:%M")

    # 1. Display user message immediately
    with st.chat_message("user", avatar="👨‍🌾"):
        st.markdown(query)
        st.caption(f"🌐 {language}  ·  🕐 {now}")

    # 2. Classify
    category, confidence = classify_query(query)
    urgency              = detect_urgency(query)

    # 3. Get response
    is_fallback   = False
    latency_ms    = 0
    tokens        = 0
    response_text = ""

    status = check_ollama_status()

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("🌾 Thinking..."):
            if status["online"]:
                history = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages[-8:]
                    if m["role"] in ("user", "assistant")
                ]
                result = query_ollama(
                    user_query=query,
                    language=language,
                    category=category,
                    history=history,
                    model=status.get("model", "phi3"),
                    temperature=st.session_state.get("temperature", 0.7),
                    max_tokens=st.session_state.get("max_tokens", 600),
                )
                if result["success"] and result.get("text", "").strip():
                    response_text = result["text"]
                    latency_ms    = result.get("latency_ms", 0)
                    tokens        = result.get("completion_tokens", 0)
                else:
                    response_text = get_fallback_response(category)
                    is_fallback   = True
            else:
                response_text = get_fallback_response(category)
                is_fallback   = True

        # 4. Render bot response immediately
        st.markdown(response_text)
        cat_info = CATEGORIES.get(category, {"icon": "📋"})
        conf_pct = int(confidence * 100)
        source   = "📚 Expert response" if is_fallback else f"🤖 Ollama phi3  ·  {latency_ms}ms"
        c1, c2, c3 = st.columns([2, 2, 1.5])
        with c1: st.markdown(f"**{cat_info['icon']} {category}**")
        with c2: st.progress(confidence, text=f"Confidence: {conf_pct}%")
        with c3: st.caption(source)

    # 5. Now save both messages to session state
    st.session_state.messages.append({
        "role": "user", "content": query,
        "language": language, "time": now,
    })
    st.session_state.messages.append({
        "role":        "assistant",
        "content":     response_text,
        "language":    language,
        "category":    category,
        "confidence":  confidence,
        "urgency":     urgency,
        "latency_ms":  latency_ms,
        "tokens":      tokens,
        "is_fallback": is_fallback,
        "time":        now,
    })

    # 6. Persist to SQLite
    try:
        save_query(
            query_text=query,
            language=language,
            category=category,
            confidence=confidence,
            response=response_text,
            model="fallback" if is_fallback else "phi3",
            latency_ms=latency_ms,
            tokens=tokens,
            urgency=urgency,
            is_fallback=is_fallback,
        )
    except Exception:
        pass

    update_session_stats(language, category, confidence)
