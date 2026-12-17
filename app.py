"""
AI Research Assistant - Ultra Modern Dark Theme UI
Sleek, Professional, and Feature-rich Interface
"""

import streamlit as st
import time
from datetime import datetime
from Agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "AI Research Assistant v1.0 - Powered by Multi-Agent System"
    }
)

# ==========================================
# ULTRA MODERN DARK THEME CSS
# ==========================================
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Root Variables - Dark Theme */
    :root {
        --bg-primary: #0a0e27;
        --bg-secondary: #151932;
        --bg-tertiary: #1e2139;
        --accent-primary: #00d9ff;
        --accent-secondary: #7c3aed;
        --accent-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --text-primary: #ffffff;
        --text-secondary: #a0aec0;
        --success: #10b981;
        --warning: #f59e0b;
        --danger: #ef4444;
        --shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
        --glow: 0 0 20px rgba(0, 217, 255, 0.3);
    }
    
    /* Global Styles */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 100%);
        background-attachment: fixed;
    }
    
    /* Animated Background Particles */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background-image: 
            radial-gradient(circle at 20% 30%, rgba(102, 126, 234, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 80% 70%, rgba(118, 75, 162, 0.1) 0%, transparent 50%);
        pointer-events: none;
        z-index: 0;
    }
    
    /* Glassmorphism Header */
    .main-header {
        background: rgba(21, 25, 50, 0.7);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 24px;
        padding: 3rem 2rem;
        text-align: center;
        margin-bottom: 3rem;
        box-shadow: var(--shadow);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 200%;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--accent-primary), transparent);
        animation: scanline 3s linear infinite;
    }
    
    @keyframes scanline {
        0% { left: -100%; }
        100% { left: 100%; }
    }
    
    .main-header h1 {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #00d9ff 0%, #7c3aed 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0;
        letter-spacing: -0.02em;
    }
    
    .main-header p {
        color: var(--text-secondary);
        font-size: 1.2rem;
        margin-top: 1rem;
        font-weight: 400;
    }
    
    /* Neon Step Cards */
    .step-card {
        background: rgba(21, 25, 50, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-left: 4px solid var(--accent-primary);
        padding: 2rem;
        border-radius: 16px;
        margin: 1.5rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
    }
    
    .step-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--accent-primary), transparent);
        opacity: 0;
        transition: opacity 0.3s;
    }
    
    .step-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: var(--glow), 0 16px 48px rgba(0, 0, 0, 0.4);
        border-left-color: var(--accent-secondary);
    }
    
    .step-card:hover::before {
        opacity: 1;
    }
    
    .step-card.in-progress {
        border-left-color: var(--warning);
        animation: pulse-glow 2s ease-in-out infinite;
    }
    
    .step-card.completed {
        border-left-color: var(--success);
    }
    
    @keyframes pulse-glow {
        0%, 100% { 
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        50% { 
            box-shadow: 0 8px 32px rgba(245, 158, 11, 0.4), 
                        0 0 40px rgba(245, 158, 11, 0.2);
        }
    }
    
    /* Futuristic Stats Boxes */
    .stat-box {
        background: rgba(21, 25, 50, 0.8);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(0, 217, 255, 0.2);
        padding: 2rem 1.5rem;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s;
        position: relative;
        overflow: hidden;
    }
    
    .stat-box::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(0, 217, 255, 0.1) 0%, transparent 70%);
        opacity: 0;
        transition: opacity 0.3s;
    }
    
    .stat-box:hover::after {
        opacity: 1;
    }
    
    .stat-box:hover {
        transform: translateY(-4px);
        border-color: var(--accent-primary);
        box-shadow: var(--glow), 0 12px 40px rgba(0, 0, 0, 0.4);
    }
    
    .stat-value {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 0.85rem;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.1em;
        font-weight: 600;
    }
    
    /* Neon Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
        color: white;
        border: none;
        padding: 1rem 2rem;
        font-size: 1.1rem;
        font-weight: 700;
        border-radius: 12px;
        letter-spacing: 0.05em;
        text-transform: uppercase;
        box-shadow: 0 8px 24px rgba(0, 217, 255, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.3);
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    
    .stButton > button:hover::before {
        width: 300px;
        height: 300px;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 12px 32px rgba(0, 217, 255, 0.5), var(--glow);
    }
    
    /* Progress Bar */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
        box-shadow: 0 0 20px rgba(0, 217, 255, 0.5);
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        background: rgba(21, 25, 50, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        color: var(--text-primary);
        padding: 1rem 1.5rem;
        font-size: 1rem;
        transition: all 0.3s;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: var(--accent-primary);
        box-shadow: 0 0 20px rgba(0, 217, 255, 0.3);
        outline: none;
    }
    
    /* Sidebar Dark Theme */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a0e27 0%, #151932 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    section[data-testid="stSidebar"] .stMarkdown {
        color: var(--text-secondary);
    }
    
    /* Result Cards with Glow */
    .result-card {
        background: rgba(21, 25, 50, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        padding: 2.5rem;
        border-radius: 20px;
        margin: 1.5rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        color: var(--text-primary);
    }
    
    /* Success Banner */
    .success-banner {
        background: linear-gradient(135deg, var(--success) 0%, #059669 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 12px;
        text-align: center;
        font-weight: 700;
        font-size: 1.1rem;
        margin: 2rem 0;
        box-shadow: 0 8px 24px rgba(16, 185, 129, 0.3);
        letter-spacing: 0.05em;
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: rgba(21, 25, 50, 0.6);
        backdrop-filter: blur(10px);
        border-radius: 12px;
        padding: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        color: var(--text-secondary);
        font-weight: 600;
        padding: 0.75rem 1.5rem;
        transition: all 0.3s;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(0, 217, 255, 0.1);
        color: var(--accent-primary);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
        color: white;
        box-shadow: 0 4px 12px rgba(0, 217, 255, 0.3);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(21, 25, 50, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        color: var(--text-primary);
        font-weight: 600;
    }
    
    .streamlit-expanderHeader:hover {
        border-color: var(--accent-primary);
    }
    
    /* Download Button */
    .stDownloadButton > button {
        background: rgba(21, 25, 50, 0.8);
        border: 1px solid var(--accent-primary);
        color: var(--accent-primary);
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s;
    }
    
    .stDownloadButton > button:hover {
        background: var(--accent-primary);
        color: white;
        box-shadow: var(--glow);
        transform: translateY(-2px);
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--bg-primary);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, var(--accent-primary) 0%, var(--accent-secondary) 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        box-shadow: var(--glow);
    }
    
    /* Info/Success/Warning Boxes */
    .stAlert {
        background: rgba(21, 25, 50, 0.8);
        backdrop-filter: blur(10px);
        border-left: 4px solid var(--accent-primary);
        border-radius: 12px;
        color: var(--text-primary);
    }
    
    /* Typography */
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-primary);
        font-weight: 700;
    }
    
    p, span, div {
        color: var(--text-secondary);
    }
    
    /* Loading Animation */
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
    }
    
    .floating {
        animation: float 3s ease-in-out infinite;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# HEADER
# ==========================================
st.markdown("""
<div class="main-header floating">
    <h1>🔬 AI RESEARCH ASSISTANT</h1>
    <p>⚡ Powered by Multi-Agent AI System | Deep Web Research | Automated Analysis ⚡</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:
    st.markdown("<div style='text-align: center; margin: 2rem 0;'>", unsafe_allow_html=True)
    st.markdown("# ⚙️ CONTROL PANEL")
    st.markdown("</div>", unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 📊 SYSTEM STATUS")
    st.success("✅ All Agents Online")
    st.info("🤖 Model: Qwen 3.8-27B")
    st.info("🔍 Search: Tavily API")
    st.info("⚡ Speed: Optimized")
    
    st.markdown("---")
    
    st.markdown("### 🤖 AGENT PIPELINE")
    st.markdown("""
    <div style='line-height: 2;'>
    <strong>STEP 1</strong> → 🔍 Search Agent<br>
    <small>Web search & data gathering</small><br><br>
    
    <strong>STEP 2</strong> → 📄 Reader Agent<br>
    <small>Content scraping & analysis</small><br><br>
    
    <strong>STEP 3</strong> → ✍️ Writer Agent<br>
    <small>Report generation</small><br><br>
    
    <strong>STEP 4</strong> → 🎯 Critic Agent<br>
    <small>Quality review & scoring</small>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### ℹ️ ABOUT")
    st.caption("🚀 Version 1.0.0")
    st.caption("⚡ Built with LangChain & Groq")
    st.caption("💎 Ultra Modern Dark UI")
    st.caption("© 2026 AI Research Lab")

# ==========================================
# MAIN CONTENT
# ==========================================

st.markdown("### 🎯 RESEARCH TOPIC")
col1, col2 = st.columns([3, 1])

with col1:
    topic = st.text_input(
        "Enter your research topic",
        placeholder="e.g., Future of AI in healthcare, Climate change solutions...",
        label_visibility="collapsed"
    )

with col2:
    start_research = st.button("🚀 START RESEARCH", type="primary")

# Examples
with st.expander("💡 EXAMPLE TOPICS"):
    st.markdown("""
    **🔬 Technology**  
    Latest AI trends • Quantum computing • Web3 revolution
    
    **💼 Business**  
    E-commerce strategies • Remote work impact • Startup growth
    
    **🌍 Science**  
    Climate solutions • Space exploration • Renewable energy
    
    **🏥 Health**  
    Mental wellness • Nutrition research • Medical AI
    
    **📚 Education**  
    Online learning • EdTech innovations • Future of education
    """)

st.markdown("---")

# ==========================================
# RESEARCH EXECUTION
# ==========================================
if start_research and topic:
    
    if 'research_state' not in st.session_state:
        st.session_state.research_state = {}
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Statistics Dashboard
    st.markdown("### 📊 LIVE STATISTICS")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        progress_stat = st.empty()
    with col2:
        time_stat = st.empty()
    with col3:
        sources_stat = st.empty()
    with col4:
        score_stat = st.empty()
    
    start_time = time.time()
    
    try:
        # STEP 1: SEARCH
        st.markdown('<div class="step-card in-progress">', unsafe_allow_html=True)
        st.markdown("### 🔍 STEP 1: WEB SEARCH")
        step1_placeholder = st.empty()
        st.markdown('</div>', unsafe_allow_html=True)
        
        progress_bar.progress(10)
        progress_stat.markdown('<div class="stat-box"><div class="stat-value">10%</div><div class="stat-label">Progress</div></div>', unsafe_allow_html=True)
        status_text.markdown("🔍 **Scanning the web for relevant sources...**")
        
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        
        search_content = search_result['messages'][-1].content
        st.session_state.research_state['search_results'] = search_content
        
        step1_placeholder.success(f"✅ **Search Complete!** Found {len(search_content)} characters of data")
        progress_bar.progress(25)
        progress_stat.markdown('<div class="stat-box"><div class="stat-value">25%</div><div class="stat-label">Progress</div></div>', unsafe_allow_html=True)
        
        # STEP 2: READER
        st.markdown('<div class="step-card in-progress">', unsafe_allow_html=True)
        st.markdown("### 📄 STEP 2: CONTENT ANALYSIS")
        step2_placeholder = st.empty()
        st.markdown('</div>', unsafe_allow_html=True)
        
        status_text.markdown("📄 **Analyzing and extracting detailed content...**")
        
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{search_content[:800]}"
            )]
        })
        
        scraped_content = reader_result['messages'][-1].content
        st.session_state.research_state['scraped_content'] = scraped_content
        
        step2_placeholder.success(f"✅ **Analysis Complete!** Extracted {len(scraped_content)} characters")
        progress_bar.progress(50)
        progress_stat.markdown('<div class="stat-box"><div class="stat-value">50%</div><div class="stat-label">Progress</div></div>', unsafe_allow_html=True)
        
        # STEP 3: WRITER
        st.markdown('<div class="step-card in-progress">', unsafe_allow_html=True)
        st.markdown("### ✍️ STEP 3: REPORT GENERATION")
        step3_placeholder = st.empty()
        st.markdown('</div>', unsafe_allow_html=True)
        
        status_text.markdown("✍️ **Crafting comprehensive research report...**")
        
        combined_research = f"{search_content}\n\n{scraped_content}"
        final_report = writer_chain.invoke({
            "topic": topic,
            "research": combined_research
        })
        
        st.session_state.research_state['final_report'] = final_report
        
        step3_placeholder.success("✅ **Report Generated Successfully!**")
        progress_bar.progress(75)
        progress_stat.markdown('<div class="stat-box"><div class="stat-value">75%</div><div class="stat-label">Progress</div></div>', unsafe_allow_html=True)
        
        # STEP 4: CRITIC
        st.markdown('<div class="step-card in-progress">', unsafe_allow_html=True)
        st.markdown("### 🎯 STEP 4: QUALITY REVIEW")
        step4_placeholder = st.empty()
        st.markdown('</div>', unsafe_allow_html=True)
        
        status_text.markdown("🎯 **Performing quality assessment...**")
        
        critique = critic_chain.invoke({"report": final_report})
        st.session_state.research_state['critique'] = critique
        
        step4_placeholder.success("✅ **Review Complete!**")
        progress_bar.progress(100)
        progress_stat.markdown('<div class="stat-box"><div class="stat-value">100%</div><div class="stat-label">Progress</div></div>', unsafe_allow_html=True)
        
        # COMPLETION
        elapsed_time = time.time() - start_time
        
        status_text.markdown(f'<div class="success-banner">✨ RESEARCH COMPLETED IN {elapsed_time:.1f} SECONDS ✨</div>', unsafe_allow_html=True)
        
        # Update stats
        time_stat.markdown(f'<div class="stat-box"><div class="stat-value">{elapsed_time:.0f}s</div><div class="stat-label">Time</div></div>', unsafe_allow_html=True)
        sources_stat.markdown(f'<div class="stat-box"><div class="stat-value">5+</div><div class="stat-label">Sources</div></div>', unsafe_allow_html=True)
        
        score_line = [line for line in critique.split('\n') if 'Score:' in line]
        score = score_line[0].split(':')[1].strip() if score_line else "N/A"
        score_stat.markdown(f'<div class="stat-box"><div class="stat-value">{score}</div><div class="stat-label">Score</div></div>', unsafe_allow_html=True)
        
        st.balloons()
        
    except Exception as e:
        st.error(f"❌ **Error:** {str(e)}")
        st.stop()

# ==========================================
# DISPLAY RESULTS
# ==========================================
if 'research_state' in st.session_state and 'final_report' in st.session_state.research_state:
    
    st.markdown("---")
    st.markdown("## 📊 RESEARCH RESULTS")
    
    tab1, tab2, tab3 = st.tabs(["📄 FINAL REPORT", "🎯 QUALITY REVIEW", "🔍 RAW DATA"])
    
    with tab1:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown("### 📝 RESEARCH REPORT")
        st.markdown(st.session_state.research_state['final_report'])
        st.markdown('</div>', unsafe_allow_html=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        st.download_button(
            label="📥 DOWNLOAD REPORT",
            data=st.session_state.research_state['final_report'],
            file_name=f"research_report_{timestamp}.txt",
            mime="text/plain"
        )
    
    with tab2:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown("### 🎯 QUALITY ASSESSMENT")
        st.markdown(st.session_state.research_state['critique'])
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tab3:
        with st.expander("🔍 SEARCH RESULTS"):
            st.text(st.session_state.research_state.get('search_results', 'N/A'))
        
        with st.expander("📄 SCRAPED CONTENT"):
            st.text(st.session_state.research_state.get('scraped_content', 'N/A'))

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 3rem 0; color: var(--text-secondary);">
    <p style="font-size: 1.1rem; font-weight: 600; margin-bottom: 0.5rem;">
        ⚡ AI RESEARCH ASSISTANT ⚡
    </p>
    <p style="font-size: 0.9rem;">
        Powered by LangChain • Groq • Tavily | Built with 💙 using Streamlit
    </p>
    <p style="font-size: 0.8rem; opacity: 0.7; margin-top: 1rem;">
        Ultra Modern Dark Theme © 2024
    </p>
</div>
""", unsafe_allow_html=True)
