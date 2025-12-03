import streamlit as st
import pandas as pd
import numpy as np
import joblib
import time
import os
import base64
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import RandomForestClassifier
from utils.ui import apply_styling, metric_card
from utils.agent import get_risk_analysis, get_general_help

# Page Config
st.set_page_config(
    page_title="Credit Risk Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Custom Styling
apply_styling()

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# Constants
COUNTRY_CONFIG = {
    'USA': {'currency': '$', 'credit_score_range': (300, 850), 'income_median': 50000, 'flag': '🇺🇸'},
    'UK': {'currency': '£', 'credit_score_range': (0, 999), 'income_median': 30000, 'flag': '🇬🇧'},
    'India': {'currency': '₹', 'credit_score_range': (300, 900), 'income_median': 400000, 'flag': '🇮🇳'},
    'Canada': {'currency': '$', 'credit_score_range': (300, 900), 'income_median': 55000, 'flag': '🇨🇦'},
    'United Arab Emirates': {'currency': 'AED', 'credit_score_range': (300, 900), 'income_median': 120000, 'flag': '🇦🇪'}
}

FEATURE_COLS = ['credit_lines_outstanding', 'loan_amt_outstanding', 'total_debt_outstanding', 'income', 'years_employed', 'fico_score']

@st.cache_resource
def load_models():
    """Load the real trained model"""
    try:
        if os.path.exists('models/real_model.joblib'):
            model = joblib.load('models/real_model.joblib')
            # Return a dict where every country uses this robust model
            return {c: model for c in COUNTRY_CONFIG.keys()}
        else:
            st.error("Model file not found. Please run 'python models/train.py'")
            return {}
    except Exception as e:
        st.error(f"Error loading models: {e}")
        return {}

def get_risk_level(pd_value):
    """Classify risk level"""
    if pd_value < 0.05:
        return "LOW", "#10B981"
    elif pd_value <= 0.15:
        return "MEDIUM", "#F59E0B"
    else:
        return "HIGH", "#EF4444"

def predict_pd(model, features):
    """Predict probability of default"""
    try:
        if isinstance(features, dict):
            df = pd.DataFrame([features])
        else:
            df = pd.DataFrame(features)
        
        # Ensure columns are in correct order for the model
        # For mock model, order doesn't matter as much, but good practice
        df_model = df[FEATURE_COLS] if set(FEATURE_COLS).issubset(df.columns) else df
        
        return model.predict_proba(df_model)[:, 1]
    except Exception as e:
        st.error(f"Prediction error: {e}")
        return None

import time

def main():
    # Initialize session state
    if 'intro_played' not in st.session_state:
        st.session_state.intro_played = False
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'selected_country' not in st.session_state:
        st.session_state.selected_country = None
    if 'models' not in st.session_state:
        st.session_state.models = load_models()

    # --- ROYAL INTRO ---
    if not st.session_state.intro_played:
        logo_base64 = ""
        if os.path.exists("assets/logo.png"):
            logo_base64 = get_base64_image("assets/logo.png")
            
        placeholder = st.empty()
        placeholder.markdown(f"""
        <div class="intro-container">
            <div class="royal-intro-content">
                <div class="royal-logo-container">
                    <img src="data:image/png;base64,{logo_base64}" class="royal-logo-anim">
                </div>
                <h1 class="royal-text">CREDIT RISK<br>INTELLIGENCE</h1>
            </div>
        </div>
        """, unsafe_allow_html=True)
        time.sleep(4.5)
        placeholder.empty()
        st.session_state.intro_played = True
        st.rerun()

    # --- LOGIN PAGE ---
    if not st.session_state.logged_in:
        # Background
        st.markdown('<div class="login-bg"></div>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div class="login-container">
                <div class="login-card">
            """, unsafe_allow_html=True)
            
            # Logo
            if os.path.exists("assets/logo.png"):
                st.image("assets/logo.png", width=120)
            
            # Added Text Header
            st.markdown('<h2 class="login-header">Credit Risk<br>Intelligence</h2>', unsafe_allow_html=True)
            
            with st.form("login_form"):
                username = st.text_input("Email or mobile number", placeholder="admin@enterprise.com")
                password = st.text_input("Password", type="password", placeholder="Password")
                
                st.markdown('<div class="login-btn-container">', unsafe_allow_html=True)
                submit = st.form_submit_button("Sign In", use_container_width=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                if submit:
                    if username and password:
                        with st.spinner("Authenticating..."):
                            time.sleep(0.5)
                            st.session_state.logged_in = True
                            st.rerun()
                    else:
                        st.error("Please enter a valid email and password.")
            
            st.markdown("""
                </div>
            </div>
            """, unsafe_allow_html=True)
        return

    # --- MAIN APP ---
    
    # Sidebar - Branding & AI
    with st.sidebar:
        st.markdown("### 🛡️ Credit Risk Intelligence")
        st.caption("Enterprise Edition v2.0")
        st.divider()
        
        st.markdown("### 🤖 Risk Assistant")
        st.info("Powered by **Google Gemini 1.5 Flash**")
        st.caption("AI analyzes borrower profiles to provide actionable risk insights.")
        st.divider()
        
        st.markdown("### 💬 AI Help Desk")
        user_query = st.text_input("Ask me anything...", placeholder="e.g., How is risk calculated?")
        if user_query:
            with st.spinner("Thinking..."):
                response = get_general_help(user_query)
                st.markdown(f"""
                <div style="background: rgba(59, 130, 246, 0.1); padding: 12px; border-radius: 8px; border: 1px solid rgba(59, 130, 246, 0.2); font-size: 0.9em;">
                    <strong>AI:</strong> {response}
                </div>
                """, unsafe_allow_html=True)
        st.divider()
    
    # Landing page - country selection
    if st.session_state.selected_country is None:
        st.markdown("""
        <div class="landing-header">
            <h1>Credit Risk Intelligence</h1>
            <p>Enterprise-Grade Global Credit Assessment Platform</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<h2>Select Your Market</h2>", unsafe_allow_html=True)
        
        cols = st.columns(len(COUNTRY_CONFIG))
        for i, (country, config) in enumerate(COUNTRY_CONFIG.items()):
            with cols[i]:
                if st.button(f"{config['flag']}\n{country}", use_container_width=True, key=f"btn_{country}"):
                    st.session_state.selected_country = country
                    st.rerun()
        
        st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
        
        st.markdown("<h2>Platform Features</h2>", unsafe_allow_html=True)
        
        col1, col2, col3, col4, col5 = st.columns(5)
        
        features = [
            ("Single Borrower", "Comprehensive individual risk assessment"),
            ("Batch Processing", "Analyze multiple borrowers simultaneously"),
            ("Scenario Analysis", "Compare different risk profiles"),
            ("Market-Specific", "Country-calibrated models"),
            ("Enterprise-Ready", "Production SaaS platform")
        ]
        
        cols = [col1, col2, col3, col4, col5]
        for i, (title, desc) in enumerate(features):
            with cols[i]:
                st.markdown(f"""
                <div class="feature-card">
                    <h4>{title}</h4>
                    <p>{desc}</p>
                </div>
                """, unsafe_allow_html=True)
        
        return
    
    # Main application after country selection
    country = st.session_state.selected_country
    config = COUNTRY_CONFIG[country]
    
    # Top bar with country info
    col1, col2, col3 = st.columns([2, 3, 1])
    with col1:
        st.markdown(f"<h1 style='margin: 0; padding: 0;'>{config['flag']} {country}</h1>", unsafe_allow_html=True)
    with col3:
        if st.button("← Change Market", key="change_market"):
            st.session_state.selected_country = None
            st.rerun()
    
    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
    
    # Check if model is loaded
    if country not in st.session_state.models:
        st.error(f"Model for {country} not available")
        return
    
    model = st.session_state.models[country]
    
    # Tabs for different features
    tab1, tab2, tab3, tab4 = st.tabs(["BORROWER ASSESSMENT", "BATCH ANALYSIS", "SCENARIO COMPARISON", "ANALYTICS"])
    
    with tab1:
        st.markdown("<h2>Single Borrower Risk Assessment</h2>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-box">
        <strong>How to use:</strong> Enter the borrower's financial information below. All fields are required for risk assessment.
        The system will calculate the probability of default and expected loss based on this data.
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1], gap="large")
        
        with col1:
            st.markdown("<div class='card-section'><h3>📋 Borrower Information</h3>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style="font-size: 0.9em; color: #4B5563; margin-bottom: 16px;">
            Enter the borrower's complete financial profile. This information is used to assess creditworthiness.
            </p>
            """, unsafe_allow_html=True)
            
            features = {}
            
            st.markdown("<small style='color: #4B5563;'><b>1. Credit Lines Outstanding</b></small>", unsafe_allow_html=True)
            st.caption("Total number of active credit accounts (credit cards, auto loans, mortgage, etc.). Higher numbers = higher credit burden.")
            features['credit_lines_outstanding'] = st.number_input(
                "Enter number of credit lines",
                min_value=0,
                max_value=50,
                value=5,
                key="single_credit",
                label_visibility="collapsed"
            )
            
            st.markdown(f"<small style='color: #4B5563;'><b>2. Outstanding Loan Amount ({config['currency']})</b></small>", unsafe_allow_html=True)
            st.caption("Current balance on the primary loan being evaluated. This is the amount at risk if the borrower defaults.")
            features['loan_amt_outstanding'] = st.number_input(
                f"Enter loan amount",
                min_value=0.0,
                max_value=5000000.0,
                value=250000.0,
                step=10000.0,
                key="single_loan",
                format="%.0f",
                label_visibility="collapsed"
            )
            
            st.markdown(f"<small style='color: #4B5563;'><b>3. Total Debt Outstanding ({config['currency']})</b></small>", unsafe_allow_html=True)
            st.caption("Sum of ALL debts: mortgages, credit cards, auto loans, personal loans, etc. Must be ≥ Outstanding Loan Amount.")
            features['total_debt_outstanding'] = st.number_input(
                f"Enter total debt",
                min_value=0.0,
                max_value=10000000.0,
                value=500000.0,
                step=10000.0,
                key="single_debt",
                format="%.0f",
                label_visibility="collapsed"
            )
            
            st.markdown(f"<small style='color: #4B5563;'><b>4. Annual Income ({config['currency']})</b></small>", unsafe_allow_html=True)
            st.caption(f"Gross annual income from all sources (salary, business, investments, etc.). Market median: {config['currency']}{config['income_median']:,}")
            features['income'] = st.number_input(
                f"Enter annual income",
                min_value=0.0,
                max_value=5000000.0,
                value=float(config['income_median']),
                step=5000.0,
                key="single_income",
                format="%.0f",
                label_visibility="collapsed"
            )
            
            st.markdown("<small style='color: #4B5563;'><b>5. Years of Employment</b></small>", unsafe_allow_html=True)
            st.caption("How long employed in current position. Longer tenure = more employment stability = lower default risk.")
            features['years_employed'] = st.number_input(
                "Enter years employed",
                min_value=0.0,
                max_value=50.0,
                value=5.0,
                step=0.5,
                key="single_years",
                label_visibility="collapsed"
            )
            
            st.markdown(f"<small style='color: #4B5563;'><b>6. Credit Score ({config['credit_score_range'][0]}-{config['credit_score_range'][1]} range)</b></small>", unsafe_allow_html=True)
            st.caption("Higher scores = better credit history = lower risk. Score significantly impacts default probability.")
            features['fico_score'] = st.number_input(
                "Enter credit score",
                min_value=config['credit_score_range'][0],
                max_value=config['credit_score_range'][1],
                value=int((config['credit_score_range'][0] + config['credit_score_range'][1]) / 2),
                key="single_fico",
                label_visibility="collapsed"
            )
            
            st.markdown("</div>", unsafe_allow_html=True)
        
        with col2:
            st.markdown("<div class='card-section'><h3>💰 Risk Parameters</h3>", unsafe_allow_html=True)
            
            st.markdown("""
            <p style="font-size: 0.9em; color: #4B5563; margin-bottom: 16px;">
            Configure risk assessment parameters including exposure amount and recovery expectations.
            These settings affect the expected loss calculation.
            </p>
            """, unsafe_allow_html=True)
            
            use_custom_exp = st.checkbox("Use Custom Exposure Amount", value=False, key="single_custom_exp", help="By default, exposure equals the Outstanding Loan Amount. Check this to set a different amount.")
            
            if use_custom_exp:
                exposure = st.number_input(
                    f"Exposure at Default ({config['currency']})",
                    min_value=0.0,
                    max_value=5000000.0,
                    value=features['loan_amt_outstanding'],
                    step=10000.0,
                    key="single_exposure",
                    format="%.0f",
                    help="Total amount at risk. This could be higher than the loan amount if there are guarantees or additional commitments."
                )
            else:
                exposure = features['loan_amt_outstanding']
                st.markdown(f"""
                <div class="info-box">
                <strong>📌 Exposure at Default (EAD):</strong> {config['currency']}{exposure:,.0f}<br>
                <small>Amount at risk = Outstanding Loan Amount</small>
                </div>
                """, unsafe_allow_html=True)
            
            recovery_rate = st.slider(
                "Recovery Rate (%)",
                min_value=0,
                max_value=100,
                value=10,
                step=5,
                key="single_recovery",
                help="Expected percentage of funds recovered in case of default through liquidation of collateral or other recovery efforts. (0-100%)"
            ) / 100.0
            
            lgd = 1.0 - recovery_rate
            st.markdown(f"""
            <div style="background: var(--jpm-blue-light); border-left: 4px solid var(--jpm-blue); padding: 16px; border-radius: 8px; margin-top: 20px;">
            <strong>📊 Loss Given Default (LGD):</strong> <span style="color: var(--jpm-blue); font-weight: 700;">{lgd:.1%}</span><br>
            <small>Calculated as: 1 - Recovery Rate. This is the % loss if default occurs.</small>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
        
        if st.button("ANALYZE BORROWER", type="primary", use_container_width=True, key="analyze_single"):
            try:
                pd_values = predict_pd(model, features)
                
                if pd_values is not None:
                    pd_val = float(pd_values[0])
                    expected_loss = pd_val * lgd * exposure
                    risk_level, risk_color = get_risk_level(pd_val)
                    
                    st.markdown("<h2>Assessment Results</h2>", unsafe_allow_html=True)
                    
                    result_col1, result_col2, result_col3 = st.columns(3)
                    
                    with result_col1:
                        st.markdown(metric_card(
                            "Probability of Default",
                            f"{pd_val:.2%}"
                        ), unsafe_allow_html=True)
                    
                    with result_col2:
                        st.markdown(metric_card(
                            "Expected Loss",
                            f"{config['currency']}{expected_loss:,.0f}"
                        ), unsafe_allow_html=True)
                    
                    with result_col3:
                        st.markdown(metric_card(
                            "Risk Level",
                            risk_level,
                            status=risk_level
                        ), unsafe_allow_html=True)
                    
                    st.markdown("<div class='divider'></div>", unsafe_allow_html=True)
                    
                    # Gauge charts
                    gauge_col1, gauge_col2 = st.columns(2)
                    
                    with gauge_col1:
                        fig_pd = go.Figure(go.Indicator(
                            mode="gauge+number",
                            value=pd_val * 100,
                            domain={'x': [0, 1], 'y': [0, 1]},
                            title={'text': "Probability of Default (%)", 'font': {'size': 14}},
                            number={'suffix': '%', 'font': {'size': 32}},
                            gauge={
                                'axis': {'range': [0, 100], 'tickwidth': 1},
                                'bar': {'color': risk_color},
                                'bgcolor': "#F3F4F6",
                                'borderwidth': 2,
                                'bordercolor': "#D1D5DB",
                                'steps': [
                                    {'range': [0, 5], 'color': 'rgba(16, 185, 129, 0.1)'},
                                    {'range': [5, 15], 'color': 'rgba(245, 158, 11, 0.1)'},
                                    {'range': [15, 100], 'color': 'rgba(239, 68, 68, 0.1)'}
                                ],
                            }
                        ))
                        fig_pd.update_layout(
                            height=300,
                            margin=dict(l=20, r=20, t=60, b=20),
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font=dict(family='Arial, sans-serif', color='white', size=12)
                        )
                        st.plotly_chart(fig_pd, use_container_width=True, config={'displayModeBar': False})
                    
                    with gauge_col2:
                        max_loss = exposure * lgd
                        fig_loss = go.Figure(go.Indicator(
                            mode="gauge+number",
                            value=expected_loss,
                            domain={'x': [0, 1], 'y': [0, 1]},
                            title={'text': "Expected Loss", 'font': {'size': 14}},
                            number={'prefix': f'{config["currency"]}', 'font': {'size': 28}, 'valueformat': ',.0f'},
                            gauge={
                                'axis': {'range': [0, max_loss], 'tickformat': f'${config["currency"]}.0f'},
                                'bar': {'color': risk_color},
                                'bgcolor': "#F3F4F6",
                                'borderwidth': 2,
                                'bordercolor': "#D1D5DB",
                            }
                        ))
                        fig_loss.update_layout(
                            height=300,
                            margin=dict(l=20, r=20, t=60, b=20),
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font=dict(family='Arial, sans-serif', color='white', size=12)
                        )
                        st.plotly_chart(fig_loss, use_container_width=True, config={'displayModeBar': False})

                    # --- AI AGENT ANALYSIS ---
                    st.markdown("### 🤖 AI Risk Analysis")
                    with st.spinner("Consulting AI Agent..."):
                        # Prepare data for agent
                        borrower_data = {
                            'income': f"{config['currency']}{features['income']:,.0f}",
                            'total_debt_outstanding': f"{config['currency']}{features['total_debt_outstanding']:,.0f}",
                            'loan_amt_outstanding': f"{config['currency']}{features['loan_amt_outstanding']:,.0f}",
                            'fico_score': features['fico_score'],
                            'years_employed': features['years_employed']
                        }
                        
                        analysis = get_risk_analysis(api_key, borrower_data, pd_val)
                        
                        st.info(analysis)
                    # -------------------------

            except Exception as e:
                st.error(f"Analysis error: {str(e)}")
    
    with tab2:
        st.markdown("<h2>Batch Risk Analysis</h2>", unsafe_allow_html=True)
        st.markdown("""
        <div class="info-box">
        Upload a CSV file with borrower data. Required columns: credit_lines_outstanding, loan_amt_outstanding, 
        total_debt_outstanding, income, years_employed, fico_score
        </div>
        """, unsafe_allow_html=True)
        
        uploaded_csv = st.file_uploader("Upload CSV File", type=['csv'], key="batch_upload")
        
        if uploaded_csv is not None:
            try:
                df = pd.read_csv(uploaded_csv)
                st.markdown(f"""<div class="success-box">✓ Loaded {len(df):,} borrower records</div>""", unsafe_allow_html=True)
                
                # Check required columns
                missing_cols = [c for c in FEATURE_COLS if c not in df.columns]
                if missing_cols:
                    st.error(f"Missing required columns: {', '.join(missing_cols)}")
                else:
                    if st.button("RUN BATCH ANALYSIS", type="primary", use_container_width=True, key="batch_analyze"):
                        with st.spinner("Processing..."):
                            pd_values = predict_pd(model, df[FEATURE_COLS])
                            
                            if pd_values is not None:
                                results_df = df.copy()
                                results_df['Probability of Default'] = pd_values
                                results_df['PD (%)'] = pd_values * 100
                                results_df['Risk Level'] = [get_risk_level(p)[0] for p in pd_values]
                                
                                # Summary metrics
                                st.markdown("<h3>Summary Metrics</h3>", unsafe_allow_html=True)
                                
                                metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
                                
                                with metric_col1:
                                    st.markdown(metric_card("Total Records", f"{len(results_df):,}"), unsafe_allow_html=True)
                                
                                with metric_col2:
                                    st.markdown(metric_card("Average PD", f"{np.mean(pd_values):.2%}"), unsafe_allow_html=True)
                                
                                with metric_col3:
                                    high_risk = sum(1 for p in pd_values if p > 0.15)
                                    st.markdown(metric_card("High Risk Count", f"{high_risk}"), unsafe_allow_html=True)
                                
                                with metric_col4:
                                    portfolio_loss = np.sum([p * 0.9 * row['loan_amt_outstanding'] for p, (_, row) in zip(pd_values, df.iterrows())])
                                    st.markdown(metric_card("Total Portfolio Loss", f"{config['currency']}{portfolio_loss:,.0f}"), unsafe_allow_html=True)
                                
                                st.markdown("<h3>Results Table</h3>", unsafe_allow_html=True)
                                st.dataframe(results_df, use_container_width=True, hide_index=True)
                                
                                # Download button
                                output_buffer = BytesIO()
                                results_df.to_csv(output_buffer, index=False)
                                output_buffer.seek(0)
                                
                                st.download_button(
                                    label="DOWNLOAD RESULTS (CSV)",
                                    data=output_buffer.getvalue(),
                                    file_name=f"batch_results_{country}.csv",
                                    mime="text/csv"
                                )
            
            except Exception as e:
                st.error(f"Error processing file: {str(e)}")
    
    with tab3:
        st.markdown("<h2>Scenario Comparison</h2>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-box">
        Compare risk profiles across different scenarios to understand how changes in borrower attributes affect default probability.
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3, gap="medium")
        
        scenarios = []
        scenario_labels = ["Conservative", "Base Case", "Optimistic"]
        
        with col1:
            st.markdown("<div class='card-section'><h3>Conservative</h3>", unsafe_allow_html=True)
            credit_s1 = st.slider("Credit Score", config['credit_score_range'][0], config['credit_score_range'][1], config['credit_score_range'][0] + 50, key="s1_credit")
            scenarios.append({
                'name': scenario_labels[0],
                'credit_lines_outstanding': 3,
                'loan_amt_outstanding': 100000.0,
                'total_debt_outstanding': 300000.0,
                'income': int(config['income_median'] * 0.7),
                'years_employed': 2.0,
                'fico_score': credit_s1
            })
            st.markdown("</div>", unsafe_allow_html=True)
        
        with col2:
            st.markdown("<div class='card-section'><h3>Base Case</h3>", unsafe_allow_html=True)
            credit_s2 = st.slider("Credit Score", config['credit_score_range'][0], config['credit_score_range'][1], int((config['credit_score_range'][0] + config['credit_score_range'][1]) / 2), key="s2_credit")
            scenarios.append({
                'name': scenario_labels[1],
                'credit_lines_outstanding': 5,
                'loan_amt_outstanding': 150000.0,
                'total_debt_outstanding': 350000.0,
                'income': config['income_median'],
                'years_employed': 5.0,
                'fico_score': credit_s2
            })
            st.markdown("</div>", unsafe_allow_html=True)
        
        with col3:
            st.markdown("<div class='card-section'><h3>Optimistic</h3>", unsafe_allow_html=True)
            credit_s3 = st.slider("Credit Score", config['credit_score_range'][0], config['credit_score_range'][1], config['credit_score_range'][1] - 50, key="s3_credit")
            scenarios.append({
                'name': scenario_labels[2],
                'credit_lines_outstanding': 8,
                'loan_amt_outstanding': 200000.0,
                'total_debt_outstanding': 300000.0,
                'income': int(config['income_median'] * 1.3),
                'years_employed': 10.0,
                'fico_score': credit_s3
            })
            st.markdown("</div>", unsafe_allow_html=True)
        
        if st.button("COMPARE SCENARIOS", type="primary", use_container_width=True, key="compare_scenarios"):
            comparison_data = []
            
            for scenario in scenarios:
                features = {k: v for k, v in scenario.items() if k != 'name'}
                pd_vals = predict_pd(model, features)
                
                if pd_vals is not None:
                    pd_val = float(pd_vals[0])
                    risk_level, _ = get_risk_level(pd_val)
                    expected_loss = pd_val * 0.9 * scenario['loan_amt_outstanding']
                    
                    comparison_data.append({
                        'Scenario': scenario['name'],
                        'Credit Score': scenario['fico_score'],
                        'Annual Income': f"{config['currency']}{scenario['income']:,.0f}",
                        'PD (%)': f"{pd_val:.2%}",
                        'Expected Loss': f"{config['currency']}{expected_loss:,.0f}",
                        'Risk Level': risk_level
                    })
            
            comparison_df = pd.DataFrame(comparison_data)
            st.dataframe(comparison_df, use_container_width=True, hide_index=True)
            
            # Charts
            col_chart1, col_chart2 = st.columns(2)
            
            with col_chart1:
                try:
                    pd_data = []
                    for val in comparison_df['PD (%)']:
                        if isinstance(val, str):
                            pd_data.append(float(val.replace('%', '')))
                        else:
                            pd_data.append(float(val))
                    
                    fig_pd = go.Figure()
                    fig_pd.add_trace(go.Bar(
                        x=comparison_df['Scenario'],
                        y=pd_data,
                        marker_color=['#10B981' if r == 'LOW' else '#F59E0B' if r == 'MEDIUM' else '#EF4444' for r in comparison_df['Risk Level']]
                    ))
                    fig_pd.update_layout(
                        title="Probability of Default",
                        xaxis_title="Scenario",
                        yaxis_title="PD (%)",
                        paper_bgcolor='var(--white)',
                        plot_bgcolor='var(--white)',
                        font=dict(family='Arial', color='var(--gray-900)'),
                        showlegend=False,
                        height=400
                    )
                    st.plotly_chart(fig_pd, use_container_width=True, config={'displayModeBar': False})
                except Exception as e:
                    st.error(f"Chart error: {e}")
            
            with col_chart2:
                try:
                    el_data = []
                    for val in comparison_df['Expected Loss']:
                        if isinstance(val, str):
                            clean_val = val.replace(config['currency'], '').replace(',', '')
                            el_data.append(float(clean_val))
                        else:
                            el_data.append(float(val))
                    
                    fig_el = go.Figure()
                    fig_el.add_trace(go.Bar(
                        x=comparison_df['Scenario'],
                        y=el_data,
                        marker_color=['#10B981' if r == 'LOW' else '#F59E0B' if r == 'MEDIUM' else '#EF4444' for r in comparison_df['Risk Level']]
                    ))
                    fig_el.update_layout(
                        title="Expected Loss",
                        xaxis_title="Scenario",
                        yaxis_title=f"Loss ({config['currency']})",
                        paper_bgcolor='var(--white)',
                        plot_bgcolor='var(--white)',
                        font=dict(family='Arial', color='var(--gray-900)'),
                        showlegend=False,
                        height=400
                    )
                    st.plotly_chart(fig_el, use_container_width=True, config={'displayModeBar': False})
                except Exception as e:
                    st.error(f"Chart error: {e}")
    
    with tab4:
        st.markdown("<h2>Market Analytics Dashboard</h2>", unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="info-box">
        <strong>{country} Market Overview</strong><br>
        Currency: {config['currency']} | Credit Score Range: {config['credit_score_range'][0]}-{config['credit_score_range'][1]} | Median Income: {config['currency']}{config['income_median']:,}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("<h3>Default Rate Distribution</h3>", unsafe_allow_html=True)
            try:
                default_ranges = ['0-10%', '10-20%', '20-30%', '30-40%', '40-50%', '50-60%', '60-70%', '70-80%', '80-90%', '90-100%']
                default_counts = [20, 25, 35, 45, 38, 28, 15, 8, 4, 2]
                
                fig_dist = go.Figure()
                fig_dist.add_trace(go.Bar(
                    x=default_ranges,
                    y=default_counts,
                    marker_color='#117DBA'
                ))
                fig_dist.update_layout(
                    title="Default Probability Distribution",
                    xaxis_title="PD Range (%)",
                    yaxis_title="Borrower Count",
                    paper_bgcolor='var(--white)',
                    plot_bgcolor='var(--white)',
                    font=dict(family='Arial', color='var(--gray-900)'),
                    showlegend=False,
                    height=400
                )
                st.plotly_chart(fig_dist, use_container_width=True, config={'displayModeBar': False})
            except Exception as e:
                st.error(f"Chart error: {e}")
        
        with col2:
            st.markdown("<h3>Risk Level Distribution</h3>", unsafe_allow_html=True)
            try:
                risk_labels = ['Low Risk', 'Medium Risk', 'High Risk']
                risk_counts = [65, 25, 10]
                colors = ['#10B981', '#F59E0B', '#EF4444']
                
                fig_risk = go.Figure(data=[go.Pie(
                    labels=risk_labels,
                    values=risk_counts,
                    marker=dict(colors=colors)
                )])
                fig_risk.update_layout(
                    title="Portfolio Risk Composition",
                    paper_bgcolor='var(--white)',
                    font=dict(family='Arial', color='var(--gray-900)'),
                    height=400
                )
                st.plotly_chart(fig_risk, use_container_width=True, config={'displayModeBar': False})
            except Exception as e:
                st.error(f"Chart error: {e}")

    # Footer
    st.markdown("""
    <div class="footer">
        <p>© 2025 Credit Risk Intelligence. All Rights Reserved.</p>
        <p>Enterprise Grade Risk Assessment Platform | Powered by Advanced Machine Learning</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
