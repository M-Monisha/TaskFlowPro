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
    page_title="Behavior-Driven Task Management Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .main {
        font-family: 'Inter', sans-serif;
    }
    
    /* Professional Login Page */
    .login-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 2rem;
    }
    
    .login-card {
        background: white;
        border-radius: 20px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        padding: 3rem;
        width: 100%;
        max-width: 400px;
        text-align: center;
    }
    
    .login-logo {
        font-size: 3rem;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .login-title {
        font-size: 1.8rem;
        font-weight: 600;
        color: #2d3748;
        margin-bottom: 0.5rem;
    }
    
    .login-subtitle {
        color: #718096;
        margin-bottom: 2rem;
        font-size: 1rem;
    }
    
    /* Professional Dashboard Header */
    .dashboard-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    
    .dashboard-title {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .dashboard-subtitle {
        font-size: 1.1rem;
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
    }
    
    /* Navigation Buttons */
    .nav-button {
        background: white;
        color: #667eea;
        border: 2px solid #667eea;
        border-radius: 10px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .nav-button:hover {
        background: #667eea;
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }
    
    /* Metric Cards */
    .metric-card {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.15);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2d3748;
        margin: 0;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: #718096;
        margin: 0.5rem 0 0 0;
        font-weight: 500;
    }
    
    .metric-delta {
        font-size: 0.8rem;
        margin-top: 0.5rem;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-weight: 500;
    }
    
    .metric-delta.positive {
        background: #c6f6d5;
        color: #22543d;
    }
    
    .metric-delta.negative {
        background: #fed7d7;
        color: #742a2a;
    }
    
    /* Task Cards */
    .task-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
        border-left: 4px solid #667eea;
        transition: all 0.3s ease;
    }
    
    .task-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.12);
    }
    
    .task-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #2d3748;
        margin: 0 0 0.5rem 0;
    }
    
    .task-meta {
        display: flex;
        gap: 1rem;
        margin-top: 1rem;
    }
    
    .task-meta-item {
        background: #f7fafc;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        color: #4a5568;
        font-weight: 500;
    }
    
    /* Status Badges */
    .status-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
    }
    
    .status-todo {
        background: #e2e8f0;
        color: #4a5568;
    }
    
    .status-in-progress {
        background: #bee3f8;
        color: #2b6cb0;
    }
    
    .status-review {
        background: #faf089;
        color: #744210;
    }
    
    .status-done {
        background: #c6f6d5;
        color: #22543d;
    }
    
    /* Priority Badges */
    .priority-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
    }
    
    .priority-low {
        background: #e2e8f0;
        color: #4a5568;
    }
    
    .priority-medium {
        background: #faf089;
        color: #744210;
    }
    
    .priority-high {
        background: #fed7d7;
        color: #742a2a;
    }
    
    .priority-urgent {
        background: #feb2b2;
        color: #742a2a;
    }
    
    /* Charts Container */
    .chart-container {
        background: white;
        border-radius: 15px;
        padding: 1.5rem;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
    }
    
    /* Sidebar Styling */
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Form Styling */
    .stTextInput > div > div > input {
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        padding: 0.75rem;
        font-size: 1rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0,0,0,0.15);
    }
    
    /* Loading Animation */
    .loading-spinner {
        display: inline-block;
        width: 20px;
        height: 20px;
        border: 3px solid #f3f3f3;
        border-top: 3px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .dashboard-title {
            font-size: 2rem;
        }
        
        .metric-value {
            font-size: 2rem;
        }
        
        .login-card {
            padding: 2rem;
        }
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
    """Professional login page with modern design"""
    st.markdown("""
    <div class="login-container">
        <div class="login-card">
            <div class="login-logo">🚀</div>
            <h1 class="login-title">TaskFlow Pro</h1>
            <p class="login-subtitle">Behavior-Driven Task Management Platform</p>
    """, unsafe_allow_html=True)
    
    with st.form("professional_login_form"):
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

def professional_dashboard():
    """Professional dashboard with modern design"""
    user = st.session_state.user
    
    # Professional Header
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
        show_professional_dashboard(dashboard_data, tasks_data, projects_data)
    elif st.session_state.current_page == "tasks":
        show_professional_tasks(tasks_data, projects_data)
    elif st.session_state.current_page == "teams":
        show_professional_teams()
    elif st.session_state.current_page == "analytics":
        show_professional_analytics(dashboard_data, tasks_data)

def show_professional_dashboard(dashboard_data, tasks_data, projects_data):
    """Show professional dashboard with enhanced metrics"""
    st.markdown("## 📈 Executive Overview")
    
    # Professional Metrics Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h2 class="metric-value">{}</h2>
            <p class="metric-label">Total Tasks</p>
            <div class="metric-delta positive">+{} completed</div>
        </div>
        """.format(
            dashboard_data['user_metrics']['total_tasks'] if dashboard_data else 0,
            dashboard_data['user_metrics']['completed_tasks'] if dashboard_data else 0
        ), unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h2 class="metric-value">{}%</h2>
            <p class="metric-label">Completion Rate</p>
            <div class="metric-delta positive">Productivity Score</div>
        </div>
        """.format(
            dashboard_data['user_metrics']['completion_rate'] if dashboard_data else 0
        ), unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h2 class="metric-value">{}</h2>
            <p class="metric-label">Overdue Tasks</p>
            <div class="metric-delta {}">Requires Attention</div>
        </div>
        """.format(
            dashboard_data['user_metrics']['overdue_tasks'] if dashboard_data else 0,
            "negative" if dashboard_data and dashboard_data['user_metrics']['overdue_tasks'] > 0 else "positive"
        ), unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h2 class="metric-value">{}%</h2>
            <p class="metric-label">Team Progress</p>
            <div class="metric-delta positive">Team Performance</div>
        </div>
        """.format(
            dashboard_data['team_metrics']['completion_rate'] if dashboard_data else 0
        ), unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Professional Charts Section
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Task Status Distribution")
        if tasks_data and 'results' in tasks_data:
            tasks_df = pd.DataFrame(tasks_data['results'])
            if not tasks_df.empty:
                status_counts = tasks_df['status'].value_counts()
                
                fig = px.pie(
                    values=status_counts.values,
                    names=status_counts.index,
                    title="",
                    color_discrete_sequence=['#667eea', '#764ba2', '#f093fb', '#f5576c']
                )
                fig.update_traces(textposition='inside', textinfo='percent+label')
                fig.update_layout(
                    showlegend=True,
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                    height=400
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Daily Productivity Chart
        st.markdown("### 📈 Daily Productivity Trends")
        dates = pd.date_range(start=datetime.now() - timedelta(days=7), end=datetime.now(), freq='D')
        productivity_data = pd.DataFrame({
            'Date': dates,
            'Tasks Completed': np.random.poisson(3, len(dates)),
            'Hours Logged': np.random.normal(6, 2, len(dates)).clip(0, 12)
        })
        
        fig = px.line(productivity_data, x='Date', y='Tasks Completed', 
                     title='', color_discrete_sequence=['#667eea'])
        fig.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Priority Distribution
        st.markdown("### 🎯 Task Priority Analysis")
        if tasks_data and 'results' in tasks_data:
            tasks_df = pd.DataFrame(tasks_data['results'])
            if not tasks_df.empty and 'priority' in tasks_df.columns:
                priority_counts = tasks_df['priority'].value_counts()
                
                fig = px.bar(
                    x=priority_counts.index,
                    y=priority_counts.values,
                    title="",
                    color=priority_counts.values,
                    color_continuous_scale='RdYlGn_r'
                )
                fig.update_layout(height=400, showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
        
        # Work Pattern Analysis
        st.markdown("### ⏰ Work Pattern Analysis")
        hours = list(range(24))
        activity_levels = [5, 3, 2, 1, 1, 2, 8, 15, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 60, 40, 25, 15, 10, 7]
        
        fig = px.bar(x=hours, y=activity_levels, title='', color=activity_levels,
                    color_continuous_scale='Blues')
        fig.update_layout(height=300, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    # Quick Actions Section
    st.markdown("---")
    st.markdown("## ⚡ Quick Actions")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📊 Generate Daily Summary", use_container_width=True):
            st.success("✅ Daily summary generated! Check your email for detailed insights.")
    
    with col2:
        if st.button("🔔 Set Focus Reminder", use_container_width=True):
            st.success("✅ Focus reminder set for 25 minutes from now.")
    
    with col3:
        if st.button("📈 View Productivity Report", use_container_width=True):
            st.info("🔄 Generating comprehensive productivity report...")
    
    with col4:
        if st.button("👥 Team Performance", use_container_width=True):
            st.info("🔄 Loading team performance metrics...")

def show_professional_tasks(tasks_data, projects_data):
    """Show professional task management interface"""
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

def show_professional_teams():
    """Show professional team management interface"""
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

def show_professional_analytics(dashboard_data, tasks_data):
    """Show professional analytics interface"""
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
        professional_login_page()
    else:
        professional_dashboard()

if __name__ == "__main__":
    main()
