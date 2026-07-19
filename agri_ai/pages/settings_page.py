"""
Settings Page
"""

import streamlit as st
from utils.ollama_client import check_ollama_status, list_ollama_models


def render_settings_page():
    st.markdown("""
    <div class="page-header">
        <h1>⚙️ Settings</h1>
        <p>Configure AI model parameters, language, and display preferences</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        # Ollama Settings
        st.markdown('<div class="settings-section">', unsafe_allow_html=True)
        st.markdown("### 🤖 Ollama phi3 Configuration")

        status = check_ollama_status()
        if status["online"]:
            st.success(f"✅ Ollama is online — {len(status['models'])} model(s) available")
            models = [m for m in status["models"]] or ["phi3"]
            selected_model = st.selectbox(
                "Active Model",
                models,
                index=0,
                help="Select the Ollama model to use for responses"
            )
            st.session_state.ollama_model = selected_model
        else:
            st.error("❌ Ollama is offline. Running in fallback mode.")
            st.code("# To start Ollama:\nOLLAMA_ORIGINS='*' ollama serve", language="bash")
            st.code("# Pull phi3 model:\nollama pull phi3", language="bash")

        st.markdown("---")

        st.markdown("**Model Parameters**")
        temp = st.slider(
            "Temperature (creativity)",
            min_value=0.0, max_value=1.0,
            value=float(st.session_state.get("temperature", 0.7)),
            step=0.05,
            help="Higher = more creative. Lower = more factual. Recommended: 0.6-0.8"
        )
        st.session_state.temperature = temp

        max_tok = st.slider(
            "Max Response Tokens",
            min_value=100, max_value=1000,
            value=int(st.session_state.get("max_tokens", 600)),
            step=50,
            help="Maximum length of AI response. 400-600 is recommended for farmers."
        )
        st.session_state.max_tokens = max_tok

        st.markdown('</div>', unsafe_allow_html=True)

        # Language Settings
        st.markdown('<div class="settings-section" style="margin-top:1rem">', unsafe_allow_html=True)
        st.markdown("### 🌐 Language Settings")

        auto_detect = st.toggle(
            "Auto-detect language from text",
            value=st.session_state.get("auto_detect_lang", True),
            help="Automatically detect language from the script/characters used"
        )
        st.session_state.auto_detect_lang = auto_detect

        st.markdown("""
        <div style="font-size:13px; color:var(--muted); margin-top:8px; line-height:1.8">
        Supported languages:<br>
        🇬🇧 English | 🇮🇳 Tamil | 🇮🇳 Hindi | 🇮🇳 Telugu<br>
        🇮🇳 Kannada | 🇮🇳 Malayalam | 🇮🇳 Bengali | 🇮🇳 Marathi<br>
        🇮🇳 Punjabi | 🇮🇳 Odia
        </div>
        """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        # Display Settings
        st.markdown('<div class="settings-section">', unsafe_allow_html=True)
        st.markdown("### 🖥️ Display Settings")

        show_conf = st.toggle(
            "Show confidence scores",
            value=st.session_state.get("show_confidence", True),
        )
        st.session_state.show_confidence = show_conf

        show_ent = st.toggle(
            "Show detected entities (crops/chemicals)",
            value=st.session_state.get("show_entities", False),
        )
        st.session_state.show_entities = show_ent

        stream_mode = st.toggle(
            "Streaming mode (show tokens as generated)",
            value=st.session_state.get("stream_mode", True),
        )
        st.session_state.stream_mode = stream_mode
        st.markdown('</div>', unsafe_allow_html=True)

        # About Ollama phi3
        st.markdown('<div class="settings-section" style="margin-top:1rem">', unsafe_allow_html=True)
        st.markdown("### 📦 phi3 Model Info")
        st.markdown("""
        | Property | Value |
        |----------|-------|
        | Model | Microsoft phi3 |
        | Size | 3.8B parameters |
        | Context | 4K / 128K tokens |
        | Quantization | Q4 (default) |
        | RAM Required | ~4 GB |
        | License | MIT |
        """)

        st.markdown("""
        **phi3 is ideal for:**
        - Low-resource environments
        - Fast inference on CPU
        - Multilingual understanding
        - Concise, factual responses
        """)
        st.markdown('</div>', unsafe_allow_html=True)

        # Save button
        if st.button("💾 Save Settings", type="primary", use_container_width=True):
            st.success("✅ Settings saved successfully!")
