# app.py
import os
import requests
from dotenv import load_dotenv
import streamlit as st
from datetime import datetime

# --------------------
# Environment & Page Config
# --------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
DEFAULT_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

st.set_page_config(
    page_title="IntelliAnalyst — AI Analytics Assistant",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="📊"
)

# --------------------
# Enhanced CSS with proper z-index management
# --------------------
CSS = """
<style>
/* Import modern font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* Global styles */
* {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Main container padding fix */
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
    max-width: 1400px;
}

/* Remove Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Header styles - fixed z-index */
.intellianalyst-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 1.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 2rem;
    box-shadow: 0 8px 32px rgba(102, 126, 234, 0.25);
    position: relative;
    z-index: 1;
}

.intellianalyst-header h1 {
    color: white;
    margin: 0;
    font-size: 1.8rem;
    font-weight: 700;
}

.intellianalyst-header p {
    color: rgba(255, 255, 255, 0.9);
    margin: 0.5rem 0 0 0;
    font-size: 1rem;
}

/* Sidebar styling */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f8f9fa 0%, #ffffff 100%);
    border-right: 1px solid #e9ecef;
}

section[data-testid="stSidebar"] > div {
    padding-top: 2rem;
}

/* Sidebar logo */
.sidebar-logo {
    text-align: center;
    padding: 1rem 0 1.5rem 0;
    margin-bottom: 1rem;
    border-bottom: 2px solid #e9ecef;
}

.sidebar-logo h2 {
    color: #667eea;
    font-size: 1.5rem;
    font-weight: 700;
    margin: 0.5rem 0 0 0;
}

.sidebar-logo p {
    color: #6c757d;
    font-size: 0.85rem;
    margin: 0.25rem 0 0 0;
}

/* Card styles */
.metric-card {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
    border: 1px solid #e9ecef;
    margin-bottom: 1.5rem;
    transition: transform 0.2s, box-shadow 0.2s;
}

.metric-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 20px rgba(102, 126, 234, 0.15);
}

.metric-label {
    font-size: 0.75rem;
    font-weight: 600;
    color: #6c757d;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 0.5rem;
}

.metric-value {
    font-size: 2rem;
    font-weight: 700;
    color: #667eea;
    line-height: 1;
}

/* Input area styling */
.stTextArea textarea {
    background-color: #f8f9fa !important;
    border: 2px solid #e9ecef !important;
    border-radius: 12px !important;
    padding: 1rem !important;
    font-size: 0.95rem !important;
    color: #212529 !important;
    transition: border-color 0.2s;
}

.stTextArea textarea:focus {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
}

/* Select box styling */
.stSelectbox > div > div {
    background-color: white;
    border: 2px solid #e9ecef;
    border-radius: 10px;
    padding: 0.5rem;
}

/* Button styling */
.stButton > button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.75rem 1.5rem;
    font-weight: 600;
    font-size: 0.95rem;
    transition: all 0.3s;
    box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

.stButton > button:active {
    transform: translateY(0);
}

/* Secondary buttons */
.stButton > button[kind="secondary"] {
    background: white;
    color: #667eea;
    border: 2px solid #667eea;
    box-shadow: none;
}

.stButton > button[kind="secondary"]:hover {
    background: #f8f9fa;
}

/* Result box */
.result-container {
    background: white;
    border-radius: 12px;
    padding: 2rem;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
    border: 1px solid #e9ecef;
    margin-top: 1.5rem;
}

.result-box {
    background: #f8f9fa;
    border-radius: 8px;
    padding: 1.5rem;
    border-left: 4px solid #667eea;
    white-space: pre-wrap;
    font-size: 0.95rem;
    line-height: 1.6;
    color: #212529;
}

/* Info/Success/Warning boxes */
.stAlert {
    border-radius: 10px;
    border: none;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

/* Mode selector card */
.mode-selector {
    background: white;
    border-radius: 12px;
    padding: 1.5rem;
    box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
    border: 1px solid #e9ecef;
    margin-bottom: 1.5rem;
}

/* Footer */
.app-footer {
    text-align: center;
    padding: 2rem 0 1rem 0;
    color: #6c757d;
    font-size: 0.875rem;
    border-top: 1px solid #e9ecef;
    margin-top: 3rem;
}

/* Download button */
.stDownloadButton > button {
    background: #28a745;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.75rem 1.5rem;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background: #218838;
    transform: translateY(-2px);
}

/* Metrics container */
.metrics-row {
    display: flex;
    gap: 1rem;
    margin-bottom: 2rem;
}

/* Radio buttons in sidebar */
.stRadio > div {
    background: white;
    border-radius: 10px;
    padding: 1rem;
    border: 1px solid #e9ecef;
}

.stRadio > div > label {
    font-weight: 600;
    color: #495057;
}

/* Expander styling */
.streamlit-expanderHeader {
    background: white;
    border-radius: 10px;
    border: 1px solid #e9ecef;
    font-weight: 600;
}

/* Code blocks */
pre {
    background: #282c34 !important;
    border-radius: 8px;
    padding: 1rem !important;
}

code {
    color: #61dafb !important;
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# --------------------
# Initialize Session State
# --------------------
if "user_input" not in st.session_state:
    st.session_state["user_input"] = ""
if "mode" not in st.session_state:
    st.session_state["mode"] = "KPI Generator"
if "result" not in st.session_state:
    st.session_state["result"] = ""
if "last_run" not in st.session_state:
    st.session_state["last_run"] = "—"

# --------------------
# App Constants
# --------------------
MODES = [
    "KPI Generator",
    "Dashboard Design Helper",
    "SQL Assistant",
    "DAX Helper",
    "Insight Generator",
]

examples = {
    "KPI Generator": "Business: Pizza delivery startup in Delhi. Provide 5 KPIs with: Name, Formula, Visualization Type, and Target (if applicable).",
    "Dashboard Design Helper": "Columns: date, region, product_category, orders, revenue, profit. Suggest a 3-card + 2-chart dashboard layout mapping columns to charts and short notes on interactivity.",
    "SQL Assistant": "This SQL has an issue: SELECT customer_id, SUM(amount) FROM orders WHERE order_date >= '2025-01-01'; Explain and correct it.",
    "DAX Helper": "Create a DAX measure for Year-over-Year revenue growth using a standard 'Calendar' table. Include explanation.",
    "Insight Generator": "Date, Orders, Revenue\n2025-01-01,100,5000\n2025-01-02,120,6400\n2025-01-03,90,4500\nProvide 5 concise insights (trend, anomaly, suggestion).",
}

# --------------------
# Sidebar
# --------------------
with st.sidebar:
    # Logo and branding
    st.markdown("""
        <div class='sidebar-logo'>
            <svg viewBox="0 0 80 80" width="80" height="80" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <linearGradient id="logoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                        <stop offset="0%" stop-color="#667eea"/>
                        <stop offset="100%" stop-color="#764ba2"/>
                    </linearGradient>
                </defs>
                <rect width="80" height="80" rx="16" fill="url(#logoGrad)"/>
                <text x="17" y="52" font-family="Inter, Arial" font-size="32" font-weight="700" fill="white">IA</text>
            </svg>
            <h2>IntelliAnalyst</h2>
            <p>AI Analytics Co-pilot</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Navigation
    nav = st.radio("📍 Navigate", ["🏠 Home", "🎮 Demo", "ℹ️ About"], label_visibility="visible")
    
    st.markdown("---")
    
    # Quick Actions
    st.markdown("### ⚡ Quick Actions")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("📊 KPI", use_container_width=True):
            st.session_state["user_input"] = examples["KPI Generator"]
            st.session_state["mode"] = "KPI Generator"
            st.rerun()
    with col2:
        if st.button("🧮 SQL", use_container_width=True):
            st.session_state["user_input"] = examples["SQL Assistant"]
            st.session_state["mode"] = "SQL Assistant"
            st.rerun()
    
    col3, col4 = st.columns(2)
    with col3:
        if st.button("📈 DAX", use_container_width=True):
            st.session_state["user_input"] = examples["DAX Helper"]
            st.session_state["mode"] = "DAX Helper"
            st.rerun()
    with col4:
        if st.button("💡 Insights", use_container_width=True):
            st.session_state["user_input"] = examples["Insight Generator"]
            st.session_state["mode"] = "Insight Generator"
            st.rerun()
    
    st.markdown("---")
    
    # API Status
    if GROQ_API_KEY:
        st.success("✅ API Connected")
    else:
        st.error("❌ API Key Missing")
    
    st.caption(f"Model: {DEFAULT_MODEL}")

# --------------------
# Main Header
# --------------------
st.markdown("""
    <div class='intellianalyst-header'>
        <h1>🤖 IntelliAnalyst</h1>
        <p>Your AI-powered analytics assistant for KPIs, SQL, DAX, dashboards, and insights</p>
    </div>
""", unsafe_allow_html=True)

# --------------------
# Metrics Row
# --------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
        <div class='metric-card'>
            <div class='metric-label'>Available Modes</div>
            <div class='metric-value'>5</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='metric-card'>
            <div class='metric-label'>Examples</div>
            <div class='metric-value'>5</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-label'>Last Run</div>
            <div class='metric-value' style='font-size:1.2rem'>{st.session_state['last_run']}</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
        <div class='metric-card'>
            <div class='metric-label'>Status</div>
            <div class='metric-value' style='font-size:1.2rem'>🟢 Ready</div>
        </div>
    """, unsafe_allow_html=True)

# --------------------
# Mode Selection
# --------------------
st.markdown("<div class='mode-selector'>", unsafe_allow_html=True)
st.markdown("### 🎯 Select Analysis Mode")

mode = st.selectbox(
    "Choose your task",
    MODES,
    index=MODES.index(st.session_state["mode"]),
    label_visibility="collapsed"
)
st.session_state["mode"] = mode

# Show mode description
mode_descriptions = {
    "KPI Generator": "📊 Generate key performance indicators with formulas and visualizations",
    "Dashboard Design Helper": "📈 Get dashboard layout suggestions and chart recommendations",
    "SQL Assistant": "🧮 Debug, explain, and optimize SQL queries",
    "DAX Helper": "📉 Create and explain Power BI DAX measures",
    "Insight Generator": "💡 Extract actionable insights from your data"
}

st.info(mode_descriptions.get(mode, "Select a mode to get started"))
st.markdown("</div>", unsafe_allow_html=True)

# --------------------
# Input Area
# --------------------
st.markdown("### 📝 Enter Your Query")

user_input = st.text_area(
    "Paste your code, data, or describe what you need",
    value=st.session_state["user_input"],
    height=200,
    placeholder="Type your query here or load an example...",
    label_visibility="collapsed"
)
st.session_state["user_input"] = user_input

# --------------------
# Action Buttons
# --------------------
col1, col2, col3, col4 = st.columns([2, 2, 2, 2])

def load_example():
    st.session_state["user_input"] = examples.get(st.session_state["mode"], "")
    st.rerun()

def clear_input():
    st.session_state["user_input"] = ""
    st.session_state["result"] = ""
    st.rerun()

def generate_now():
    text = st.session_state.get("user_input", "").strip()
    if not text:
        st.session_state["result"] = "⚠️ Please enter a query or load an example before generating."
        return
    
    with st.spinner("🔄 Analyzing your query..."):
        prompt = build_prompt(st.session_state["mode"], text)
        try:
            resp = call_groq_chat(prompt)
            st.session_state["result"] = resp
            st.session_state["last_run"] = datetime.now().strftime("%H:%M")
        except requests.exceptions.RequestException as e:
            st.session_state["result"] = f"❌ Network/API error: {e}"
        except Exception as e:
            st.session_state["result"] = f"❌ Unexpected error: {e}"
    st.rerun()

with col1:
    st.button("📥 Load Example", on_click=load_example, use_container_width=True)

with col2:
    st.button("🗑️ Clear", on_click=clear_input, use_container_width=True)

with col3:
    st.button("🚀 Generate", on_click=generate_now, use_container_width=True, type="primary")

with col4:
    if st.session_state.get("result"):
        st.download_button(
            "💾 Download",
            st.session_state["result"],
            file_name=f"intellianalyst_{st.session_state['mode'].lower().replace(' ', '_')}.md",
            use_container_width=True
        )

# --------------------
# Groq API Function
# --------------------
def call_groq_chat(prompt: str, model: str = DEFAULT_MODEL, timeout: int = 60) -> str:
    """Call Groq API with error handling"""
    if not GROQ_API_KEY:
        return "❌ GROQ_API_KEY not set. Please add it to your .env file."

    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 1500,
        "temperature": 0.7
    }
    
    resp = requests.post(url, headers=headers, json=payload, timeout=timeout)
    resp.raise_for_status()
    
    try:
        j = resp.json()
    except Exception:
        return "❌ Could not decode JSON response from API."

    # Parse response
    if isinstance(j, dict):
        if "choices" in j and isinstance(j["choices"], list) and j["choices"]:
            choice = j["choices"][0]
            if isinstance(choice, dict):
                if "message" in choice and "content" in choice["message"]:
                    return choice["message"]["content"]
                if "text" in choice:
                    return choice["text"]
        if "error" in j:
            return f"❌ API Error: {j['error'].get('message', 'Unknown error')}"
    
    return str(j)

# --------------------
# Prompt Builder
# --------------------
def build_prompt(mode: str, text: str) -> str:
    """Build optimized prompts for each mode"""
    prompts = {
        "KPI Generator": f"""You are an expert data analyst. Generate 5 structured KPIs for the following business context.

For EACH KPI provide:
1. **Name**: Clear, descriptive name
2. **Description**: What it measures (1 sentence)
3. **Formula**: How to calculate it
4. **Visualization**: Best chart type (line, bar, gauge, etc.)
5. **Target**: Suggested benchmark (if applicable)

Business Context:
{text}

Format your response with clear headers and bullet points.""",

        "Dashboard Design Helper": f"""You are a UX-savvy dashboard designer. Analyze the data columns provided and suggest an optimal dashboard layout.

Provide:
1. **Layout Structure**: Number of cards/sections and their arrangement
2. **Chart Recommendations**: Which columns to use for each chart
3. **Chart Types**: Specific visualization types (bar, line, pie, etc.)
4. **Interactivity**: Suggested filters, drill-downs, or interactions
5. **Color Scheme**: Brief color palette suggestion

Data Context:
{text}

Be specific about which columns map to which charts.""",

        "SQL Assistant": f"""You are an SQL expert. Analyze the provided SQL query and:

1. **Identify Issues**: List all problems (syntax, logic, performance)
2. **Explain Problems**: Why each issue matters
3. **Corrected Query**: Provide the fixed SQL in a code block
4. **Optimizations**: Suggest performance improvements
5. **Best Practices**: Any additional recommendations

SQL Query:
{text}

Format code blocks with ```sql""",

        "DAX Helper": f"""You are a Power BI DAX expert. Create a DAX measure based on the request.

Provide:
1. **DAX Measure**: Complete code in a code block
2. **Explanation**: How the measure works
3. **Tables/Columns Used**: What data is required
4. **Context**: When to use this measure
5. **Caveats**: Any limitations or considerations

Request:
{text}

Format DAX code with ```dax""",

        "Insight Generator": f"""You are a data analyst. Analyze the provided dataset and generate actionable insights.

Provide 5 insights covering:
1. **Trends**: What patterns emerge over time?
2. **Anomalies**: Any unusual data points?
3. **Top Contributors**: What drives the numbers?
4. **Correlations**: Relationships between variables?
5. **Recommendations**: Actionable next steps

Data:
{text}

Be specific and quantitative where possible."""
    }
    
    return prompts.get(mode, prompts["Insight Generator"])

# --------------------
# Results Area
# --------------------
st.markdown("---")
st.markdown("<div class='result-container'>", unsafe_allow_html=True)
st.markdown("### 📊 Results")

result = st.session_state.get("result", "")
if result:
    st.markdown(f"<div class='result-box'>{result}</div>", unsafe_allow_html=True)
else:
    st.info("👆 Enter your query above and click **Generate** to see results")

st.markdown("</div>", unsafe_allow_html=True)

# --------------------
# Footer
# --------------------
st.markdown("""
    <div class='app-footer'>
        <p>Built with using Streamlit & Groq LLM API & python</p>
        <p>IntelliAnalyst © 2025 | Created By Lakshay Gupta</p>
    </div>
""", unsafe_allow_html=True)