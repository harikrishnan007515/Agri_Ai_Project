"""
Dashboard Page — Analytics and Visual Reports
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from utils.session_manager import get_analytics
from utils.ollama_client import CATEGORIES


CATEGORY_COLORS = {
    "Crop Disease":  "#D85A30",
    "Fertilizer":    "#639922",
    "Irrigation":    "#1D9E75",
    "Market Price":  "#BA7517",
    "Weather":       "#378ADD",
    "Pest Control":  "#993C1D",
    "Soil Health":   "#27500A",
    "Seed Variety":  "#3B6D11",
    "Govt Scheme":   "#185FA5",
    "General Query": "#5F5E5A",
}

LANG_COLORS = {
    "English": "#185FA5", "Tamil": "#D85A30", "Hindi": "#639922",
    "Telugu": "#BA7517", "Kannada": "#1D9E75", "Malayalam": "#993C1D",
    "Bengali": "#3B6D11", "Marathi": "#5F5E5A",
}


def render_dashboard_page():
    st.markdown("""
    <div class="page-header">
        <h1>📊 Analytics Dashboard</h1>
        <p>Real-time insights on farmer queries and system performance</p>
    </div>
    """, unsafe_allow_html=True)

    data = get_analytics()

    if data["total"] == 0:
        st.info("📭 No queries yet. Start chatting on the **💬 Chat** page to see analytics here!")
        render_demo_dashboard()
        return

    render_metrics(data)
    st.markdown("---")

    col1, col2 = st.columns(2)
    with col1:
        render_category_chart(data)
    with col2:
        render_language_chart(data)

    st.markdown("---")

    col3, col4 = st.columns(2)
    with col3:
        render_daily_trend(data)
    with col4:
        render_urgency_chart(data)

    st.markdown("---")
    render_performance_metrics(data)


# ── Summary Metrics ────────────────────────────────────────────────────────
def render_metrics(data):
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.metric("Total Queries", data["total"], delta=None)
    with c2:
        st.metric("Languages Used", len(data["by_language"]))
    with c3:
        st.metric("Categories", len(data["by_category"]))
    with c4:
        conf = data.get("avg_confidence", 0) or 0
        st.metric("Avg Confidence", f"{conf:.1%}")
    with c5:
        latency = data.get("avg_latency", 0) or 0
        st.metric("Avg Latency", f"{latency:.0f} ms" if latency else "N/A")


# ── Category Pie Chart ────────────────────────────────────────────────────
def render_category_chart(data):
    st.markdown("#### 🗂️ Queries by Category")
    by_cat = data.get("by_category", {})
    if not by_cat:
        st.info("No category data yet.")
        return
    df = pd.DataFrame(list(by_cat.items()), columns=["Category", "Count"])
    df["Color"] = df["Category"].map(lambda c: CATEGORY_COLORS.get(c, "#888"))
    fig = px.pie(
        df, names="Category", values="Count",
        color="Category",
        color_discrete_map={r["Category"]: r["Color"] for _, r in df.iterrows()},
        hole=0.4,
    )
    fig.update_layout(
        margin=dict(t=0, b=0, l=0, r=0),
        height=300,
        showlegend=True,
        legend=dict(font=dict(size=11)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    fig.update_traces(textposition='inside', textinfo='percent+label', textfont_size=11)
    st.plotly_chart(fig, use_container_width=True)


# ── Language Bar Chart ────────────────────────────────────────────────────
def render_language_chart(data):
    st.markdown("#### 🌐 Queries by Language")
    by_lang = data.get("by_language", {})
    if not by_lang:
        st.info("No language data yet.")
        return
    df = pd.DataFrame(list(by_lang.items()), columns=["Language", "Count"])
    df = df.sort_values("Count", ascending=True)
    df["Color"] = df["Language"].map(lambda l: LANG_COLORS.get(l, "#639922"))
    fig = px.bar(
        df, x="Count", y="Language", orientation="h",
        color="Language",
        color_discrete_map={r["Language"]: r["Color"] for _, r in df.iterrows()},
    )
    fig.update_layout(
        margin=dict(t=0, b=0, l=0, r=30),
        height=300,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=True, gridcolor="rgba(0,0,0,0.07)"),
        yaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig, use_container_width=True)


# ── Daily Trend ───────────────────────────────────────────────────────────
def render_daily_trend(data):
    st.markdown("#### 📅 Daily Query Trend")
    by_day = data.get("by_day", {})
    if not by_day:
        st.info("No trend data yet.")
        return
    df = pd.DataFrame(list(by_day.items()), columns=["Date", "Count"])
    df = df.sort_values("Date")
    fig = px.area(
        df, x="Date", y="Count",
        color_discrete_sequence=["#639922"],
    )
    fig.update_traces(fill='tozeroy', fillcolor='rgba(99,153,34,0.15)')
    fig.update_layout(
        margin=dict(t=0, b=0, l=0, r=0),
        height=280,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="rgba(0,0,0,0.07)"),
    )
    st.plotly_chart(fig, use_container_width=True)


# ── Urgency Chart ─────────────────────────────────────────────────────────
def render_urgency_chart(data):
    st.markdown("#### 🚨 Query Urgency Distribution")
    urgency = data.get("urgency", {})
    if not urgency:
        st.info("No urgency data yet.")
        return
    labels = list(urgency.keys())
    values = list(urgency.values())
    colors = {"high": "#D85A30", "normal": "#639922"}
    fig = go.Figure(data=[
        go.Bar(
            x=labels, y=values,
            marker_color=[colors.get(l, "#888") for l in labels],
            text=values, textposition='outside',
        )
    ])
    fig.update_layout(
        margin=dict(t=20, b=0, l=0, r=0),
        height=280,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="rgba(0,0,0,0.07)"),
    )
    st.plotly_chart(fig, use_container_width=True)


# ── Performance Metrics ───────────────────────────────────────────────────
def render_performance_metrics(data):
    st.markdown("#### ⚡ System Performance")
    total = data["total"]
    fallback = data.get("fallback_count", 0)
    ai_count = total - fallback

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        rate = (ai_count / total * 100) if total else 0
        st.metric("AI Response Rate", f"{rate:.1f}%")
    with c2:
        rate2 = (fallback / total * 100) if total else 0
        st.metric("Fallback Rate", f"{rate2:.1f}%")
    with c3:
        top_cat = max(data["by_category"], key=data["by_category"].get) if data["by_category"] else "—"
        st.metric("Top Category", top_cat)
    with c4:
        top_lang = max(data["by_language"], key=data["by_language"].get) if data["by_language"] else "—"
        st.metric("Top Language", top_lang)


# ── Demo Dashboard (when no data) ─────────────────────────────────────────
def render_demo_dashboard():
    st.markdown("#### 📊 Sample Dashboard Preview")
    demo_cat = {
        "Crop Disease": 8, "Fertilizer": 6, "Irrigation": 5,
        "Market Price": 4, "Pest Control": 3, "Weather": 2, "Govt Scheme": 2
    }
    demo_lang = {
        "English": 12, "Tamil": 7, "Hindi": 5, "Telugu": 3, "Kannada": 2, "Bengali": 1
    }

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("##### Category Distribution (Demo)")
        df = pd.DataFrame(list(demo_cat.items()), columns=["Category", "Count"])
        fig = px.pie(df, names="Category", values="Count", hole=0.4,
                     color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_layout(height=280, margin=dict(t=0, b=0, l=0, r=0),
                          paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
    with col2:
        st.markdown("##### Language Distribution (Demo)")
        df2 = pd.DataFrame(list(demo_lang.items()), columns=["Language", "Count"])
        df2 = df2.sort_values("Count", ascending=True)
        fig2 = px.bar(df2, x="Count", y="Language", orientation="h",
                      color_discrete_sequence=["#639922"])
        fig2.update_layout(height=280, margin=dict(t=0, b=0, l=0, r=0),
                           showlegend=False, paper_bgcolor="rgba(0,0,0,0)",
                           plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig2, use_container_width=True)
