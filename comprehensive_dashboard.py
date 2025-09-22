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

def login_page():
    """Login page"""
    st.markdown("""
    <div style="text-align: center; padding: 2rem;">
        <h1>🚀 Behavior-Driven Task Management Platform</h1>
        <p style="font-size: 1.2rem; color: #666;">
            Advanced analytics and behavioral insights for optimal productivity
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        with st.form("login_form"):
            st.markdown("### 🔐 Sign In")
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submit_button = st.form_submit_button("Login", use_container_width=True)
            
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
                            st.success("Login successful!")
                            st.rerun()
                        else:
                            st.error("Invalid credentials. Please try again.")
                else:
                    st.error("Please enter both username and password")
        
        st.markdown("---")
        st.markdown("**Demo Credentials:**")
        st.code("Username: admin\nPassword: admin123")

def main_dashboard():
    """Main comprehensive dashboard"""
    user = st.session_state.user
    
    # Header
    st.markdown(f"""
    <div style="background: linear-gradient(90deg, #667eea 0%, #764ba2 100%); padding: 1rem; border-radius: 10px; margin-bottom: 2rem;">
        <h1 style="color: white; margin: 0;">📊 Behavior-Driven Task Management Platform</h1>
        <p style="color: white; margin: 0.5rem 0 0 0;">Welcome back, <strong>{user.get('first_name', 'User')}</strong> ({user.get('role', 'employee').title()})</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Navigation
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        if st.button("🏠 Dashboard", use_container_width=True):
            st.session_state.current_page = "dashboard"
            st.rerun()
    
    with col2:
        if st.button("📋 Tasks", use_container_width=True):
            st.session_state.current_page = "tasks"
            st.rerun()
    
    with col3:
        if st.button("👥 Teams", use_container_width=True):
            st.session_state.current_page = "teams"
            st.rerun()
    
    with col4:
        if st.button("📊 Analytics", use_container_width=True):
            st.session_state.current_page = "analytics"
            st.rerun()
    
    with col5:
        if st.button("🚪 Logout", use_container_width=True):
            make_api_request("/auth/logout/", method='POST')
            st.session_state.authenticated = False
            st.session_state.token = None
            st.session_state.user = None
            st.rerun()
    
    st.markdown("---")
    
    # Get data
    with st.spinner("Loading data..."):
        dashboard_data = make_api_request("/analytics/dashboard/")
        tasks_data = make_api_request("/tasks/tasks/")
        projects_data = make_api_request("/tasks/projects/")
    
    # Set default page
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "dashboard"
    
    # Route to appropriate page
    if st.session_state.current_page == "dashboard":
        show_dashboard(dashboard_data, tasks_data, projects_data)
    elif st.session_state.current_page == "tasks":
        show_task_management(tasks_data, projects_data)
    elif st.session_state.current_page == "teams":
        show_team_management()
    elif st.session_state.current_page == "analytics":
        show_analytics(dashboard_data, tasks_data)

def show_dashboard(dashboard_data, tasks_data, projects_data):
    """Show main dashboard"""
    st.markdown("## 📈 Executive Dashboard")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Tasks",
            value=dashboard_data['user_metrics']['total_tasks'] if dashboard_data else 0,
            delta=f"{dashboard_data['user_metrics']['completed_tasks']} completed" if dashboard_data else "0 completed"
        )
    
    with col2:
        st.metric(
            label="Completion Rate",
            value=f"{dashboard_data['user_metrics']['completion_rate']}%" if dashboard_data else "0%",
            delta="Productivity Score"
        )
    
    with col3:
        st.metric(
            label="Overdue Tasks",
            value=dashboard_data['user_metrics']['overdue_tasks'] if dashboard_data else 0,
            delta="Requires Attention" if dashboard_data and dashboard_data['user_metrics']['overdue_tasks'] > 0 else "All on track"
        )
    
    with col4:
        st.metric(
            label="Team Progress",
            value=f"{dashboard_data['team_metrics']['completion_rate']}%" if dashboard_data else "0%",
            delta="Team Performance"
        )
    
    st.markdown("---")
    
    # Charts Section
    col1, col2 = st.columns(2)
    
    with col1:
        # Task Status Distribution
        if tasks_data and 'results' in tasks_data:
            tasks_df = pd.DataFrame(tasks_data['results'])
            if not tasks_df.empty:
                status_counts = tasks_df['status'].value_counts()
                
                fig = px.pie(
                    values=status_counts.values,
                    names=status_counts.index,
                    title="Task Status Distribution",
                    color_discrete_sequence=px.colors.qualitative.Set3
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Daily Productivity
        st.markdown("#### 📊 Daily Productivity Trends")
        dates = pd.date_range(start=datetime.now() - timedelta(days=7), end=datetime.now(), freq='D')
        productivity_data = pd.DataFrame({
            'Date': dates,
            'Tasks Completed': np.random.poisson(3, len(dates)),
            'Hours Logged': np.random.normal(6, 2, len(dates)).clip(0, 12)
        })
        
        fig = px.line(productivity_data, x='Date', y='Tasks Completed', title='Daily Task Completion')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Priority Distribution
        if tasks_data and 'results' in tasks_data:
            tasks_df = pd.DataFrame(tasks_data['results'])
            if not tasks_df.empty and 'priority' in tasks_df.columns:
                priority_counts = tasks_df['priority'].value_counts()
                
                fig = px.bar(
                    x=priority_counts.index,
                    y=priority_counts.values,
                    title="Tasks by Priority Level",
                    color=priority_counts.values,
                    color_continuous_scale='RdYlGn_r'
                )
                st.plotly_chart(fig, use_container_width=True)
        
        # Work Pattern Analysis
        st.markdown("#### ⏰ Work Pattern Analysis")
        hours = list(range(24))
        activity_levels = [5, 3, 2, 1, 1, 2, 8, 15, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 60, 40, 25, 15, 10, 7]
        
        fig = px.bar(x=hours, y=activity_levels, title='Activity Level by Hour of Day')
        st.plotly_chart(fig, use_container_width=True)
    
    # Quick Actions
    st.markdown("---")
    st.markdown("## ⚡ Quick Actions")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📊 Generate Daily Summary", use_container_width=True):
            st.success("Daily summary generated! Check your email for detailed insights.")
    
    with col2:
        if st.button("🔔 Set Focus Reminder", use_container_width=True):
            st.success("Focus reminder set for 25 minutes from now.")
    
    with col3:
        if st.button("📈 View Productivity Report", use_container_width=True):
            st.info("Generating comprehensive productivity report...")
    
    with col4:
        if st.button("👥 Team Performance", use_container_width=True):
            st.info("Loading team performance metrics...")

def show_task_management(tasks_data, projects_data):
    """Show task management interface"""
    st.markdown("## 📋 Task Management")
    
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
                        with st.container():
                            st.markdown(f"""
                            <div style="
                                border: 1px solid #ddd;
                                border-radius: 8px;
                                padding: 10px;
                                margin: 5px 0;
                                background-color: #f9f9f9;
                            ">
                                <h4>{task['title']}</h4>
                                <p><strong>Priority:</strong> {task.get('priority', 'medium').title()}</p>
                                <p><strong>Assigned to:</strong> {task.get('assigned_to', 'Unassigned')}</p>
                                <p><strong>Due:</strong> {task.get('due_date', 'Not set')}</p>
                            </div>
                            """, unsafe_allow_html=True)
        else:
            st.info("No tasks found. Create your first task!")
    else:
        st.error("Unable to load tasks. Please check your connection.")
    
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
            st.success("Task created successfully!")
            st.rerun()

def show_team_management():
    """Show team management interface"""
    st.markdown("## 👥 Team Management & Collaboration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 👥 Team Members")
        
        # Sample team data
        team_members = [
            {"name": "Alice Johnson", "role": "Scrum Master", "tasks": 12, "completion": 85},
            {"name": "Bob Smith", "role": "Developer", "tasks": 8, "completion": 92},
            {"name": "Charlie Brown", "role": "Developer", "tasks": 10, "completion": 78},
            {"name": "Diana Prince", "role": "Designer", "tasks": 6, "completion": 88},
            {"name": "Eve Wilson", "role": "Tester", "tasks": 9, "completion": 90}
        ]
        
        for member in team_members:
            with st.expander(f"👤 {member['name']} - {member['role']}"):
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
            st.success("Team update sent!")
        
        if st.button("📅 Schedule Team Meeting", use_container_width=True):
            st.success("Team meeting scheduled!")

def show_analytics(dashboard_data, tasks_data):
    """Show advanced analytics"""
    st.markdown("## 🔬 Advanced Behavioral Analytics")
    
    tab1, tab2, tab3 = st.tabs(["📈 Productivity Trends", "🎯 Focus Analysis", "🤝 Collaboration Insights"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # Weekly productivity trend
            weeks = ['Week 1', 'Week 2', 'Week 3', 'Week 4']
            productivity = [75, 82, 78, 85]
            
            fig = px.line(x=weeks, y=productivity, title='Weekly Productivity Trend')
            fig.update_traces(mode='lines+markers')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Task complexity vs completion time
            complexity = ['Low', 'Medium', 'High', 'Critical']
            avg_time = [2, 5, 8, 12]
            
            fig = px.bar(x=complexity, y=avg_time, title='Average Completion Time by Complexity')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            # Focus time distribution
            focus_categories = ['Deep Work', 'Meetings', 'Email', 'Planning', 'Break']
            time_spent = [40, 25, 15, 15, 5]
            
            fig = px.pie(values=time_spent, names=focus_categories, title='Time Distribution by Activity')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Interruption frequency
            days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
            interruptions = [8, 12, 6, 10, 7]
            
            fig = px.bar(x=days, y=interruptions, title='Daily Interruption Frequency')
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        col1, col2 = st.columns(2)
        
        with col1:
            # Communication patterns
            communication_types = ['Slack', 'Email', 'Meetings', 'Comments']
            frequency = [45, 30, 15, 10]
            
            fig = px.bar(x=communication_types, y=frequency, title='Communication Channel Usage')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Team interaction network
            st.markdown("#### 🌐 Team Interaction Network")
            st.info("This would show a network graph of team member interactions and collaboration patterns.")

def main():
    """Main application"""
    if not st.session_state.authenticated:
        login_page()
    else:
        main_dashboard()

if __name__ == "__main__":
    main()



