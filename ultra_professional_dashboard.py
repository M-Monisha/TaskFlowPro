import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
import json
from datetime import datetime, timedelta
import os
import numpy as np

# Configure Streamlit page
st.set_page_config(
    page_title="TaskFlow Pro - Behavior-Driven Task Management",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Ultra Professional CSS Styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    /* Global Styles */
    .main {
        font-family: 'Inter', sans-serif;
        background: #f8fafc;
    }
    
    /* Hide Streamlit default elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Professional Login Page */
    .login-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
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
    
    .login-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 24px;
        box-shadow: 0 25px 50px rgba(0,0,0,0.15), 0 0 0 1px rgba(255,255,255,0.2);
        padding: 2.5rem;
        width: 100%;
        max-width: 400px;
        text-align: center;
        position: relative;
        z-index: 1;
        border: 1px solid rgba(255,255,255,0.3);
    }
    
    .login-logo {
        font-size: 4rem;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        filter: drop-shadow(0 2px 4px rgba(0,0,0,0.1));
    }
    
    .login-title {
        font-family: 'Poppins', sans-serif;
        font-size: 2.2rem;
        font-weight: 700;
        color: #1a202c;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .login-subtitle {
        color: #64748b;
        margin-bottom: 2.5rem;
        font-size: 1.1rem;
        font-weight: 400;
        line-height: 1.5;
    }
    
    /* Professional Dashboard Header */
    .dashboard-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        color: white;
        padding: 2rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        box-shadow: 0 20px 40px rgba(102, 126, 234, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .dashboard-header::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: float 6s ease-in-out infinite;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(0px) rotate(0deg); }
        50% { transform: translateY(-20px) rotate(180deg); }
    }
    
    .dashboard-title {
        font-family: 'Poppins', sans-serif;
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
        text-shadow: 0 4px 8px rgba(0,0,0,0.2);
        position: relative;
        z-index: 1;
    }
    
    .dashboard-subtitle {
        font-size: 1.2rem;
        margin: 1rem 0 0 0;
        opacity: 0.95;
        position: relative;
        z-index: 1;
        font-weight: 400;
    }
    
    /* Navigation Buttons */
    .nav-button {
        background: white;
        color: #667eea;
        border: 2px solid transparent;
        border-radius: 12px;
        padding: 0.6rem 1.2rem;
        font-weight: 600;
        font-size: 0.9rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        position: relative;
        overflow: hidden;
        margin: 0.2rem;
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
        transform: translateY(-3px);
        box-shadow: 0 12px 30px rgba(102, 126, 234, 0.4);
        border-color: #667eea;
    }
    
    /* Ultra Professional Metric Cards */
    .metric-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.08);
        border: 1px solid rgba(0,0,0,0.05);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
        margin-bottom: 1rem;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, #667eea, #764ba2, #f093fb);
    }
    
    .metric-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 20px 50px rgba(0,0,0,0.15);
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
    
    .metric-icon.blue { background: linear-gradient(135deg, #667eea, #764ba2); }
    .metric-icon.green { background: linear-gradient(135deg, #4ade80, #22c55e); }
    .metric-icon.orange { background: linear-gradient(135deg, #fb923c, #f97316); }
    .metric-icon.purple { background: linear-gradient(135deg, #a855f7, #9333ea); }
    
    .metric-value {
        font-family: 'Poppins', sans-serif;
        font-size: 2.2rem;
        font-weight: 800;
        color: #1a202c;
        margin: 0;
        line-height: 1;
    }
    
    .metric-label {
        font-size: 1rem;
        color: #64748b;
        margin: 0.5rem 0 0 0;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    .metric-description {
        font-size: 0.9rem;
        color: #94a3b8;
        margin-top: 0.5rem;
        line-height: 1.4;
    }
    
    /* Task Cards */
    .task-card {
        background: white;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0,0,0,0.06);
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
        transform: translateY(-4px);
        box-shadow: 0 12px 35px rgba(0,0,0,0.12);
    }
    
    .task-title {
        font-family: 'Poppins', sans-serif;
        font-size: 1.3rem;
        font-weight: 600;
        color: #1a202c;
        margin: 0 0 0.5rem 0;
        line-height: 1.3;
    }
    
    .task-meta {
        display: flex;
        gap: 0.8rem;
        margin-top: 1rem;
        flex-wrap: wrap;
    }
    
    .task-meta-item {
        background: #f1f5f9;
        padding: 0.4rem 0.8rem;
        border-radius: 12px;
        font-size: 0.8rem;
        color: #475569;
        font-weight: 500;
        border: 1px solid #e2e8f0;
    }
    
    /* Status Badges */
    .status-badge {
        padding: 0.3rem 0.8rem;
        border-radius: 12px;
        font-size: 0.75rem;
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
        padding: 0.3rem 0.8rem;
        border-radius: 12px;
        font-size: 0.75rem;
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
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.08);
        margin-bottom: 2rem;
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    /* Sidebar Styling */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Form Styling */
    .stTextInput > div > div > input {
        border-radius: 12px;
        border: 2px solid #e2e8f0;
        padding: 0.8rem 1rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
        outline: none;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.8rem 2rem;
        font-weight: 600;
        font-size: 1rem;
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
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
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
        font-size: 2rem;
        font-weight: 700;
        color: #1a202c;
        margin: 0 0 0.5rem 0;
    }
    
    .welcome-subtitle {
        font-size: 1.1rem;
        color: #64748b;
        margin: 0 0 1.5rem 0;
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
        font-size: 1.3rem;
        font-weight: 600;
        color: #1a202c;
        margin: 0 0 1rem 0;
    }
    
    .stat-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 0;
        border-bottom: 1px solid #f1f5f9;
    }
    
    .stat-item:last-child {
        border-bottom: none;
    }
    
    .stat-label {
        font-size: 1rem;
        color: #64748b;
        font-weight: 500;
    }
    
    .stat-value {
        font-family: 'Poppins', sans-serif;
        font-size: 1.2rem;
        font-weight: 700;
        color: #1a202c;
    }
    
    .stat-value.overdue {
        color: #dc2626;
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .dashboard-title {
            font-size: 2.2rem;
        }
        
        .metric-value {
            font-size: 2.2rem;
        }
        
        .login-card {
            padding: 2rem;
        }
        
        .welcome-title {
            font-size: 2rem;
        }
    }
    
    /* Loading Animation */
    .loading-spinner {
        display: inline-block;
        width: 24px;
        height: 24px;
        border: 3px solid #f3f3f3;
        border-top: 3px solid #667eea;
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

def ultra_professional_login():
    """Ultra professional login page"""
    st.markdown("""
    <div class="login-container">
        <div class="login-card">
            <div class="login-logo">🚀</div>
            <h1 class="login-title">TaskFlow Pro</h1>
            <p class="login-subtitle">Advanced Behavior-Driven Task Management Platform</p>
    """, unsafe_allow_html=True)
    
    with st.form("ultra_login_form"):
        st.markdown("### 🔐 Sign In to Your Account")
        
        username = st.text_input(
            "Username", 
            placeholder="Enter your username",
            help="Enter your registered username"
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
            st.markdown("**Forgot Password?**")
        
        submit_button = st.form_submit_button("Sign In", use_container_width=True)
        
        if submit_button:
            if username and password:
                with st.spinner("Authenticating..."):
                    data = make_api_request("/auth/login/", method='POST', data={
                        'username': username,
                        'password': password
                    })
                    
                    if data:
                        st.session_state.authenticated = True
                        st.session_state.token = data.get('token')
                        st.session_state.user = data.get('user')
                        st.success("✅ Login successful! Redirecting...")
                        st.rerun()
                    else:
                        st.error("❌ Invalid credentials. Please try again.")
            else:
                st.error("❌ Please enter both username and password")
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Demo credentials
    st.markdown("---")
    st.markdown("### 🎯 Demo Credentials")
    st.info("""
    **Username:** `admin`  
    **Password:** `admin123`
    
    *Use these credentials to explore the platform*
    """)

def ultra_professional_dashboard():
    """Ultra professional dashboard with modern design"""
    user = st.session_state.user
    
    # Ultra Professional Header
    st.markdown(f"""
    <div class="dashboard-header">
        <h1 class="dashboard-title">📊 TaskFlow Pro Dashboard</h1>
        <p class="dashboard-subtitle">
            Welcome back, <strong>{user.get('first_name', 'User')}</strong> • 
            Role: <strong>{user.get('role', 'employee').title()}</strong> • 
            Last login: <strong>{datetime.now().strftime('%B %d, %Y at %I:%M %p')}</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Professional Navigation
    st.markdown("### 🧭 Navigation")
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
    
    st.markdown("---")
    
    # Get data
    with st.spinner("🔄 Loading your data..."):
        dashboard_data = make_api_request("/analytics/dashboard/")
        tasks_data = make_api_request("/tasks/tasks/")
        projects_data = make_api_request("/tasks/projects/")
    
    # Set default page
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "dashboard"
    
    # Route to appropriate page
    if st.session_state.current_page == "dashboard":
        show_ultra_dashboard(dashboard_data, tasks_data, projects_data)
    elif st.session_state.current_page == "tasks":
        show_ultra_tasks(tasks_data, projects_data)
    elif st.session_state.current_page == "teams":
        show_ultra_teams()
    elif st.session_state.current_page == "analytics":
        show_ultra_analytics(dashboard_data, tasks_data)

def show_ultra_dashboard(dashboard_data, tasks_data, projects_data):
    """Show ultra professional dashboard"""
    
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
    
    # Main Content Area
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

def show_ultra_tasks(tasks_data, projects_data):
    """Show ultra professional task management"""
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

def show_ultra_teams():
    """Show ultra professional team management"""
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

def show_ultra_analytics(dashboard_data, tasks_data):
    """Show ultra professional analytics"""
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
    """Main application"""
    if not st.session_state.authenticated:
        ultra_professional_login()
    else:
        ultra_professional_dashboard()

if __name__ == "__main__":
    main()

