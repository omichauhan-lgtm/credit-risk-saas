import streamlit as st

def apply_styling():
    st.markdown("""
    <style>
    :root {
        --jpm-blue: #117DBA;
        --jpm-blue-dark: #0B548C;
        --jpm-blue-light: #E8F1F7;
        --white: #FFFFFF;
        --gray-50: #F9FAFB;
        --gray-100: #F3F4F6;
        --gray-200: #E5E7EB;
        --gray-300: #D1D5DB;
        --gray-600: #4B5563;
        --gray-900: #111827;
        --success: #10B981;
        --warning: #F59E0B;
        --danger: #EF4444;
        --neutral-text: #374151;
    }

    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }

    html, body, [data-testid="stAppViewContainer"], .stApp {
        background-color: var(--white);
        color: var(--gray-900);
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', sans-serif;
    }

    .main {
        background-color: var(--white);
    }

    [data-testid="stSidebar"] {
        background-color: var(--gray-50);
        border-right: 1px solid var(--gray-200);
    }

    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        color: var(--gray-900);
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        font-weight: 700;
        letter-spacing: -0.3px;
    }

    .stMarkdown h1 {
        font-size: 2.5em;
        margin-bottom: 12px;
        color: var(--jpm-blue);
    }

    .stMarkdown h2 {
        font-size: 1.75em;
        color: var(--gray-900);
        border: none;
        padding: 0;
        margin: 32px 0 20px 0;
        font-weight: 700;
    }

    .stMarkdown h3 {
        font-size: 1.2em;
        color: var(--jpm-blue);
        font-weight: 600;
        text-transform: none;
        letter-spacing: 0;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    .metric-card {
        background: linear-gradient(135deg, var(--white) 0%, var(--gray-50) 100%);
        border: 1px solid var(--gray-200);
        border-radius: 12px;
        padding: 24px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    }

    .metric-card:hover {
        border-color: var(--jpm-blue);
        box-shadow: 0 8px 16px rgba(17, 125, 186, 0.12);
        transform: translateY(-2px);
    }

    .metric-value {
        font-size: 2.2em;
        font-weight: 800;
        color: var(--jpm-blue);
        font-family: 'Courier New', monospace;
        letter-spacing: -0.5px;
        margin-bottom: 8px;
    }

    .metric-label {
        font-size: 0.9em;
        color: var(--gray-600);
        text-transform: uppercase;
        letter-spacing: 0.3px;
        font-weight: 600;
    }

    .card-section {
        background: var(--white);
        border: 1px solid var(--gray-200);
        border-radius: 12px;
        padding: 28px;
        margin: 20px 0;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    }

    .stButton > button {
        background: linear-gradient(135deg, var(--jpm-blue) 0%, var(--jpm-blue-dark) 100%);
        color: var(--white);
        border: none;
        font-weight: 700;
        letter-spacing: 0.3px;
        transition: all 0.3s ease;
        border-radius: 8px;
        text-transform: uppercase;
        font-size: 0.95em;
        padding: 12px 28px;
        box-shadow: 0 2px 8px rgba(17, 125, 186, 0.2);
    }

    .stButton > button:hover {
        background: linear-gradient(135deg, var(--jpm-blue-dark) 0%, #084A70 100%);
        box-shadow: 0 8px 20px rgba(17, 125, 186, 0.35);
        transform: translateY(-2px);
    }

    .stNumberInput > div > input,
    .stSlider > div > input,
    .stSelectbox > div > div,
    .stTextInput > div > input {
        background-color: var(--white);
        border: 1.5px solid var(--gray-300);
        color: var(--gray-900);
        border-radius: 8px;
        font-size: 0.95em;
    }

    .stNumberInput > div > input:focus,
    .stSlider > div > input:focus,
    .stSelectbox > div > div:focus,
    .stTextInput > div > input:focus {
        border: 2px solid var(--jpm-blue);
        box-shadow: 0 0 0 3px rgba(17, 125, 186, 0.1);
    }

    .stCheckbox > label {
        color: var(--gray-900);
        font-weight: 500;
    }

    .stTabs [data-baseweb="tab-list"] {
        border-bottom: 2px solid var(--gray-200);
        gap: 0;
    }

    .stTabs [data-baseweb="tab"] {
        color: var(--gray-600);
        border-bottom: 3px solid transparent;
        transition: all 0.3s ease;
        text-transform: uppercase;
        font-weight: 700;
        font-size: 0.85em;
        letter-spacing: 0.5px;
        padding: 16px 20px;
    }

    .stTabs [aria-selected="true"] {
        border-bottom: 3px solid var(--jpm-blue);
        color: var(--jpm-blue);
    }

    .divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--gray-300), transparent);
        margin: 32px 0;
    }

    .status-low { color: var(--success); font-weight: 700; }
    .status-medium { color: var(--warning); font-weight: 700; }
    .status-high { color: var(--danger); font-weight: 700; }

    .info-box {
        background: var(--jpm-blue-light);
        border-left: 4px solid var(--jpm-blue);
        padding: 16px 20px;
        border-radius: 8px;
        color: var(--gray-900);
        font-size: 0.95em;
        font-weight: 500;
    }

    .success-box {
        background: rgba(16, 185, 129, 0.08);
        border-left: 4px solid var(--success);
        padding: 16px 20px;
        border-radius: 8px;
        color: var(--gray-900);
        font-weight: 500;
    }

    .country-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
        gap: 16px;
        margin: 40px 0;
    }

    .landing-header {
        text-align: center;
        padding: 60px 40px;
        background: linear-gradient(135deg, var(--jpm-blue-light) 0%, var(--white) 100%);
        border-radius: 16px;
        margin-bottom: 40px;
    }

    .landing-header h1 {
        font-size: 3em;
        margin-bottom: 12px;
    }

    .landing-header p {
        font-size: 1.3em;
        color: var(--gray-600);
        font-weight: 500;
    }

    .feature-card {
        background: var(--white);
        border: 1px solid var(--gray-200);
        border-radius: 12px;
        padding: 28px;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    }

    .feature-card:hover {
        border-color: var(--jpm-blue);
        box-shadow: 0 8px 16px rgba(17, 125, 186, 0.12);
    }

    .feature-card h4 {
        color: var(--jpm-blue);
        font-weight: 700;
        margin-bottom: 12px;
        font-size: 1.1em;
    }
    </style>
    """, unsafe_allow_html=True)

def metric_card(label, value, suffix="", status=""):
    """Create metric card HTML"""
    status_class = f"status-{status.lower()}" if status else ""
    return f"""
    <div class="metric-card">
        <div class="metric-value {status_class}">{value}{suffix}</div>
        <div class="metric-label">{label}</div>
    </div>
    """
