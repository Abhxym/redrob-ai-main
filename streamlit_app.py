"""
streamlit_app.py — RedRob AI Recruiter (Streamlit App)
Enhanced UI with modern design, animations, and professional styling
"""

import streamlit as st
import gzip
import json
import pandas as pd
from pathlib import Path
import time

from main import DEFAULT_JD, load_candidates
from retrieval import retrieve
from ranking import rank as rank_candidates
from reasoning import reason
from outputs import save

# Page config
st.set_page_config(
    page_title="RedRob AI Recruiter",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Global Styles with emoji support */
    * {
        font-family: 'Inter', 'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol', 'Noto Color Emoji', sans-serif;
    }
    
   /* Better emoji support */
.main-header,
.sidebar-header,
.sidebar-subheader {
    font-family:
        "Segoe UI Emoji",
        "Apple Color Emoji",
        "Noto Color Emoji",
        "Twemoji Mozilla",
        "Segoe UI Symbol",
        "Inter",
        sans-serif;
}
    /* Main container */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: white;
        border-radius: 20px;
        margin: 1rem;
        box-shadow: 0 20px 60px rgba(0,0,0,0.3);
    }
    
    /* Header Styles */
    .main-header {
        font-size: 3.5rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        animation: fadeInDown 0.8s ease-out;
    }
    
    .sub-header {
        text-align: center;
        color: #64748b;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        animation: fadeInUp 0.8s ease-out;
    }
    
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.25rem;
    }
    
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 30px rgba(102, 126, 234, 0.6);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0.5rem 0;
    }
    
    .metric-label {
        font-size: 0.9rem;
        opacity: 0.9;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Progress Bar */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Buttons */
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        border: none;
        padding: 0.6rem 1.5rem;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.2);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background-color: #f8fafc;
        padding: 1rem;
        border-radius: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Sidebar - Use solid color instead of gradient */
    [data-testid="stSidebar"] {
        background-color: #4c51bf !important;
    }
    
    /* Sidebar text - ensure all text is white and visible */
    [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stSidebar"] .stMarkdown *,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4,
    [data-testid="stSidebar"] h5,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] div,
    [data-testid="stSidebar"] .stCaption {
        color: white !important;
    }
    
    /* Sidebar input labels and file uploader */
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stFileUploader label,
    [data-testid="stSidebar"] .stFileUploader span {
        color: white !important;
    }
    
    /* File uploader styling - make it visible with white background */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] {
        background: white !important;
        border: 2px solid rgba(255, 255, 255, 0.8) !important;
        border-radius: 10px !important;
        padding: 1rem !important;
    }
    
    /* File uploader label - make it dark and visible */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] label,
    [data-testid="stSidebar"] [data-testid="stFileUploader"] label span,
    [data-testid="stSidebar"] [data-testid="stFileUploader"] label div {
        color: #1f2937 !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    
    /* File uploader main container text */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] > label {
        color: #1f2937 !important;
    }
    
    /* All text elements inside file uploader */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] * {
        color: #1f2937 !important;
    }
    
    /* Override any white text inside uploader */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] .st-emotion-cache-1erivf3,
    [data-testid="stSidebar"] [data-testid="stFileUploader"] span,
    [data-testid="stSidebar"] [data-testid="stFileUploader"] div {
        color: #1f2937 !important;
    }
    
    /* Upload button and icons - dark on white background */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] button {
        background: #4c51bf !important;
        color: white !important;
        border: 1px solid #4c51bf !important;
        border-radius: 6px !important;
    }
    
    [data-testid="stSidebar"] [data-testid="stFileUploader"] svg {
        fill: #4c51bf !important;
        color: #4c51bf !important;
    }
    
    /* File upload help text */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] .st-emotion-cache-16txtl3 {
        color: #6b7280 !important;
    }
    
    /* File upload drag and drop area */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] .st-emotion-cache-1x8cf1d {
        background: rgba(76, 81, 191, 0.05) !important;
        border: 2px dashed #4c51bf !important;
        color: #4c51bf !important;
    }
    
    /* File upload text inside drag area */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] .st-emotion-cache-1x8cf1d div,
    [data-testid="stSidebar"] [data-testid="stFileUploader"] .st-emotion-cache-1x8cf1d span {
        color: #4c51bf !important;
    }
    
    /* Browse files button */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] button:hover {
        background: #3730a3 !important;
        color: white !important;
    }
    
    /* Metric labels and values */
    [data-testid="stSidebar"] [data-testid="metric-container"] {
        background: rgba(255, 255, 255, 0.1) !important;
        padding: 1rem !important;
        border-radius: 8px !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }
    
    [data-testid="stSidebar"] [data-testid="metric-container"] label,
    [data-testid="stSidebar"] [data-testid="metric-container"] div {
        color: white !important;
    }
    
    /* Sidebar divider */
    [data-testid="stSidebar"] hr {
        border-color: rgba(255, 255, 255, 0.3) !important;
        margin: 1rem 0 !important;
    }
    
    /* Sidebar icons in headers */
    [data-testid="stSidebar"] h1 svg,
    [data-testid="stSidebar"] h2 svg, 
    [data-testid="stSidebar"] h3 svg {
        fill: white !important;
    }
    
    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: white;
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Text Area */
    .stTextArea textarea {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        font-size: 0.95rem;
    }
    
    .stTextArea textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Dataframe */
    .dataframe {
        border-radius: 10px;
        overflow: hidden;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: #f8fafc;
        border-radius: 10px;
        font-weight: 600;
    }
    
    /* Info Box */
    .stAlert {
        border-radius: 10px;
        border-left: 4px solid #667eea;
    }
    
    /* Success Box */
    .element-container .stSuccess {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.5;
        }
    }
    
    /* Loading Animation */
    .loading {
        animation: pulse 2s ease-in-out infinite;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #64748b;
        font-size: 0.9rem;
        background: #f8fafc;
        border-radius: 10px;
        margin-top: 2rem;
    }
    
    /* Cards */
    .card {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
    }
    
    /* Status Badge */
    .status-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.85rem;
    }
    
    .status-success {
        background: #d1fae5;
        color: #065f46;
    }
    
    .status-warning {
        background: #fef3c7;
        color: #92400e;
    }
    
    .status-info {
        background: #dbeafe;
        color: #1e40af;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'results' not in st.session_state:
    st.session_state.results = None
if 'uploaded_candidates' not in st.session_state:
    st.session_state.uploaded_candidates = None
if 'pipeline_running' not in st.session_state:
    st.session_state.pipeline_running = False

def parse_upload(file_bytes: bytes, filename: str) -> list:
    """Parse uploaded bytes into candidate list"""
    fname = filename.lower()
    
    if fname.endswith(".gz"):
        file_bytes = gzip.decompress(file_bytes)
        fname = fname[:-3]
    
    text = file_bytes.decode("utf-8")
    
    if fname.endswith(".jsonl"):
        candidates = [json.loads(line) for line in text.splitlines() if line.strip()]
        return candidates
    
    data = json.loads(text)
    if isinstance(data, list):
        return data
    raise ValueError("JSON file must be an array of candidate objects.")

def run_pipeline(job_description: str, candidates: list, top_n: int = 100):
    """Run the ranking pipeline"""
    progress_bar = st.progress(0)
    status_text = st.empty()
    logs_container = st.expander("📋 Pipeline Logs", expanded=True)
    
    logs = []
    
    def log(msg: str):
        logs.append(msg)
        with logs_container:
            st.text("\n".join(logs[-20:]))  # Show last 20 logs
    
    try:
        start_time = time.time()
        
        # Step 1: Load
        status_text.text("⏳ Step 1/4: Loading candidates...")
        progress_bar.progress(0.1)
        log(f"Loaded {len(candidates):,} candidates")
        
        # Step 2: Retrieve
        status_text.text("⏳ Step 2/4: Semantic retrieval...")
        progress_bar.progress(0.3)
        top_k = min(300, len(candidates))
        retrieved = retrieve(job_description, candidates, top_k=top_k, progress_callback=log)
        log(f"✅ Retrieved {len(retrieved)} candidates")
        
        # Step 3: Rank
        status_text.text("⏳ Step 3/4: Multi-signal ranking...")
        progress_bar.progress(0.6)
        ranked = rank_candidates(job_description, retrieved, top_n=top_n, progress_callback=log)
        log(f"✅ Ranked {len(ranked)} candidates")
        
        # Step 4: Reason
        status_text.text("⏳ Step 4/4: Generating explanations...")
        progress_bar.progress(0.8)
        reasoned = reason(job_description, ranked, progress_callback=log)
        log(f"✅ Generated reasoning for all candidates")
        
        # Save
        progress_bar.progress(0.9)
        output_path = save(reasoned, progress_callback=log)
        
        # Build results
        results = []
        for i, cand in enumerate(reasoned, start=1):
            raw = cand.get("raw_data", {})
            profile = raw.get("profile", {})
            signals = raw.get("redrob_signals", {})
            
            results.append({
                "Rank": i,
                "Candidate ID": cand["candidate_id"],
                "Name": profile.get("anonymized_name", "-"),
                "Title": profile.get("current_title", "-"),
                "Company": profile.get("current_company", "-"),
                "Experience (Years)": round(profile.get("years_of_experience", 0), 1),
                "Score": round(cand["final_score"], 4),
                "Reasoning": cand.get("reasoning", ""),
                "Open to Work": signals.get("open_to_work_flag", False),
                "Response Rate %": round(signals.get("recruiter_response_rate", 0) * 100, 1),
            })
        
        elapsed = round(time.time() - start_time, 2)
        progress_bar.progress(1.0)
        status_text.text(f"✅ Complete! Processed in {elapsed}s")
        log(f"🎉 Pipeline complete! Processed {len(results)} candidates in {elapsed}s")
        
        return results, output_path, reasoned
        
    except Exception as e:
        status_text.text(f"❌ Error: {str(e)}")
        log(f"❌ Error: {str(e)}")
        st.error(f"Pipeline failed: {str(e)}")
        return None, None, None

# Header with animation
st.markdown('''
<div class="main-header">🤖 RedRob AI Recruiter</div>
<div class="sub-header">
    Intelligent Candidate Discovery & Ranking System
    <br>
    <span class="badge">&#128640; ML Powered</span>
    <span class="badge">&#9889; Real-time</span>
    <span class="badge">&#127919; Multi-Signal</span>
</div>
''', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    # Add custom styling for better visibility
    st.markdown("""
    <style>
    .sidebar-header {
        color: white !important;
        font-size: 1.5rem !important;
        font-weight: bold !important;
        margin-bottom: 1rem !important;
    }
    .sidebar-subheader {
        color: white !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        margin-bottom: 0.5rem !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="sidebar-header">&#9881;&#65039; Configuration</div>', unsafe_allow_html=True)
    
    # Dataset upload
    st.markdown('<div class="sidebar-subheader">&#128193; Dataset Upload</div>', unsafe_allow_html=True)
    
    # Add a white background specifically for the uploader with dark text
    st.markdown("""
<div style=" padding: 1rem; border-radius: 8px; margin: 0.5rem 0;">
    <label style="color: #000000; font-weight: 600; font-size: 1rem; display: block; margin-bottom: 0.5rem;">
        &#128193; Upload candidate dataset
    </label>
</div>
""", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Select your file",  # Changed to shorter, clearer text
        type=["json", "jsonl", "gz"],
        help="Supported formats: .json, .jsonl, or .jsonl.gz",
        key="file_uploader",
        label_visibility="collapsed"  # Hide the default label since we added custom one above
    )
    
    if uploaded_file is not None:
        try:
            file_bytes = uploaded_file.read()
            candidates = parse_upload(file_bytes, uploaded_file.name)
            st.session_state.uploaded_candidates = candidates
            st.success(f"✅ Loaded {len(candidates):,} candidates")
        except Exception as e:
            st.error(f"❌ Failed to parse file: {str(e)}")
    
    # Show current dataset info
    st.divider()
    st.markdown('<div class="sidebar-subheader">&#128202; Active Dataset</div>', unsafe_allow_html=True)
    
    if st.session_state.uploaded_candidates:
        st.markdown(f"""
        <div style="background: rgba(255, 255, 255, 0.15); padding: 1rem; border-radius: 8px; border: 1px solid rgba(255, 255, 255, 0.3); text-align: center;">
            <div style="color: white; font-size: 0.9rem; margin-bottom: 0.5rem;">Uploaded Candidates</div>
            <div style="color: white; font-size: 2rem; font-weight: bold;">{len(st.session_state.uploaded_candidates):,}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        try:
            default_candidates = load_candidates()
            st.markdown(f"""
            <div style="background: rgba(255, 255, 255, 0.15); padding: 1rem; border-radius: 8px; border: 1px solid rgba(255, 255, 255, 0.3); text-align: center;">
                <div style="color: white; font-size: 0.9rem; margin-bottom: 0.5rem;">Sample Candidates</div>
                <div style="color: white; font-size: 2rem; font-weight: bold;">{len(default_candidates):,}</div>
            </div>
            """, unsafe_allow_html=True)
        except:
            st.warning("⚠️ No dataset loaded")
    
    # Top N slider
    st.divider()
    st.markdown('<div class="sidebar-subheader">&#127919; Results Configuration</div>', unsafe_allow_html=True)
    top_n = st.slider(
        "Number of candidates to rank",
        min_value=10,
        max_value=100,
        value=100,
        step=10,
        help="Top N candidates to return",
        key="top_n_slider"
    )
    
    # Pipeline info
    st.divider()
    st.markdown('<div class="sidebar-subheader">&#128202; Pipeline Stages</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: rgba(255, 255, 255, 0.15); padding: 1rem; border-radius: 8px; border: 1px solid rgba(255, 255, 255, 0.3);">
        <div style="color: white; margin-bottom: 0.75rem;">
            <strong>1&#65039;&#8419; Semantic Retrieval</strong><br/>
            <span style="color: rgba(255, 255, 255, 0.8); font-size: 0.85rem;">FAISS vector search</span>
        </div>
        <div style="color: white; margin-bottom: 0.75rem;">
            <strong>2&#65039;&#8419; Multi-Signal Scoring</strong><br/>
            <span style="color: rgba(255, 255, 255, 0.8); font-size: 0.85rem;">5 weighted factors</span>
        </div>
        <div style="color: white; margin-bottom: 0.75rem;">
            <strong>3&#65039;&#8419; AI Reasoning</strong><br/>
            <span style="color: rgba(255, 255, 255, 0.8); font-size: 0.85rem;">Automated explanations</span>
        </div>
        <div style="color: white;">
            <strong>4&#65039;&#8419; CSV Export</strong><br/>
            <span style="color: rgba(255, 255, 255, 0.8); font-size: 0.85rem;">Challenge-ready format</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Tech stack
    st.divider()
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <div style="color: rgba(255, 255, 255, 0.8); font-size: 0.85rem; margin-bottom: 0.5rem;">Powered by</div>
        <div style="color: white; font-weight: bold;">&#128293; FAISS &bull; &#129302; Transformers &bull; &#128060; Pandas</div>
    </div>
    """, unsafe_allow_html=True)

# Main content
tab1, tab2, tab3 = st.tabs(["🎯 Run Pipeline", "📊 Results & Analytics", "ℹ️ About & Tech Stack"])

with tab1:
    # Enhanced header with icon
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        st.markdown("""
        <div style="text-align:center; padding:1rem 0;">
            <h2 style="color:#667eea; margin:0;">📝 Job Description Input</h2>
            <p style="color:#64748b; margin:0.5rem 0;">Paste or use the default job description</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Initialize JD text in session state if not exists
    if 'jd_text' not in st.session_state:
        st.session_state.jd_text = ""
    
    # Button row with enhanced styling
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        if st.button("📌 Use Default JD", use_container_width=True, key="btn_default_jd", type="primary"):
            st.session_state.jd_text = DEFAULT_JD
            st.rerun()
    
    with col2:
        if st.button("🗑️ Clear", use_container_width=True, key="btn_clear_jd"):
            st.session_state.jd_text = ""
            st.rerun()
    
    # Job description text area
    job_description = st.text_area(
        "Job Description",
        value=st.session_state.jd_text,
        height=350,
        placeholder="✍️ Enter the job description for which you want to rank candidates...",
        key="jd_input",
        label_visibility="collapsed"
    )
    
    # Update session state when text area changes
    if job_description != st.session_state.jd_text:
        st.session_state.jd_text = job_description
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Enhanced run button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        run_button = st.button(
            "🚀 Run AI Pipeline", 
            type="primary", 
            use_container_width=True, 
            disabled=st.session_state.pipeline_running
        )
    
    if run_button:
        if not job_description.strip():
            st.error("⚠️ Please enter a job description!")
        else:
            st.session_state.pipeline_running = True
            
            # Get candidates
            if st.session_state.uploaded_candidates:
                candidates = st.session_state.uploaded_candidates
            else:
                try:
                    candidates = load_candidates()
                except Exception as e:
                    st.error(f"❌ Failed to load candidates: {str(e)}")
                    st.session_state.pipeline_running = False
                    st.stop()
            
            # Run pipeline
            results, output_path, reasoned_data = run_pipeline(job_description, candidates, top_n)
            
            if results:
                st.session_state.results = results
                st.session_state.output_path = output_path
                st.session_state.reasoned_data = reasoned_data
                st.success("✅ Pipeline completed successfully!")
                st.balloons()
            
            st.session_state.pipeline_running = False

with tab2:
    st.markdown("""
    <div style="text-align:center; padding:1rem 0;">
        <h2 style="color:#667eea; margin:0;">📊 Ranked Results & Analytics</h2>
        <p style="color:#64748b; margin:0.5rem 0;">Explore and analyze candidate rankings</p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.results:
        results_df = pd.DataFrame(st.session_state.results)
        
        # Enhanced Metrics with gradient cards
        st.markdown("#### 📈 Key Metrics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Total Ranked</div>
                <div class="metric-value">{len(results_df)}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            best_score = results_df['Score'].max()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Best Score</div>
                <div class="metric-value">{best_score:.4f}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            open_to_work = results_df['Open to Work'].sum()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Open to Work</div>
                <div class="metric-value">{open_to_work}</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            avg_response = results_df['Response Rate %'].mean()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">Avg Response</div>
                <div class="metric-value">{avg_response:.1f}%</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Filters section with enhanced styling
        st.markdown("#### 🔍 Filter & Sort")
        col1, col2 = st.columns(2)
        
        with col1:
            search = st.text_input(
                "🔎 Search candidates",
                placeholder="Search by name, title, or ID...",
                key="search_input"
            )
        
        with col2:
            sort_by = st.selectbox(
                "📊 Sort by",
                ["Rank", "Score", "Experience (Years)", "Response Rate %"],
                key="sort_select"
            )
        
        # Filter dataframe
        filtered_df = results_df.copy()
        
        if search:
            mask = (
                filtered_df['Name'].str.contains(search, case=False, na=False) |
                filtered_df['Title'].str.contains(search, case=False, na=False) |
                filtered_df['Candidate ID'].str.contains(search, case=False, na=False)
            )
            filtered_df = filtered_df[mask]
        
        # Sort
        ascending = sort_by == "Rank"
        filtered_df = filtered_df.sort_values(sort_by, ascending=ascending)
        
        # Display count
        st.markdown(f"""
        <div class="status-badge status-info">
            Showing {len(filtered_df)} of {len(results_df)} candidates
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display table with enhanced styling
        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True,
            height=400,
            column_config={
                "Rank": st.column_config.NumberColumn("🏆 Rank", width="small"),
                "Candidate ID": st.column_config.TextColumn("🆔 ID", width="medium"),
                "Name": st.column_config.TextColumn("👤 Name", width="medium"),
                "Title": st.column_config.TextColumn("💼 Title", width="large"),
                "Company": st.column_config.TextColumn("🏢 Company", width="medium"),
                "Experience (Years)": st.column_config.NumberColumn("📅 Years", format="%.1f", width="small"),
                "Score": st.column_config.NumberColumn("⭐ Score", format="%.4f", width="small"),
                "Open to Work": st.column_config.CheckboxColumn("✅ Available", width="small"),
                "Response Rate %": st.column_config.NumberColumn("📊 Response", format="%.1f%%", width="small"),
            }
        )
        
        # Download section with enhanced buttons
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("#### 📥 Download Results")
        
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            # Download filtered results
            csv = filtered_df.to_csv(index=False)
            st.download_button(
                "📥 Filtered Results (CSV)",
                csv,
                "filtered_results.csv",
                "text/csv",
                use_container_width=True,
                type="primary"
            )
        
        with col2:
            # Download submission CSV
            if st.session_state.output_path and Path(st.session_state.output_path).exists():
                with open(st.session_state.output_path, 'r', encoding='utf-8') as f:
                    submission_csv = f.read()
                st.download_button(
                    "📥 Submission CSV",
                    submission_csv,
                    "submission.csv",
                    "text/csv",
                    use_container_width=True,
                    type="secondary"
                )
        
        with col3:
            # Download full data as JSON
            json_data = filtered_df.to_json(orient='records', indent=2)
            st.download_button(
                "📥 JSON Format",
                json_data,
                "results.json",
                "application/json",
                use_container_width=True
            )
        
        # Detailed candidate view
        st.markdown("---")
        st.markdown("#### 🔍 Detailed Candidate Profile")
        
        candidate_id = st.selectbox(
            "Select a candidate to view details:",
            filtered_df['Candidate ID'].tolist(),
            key="candidate_select"
        )
        
        if candidate_id:
            candidate = next((c for c in st.session_state.reasoned_data if c['candidate_id'] == candidate_id), None)
            if candidate:
                raw = candidate.get("raw_data", {})
                profile = raw.get("profile", {})
                signals = raw.get("redrob_signals", {})
                breakdown = candidate.get("score_breakdown", {})
                
                # Profile header
                st.markdown(f"""
                <div class="card">
                    <h3 style="color:#667eea; margin:0;">{profile.get('anonymized_name', 'Candidate')}</h3>
                    <p style="color:#64748b; margin:0.5rem 0; font-size:1.1rem;">
                        {profile.get('current_title', 'Professional')} at {profile.get('current_company', 'Company')}
                    </p>
                    <div style="margin-top:1rem;">
                        <span class="badge">📍 {profile.get('location', '-')}, {profile.get('country', '-')}</span>
                        <span class="badge">📅 {profile.get('years_of_experience', 0):.1f} years exp</span>
                        {'<span class="badge">✅ Open to Work</span>' if signals.get('open_to_work_flag') else ''}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Two column layout for details
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("##### 📊 Score Breakdown")
                    
                    # Create a visual score breakdown
                    for key, value in breakdown.items():
                        percentage = value * 100
                        st.markdown(f"""
                        <div style="margin:0.5rem 0;">
                            <div style="display:flex; justify-content:space-between;">
                                <span style="font-weight:600; text-transform:capitalize;">{key}</span>
                                <span style="color:#667eea; font-weight:600;">{value:.4f}</span>
                            </div>
                            <div style="background:#e2e8f0; height:8px; border-radius:4px; overflow:hidden; margin-top:0.25rem;">
                                <div style="background:linear-gradient(90deg, #667eea 0%, #764ba2 100%); height:100%; width:{percentage}%;"></div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("##### 🎯 Availability")
                    notice = signals.get('notice_period_days', 0)
                    st.markdown(f"""
                    <div class="card">
                        <p style="margin:0.25rem 0;"><strong>Open to Work:</strong> {'✅ Yes' if signals.get('open_to_work_flag') else '❌ No'}</p>
                        <p style="margin:0.25rem 0;"><strong>Notice Period:</strong> {notice} days</p>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.markdown("##### 📈 Platform Signals")
                    response_rate = signals.get('recruiter_response_rate', 0) * 100
                    completeness = signals.get('profile_completeness_score', 0)
                    github = signals.get('github_activity_score', -1)
                    
                    st.markdown(f"""
                    <div class="card">
                        <p style="margin:0.5rem 0;">
                            <strong>📞 Response Rate:</strong> 
                            <span style="color:#667eea; font-weight:600;">{response_rate:.1f}%</span>
                        </p>
                        <p style="margin:0.5rem 0;">
                            <strong>📋 Profile Completeness:</strong> 
                            <span style="color:#667eea; font-weight:600;">{completeness:.0f}/100</span>
                        </p>
                        {f'<p style="margin:0.5rem 0;"><strong>💻 GitHub Score:</strong> <span style="color:#667eea; font-weight:600;">{github:.0f}/100</span></p>' if github >= 0 else ''}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("##### 🎓 Education")
                    education = raw.get('education', [])
                    if education:
                        for edu in education[:2]:  # Show top 2
                            st.markdown(f"""
                            <div class="card">
                                <p style="margin:0.25rem 0; font-weight:600;">{edu.get('degree', 'Degree')}</p>
                                <p style="margin:0.25rem 0; color:#64748b;">{edu.get('institution', 'Institution')}</p>
                            </div>
                            """, unsafe_allow_html=True)
                    else:
                        st.info("No education information available")
                
                # Reasoning section
                st.markdown("---")
                st.markdown("##### 💡 AI Reasoning")
                st.markdown(f"""
                <div class="card" style="background:linear-gradient(135deg, #667eea 0%, #764ba2 100%); color:white;">
                    <p style="margin:0; font-size:1.05rem; line-height:1.6;">
                        {candidate.get('reasoning', 'No reasoning available')}
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # Summary section if available
                if profile.get('summary'):
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("##### 📝 Profile Summary")
                    with st.expander("View Full Summary", expanded=False):
                        st.write(profile['summary'])
    
    else:
        # Empty state with call to action
        st.markdown("""
        <div style="text-align:center; padding:4rem 2rem;">
            <div style="font-size:4rem; margin-bottom:1rem;">📊</div>
            <h3 style="color:#667eea; margin-bottom:1rem;">No Results Yet</h3>
            <p style="color:#64748b; font-size:1.1rem;">
                Run the AI pipeline in the <strong>Run Pipeline</strong> tab to see ranked results here.
            </p>
        </div>
        """, unsafe_allow_html=True)

with tab3:
    st.markdown("""
    <div style="text-align:center; padding:1rem 0;">
        <h2 style="color:#667eea; margin:0;">ℹ️ About RedRob AI Recruiter</h2>
        <p style="color:#64748b; margin:0.5rem 0;">Learn about the technology and methodology</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Overview section
    st.markdown("---")
    st.markdown("### 🚀 Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="card">
            <h4 style="color:#667eea;">🎯 What We Do</h4>
            <p>An end-to-end ML pipeline that intelligently ranks candidates using semantic search, 
            multi-signal scoring, and automated reasoning.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="card">
            <h4 style="color:#667eea;">⚡ Key Features</h4>
            <ul style="margin:0; padding-left:1.5rem;">
                <li>FAISS-powered semantic search</li>
                <li>5-factor composite scoring</li>
                <li>Real-time progress tracking</li>
                <li>Challenge-compliant CSV export</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Tech stack section
    st.markdown("---")
    st.markdown("### 🛠️ Technology Stack")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="card">
            <h4 style="color:#667eea;">🤖 ML & AI</h4>
            <p><strong>sentence-transformers</strong><br/>
            Model: all-MiniLM-L6-v2<br/>
            384-dim embeddings</p>
            <p><strong>FAISS</strong><br/>
            Vector similarity search<br/>
            IndexFlatIP (cosine)</p>
            <p><strong>scikit-learn</strong><br/>
            ML utilities & metrics</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="card">
            <h4 style="color:#667eea;">📊 Data Processing</h4>
            <p><strong>pandas</strong><br/>
            Data manipulation</p>
            <p><strong>NumPy</strong><br/>
            Numerical computing</p>
            <p><strong>PyYAML</strong><br/>
            Configuration</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="card">
            <h4 style="color:#667eea;">🌐 Frontend</h4>
            <p><strong>Streamlit</strong><br/>
            Web framework</p>
            <p><strong>Python 3.8+</strong><br/>
            Core language</p>
            <p><strong>CSS3</strong><br/>
            Custom styling</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Pipeline stages
    st.markdown("---")
    st.markdown("### 📊 Pipeline Architecture")
    
    st.markdown("""
    <div class="card">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
            <div style="text-align:center; margin:1rem;">
                <div style="font-size:2rem;">1️⃣</div>
                <h4 style="color:#667eea;">Load Data</h4>
                <p style="color:#64748b; margin:0;">Parse candidate JSON</p>
            </div>
            <div style="font-size:2rem; color:#667eea;">→</div>
            <div style="text-align:center; margin:1rem;">
                <div style="font-size:2rem;">2️⃣</div>
                <h4 style="color:#667eea;">Retrieve</h4>
                <p style="color:#64748b; margin:0;">FAISS top-300</p>
            </div>
            <div style="font-size:2rem; color:#667eea;">→</div>
            <div style="text-align:center; margin:1rem;">
                <div style="font-size:2rem;">3️⃣</div>
                <h4 style="color:#667eea;">Rank</h4>
                <p style="color:#64748b; margin:0;">Multi-signal scoring</p>
            </div>
            <div style="font-size:2rem; color:#667eea;">→</div>
            <div style="text-align:center; margin:1rem;">
                <div style="font-size:2rem;">4️⃣</div>
                <h4 style="color:#667eea;">Reason</h4>
                <p style="color:#64748b; margin:0;">Generate explanations</p>
            </div>
            <div style="font-size:2rem; color:#667eea;">→</div>
            <div style="text-align:center; margin:1rem;">
                <div style="font-size:2rem;">5️⃣</div>
                <h4 style="color:#667eea;">Export</h4>
                <p style="color:#64748b; margin:0;">CSV output</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Scoring algorithm
    st.markdown("---")
    st.markdown("### ⚖️ Scoring Algorithm")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Multi-Signal Composite Score")
        st.write("**Formula:**")
        st.code("Score = (Weighted Sum) × Availability + Bonus", language="text")
        
        st.write("**Components:**")
        st.write("• **Semantic (35%):** Job description similarity")
        st.write("• **Skills (25%):** Technical skill match with proficiency")
        st.write("• **Experience (15%):** Years of experience fit")
        st.write("• **Behavioral (15%):** Response rates, engagement")
        st.write("• **Education (10%):** Institution tier quality")
        
        st.write("**Multipliers & Bonuses:**")
        st.write("• **Availability:** Notice period & open-to-work status")
        st.write("• **Bonuses:** GitHub activity, assessments, verifications")
    
    with col2:
        st.subheader("📈 Performance")
        st.metric("Processing Time", "10-30 seconds", "5K candidates")
        st.metric("Memory Usage", "2-4GB RAM")
        st.metric("First Load", "30-60 seconds", "model download")
        st.info("**Accuracy:** Semantic + Multi-signal")
    
    # Model details
    st.markdown("---")
    st.markdown("### 🧠 ML Model Details")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("Model")
        st.write("**all-MiniLM-L6-v2**")
        st.write("Size: ~80MB")
        st.write("Speed: 3000 sentences/sec")
        st.write("Dimensions: 384")
    
    with col2:
        st.subheader("FAISS Index")
        st.write("**IndexFlatIP**")
        st.write("Type: Exact search")
        st.write("Metric: Cosine similarity")
        st.write("Latency: <10ms")
    
    with col3:
        st.subheader("Dataset")
        st.write("**Candidates**")
        st.write("Sample: 50")
        st.write("Full: 100K")
        st.write("Format: JSON/JSONL")
    
    # Built for section
    st.markdown("---")
    st.success("🏆 **Built For: India Runs Data & AI Challenge**")
    st.info("Intelligent Candidate Ranking System")

# Footer
st.markdown("---")
st.markdown("### 🤖 RedRob AI Recruiter")
st.caption("⚡ Powered by Streamlit | 🏆 India Runs Challenge")
st.caption("Built with ❤️ using FAISS, Transformers, and Modern ML")
st.caption("© 2026 RedRob AI | Intelligent Candidate Discovery & Ranking System")
