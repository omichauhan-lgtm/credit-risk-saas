import streamlit as st

def apply_styling():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&display=swap');
        
        :root {
            --bg-dark: #0f172a;
            --card-bg: rgba(30, 41, 59, 0.7);
            --card-border: rgba(148, 163, 184, 0.1);
            --primary: #3b82f6;
            --primary-glow: rgba(59, 130, 246, 0.5);
            --success: #10b981;
            --warning: #f59e0b;
            --danger: #ef4444;
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            --gold: #d4af37;
        }

        .stApp {
            background-color: var(--bg-dark);
            background-image: 
                radial-gradient(at 0% 0%, rgba(59, 130, 246, 0.15) 0px, transparent 50%),
                radial-gradient(at 100% 0%, rgba(16, 185, 129, 0.1) 0px, transparent 50%);
            color: var(--text-primary);
            font-family: 'Inter', sans-serif;
        }
        
        /* Headers */
        h1, h2, h3 {
            font-family: 'Inter', sans-serif;
            font-weight: 600;
            letter-spacing: -0.02em;
            color: var(--text-primary);
        }
        
        h1 {
            background: linear-gradient(to right, #fff, #94a3b8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 2.5rem;
            padding-bottom: 1rem;
        }

        /* Animations */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes slideUp {
            from { transform: translateY(30px); opacity: 0; }
            to { transform: translateY(0); opacity: 1; }
        }
        
        .stApp {
            animation: fadeIn 0.6s cubic-bezier(0.22, 1, 0.36, 1);
        }
        
        /* Cards */
        .metric-card {
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 20px;
            backdrop-filter: blur(10px);
            transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1);
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
            animation: slideUp 0.5s cubic-bezier(0.22, 1, 0.36, 1) forwards;
        }
        
        .metric-card:hover {
            transform: translateY(-4px) scale(1.01);
            box-shadow: 0 20px 30px -10px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.1);
            border-color: var(--primary-glow);
            background: rgba(30, 41, 59, 0.9);
        }
        
        /* Feature Cards Animation Stagger */
        .feature-card {
            animation: slideUp 0.4s ease-out forwards;
        }
        
        /* Custom Sections */
        .card-section {
            background: var(--card-bg);
            border: 1px solid var(--card-border);
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 20px;
            animation: slideUp 0.5s ease-out forwards;
            transition: border-color 0.3s ease;
        }
        
        .card-section:hover {
            border-color: rgba(148, 163, 184, 0.3);
        }

        /* Loading Spinner */
        .stSpinner > div {
            border-top-color: var(--primary) !important;
        }
        
        /* Footer */
        .footer {
            text-align: center;
            padding: 40px 0;
            color: var(--text-secondary);
            font-size: 0.8rem;
            border-top: 1px solid var(--card-border);
            margin-top: 60px;
        }

        /* --- ROYAL INTRO ANIMATION --- */
        @keyframes royalFadeIn {
            0% { opacity: 0; transform: scale(0.95); }
            100% { opacity: 1; transform: scale(1); }
        }
        
        @keyframes goldShimmer {
            0% { background-position: -200% center; }
            100% { background-position: 200% center; }
        }

        .intro-container {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background-color: #050505; /* Deep Black */
            z-index: 9999;
            display: flex;
            justify-content: center;
            align-items: center;
            pointer-events: none;
        }

        .royal-intro-content {
            text-align: center;
            animation: royalFadeIn 2.0s ease-out forwards;
        }

        .royal-logo-container {
            margin-bottom: 2rem;
        }

        .royal-logo-anim {
            width: 150px;
            height: auto;
            filter: drop-shadow(0 0 20px rgba(212, 175, 55, 0.3));
        }

        .royal-text {
            font-family: 'Playfair Display', serif;
            font-size: 3.5rem;
            font-weight: 700;
            background: linear-gradient(to right, #bf953f, #fcf6ba, #b38728, #fbf5b7, #aa771c);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            animation: goldShimmer 3s linear infinite;
        }

        /* --- ROYAL LOGIN --- */
        .login-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw;
            height: 100vh;
            background: linear-gradient(rgba(15, 23, 42, 0.8), rgba(15, 23, 42, 0.9)), url('https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?q=80&w=2070&auto=format&fit=crop');
            background-size: cover;
            z-index: 0;
        }

        .login-container {
            position: relative;
            z-index: 1;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            height: 85vh;
        }

        .login-card {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid #d4af37; /* Gold Border */
            padding: 40px 40px 30px; /* Reduced padding */
            border-radius: 8px;
            width: 100%;
            max-width: 380px; /* Reduced width */
            min-height: auto; /* Remove fixed min-height */
            box-shadow: 0 0 30px rgba(212, 175, 55, 0.15); /* Subtle Gold Glow */
            backdrop-filter: blur(10px);
        }
        
        .login-header {
            color: #d4af37; /* Gold Text */
            font-family: 'Playfair Display', serif; /* Royal Serif Font */
            font-size: 36px;
            font-weight: 700;
            margin-bottom: 28px;
            text-align: center;
            letter-spacing: 0.05em;
        }
        
        .stTextInput input {
            background: rgba(255, 255, 255, 0.05) !important;
            border: 1px solid rgba(212, 175, 55, 0.3) !important;
            border-radius: 4px !important;
            color: #f8fafc !important;
            height: 50px;
            padding: 16px 20px !important;
            font-family: 'Inter', sans-serif;
        }
        
        .stTextInput input:focus {
            background: rgba(255, 255, 255, 0.1) !important;
            outline: none !important;
            border-color: #d4af37 !important;
            box-shadow: 0 0 0 1px #d4af37 !important;
        }
        
        .login-btn-container button {
            background: linear-gradient(135deg, #d4af37 0%, #b49321 100%) !important;
            color: #0f172a !important;
            font-weight: 700 !important;
            border-radius: 4px !important;
            height: 48px !important;
            width: 100% !important;
            margin-top: 24px !important;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            border: none !important;
        }
        
        .login-btn-container button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(212, 175, 55, 0.4);
        }
        </style>
    """, unsafe_allow_html=True)

def metric_card(label, value, suffix="", status=""):
    """Create a premium metric card"""
    status_class = f"status-{status.lower()}" if status else ""
    return f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value {status_class}">{value}{suffix}</div>
    </div>
    """
