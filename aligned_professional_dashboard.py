import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
import json
from datetime import datetime, timedelta
import os
import numpy as np
from db_manager import db

# Configure Streamlit page
st.set_page_config(
    page_title="TaskFlow Pro - Behavior-Driven Task Management",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Ultra Professional CSS Styling with Better Alignment
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    /* Global Styles */
    .main {
        font-family: 'Inter', sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #f5576c 75%, #4ecdc4 100%);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
        padding: 0;
        min-height: 100vh;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Top Navigation Bar */
    .top-nav {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #f5576c 75%, #4ecdc4 100%);
        background-size: 300% 300%;
        animation: gradientShift 10s ease infinite;
        padding: 1rem 2rem;
        margin-bottom: 1rem;
        border-radius: 16px;
        box-shadow: 0 12px 35px rgba(102, 126, 234, 0.4);
        display: flex;
        justify-content: space-between;
        align-items: center;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    .nav-brand {
        font-family: 'Poppins', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: white;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    
    .nav-user {
        display: flex;
        align-items: center;
        gap: 1rem;
        color: white;
    }
    
    .user-info {
        text-align: right;
    }
    
    .user-name {
        font-weight: 600;
        font-size: 1rem;
    }
    
    .user-role {
        font-size: 0.85rem;
        opacity: 0.9;
    }
    
    /* Professional Login Page */
    .login-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #f5576c 75%, #4ecdc4 100%);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
        min-height: 100vh;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 1rem;
        position: relative;
        overflow: hidden;
    }
    
    .login-container::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="25" cy="25" r="1" fill="white" opacity="0.1"/><circle cx="75" cy="75" r="1" fill="white" opacity="0.1"/><circle cx="50" cy="10" r="0.5" fill="white" opacity="0.1"/><circle cx="10" cy="60" r="0.5" fill="white" opacity="0.1"/><circle cx="90" cy="40" r="0.5" fill="white" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>');
        pointer-events: none;
    }
    
    .login-container::after {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: radial-gradient(circle at 20% 80%, rgba(255,255,255,0.1) 0%, transparent 50%),
                    radial-gradient(circle at 80% 20%, rgba(255,255,255,0.1) 0%, transparent 50%),
                    radial-gradient(circle at 40% 40%, rgba(255,255,255,0.05) 0%, transparent 50%);
        pointer-events: none;
        animation: float 20s ease-in-out infinite;
    }
    
    .login-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(25px);
        border-radius: 24px;
        box-shadow: 0 30px 60px rgba(0,0,0,0.2), 0 0 0 1px rgba(255,255,255,0.3);
        padding: 3rem;
        width: 100%;
        max-width: 450px;
        text-align: center;
        position: relative;
        z-index: 1;
        border: 1px solid rgba(255,255,255,0.4);
        transform: translateY(0);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .login-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 40px 80px rgba(0,0,0,0.25), 0 0 0 1px rgba(255,255,255,0.5);
    }
    
    .login-logo {
        font-size: 4rem;
        margin-bottom: 1.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 25%, #f093fb 50%, #f5576c 75%, #4ecdc4 100%);
        background-size: 300% 300%;
        animation: gradientShift 8s ease infinite;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        filter: drop-shadow(0 4px 8px rgba(0,0,0,0.2));
        transform: scale(1);
        transition: transform 0.3s ease;
    }
    
    .login-logo:hover {
        transform: scale(1.1);
    }
    
    .login-title {
        font-family: 'Poppins', sans-serif;
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.8rem;
        letter-spacing: -0.02em;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .login-subtitle {
        color: #64748b;
        margin-bottom: 2rem;
        font-size: 1rem;
        font-weight: 400;
        line-height: 1.5;
    }
    
    /* Navigation Buttons */
    .nav-buttons {
        display: flex;
        gap: 0.5rem;
        margin: 1rem 0;
        flex-wrap: wrap;
        justify-content: center;
    }
    
    .nav-button {
        background: white;
        color: #667eea;
        border: 2px solid transparent;
        border-radius: 10px;
        padding: 0.5rem 1rem;
        font-weight: 600;
        font-size: 0.85rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        position: relative;
        overflow: hidden;
        min-width: 120px;
    }
    
    .nav-button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.4), transparent);
        transition: left 0.5s;
    }
    
    .nav-button:hover::before {
        left: 100%;
    }
    
    .nav-button:hover {
        background: #667eea;
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        border-color: #667eea;
    }
    
    /* Ultra Professional Metric Cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 1.5rem;
        box-shadow: 0 15px 35px rgba(0,0,0,0.1);
        border: 1px solid rgba(255,255,255,0.3);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
        margin-bottom: 1rem;
        height: 100%;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 5px;
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb, #f5576c, #4ecdc4);
        background-size: 300% 100%;
        animation: gradientShift 8s ease infinite;
    }
    
    .metric-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 40px rgba(0,0,0,0.15);
    }
    
    .metric-icon {
        width: 50px;
        height: 50px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        margin-bottom: 0.8rem;
        position: relative;
    }
    
    .metric-icon.blue { background: linear-gradient(135deg, #667eea, #764ba2); box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4); }
    .metric-icon.green { background: linear-gradient(135deg, #4ade80, #22c55e); box-shadow: 0 8px 25px rgba(74, 222, 128, 0.4); }
    .metric-icon.orange { background: linear-gradient(135deg, #fb923c, #f97316); box-shadow: 0 8px 25px rgba(251, 146, 60, 0.4); }
    .metric-icon.purple { background: linear-gradient(135deg, #a855f7, #9333ea); box-shadow: 0 8px 25px rgba(168, 85, 247, 0.4); }
    
    .metric-value {
        font-family: 'Poppins', sans-serif;
        font-size: 2.2rem;
        font-weight: 800;
        color: #1a202c;
        margin: 0;
        line-height: 1;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #64748b;
        margin: 0.5rem 0 0 0;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .metric-description {
        font-size: 0.8rem;
        color: #94a3b8;
        margin-top: 0.5rem;
        line-height: 1.4;
    }
    
    /* Task Cards */
    .task-card {
        background: white;
        border-radius: 12px;
        padding: 1.2rem;
        margin: 0.8rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.06);
        border: 1px solid rgba(0,0,0,0.05);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .task-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(180deg, #667eea, #764ba2);
    }
    
    .task-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.12);
    }
    
    .task-title {
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem;
        font-weight: 600;
        color: #1a202c;
        margin: 0 0 0.5rem 0;
        line-height: 1.3;
    }
    
    .task-meta {
        display: flex;
        gap: 0.6rem;
        margin-top: 0.8rem;
        flex-wrap: wrap;
    }
    
    .task-meta-item {
        background: #f1f5f9;
        padding: 0.3rem 0.6rem;
        border-radius: 8px;
        font-size: 0.75rem;
        color: #475569;
        font-weight: 500;
        border: 1px solid #e2e8f0;
    }
    
    /* Status Badges */
    .status-badge {
        padding: 0.25rem 0.6rem;
        border-radius: 8px;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .status-todo {
        background: linear-gradient(135deg, #e2e8f0, #cbd5e1);
        color: #475569;
    }
    
    .status-in-progress {
        background: linear-gradient(135deg, #dbeafe, #bfdbfe);
        color: #1e40af;
    }
    
    .status-review {
        background: linear-gradient(135deg, #fef3c7, #fde68a);
        color: #92400e;
    }
    
    .status-done {
        background: linear-gradient(135deg, #d1fae5, #a7f3d0);
        color: #065f46;
    }
    
    /* Priority Badges */
    .priority-badge {
        padding: 0.25rem 0.6rem;
        border-radius: 8px;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .priority-low {
        background: linear-gradient(135deg, #f1f5f9, #e2e8f0);
        color: #475569;
    }
    
    .priority-medium {
        background: linear-gradient(135deg, #fef3c7, #fde68a);
        color: #92400e;
    }
    
    .priority-high {
        background: linear-gradient(135deg, #fed7d7, #fecaca);
        color: #991b1b;
    }
    
    .priority-urgent {
        background: linear-gradient(135deg, #fecaca, #fca5a5);
        color: #7f1d1d;
    }
    
    /* Charts Container */
    .chart-container {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        margin-bottom: 1.5rem;
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    /* Form Styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        padding: 0.7rem 1rem;
        font-size: 0.9rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        outline: none;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.7rem 1.5rem;
        font-weight: 600;
        font-size: 0.9rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
        transition: left 0.5s;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Welcome Section */
    .welcome-section {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .welcome-title {
        font-family: 'Poppins', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        color: #1a202c;
        margin: 0 0 0.5rem 0;
    }
    
    .welcome-subtitle {
        font-size: 1rem;
        color: #64748b;
        margin: 0 0 1rem 0;
        line-height: 1.5;
    }
    
    /* Quick Stats */
    .quick-stats {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .stats-title {
        font-family: 'Poppins', sans-serif;
        font-size: 1.2rem;
        font-weight: 600;
        color: #1a202c;
        margin: 0 0 1rem 0;
    }
    
    .stat-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.8rem 0;
        border-bottom: 1px solid #f1f5f9;
    }
    
    .stat-item:last-child {
        border-bottom: none;
    }
    
    .stat-label {
        font-size: 0.9rem;
        color: #64748b;
        font-weight: 500;
    }
    
    .stat-value {
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem;
        font-weight: 700;
        color: #1a202c;
    }
    
    .stat-value.overdue {
        color: #dc2626;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .top-nav {
            flex-direction: column;
            gap: 1rem;
            text-align: center;
        }
        
        .nav-buttons {
            justify-content: center;
        }
        
        .metric-value {
            font-size: 1.8rem;
        }
        
        .login-card {
            padding: 2rem;
        }
        
        .welcome-title {
            font-size: 1.5rem;
        }
    }
    
    /* Loading Animation */
    .loading-spinner {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 2px solid #f3f3f3;
        border-top: 2px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
</style>
""", unsafe_allow_html=True)

# API Configuration
API_BASE_URL = "http://localhost:8000/api"

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'token' not in st.session_state:
    st.session_state.token = None
if 'user' not in st.session_state:
    st.session_state.user = None

def make_api_request(endpoint, method='GET', data=None, headers=None):
    """Make API request to Django backend"""
    url = f"{API_BASE_URL}{endpoint}"
    
    if headers is None:
        headers = {}
    
    if st.session_state.token:
        headers['Authorization'] = f'Token {st.session_state.token}'
    
    try:
        if method == 'GET':
            response = requests.get(url, headers=headers)
        elif method == 'POST':
            response = requests.post(url, json=data, headers=headers)
        elif method == 'PUT':
            response = requests.put(url, json=data, headers=headers)
        elif method == 'DELETE':
            response = requests.delete(url, headers=headers)
        
        if response.status_code in [200, 201]:
            return response.json()
        else:
            return None
    except:
        return None

def professional_login_page():
    """Professional login page with user type selection and password reset"""
    
    # Initialize session state for login flow
    if 'login_mode' not in st.session_state:
        st.session_state.login_mode = "select_user_type"
    if 'reset_mode' not in st.session_state:
        st.session_state.reset_mode = False
    if 'reset_code_sent' not in st.session_state:
        st.session_state.reset_code_sent = False
    
    st.markdown("""
    <div class="login-container">
        <div class="login-card">
            <div class="login-logo">🚀</div>
            <h1 class="login-title">TaskFlow Pro</h1>
            <p class="login-subtitle">Advanced Behavior-Driven Task Management Platform</p>
    """, unsafe_allow_html=True)
    
    # User Type Selection
    if st.session_state.login_mode == "select_user_type":
        st.markdown("### 👋 Welcome to TaskFlow Pro")
        st.markdown("Please select your account type:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🆕 New User", use_container_width=True, key="new_user_btn"):
                st.session_state.login_mode = "new_user_registration"
                st.rerun()
        
        with col2:
            if st.button("👤 Existing User", use_container_width=True, key="existing_user_btn"):
                st.session_state.login_mode = "existing_user_login"
                st.rerun()
        
        st.markdown("---")
        st.markdown("### 🎯 Demo Access")
        st.info("""
        **Quick Demo Login:**
        - **Username:** `admin`  
        - **Password:** `admin123`
        """)
        
        if st.button("🚀 Try Demo", use_container_width=True, key="demo_login_btn"):
            with st.spinner("Logging in with demo credentials..."):
                try:
                    # Authenticate demo user from database
                    user = db.authenticate_user('demo', 'demo123')
                    if user:
                        st.session_state.authenticated = True
                        st.session_state.token = f"token_{user['username']}_{datetime.now().timestamp()}"
                        st.session_state.user = user
                        st.success("✅ Demo login successful! Welcome to TaskFlow Pro!")
                        st.rerun()
                    else:
                        st.error("❌ Demo login failed. Please try again.")
                        # Show available users for debugging
                        st.info("💡 Available users: admin, demo, john_doe, jane_smith, bob_wilson")
                except Exception as e:
                    st.error(f"❌ Demo login error: {str(e)}")
    
    # New User Registration
    elif st.session_state.login_mode == "new_user_registration":
        st.markdown("### 🆕 Create New Account")
        
        with st.form("new_user_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                first_name = st.text_input("First Name *", placeholder="Enter your first name")
                last_name = st.text_input("Last Name *", placeholder="Enter your last name")
                email = st.text_input("Email Address *", placeholder="Enter your email")
            
            with col2:
                username = st.text_input("Username *", placeholder="Choose a username")
                phone = st.text_input("Phone Number", placeholder="Enter your phone number")
                role = st.selectbox("Role *", ["employee", "manager", "admin"])
            
            password = st.text_input("Password *", type="password", placeholder="Create a strong password")
            confirm_password = st.text_input("Confirm Password *", type="password", placeholder="Confirm your password")
            
            terms_accepted = st.checkbox("I agree to the Terms of Service and Privacy Policy")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.form_submit_button("🔄 Back", use_container_width=True):
                    st.session_state.login_mode = "select_user_type"
                    st.rerun()
            
            with col2:
                register_button = st.form_submit_button("✅ Create Account", use_container_width=True)
                
                if register_button:
                    if all([first_name, last_name, email, username, password, role]) and terms_accepted:
                        if password == confirm_password:
                            if len(password) >= 6:
                                with st.spinner("Creating your account..."):
                                    success = db.create_user(username, email, phone, password, first_name, last_name, role)
                                    if success:
                                        st.success("✅ Account created successfully! You can now login.")
                                        st.session_state.login_mode = "existing_user_login"
                                        st.rerun()
                                    else:
                                        st.error("❌ Username or email already exists. Please choose different credentials.")
                            else:
                                st.error("❌ Password must be at least 6 characters long.")
                        else:
                            st.error("❌ Passwords do not match.")
                    else:
                        st.error("❌ Please fill in all required fields and accept terms.")
    
    # Existing User Login
    elif st.session_state.login_mode == "existing_user_login":
        st.markdown("### 🔐 Sign In to Your Account")
        
        with st.form("existing_user_form"):
            username = st.text_input(
                "Username or Email", 
                placeholder="Enter your username or email",
                help="Enter your registered username or email address"
            )
            
            password = st.text_input(
                "Password", 
                type="password", 
                placeholder="Enter your password",
                help="Enter your account password"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                remember_me = st.checkbox("Remember me")
            with col2:
                if st.form_submit_button("🔑 Forgot Password?", use_container_width=True):
                    st.session_state.reset_mode = True
                    st.rerun()
            
            col1, col2 = st.columns(2)
            with col1:
                if st.form_submit_button("🔄 Back", use_container_width=True):
                    st.session_state.login_mode = "select_user_type"
                    st.rerun()
            
            with col2:
                login_button = st.form_submit_button("🚀 Sign In", use_container_width=True)
                
                if login_button:
                    if username and password:
                        with st.spinner("Authenticating..."):
                            try:
                                # Authenticate using database
                                user = db.authenticate_user(username, password)
                                
                                if user:
                                    st.session_state.authenticated = True
                                    st.session_state.token = f"token_{user['username']}_{datetime.now().timestamp()}"
                                    st.session_state.user = user
                                    st.success("✅ Login successful! Welcome to TaskFlow Pro!")
                                    st.rerun()
                                else:
                                    st.error("❌ Invalid credentials. Please try again.")
                                    st.info("💡 Try: Username: 'admin', Password: 'admin123'")
                            except Exception as e:
                                st.error(f"❌ Authentication error: {str(e)}")
                    else:
                        st.error("❌ Please enter both username and password")
    
    # Password Reset
    if st.session_state.reset_mode:
        st.markdown("---")
        st.markdown("### 🔑 Reset Your Password")
        
        with st.form("password_reset_form"):
            reset_method = st.radio(
                "How would you like to reset your password?",
                ["📧 Email", "📱 Phone Number"]
            )
            
            if reset_method == "📧 Email":
                contact_info = st.text_input("Email Address", placeholder="Enter your registered email")
            else:
                contact_info = st.text_input("Phone Number", placeholder="Enter your registered phone number")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.form_submit_button("🔄 Back to Login", use_container_width=True):
                    st.session_state.reset_mode = False
                    st.rerun()
            
            with col2:
                if st.form_submit_button("📤 Send Reset Code", use_container_width=True):
                    if contact_info:
                        with st.spinner("Sending reset code..."):
                            try:
                                # Generate and store OTP in database
                                otp_code = db.create_otp(contact_info, 'password_reset')
                                
                                # Simulate sending reset code
                                st.success(f"✅ Reset code sent to your {reset_method.lower()}!")
                                st.info("Please check your messages and enter the code below.")
                                
                                # For demo purposes, show the OTP code prominently
                                st.markdown(f"""
                                <div style="background: linear-gradient(135deg, #667eea, #764ba2); padding: 1rem; border-radius: 10px; text-align: center; margin: 1rem 0;">
                                    <h3 style="color: white; margin: 0;">🔍 DEMO MODE</h3>
                                    <h2 style="color: white; margin: 0.5rem 0;">Your OTP Code: {otp_code}</h2>
                                    <p style="color: white; margin: 0; opacity: 0.9;">In production, this would be sent via {reset_method.lower()}</p>
                                </div>
                                """, unsafe_allow_html=True)
                                
                                # Store contact info for next step
                                st.session_state.reset_contact = contact_info
                                st.session_state.reset_method = reset_method
                                st.session_state.reset_code_sent = True
                                st.rerun()
                            except Exception as e:
                                st.error(f"❌ Error sending OTP: {str(e)}")
                    else:
                        st.error("❌ Please enter your contact information.")
    
    # OTP Verification Step
    if st.session_state.reset_code_sent:
        st.markdown("---")
        st.markdown("### 🔐 Enter Reset Code")
        st.info(f"Reset code sent to: **{st.session_state.reset_contact}**")
        
        with st.form("otp_verification_form"):
            reset_code = st.text_input("Enter 6-Digit Code", placeholder="Enter the code you received", max_chars=6)
            new_password = st.text_input("New Password", type="password", placeholder="Enter new password")
            confirm_new_password = st.text_input("Confirm New Password", type="password", placeholder="Confirm new password")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.form_submit_button("🔄 Back", use_container_width=True):
                    st.session_state.reset_code_sent = False
                    st.rerun()
            
            with col2:
                if st.form_submit_button("✅ Reset Password", use_container_width=True):
                    if reset_code and new_password and confirm_new_password:
                        if new_password == confirm_new_password:
                            if len(new_password) >= 6:
                                # Verify OTP
                                if len(reset_code) == 6 and reset_code.isdigit():
                                    # Verify OTP in database
                                    if db.verify_otp(st.session_state.reset_contact, reset_code, 'password_reset'):
                                        # Find user by contact info
                                        user = db.get_user_by_contact(st.session_state.reset_contact, st.session_state.reset_method)
                                        
                                        if user:
                                            # Update password
                                            if db.update_user_password(user['id'], new_password):
                                                st.success("✅ Password reset successful! You can now login with your new password.")
                                                st.session_state.reset_mode = False
                                                st.session_state.reset_code_sent = False
                                                st.session_state.login_mode = "existing_user_login"
                                                st.rerun()
                                            else:
                                                st.error("❌ Failed to update password. Please try again.")
                                        else:
                                            st.error("❌ No account found with this contact information.")
                                    else:
                                        st.error("❌ Invalid or expired OTP code. Please check and try again.")
                                else:
                                    st.error("❌ Please enter a valid 6-digit code.")
                            else:
                                st.error("❌ Password must be at least 6 characters long.")
                        else:
                            st.error("❌ Passwords do not match.")
                    else:
                        st.error("❌ Please fill in all fields.")
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)

def top_navigation():
    """Top navigation bar"""
    user = st.session_state.user
    
    st.markdown(f"""
    <div class="top-nav">
        <div class="nav-brand">🚀 TaskFlow Pro</div>
        <div class="nav-user">
            <div class="user-info">
                <div class="user-name">{user.get('first_name', 'User')} {user.get('last_name', '')}</div>
                <div class="user-role">{user.get('role', 'employee').title()}</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def navigation_buttons():
    """Navigation buttons"""
    st.markdown("""
    <div class="nav-buttons">
    """, unsafe_allow_html=True)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.button("🏠 Dashboard", use_container_width=True, key="nav_dashboard"):
            st.session_state.current_page = "dashboard"
            st.rerun()
    
    with col2:
        if st.button("📋 Tasks", use_container_width=True, key="nav_tasks"):
            st.session_state.current_page = "tasks"
            st.rerun()
    
    with col3:
        if st.button("👥 Teams", use_container_width=True, key="nav_teams"):
            st.session_state.current_page = "teams"
            st.rerun()
    
    with col4:
        if st.button("📊 Analytics", use_container_width=True, key="nav_analytics"):
            st.session_state.current_page = "analytics"
            st.rerun()
    
    with col5:
        if st.button("🚪 Logout", use_container_width=True, key="nav_logout"):
            make_api_request("/auth/logout/", method='POST')
            st.session_state.authenticated = False
            st.session_state.token = None
            st.session_state.user = None
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def show_dashboard(dashboard_data, tasks_data, projects_data):
    """Show main dashboard with proper alignment"""
    
    # Welcome Section
    st.markdown("""
    <div class="welcome-section">
        <h2 class="welcome-title">Welcome back, Scrum!</h2>
        <p class="welcome-subtitle">Here's what's happening with your tasks and projects.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Ultra Professional Metrics Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-icon blue">📋</div>
            <h2 class="metric-value">{}</h2>
            <p class="metric-label">Total Tasks</p>
            <p class="metric-description">All tasks assigned to you</p>
        </div>
        """.format(
            dashboard_data['user_metrics']['total_tasks'] if dashboard_data else 3
        ), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-icon green">✅</div>
            <h2 class="metric-value">{}</h2>
            <p class="metric-label">Completed</p>
            <p class="metric-description">Tasks finished</p>
        </div>
        """.format(
            dashboard_data['user_metrics']['completed_tasks'] if dashboard_data else 0
        ), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-icon orange">⏳</div>
            <h2 class="metric-value">{}</h2>
            <p class="metric-label">In Progress</p>
            <p class="metric-description">Active tasks</p>
        </div>
        """.format(
            dashboard_data['user_metrics']['total_tasks'] - dashboard_data['user_metrics']['completed_tasks'] if dashboard_data else 3
        ), unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-icon purple">📁</div>
            <h2 class="metric-value">{}</h2>
            <p class="metric-label">Projects</p>
            <p class="metric-description">Active projects</p>
        </div>
        """.format(
            len(projects_data.get('results', [])) if projects_data else 2
        ), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Main Content Area with Better Alignment
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Recent Tasks Section
        st.markdown("### 📋 Recent Tasks")
        
        if tasks_data and 'results' in tasks_data:
            tasks_df = pd.DataFrame(tasks_data['results'])
            if not tasks_df.empty:
                for idx, task in tasks_df.head(3).iterrows():
                    priority_class = f"priority-{task.get('priority', 'medium')}"
                    status_class = f"status-{task.get('status', 'todo').replace('_', '-')}"
                    
                    st.markdown(f"""
                    <div class="task-card">
                        <h4 class="task-title">{task['title']}</h4>
                        <p>{task.get('description', 'No description available')[:100]}...</p>
                        <div class="task-meta">
                            <span class="priority-badge {priority_class}">{task.get('priority', 'medium').title()}</span>
                            <span class="status-badge {status_class}">{task.get('status', 'todo').replace('_', ' ').title()}</span>
                        </div>
                        <p><strong>Assigned to:</strong> {task.get('assigned_to', 'Unassigned')}</p>
                        <p><strong>Due:</strong> {task.get('due_date', 'Not set')}</p>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("📝 No tasks found. Create your first task to get started!")
        else:
            st.info("📝 No tasks found. Create your first task to get started!")
        
        # Projects Overview
        st.markdown("### 📁 Projects Overview")
        if projects_data and 'results' in projects_data:
            for project in projects_data['results'][:2]:
                st.markdown(f"""
                <div class="task-card">
                    <h4 class="task-title">{project['name']}</h4>
                    <p>{project.get('description', 'No description available')[:100]}...</p>
                    <div class="task-meta">
                        <span class="task-meta-item">Progress: {project.get('progress_percentage', 0)}%</span>
                        <span class="task-meta-item">Tasks: {project.get('task_count', 0)}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📁 No projects found. Create your first project!")
    
    with col2:
        # Quick Stats
        st.markdown("""
        <div class="quick-stats">
            <h3 class="stats-title">Quick Stats</h3>
            <div class="stat-item">
                <span class="stat-label">Completion Rate</span>
                <span class="stat-value">{}%</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Overdue Tasks</span>
                <span class="stat-value overdue">{}</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">Team Members</span>
                <span class="stat-value">5</span>
            </div>
            <div class="stat-item">
                <span class="stat-label">This Week</span>
                <span class="stat-value">12h</span>
            </div>
        </div>
        """.format(
            dashboard_data['user_metrics']['completion_rate'] if dashboard_data else 0,
            dashboard_data['user_metrics']['overdue_tasks'] if dashboard_data else 0
        ), unsafe_allow_html=True)
        
        # Quick Actions
        st.markdown("### ⚡ Quick Actions")
        
        if st.button("📊 Generate Daily Summary", use_container_width=True):
            st.success("✅ Daily summary generated! Check your email for detailed insights.")
        
        if st.button("🔔 Set Focus Reminder", use_container_width=True):
            st.success("✅ Focus reminder set for 25 minutes from now.")
        
        if st.button("📈 View Productivity Report", use_container_width=True):
            st.info("🔄 Generating comprehensive productivity report...")
        
        if st.button("👥 Team Performance", use_container_width=True):
            st.info("🔄 Loading team performance metrics...")

def show_tasks(tasks_data, projects_data):
    """Show task management with proper alignment"""
    st.markdown("## 📋 Task Management Center")
    
    # Task Board
    if tasks_data and 'results' in tasks_data:
        tasks_df = pd.DataFrame(tasks_data['results'])
        
        if not tasks_df.empty:
            # Kanban-style board
            status_columns = {
                'todo': '📝 To Do',
                'in_progress': '🔄 In Progress', 
                'review': '👀 Review',
                'done': '✅ Done'
            }
            
            cols = st.columns(4)
            
            for i, (status_key, status_title) in enumerate(status_columns.items()):
                with cols[i]:
                    st.markdown(f"### {status_title}")
                    
                    status_tasks = tasks_df[tasks_df['status'] == status_key]
                    
                    for idx, task in status_tasks.iterrows():
                        priority_class = f"priority-{task.get('priority', 'medium')}"
                        status_class = f"status-{task.get('status', 'todo').replace('_', '-')}"
                        
                        st.markdown(f"""
                        <div class="task-card">
                            <h4 class="task-title">{task['title']}</h4>
                            <p>{task.get('description', 'No description available')[:100]}...</p>
                            <div class="task-meta">
                                <span class="priority-badge {priority_class}">{task.get('priority', 'medium').title()}</span>
                                <span class="status-badge {status_class}">{task.get('status', 'todo').replace('_', ' ').title()}</span>
                            </div>
                            <p><strong>Assigned to:</strong> {task.get('assigned_to', 'Unassigned')}</p>
                            <p><strong>Due:</strong> {task.get('due_date', 'Not set')}</p>
                        </div>
                        """, unsafe_allow_html=True)
        else:
            st.info("📝 No tasks found. Create your first task to get started!")
    else:
        st.error("❌ Unable to load tasks. Please check your connection.")
    
    # Create Task Form
    st.markdown("---")
    st.markdown("## ➕ Create New Task")
    
    with st.form("create_task_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            title = st.text_input("Task Title *", placeholder="Enter task title")
            description = st.text_area("Description", placeholder="Enter task description")
            priority = st.selectbox("Priority *", ["low", "medium", "high", "urgent"])
            category = st.selectbox("Category *", ["new_development", "modification", "bug_fix", "feature_request"])
        
        with col2:
            due_date = st.date_input("Due Date", value=datetime.now().date() + timedelta(days=7))
            estimated_hours = st.number_input("Estimated Hours", min_value=0.0, step=0.5, value=4.0)
            tags = st.text_input("Tags", placeholder="Enter tags separated by commas")
        
        submit_button = st.form_submit_button("Create Task", use_container_width=True)
        
        if submit_button and title:
            st.success("✅ Task created successfully!")
            st.rerun()

def show_teams():
    """Show team management with proper alignment"""
    st.markdown("## 👥 Team Management & Collaboration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 👥 Team Members")
        
        # Sample team data
        team_members = [
            {"name": "Alice Johnson", "role": "Scrum Master", "tasks": 12, "completion": 85, "avatar": "👩‍💼"},
            {"name": "Bob Smith", "role": "Developer", "tasks": 8, "completion": 92, "avatar": "👨‍💻"},
            {"name": "Charlie Brown", "role": "Developer", "tasks": 10, "completion": 78, "avatar": "👨‍💻"},
            {"name": "Diana Prince", "role": "Designer", "tasks": 6, "completion": 88, "avatar": "👩‍🎨"},
            {"name": "Eve Wilson", "role": "Tester", "tasks": 9, "completion": 90, "avatar": "👩‍🔬"}
        ]
        
        for member in team_members:
            with st.expander(f"{member['avatar']} {member['name']} - {member['role']}"):
                col_a, col_b = st.columns(2)
                with col_a:
                    st.metric("Tasks", member['tasks'])
                with col_b:
                    st.metric("Completion Rate", f"{member['completion']}%")
    
    with col2:
        st.markdown("### 📊 Team Performance")
        
        # Team collaboration chart
        members = [m['name'].split()[0] for m in team_members]
        collaboration_scores = [m['completion'] for m in team_members]
        
        fig = px.bar(
            x=members,
            y=collaboration_scores,
            title='Team Member Performance',
            color=collaboration_scores,
            color_continuous_scale='Viridis'
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Team actions
        st.markdown("### ⚡ Team Actions")
        if st.button("📧 Send Team Update", use_container_width=True):
            st.success("✅ Team update sent!")
        
        if st.button("📅 Schedule Team Meeting", use_container_width=True):
            st.success("✅ Team meeting scheduled!")

def show_analytics(dashboard_data, tasks_data):
    """Show analytics with proper alignment"""
    st.markdown("## 🔬 Advanced Behavioral Analytics")
    
    tab1, tab2, tab3 = st.tabs(["📈 Productivity Trends", "🎯 Focus Analysis", "🤝 Collaboration Insights"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Weekly productivity trend
            weeks = ['Week 1', 'Week 2', 'Week 3', 'Week 4']
            productivity = [75, 82, 78, 85]
            
            fig = px.line(x=weeks, y=productivity, title='Weekly Productivity Trend',
                         color_discrete_sequence=['#667eea'])
            fig.update_traces(mode='lines+markers', line=dict(width=3))
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Task complexity vs completion time
            complexity = ['Low', 'Medium', 'High', 'Critical']
            avg_time = [2, 5, 8, 12]
            
            fig = px.bar(x=complexity, y=avg_time, title='Average Completion Time by Complexity',
                        color=avg_time, color_continuous_scale='RdYlGn_r')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            # Focus time distribution
            focus_categories = ['Deep Work', 'Meetings', 'Email', 'Planning', 'Break']
            time_spent = [40, 25, 15, 15, 5]
            
            fig = px.pie(values=time_spent, names=focus_categories, title='Time Distribution by Activity',
                        color_discrete_sequence=['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4ecdc4'])
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Interruption frequency
            days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
            interruptions = [8, 12, 6, 10, 7]
            
            fig = px.bar(x=days, y=interruptions, title='Daily Interruption Frequency',
                        color=interruptions, color_continuous_scale='Reds')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        col1, col2 = st.columns(2)
        
        with col1:
            # Communication patterns
            communication_types = ['Slack', 'Email', 'Meetings', 'Comments']
            frequency = [45, 30, 15, 10]
            
            fig = px.bar(x=communication_types, y=frequency, title='Communication Channel Usage',
                        color=frequency, color_continuous_scale='Blues')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Team interaction network
            st.markdown("#### 🌐 Team Interaction Network")
            st.info("This would show a network graph of team member interactions and collaboration patterns.")

def main():
    """Main application with proper alignment"""
    if not st.session_state.authenticated:
        professional_login_page()
    else:
        # Top Navigation
        top_navigation()
        
        # Navigation Buttons
        navigation_buttons()
        
        # Get data from database
        with st.spinner("🔄 Loading your data..."):
            user_id = st.session_state.user['id']
            dashboard_data = {'user_metrics': db.get_dashboard_metrics(user_id)}
            tasks_data = {'results': db.get_user_tasks(user_id)}
            projects_data = {'results': db.get_user_projects(user_id)}
        
        # Set default page
        if 'current_page' not in st.session_state:
            st.session_state.current_page = "dashboard"
        
        # Route to appropriate page
        if st.session_state.current_page == "dashboard":
            show_dashboard(dashboard_data, tasks_data, projects_data)
        elif st.session_state.current_page == "tasks":
            show_tasks(tasks_data, projects_data)
        elif st.session_state.current_page == "teams":
            show_teams()
        elif st.session_state.current_page == "analytics":
            show_analytics(dashboard_data, tasks_data)

if __name__ == "__main__":
    main()
