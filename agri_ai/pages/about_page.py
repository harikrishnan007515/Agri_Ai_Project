"""
About Page — Project Overview and Documentation
"""

import streamlit as st


def render_about_page():
    st.markdown("""
    <div class="page-header">
        <h1>ℹ️ About AgriAI</h1>
        <p>AI-Based Multilingual Farmer Query Classification and Response System</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2], gap="large")

    with col1:
        st.markdown("""
        ## 🌾 Project Overview

        **AgriAI** is an intelligent agricultural advisory system that helps Indian farmers get
        expert answers to their farming questions in their own language.

        The system uses **Ollama phi3** (running locally on your machine) for AI-powered responses,
        combined with rule-based classification and expert fallback responses to ensure farmers
        always get helpful information.

        ---

        ## 🎯 Key Features

        **🌐 Multilingual Support**
        - 10 Indian languages: English, Tamil, Hindi, Telugu, Kannada, Malayalam, Bengali, Marathi, Punjabi, Odia
        - Automatic language detection from Unicode script
        - AI responds in the farmer's own language

        **🧠 Query Classification**
        - 10 categories: Crop Disease, Fertilizer, Irrigation, Market Price, Weather, Pest Control, Soil Health, Seed Variety, Govt Scheme, General
        - Rule-based NLP with confidence scoring
        - Urgency detection for critical queries

        **🤖 Ollama phi3 Integration**
        - Runs entirely offline on local machine
        - No data leaves the device — 100% private
        - Fallback to expert responses when offline
        - Streaming response support

        **📊 Analytics Dashboard**
        - Query distribution by category and language
        - Daily trend charts
        - Confidence and latency metrics

        **💾 Persistent History**
        - SQLite database for query storage
        - Searchable and filterable history
        - CSV export support

        ---

        ## 🏗️ System Architecture

        ```
        ┌─────────────────────────────────────┐
        │         Streamlit Frontend           │
        │  Chat | Dashboard | History | Settings│
        └────────────┬────────────────────────┘
                     │
        ┌────────────▼────────────────────────┐
        │        Processing Pipeline           │
        │  Language Detection → Classification │
        │  → Urgency Detection → Entity NER    │
        └────────────┬────────────────────────┘
                     │
        ┌────────────▼────────────────────────┐
        │         AI Response Layer            │
        │  Ollama phi3 API → Expert Fallback   │
        └────────────┬────────────────────────┘
                     │
        ┌────────────▼────────────────────────┐
        │         SQLite Database              │
        │    Queries | Sessions | Analytics    │
        └─────────────────────────────────────┘
        ```

        ---

        ## 🔧 Technology Stack

        | Component | Technology |
        |-----------|------------|
        | Frontend | Streamlit 1.32+ |
        | AI Model | Ollama phi3 (3.8B) |
        | NLP | Rule-based + Unicode detection |
        | Database | SQLite (via Python sqlite3) |
        | Charts | Plotly Express |
        | Language | Python 3.9+ |

        ---

        ## 🌾 Supported Crop Categories

        The system handles queries about 50+ Indian crops including:
        Rice, Wheat, Cotton, Sugarcane, Maize, Tomato, Onion, Potato, Chili,
        Turmeric, Groundnut, Soybean, Sunflower, Mustard, and more.
        """)

    with col2:
        st.markdown("""
        ## 🚀 Quick Start

        **1. Install Dependencies**
        ```bash
        pip install -r requirements.txt
        ```

        **2. Install Ollama**
        ```bash
        curl -fsSL \\
          https://ollama.ai/install.sh | sh
        ```

        **3. Pull phi3 Model**
        ```bash
        ollama pull phi3
        ```

        **4. Start Ollama Server**
        ```bash
        OLLAMA_ORIGINS='*' ollama serve
        ```

        **5. Run AgriAI**
        ```bash
        streamlit run app.py
        ```

        ---

        ## 📞 Key Farmer Helplines

        | Helpline | Number |
        |----------|--------|
        | Kisan Call Centre | **1800-180-1551** |
        | PM-Kisan | **155261** |
        | Agriculture Ministry | **1800-11-8551** |

        ---

        ## 🌐 Key Portals

        - [PM-Kisan](https://pmkisan.gov.in)
        - [Agmarknet](https://agmarknet.gov.in)
        - [eNAM](https://enam.gov.in)
        - [PMFBY](https://pmfby.gov.in)
        - [Soil Health Card](https://soilhealth.dac.gov.in)
        - [IMD Mausam](https://mausam.imd.gov.in)
        - [ICAR](https://icar.org.in)

        ---

        ## 📁 Project Structure

        ```
        agri_ai/
        ├── app.py              # Main entry
        ├── requirements.txt
        ├── pages/
        │   ├── chat_page.py
        │   ├── dashboard_page.py
        │   ├── history_page.py
        │   ├── settings_page.py
        │   └── about_page.py
        ├── utils/
        │   ├── ollama_client.py
        │   ├── session_manager.py
        │   ├── fallback_responses.py
        │   └── styles.py
        └── data/
            └── agri_ai.db      # Auto-created
        ```

        ---

        ## 📄 License & Credits

        - **Model**: Microsoft phi3 (MIT License)
        - **Framework**: Streamlit (Apache 2.0)
        - **Ollama**: ollama.ai (MIT License)
        - **Agricultural Data**: ICAR, APEDA, IMD

        Built for Indian farmers 🌾 with ❤️
        """)
