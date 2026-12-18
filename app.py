"""
AI Research Assistant — Editorial Dark UI
Multi-Agent Deep Research & Synthesis Workspace
"""

import html
import os
import re
import time
from datetime import datetime

import streamlit as st
from Agents import (
    build_reader_agent,
    build_search_agent,
    critic_chain,
    llm,
    writer_chain,
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="DeepResearch Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "DeepResearch Studio — Multi-Agent AI Research & Report Generation"
    },
)

# ==========================================
# DESIGN SYSTEM & MODERN EDITORIAL DARK CSS
# ==========================================
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --bg-canvas: #09090b;
    --bg-surface: #111115;
    --bg-elevated: #18181f;
    --bg-hover: #20202a;
    --border-subtle: rgba(255, 255, 255, 0.08);
    --border-strong: rgba(255, 255, 255, 0.16);
    --text-primary: #f4f4f5;
    --text-secondary: #a1a1aa;
    --text-muted: #71717a;
    --accent: #6366f1;
    --accent-soft: #818cf8;
    --accent-glow: rgba(99, 102, 241, 0.18);
    --success: #10b981;
    --success-bg: rgba(16, 185, 129, 0.12);
    --warning: #f59e0b;
    --warning-bg: rgba(245, 158, 11, 0.12);
    --danger: #ef4444;
    --radius-lg: 16px;
    --radius-md: 12px;
    --radius-sm: 8px;
}

/* Base Canvas & Typography */
html, body, .stApp {
    background-color: var(--bg-canvas) !important;
    color: var(--text-primary);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

.stApp {
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -15%, rgba(99, 102, 241, 0.14), transparent 70%),
        radial-gradient(ellipse 50% 40% at 85% 15%, rgba(16, 185, 129, 0.06), transparent 60%);
    background-attachment: fixed;
}

/* Subtle Streamlit Chrome */
header[data-testid="stHeader"] {
    background: rgba(9, 9, 11, 0.65) !important;
    backdrop-filter: blur(12px);
    border-bottom: 1px solid var(--border-subtle);
}

.block-container {
    max-width: 1180px;
    padding-top: 2.2rem !important;
    padding-bottom: 3.5rem !important;
}

h1, h2, h3, h4 {
    font-family: 'Plus Jakarta Sans', 'Inter', sans-serif !important;
    color: var(--text-primary) !important;
    letter-spacing: -0.025em;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #0c0c10 !important;
    border-right: 1px solid var(--border-subtle) !important;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem !important;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 0.25rem 0 1rem 0;
    border-bottom: 1px solid var(--border-subtle);
    margin-bottom: 1.25rem;
}

.brand-mark {
    width: 34px;
    height: 34px;
    border-radius: 10px;
    background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    color: #fff;
    font-weight: 700;
    font-size: 1rem;
    box-shadow: 0 4px 16px rgba(99, 102, 241, 0.35);
}

.brand-text-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-weight: 700;
    font-size: 1.02rem;
    color: var(--text-primary);
    line-height: 1.2;
}

.brand-text-sub {
    font-size: 0.74rem;
    color: var(--text-muted);
    font-family: 'JetBrains Mono', monospace;
}

.sidebar-section-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--text-muted);
    margin: 1.25rem 0 0.65rem 0;
}

.status-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 0.85rem 1rem;
    display: flex;
    flex-direction: column;
    gap: 0.55rem;
}

.status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 0.82rem;
    color: var(--text-secondary);
}

.status-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    padding: 2px 8px;
    border-radius: 999px;
    border: 1px solid var(--border-subtle);
    background: var(--bg-elevated);
    color: var(--text-primary);
}

.status-pill.ok {
    color: #34d399;
    background: var(--success-bg);
    border-color: rgba(16, 185, 129, 0.28);
}

.status-pill.missing {
    color: #fbbf24;
    background: var(--warning-bg);
    border-color: rgba(245, 158, 11, 0.28);
}

.sidebar-timeline {
    display: flex;
    flex-direction: column;
    gap: 0.6rem;
}

.timeline-item {
    display: flex;
    gap: 0.75rem;
    align-items: flex-start;
    padding: 0.6rem 0.75rem;
    border-radius: var(--radius-sm);
    background: rgba(255, 255, 255, 0.02);
    border: 1px solid var(--border-subtle);
}

.timeline-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--accent-soft);
    background: var(--accent-glow);
    border: 1px solid rgba(99, 102, 241, 0.28);
    border-radius: 6px;
    padding: 2px 6px;
    margin-top: 1px;
}

.timeline-title {
    font-size: 0.84rem;
    font-weight: 600;
    color: var(--text-primary);
    line-height: 1.25;
}

.timeline-desc {
    font-size: 0.75rem;
    color: var(--text-muted);
    margin-top: 2px;
}

/* Hero Section */
.hero-wrap {
    padding: 1.5rem 0 1.25rem 0;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.74rem;
    font-weight: 500;
    color: var(--accent-soft);
    background: rgba(99, 102, 241, 0.1);
    border: 1px solid rgba(99, 102, 241, 0.28);
    padding: 5px 12px;
    border-radius: 999px;
    margin-bottom: 1rem;
}

.hero-badge-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #34d399;
    box-shadow: 0 0 8px #34d399;
}

.hero-title {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: clamp(2rem, 4vw, 2.85rem);
    font-weight: 800;
    letter-spacing: -0.035em;
    line-height: 1.12;
    margin: 0;
    background: linear-gradient(180deg, #ffffff 0%, #a1a1aa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    margin-top: 0.75rem;
    font-size: 1.02rem;
    line-height: 1.6;
    color: var(--text-secondary);
    max-width: 680px;
}

/* Inputs & Buttons */
.stTextInput > div > div > input {
    background-color: var(--bg-surface) !important;
    border: 1px solid var(--border-strong) !important;
    border-radius: var(--radius-md) !important;
    color: var(--text-primary) !important;
    padding: 0.85rem 1.1rem !important;
    font-size: 0.96rem !important;
    height: 50px !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
}

.stTextInput > div > div > input::placeholder {
    color: var(--text-muted) !important;
}

.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px var(--accent-glow) !important;
}

/* Primary Button */
.stButton > button[kind="primary"] {
    height: 50px !important;
    border-radius: var(--radius-md) !important;
    background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    font-size: 0.94rem !important;
    letter-spacing: -0.01em !important;
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.28) !important;
    transition: all 0.2s ease !important;
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #818cf8 0%, #6366f1 100%) !important;
    transform: translateY(-1px);
    box-shadow: 0 10px 26px rgba(99, 102, 241, 0.38) !important;
}

/* Secondary / Chip Buttons */
.stButton > button[kind="secondary"] {
    background: var(--bg-surface) !important;
    border: 1px solid var(--border-subtle) !important;
    color: var(--text-secondary) !important;
    border-radius: 999px !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
    padding: 0.4rem 0.9rem !important;
    min-height: 36px !important;
    transition: all 0.18s ease !important;
}

.stButton > button[kind="secondary"]:hover {
    background: var(--bg-elevated) !important;
    border-color: var(--border-strong) !important;
    color: var(--text-primary) !important;
}

/* Download Buttons */
.stDownloadButton > button {
    background: var(--bg-elevated) !important;
    border: 1px solid var(--border-strong) !important;
    color: var(--text-primary) !important;
    border-radius: var(--radius-sm) !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    padding: 0.5rem 1rem !important;
    transition: all 0.18s ease !important;
}

.stDownloadButton > button:hover {
    border-color: var(--accent-soft) !important;
    background: rgba(99, 102, 241, 0.12) !important;
}

/* Pipeline Stepper */
.stepper-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.85rem;
    margin: 1rem 0 1.25rem 0;
}

@media (max-width: 900px) {
    .stepper-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

.step-tile {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 1rem 1.05rem;
    transition: all 0.25s ease;
    position: relative;
}

.step-tile.active {
    background: rgba(99, 102, 241, 0.08);
    border-color: rgba(99, 102, 241, 0.55);
    box-shadow: 0 0 0 1px rgba(99, 102, 241, 0.2), 0 10px 25px rgba(0, 0, 0, 0.25);
}

.step-tile.done {
    background: rgba(16, 185, 129, 0.06);
    border-color: rgba(16, 185, 129, 0.35);
}

.step-tile-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.45rem;
}

.step-index {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--text-muted);
    letter-spacing: 0.04em;
}

.step-tile.active .step-index { color: var(--accent-soft); }
.step-tile.done .step-index { color: #34d399; }

.step-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--text-muted);
    opacity: 0.35;
}

.step-tile.active .step-dot {
    background: var(--accent-soft);
    opacity: 1;
    box-shadow: 0 0 10px var(--accent-soft);
    animation: pulse-dot 1.4s ease-in-out infinite;
}

.step-tile.done .step-dot {
    background: #34d399;
    opacity: 1;
}

@keyframes pulse-dot {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.35); opacity: 0.6; }
}

.step-name {
    font-size: 0.92rem;
    font-weight: 600;
    color: var(--text-primary);
}

.step-meta {
    font-size: 0.77rem;
    color: var(--text-muted);
    margin-top: 0.25rem;
}

.step-tile.active .step-meta { color: var(--text-secondary); }
.step-tile.done .step-meta { color: #6ee7b7; }

/* KPI Metrics Row */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.85rem;
    margin: 0.75rem 0 1.5rem 0;
}

@media (max-width: 900px) {
    .kpi-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

.kpi-card {
    background: var(--bg-surface);
    border: 1px solid var(--border-subtle);
    border-radius: var(--radius-md);
    padding: 1rem 1.15rem;
}

.kpi-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    color: var(--text-muted);
}

.kpi-value {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.65rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-top: 0.3rem;
    letter-spacing: -0.02em;
}

/* Progress Bar */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #6366f1 0%, #10b981 100%) !important;
    border-radius: 999px !important;
}

.stProgress > div > div {
    background-color: var(--bg-elevated) !important;
    height: 6px !important;
    border-radius: 999px !important;
}

/* Styled Bordered Containers (Report & Critic Panels) */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--bg-surface) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-lg) !important;
    padding: 1.25rem 1.5rem !important;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.28);
}

/* Clean Editorial Underline Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 1.5rem;
    background: transparent !important;
    border-bottom: 1px solid var(--border-subtle);
    padding: 0 0.25rem;
    margin-bottom: 1.25rem;
}

.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    color: var(--text-muted) !important;
    font-weight: 500 !important;
    font-size: 0.92rem !important;
    padding: 0.75rem 0.25rem !important;
    transition: color 0.18s ease !important;
}

.stTabs [data-baseweb="tab"]:hover {
    color: var(--text-primary) !important;
}

.stTabs [aria-selected="true"] {
    color: var(--text-primary) !important;
    border-bottom: 2px solid var(--accent-soft) !important;
    font-weight: 600 !important;
}

/* Report Typography */
.report-header {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    padding-bottom: 1rem;
    margin-bottom: 1.25rem;
    border-bottom: 1px solid var(--border-subtle);
}

.report-topic {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 0;
}

.report-meta {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    color: var(--text-muted);
}

/* Critic Score Banner */
.critic-banner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 1rem;
    padding: 1rem 1.25rem;
    border-radius: var(--radius-md);
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.12) 0%, rgba(16, 185, 129, 0.08) 100%);
    border: 1px solid var(--border-strong);
    margin-bottom: 1.25rem;
}

.critic-score-big {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: #34d399;
    line-height: 1;
}

/* Expanders */
details[data-testid="stExpander"] {
    background: var(--bg-surface) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: var(--radius-md) !important;
}

details[data-testid="stExpander"] summary {
    color: var(--text-primary) !important;
    font-weight: 500 !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: var(--bg-canvas); }
::-webkit-scrollbar-thumb {
    background: #27272f;
    border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover { background: #3f3f4e; }

/* Divider & Footer */
hr {
    border-color: var(--border-subtle) !important;
}

.studio-footer {
    text-align: center;
    padding: 2.2rem 0 0.5rem 0;
    color: var(--text-muted);
    font-size: 0.8rem;
}
</style>
""",
    unsafe_allow_html=True,
)


# ==========================================
# HELPERS
# ==========================================
def get_configured_model() -> str:
    return (
        getattr(llm, "model_name", None)
        or getattr(llm, "model", None)
        or "Groq LLM"
    )


def extract_score(critique_text: str) -> str:
    match = re.search(r"Score:\s*([^\n]+)", critique_text, re.IGNORECASE)
    return match.group(1).strip() if match else "N/A"


def render_stepper(active_step: int, step_notes: dict) -> str:
    """Render all 4 pipeline stages as a single cohesive HTML grid."""
    steps = [
        (1, "Web Search", "Discovering sources"),
        (2, "Deep Reader", "Extracting page content"),
        (3, "Synthesis", "Drafting structured report"),
        (4, "Quality Audit", "Scoring & critique"),
    ]
    tiles = []
    for num, title, default_desc in steps:
        if active_step > num or active_step == 5:
            cls = "done"
            meta = step_notes.get(num, "Completed")
        elif active_step == num:
            cls = "active"
            meta = step_notes.get(num, default_desc)
        else:
            cls = ""
            meta = "Queued"

        tiles.append(
            f'<div class="step-tile {cls}">'
            f'<div class="step-tile-head">'
            f'<span class="step-index">STEP 0{num}</span>'
            f'<span class="step-dot"></span>'
            f'</div>'
            f'<div class="step-name">{title}</div>'
            f'<div class="step-meta">{meta}</div>'
            f'</div>'
        )
    return f'<div class="stepper-grid">{"".join(tiles)}</div>'


def render_kpis(progress_pct: int, elapsed_str: str, sources_str: str, score_str: str) -> str:
    safe_score = html.escape(str(score_str))
    return (
        '<div class="kpi-grid">'
        f'<div class="kpi-card"><div class="kpi-label">Progress</div><div class="kpi-value">{progress_pct}%</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Elapsed Time</div><div class="kpi-value">{html.escape(elapsed_str)}</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Search Depth</div><div class="kpi-value">{html.escape(sources_str)}</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Audit Score</div><div class="kpi-value">{safe_score}</div></div>'
        '</div>'
    )


def set_topic(value: str) -> None:
    st.session_state.topic_input = value


def clear_workspace() -> None:
    st.session_state.research_state = {}
    st.session_state.topic_input = ""


# ==========================================
# SESSION STATE
# ==========================================
if "topic_input" not in st.session_state:
    st.session_state.topic_input = ""
if "research_state" not in st.session_state:
    st.session_state.research_state = {}


# ==========================================
# SIDEBAR
# ==========================================
model_name = html.escape(get_configured_model())
has_groq = bool(os.getenv("GROQ_API_KEY"))
has_tavily = bool(os.getenv("TAVILY_API_KEY"))

with st.sidebar:
    st.markdown(
        """
<div class="sidebar-brand">
<div class="brand-mark">✦</div>
<div>
<div class="brand-text-title">DeepResearch</div>
<div class="brand-text-sub">MULTI-AGENT STUDIO</div>
</div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-section-label">System Status</div>', unsafe_allow_html=True)
    groq_cls = "ok" if has_groq else "missing"
    groq_lbl = "Ready" if has_groq else "Missing"
    tavily_cls = "ok" if has_tavily else "missing"
    tavily_lbl = "Ready" if has_tavily else "Missing"

    st.markdown(
        f"""
<div class="status-card">
<div class="status-row"><span>LLM Model</span><span class="status-pill">{model_name}</span></div>
<div class="status-row"><span>Groq API</span><span class="status-pill {groq_cls}">{groq_lbl}</span></div>
<div class="status-row"><span>Tavily Search</span><span class="status-pill {tavily_cls}">{tavily_lbl}</span></div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sidebar-section-label">Agent Workflow</div>', unsafe_allow_html=True)
    st.markdown(
        """
<div class="sidebar-timeline">
<div class="timeline-item">
<span class="timeline-num">01</span>
<div><div class="timeline-title">Search Agent</div><div class="timeline-desc">Queries live web via Tavily API</div></div>
</div>
<div class="timeline-item">
<span class="timeline-num">02</span>
<div><div class="timeline-title">Reader Agent</div><div class="timeline-desc">Scrapes & cleans top source</div></div>
</div>
<div class="timeline-item">
<span class="timeline-num">03</span>
<div><div class="timeline-title">Writer Chain</div><div class="timeline-desc">Synthesizes structured brief</div></div>
</div>
<div class="timeline-item">
<span class="timeline-num">04</span>
<div><div class="timeline-title">Critic Chain</div><div class="timeline-desc">Evaluates accuracy & depth</div></div>
</div>
</div>
""",
        unsafe_allow_html=True,
    )

    if st.session_state.research_state:
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        st.button(
            "Clear Workspace",
            type="secondary",
            use_container_width=True,
            on_click=clear_workspace,
        )

    st.markdown(
        """
<div style="margin-top: 2rem; font-size: 0.74rem; color: #71717a; line-height: 1.5;">
LangChain · LangGraph · Groq · Tavily<br>
DeepResearch Studio v1.1
</div>
""",
        unsafe_allow_html=True,
    )


# ==========================================
# HERO & RESEARCH PROMPT BAR
# ==========================================
st.markdown(
    """
<div class="hero-wrap">
<div class="hero-badge"><span class="hero-badge-dot"></span>AUTONOMOUS MULTI-AGENT PIPELINE</div>
<h1 class="hero-title">Research any topic in depth.</h1>
<p class="hero-subtitle">
Four coordinated agents search live web sources, extract primary content,
synthesize a structured brief, and run an automated quality audit.
</p>
</div>
""",
    unsafe_allow_html=True,
)

col_input, col_btn = st.columns([4.2, 1.1])
with col_input:
    topic = st.text_input(
        "Research Topic",
        key="topic_input",
        placeholder="Ask anything — e.g., Solid-state battery breakthroughs in 2026...",
        label_visibility="collapsed",
    )

with col_btn:
    start_research = st.button("Run Research", type="primary", use_container_width=True)

# Clickable quick-start prompt chips
example_topics = [
    "AI agents in clinical diagnostics",
    "Quantum error correction breakthroughs",
    "Solid-state EV batteries 2026",
    "Open-source reasoning LLMs",
]
chip_cols = st.columns(len(example_topics))
for idx, sample in enumerate(example_topics):
    with chip_cols[idx]:
        st.button(
            sample,
            key=f"chip_{idx}",
            type="secondary",
            use_container_width=True,
            on_click=set_topic,
            args=(sample,),
        )

st.markdown("---")


# ==========================================
# EXECUTION PIPELINE
# ==========================================
if start_research and not topic.strip():
    st.warning("Please enter a research topic before starting.")

if start_research and topic.strip():
    clean_topic = topic.strip()
    st.session_state.research_state = {"topic": clean_topic}

    stepper_slot = st.empty()
    progress_bar = st.progress(0)
    kpi_slot = st.empty()

    step_notes = {}
    start_time = time.time()

    try:
        # STEP 1: SEARCH
        stepper_slot.markdown(render_stepper(1, step_notes), unsafe_allow_html=True)
        kpi_slot.markdown(render_kpis(10, "0s", "Scanning...", "—"), unsafe_allow_html=True)
        progress_bar.progress(10)

        search_agent = build_search_agent()
        search_result = search_agent.invoke(
            {"messages": [("user", f"Find recent, reliable and detailed information about: {clean_topic}")]}
        )
        search_content = search_result["messages"][-1].content
        st.session_state.research_state["search_results"] = search_content
        step_notes[1] = f"{len(search_content):,} chars gathered"

        # STEP 2: READER
        stepper_slot.markdown(render_stepper(2, step_notes), unsafe_allow_html=True)
        elapsed_now = f"{time.time() - start_time:.0f}s"
        kpi_slot.markdown(render_kpis(35, elapsed_now, "5+ sources", "—"), unsafe_allow_html=True)
        progress_bar.progress(35)

        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke(
            {
                "messages": [
                    (
                        "user",
                        f"Based on the following search results about '{clean_topic}', "
                        f"pick the most relevant URL and scrape it for deeper content.\n\n"
                        f"Search Results:\n{search_content[:800]}",
                    )
                ]
            }
        )
        scraped_content = reader_result["messages"][-1].content
        st.session_state.research_state["scraped_content"] = scraped_content
        step_notes[2] = f"{len(scraped_content):,} chars extracted"

        # STEP 3: WRITER
        stepper_slot.markdown(render_stepper(3, step_notes), unsafe_allow_html=True)
        elapsed_now = f"{time.time() - start_time:.0f}s"
        kpi_slot.markdown(render_kpis(65, elapsed_now, "5+ sources", "—"), unsafe_allow_html=True)
        progress_bar.progress(65)

        combined_research = f"{search_content}\n\n{scraped_content}"
        final_report = writer_chain.invoke(
            {"topic": clean_topic, "research": combined_research}
        )
        st.session_state.research_state["final_report"] = final_report
        step_notes[3] = "Report synthesized"

        # STEP 4: CRITIC
        stepper_slot.markdown(render_stepper(4, step_notes), unsafe_allow_html=True)
        elapsed_now = f"{time.time() - start_time:.0f}s"
        kpi_slot.markdown(render_kpis(88, elapsed_now, "5+ sources", "Scoring..."), unsafe_allow_html=True)
        progress_bar.progress(88)

        critique = critic_chain.invoke({"report": final_report})
        score = extract_score(critique)
        elapsed_total = time.time() - start_time

        st.session_state.research_state["critique"] = critique
        st.session_state.research_state["score"] = score
        st.session_state.research_state["elapsed"] = f"{elapsed_total:.1f}s"
        st.session_state.research_state["timestamp"] = datetime.now().strftime("%b %d, %Y · %I:%M %p")
        step_notes[4] = f"Rated {score}"

        # COMPLETE
        stepper_slot.markdown(render_stepper(5, step_notes), unsafe_allow_html=True)
        progress_bar.progress(100)
        kpi_slot.markdown(
            render_kpis(100, f"{elapsed_total:.1f}s", "5+ sources", score),
            unsafe_allow_html=True,
        )

    except Exception as exc:
        st.error(f"Pipeline halted: {exc}")
        st.stop()


# ==========================================
# RESULTS WORKSPACE
# ==========================================
state = st.session_state.research_state
if "final_report" in state:
    if not start_research:
        st.markdown(
            render_kpis(
                100,
                state.get("elapsed", "—"),
                "5+ sources",
                state.get("score", "N/A"),
            ),
            unsafe_allow_html=True,
        )

    tab_report, tab_audit, tab_sources = st.tabs(
        ["Research Brief", "Quality Audit", "Sources & Raw Data"]
    )

    with tab_report:
        with st.container(border=True):
            safe_topic = html.escape(state.get("topic", "Untitled Research"))
            safe_ts = html.escape(state.get("timestamp", ""))
            st.markdown(
                f"""
<div class="report-header">
<div>
<div class="report-meta">RESEARCH BRIEF · {safe_ts}</div>
<h2 class="report-topic">{safe_topic}</h2>
</div>
</div>
""",
                unsafe_allow_html=True,
            )
            st.markdown(state["final_report"])

        dl_col1, dl_col2, _ = st.columns([1, 1, 3])
        file_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        with dl_col1:
            st.download_button(
                label="Download Markdown (.md)",
                data=state["final_report"],
                file_name=f"research_brief_{file_stamp}.md",
                mime="text/markdown",
                use_container_width=True,
            )
        with dl_col2:
            st.download_button(
                label="Download Text (.txt)",
                data=state["final_report"],
                file_name=f"research_brief_{file_stamp}.txt",
                mime="text/plain",
                use_container_width=True,
            )

    with tab_audit:
        with st.container(border=True):
            score_val = html.escape(str(state.get("score", "N/A")))
            st.markdown(
                f"""
<div class="critic-banner">
<div>
<div class="report-meta">AUTOMATED CRITIC EVALUATION</div>
<div style="font-size: 0.95rem; color: #e4e4e7; margin-top: 2px;">
Independent review of clarity, evidence, and completeness
</div>
</div>
<div class="critic-score-big">{score_val}</div>
</div>
""",
                unsafe_allow_html=True,
            )
            st.markdown(state.get("critique", ""))

    with tab_sources:
        with st.expander("Search Agent Output (Tavily)", expanded=True):
            st.code(state.get("search_results", "N/A"), language="markdown")

        with st.expander("Reader Agent Output (Scraped Content)", expanded=False):
            st.code(state.get("scraped_content", "N/A"), language="text")

# ==========================================
# FOOTER
# ==========================================
st.markdown(
    """
<div class="studio-footer">
DeepResearch Studio · Powered by LangChain, Groq & Tavily
</div>
""",
    unsafe_allow_html=True,
)
