"""
Query History Page
"""

import streamlit as st
import pandas as pd
from utils.session_manager import get_history, clear_history
from utils.ollama_client import CATEGORIES, LANGUAGES


def render_history_page():
    st.markdown("""
    <div class="page-header">
        <h1>📜 Query History</h1>
        <p>Browse and search all farmer queries and AI responses</p>
    </div>
    """, unsafe_allow_html=True)

    # Filter row
    col1, col2, col3, col4 = st.columns([2, 1.5, 1.5, 1])
    with col1:
        search = st.text_input("🔍 Search queries", placeholder="Type to search...", label_visibility="collapsed")
    with col2:
        cat_opts = ["All"] + list(CATEGORIES.keys())
        cat_filter = st.selectbox("Category", cat_opts, label_visibility="collapsed")
    with col3:
        lang_opts = ["All"] + list(LANGUAGES.keys())
        lang_filter = st.selectbox("Language", lang_opts, label_visibility="collapsed")
    with col4:
        if st.button("🗑️ Clear All", type="secondary"):
            clear_history()
            st.success("History cleared!")
            st.rerun()

    rows = get_history(
        limit=100,
        category_filter=cat_filter if cat_filter != "All" else None,
        language_filter=lang_filter if lang_filter != "All" else None,
        search_text=search or None,
    )

    if not rows:
        st.info("No queries found. Start asking questions on the 💬 Chat page!")
        return

    st.markdown(f"**{len(rows)} queries found**")
    st.markdown("---")

    for r in rows:
        cat_info = CATEGORIES.get(r["category"], {"icon": "📋", "id": "other"})
        conf_pct = int((r.get("confidence") or 0) * 100)
        urgency_badge = "🔴 Urgent" if r.get("urgency") == "high" else ""
        model_badge = "📚 Fallback" if r.get("is_fallback") else "🤖 phi3"

        with st.expander(
            f"{cat_info['icon']} {r['query_text'][:80]}{'...' if len(r['query_text']) > 80 else ''}"
            f"  —  {r['language']} · {r['category']} · {r['created_at'][:16]}"
        ):
            st.markdown(f"""
            <div style="display:flex; gap:8px; flex-wrap:wrap; margin-bottom:12px">
                <span class="tag tag-category">{cat_info['icon']} {r['category']}</span>
                <span class="tag tag-language">🌐 {r['language']}</span>
                <span class="tag tag-time">✅ {conf_pct}% confidence</span>
                <span class="tag tag-time">{model_badge}</span>
                {'<span class="tag tag-urgency">🔴 Urgent</span>' if urgency_badge else ''}
                {f'<span class="tag tag-time">⚡ {r["latency_ms"]}ms</span>' if r.get("latency_ms") else ''}
            </div>
            """, unsafe_allow_html=True)

            st.markdown("**❓ Query:**")
            st.markdown(f"> {r['query_text']}")
            st.markdown("**💬 Response:**")
            resp = r.get("response", "") or ""
            st.markdown(resp[:1000] + ("..." if len(resp) > 1000 else ""))

    # Export
    st.markdown("---")
    if st.button("📥 Export as CSV"):
        df = pd.DataFrame(rows)
        csv = df.to_csv(index=False)
        st.download_button(
            "⬇️ Download CSV",
            data=csv,
            file_name="agri_ai_history.csv",
            mime="text/csv"
        )
