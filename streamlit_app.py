import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
import json
from datetime import datetime, timedelta
import os

# Configure Streamlit page
st.set_page_config(
    page_title="Task Management Platform",
    page_icon="📋",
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
            st.error(f"API Error: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to the API. Make sure the Django server is running on http://localhost:8000")
        return None
    except Exception as e:
        st.error(f"Request failed: {str(e)}")
        return None

def login_page():
    """Login page"""
    st.title("🔐 Login to Task Management Platform")
    
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit_button = st.form_submit_button("Login")
        
        if submit_button:
            if username and password:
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
                st.error("Please enter both username and password")

def register_page():
    """Registration page"""
    st.title("📝 Register New User")
    
    with st.form("register_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            username = st.text_input("Username")
            email = st.text_input("Email")
            first_name = st.text_input("First Name")
            last_name = st.text_input("Last Name")
        
        with col2:
            password = st.text_input("Password", type="password")
            password_confirm = st.text_input("Confirm Password", type="password")
            role = st.selectbox("Role", ["employee", "scrum_master", "admin"])
            department = st.text_input("Department")
        
        submit_button = st.form_submit_button("Register")
        
        if submit_button:
            if password == password_confirm:
                data = make_api_request("/auth/register/", method='POST', data={
                    'username': username,
                    'email': email,
                    'first_name': first_name,
                    'last_name': last_name,
                    'password': password,
                    'password_confirm': password_confirm,
                    'role': role,
                    'department': department
                })
                
                if data:
                    st.success("Registration successful! Please login.")
            else:
                st.error("Passwords do not match")

def dashboard_page():
    """Main dashboard page"""
    st.title(f"📊 Dashboard - Welcome {st.session_state.user.get('first_name', 'User')}")
    
    # Get dashboard data
    dashboard_data = make_api_request("/analytics/dashboard/")
    
    if dashboard_data:
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="Total Tasks",
                value=dashboard_data['user_metrics']['total_tasks']
            )
        
        with col2:
            st.metric(
                label="Completed Tasks",
                value=dashboard_data['user_metrics']['completed_tasks']
            )
        
        with col3:
            st.metric(
                label="Overdue Tasks",
                value=dashboard_data['user_metrics']['overdue_tasks']
            )
        
        with col4:
            st.metric(
                label="Completion Rate",
                value=f"{dashboard_data['user_metrics']['completion_rate']}%"
            )
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            # Task status pie chart
            task_data = {
                'Completed': dashboard_data['user_metrics']['completed_tasks'],
                'In Progress': dashboard_data['user_metrics']['total_tasks'] - dashboard_data['user_metrics']['completed_tasks'],
                'Overdue': dashboard_data['user_metrics']['overdue_tasks']
            }
            
            fig = px.pie(
                values=list(task_data.values()),
                names=list(task_data.keys()),
                title="Task Status Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Team metrics
            team_data = {
                'Team Total': dashboard_data['team_metrics']['total_tasks'],
                'Team Completed': dashboard_data['team_metrics']['completed_tasks']
            }
            
            fig = px.bar(
                x=list(team_data.keys()),
                y=list(team_data.values()),
                title="Team Performance"
            )
            st.plotly_chart(fig, use_container_width=True)

def tasks_page():
    """Tasks management page"""
    st.title("📋 Task Management")
    
    # Get tasks
    tasks_data = make_api_request("/tasks/tasks/")
    
    if tasks_data:
        # Create tasks DataFrame
        tasks_df = pd.DataFrame(tasks_data['results'] if 'results' in tasks_data else tasks_data)
        
        if not tasks_df.empty:
            # Filters
            col1, col2, col3 = st.columns(3)
            
            with col1:
                status_filter = st.selectbox("Filter by Status", ["All"] + list(tasks_df['status'].unique()))
            
            with col2:
                priority_filter = st.selectbox("Filter by Priority", ["All"] + list(tasks_df['priority'].unique()))
            
            with col3:
                project_filter = st.selectbox("Filter by Project", ["All"] + list(tasks_df['project'].unique()))
            
            # Apply filters
            filtered_df = tasks_df.copy()
            
            if status_filter != "All":
                filtered_df = filtered_df[filtered_df['status'] == status_filter]
            
            if priority_filter != "All":
                filtered_df = filtered_df[filtered_df['priority'] == priority_filter]
            
            if project_filter != "All":
                filtered_df = filtered_df[filtered_df['project'] == project_filter]
            
            # Display tasks
            st.dataframe(
                filtered_df[['title', 'status', 'priority', 'assigned_to', 'due_date']],
                use_container_width=True
            )
            
            # Task creation form
            with st.expander("Create New Task"):
                with st.form("create_task_form"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        title = st.text_input("Task Title")
                        description = st.text_area("Description")
                        priority = st.selectbox("Priority", ["low", "medium", "high", "urgent"])
                    
                    with col2:
                        category = st.selectbox("Category", ["new_development", "modification", "bug_fix", "feature_request"])
                        due_date = st.date_input("Due Date")
                        estimated_hours = st.number_input("Estimated Hours", min_value=0.0, step=0.5)
                    
                    submit_button = st.form_submit_button("Create Task")
                    
                    if submit_button:
                        # Get projects for the user
                        projects_data = make_api_request("/tasks/projects/")
                        if projects_data and projects_data.get('results'):
                            project_id = projects_data['results'][0]['id']  # Use first project for now
                            
                            task_data = make_api_request("/tasks/tasks/", method='POST', data={
                                'title': title,
                                'description': description,
                                'project': project_id,
                                'priority': priority,
                                'category': category,
                                'due_date': due_date.isoformat() if due_date else None,
                                'estimated_hours': estimated_hours
                            })
                            
                            if task_data:
                                st.success("Task created successfully!")
                                st.rerun()
        else:
            st.info("No tasks found. Create your first task!")

def analytics_page():
    """Analytics page"""
    st.title("📈 Analytics & Insights")
    
    # Get analytics data
    analytics_data = make_api_request("/analytics/dashboard/")
    
    if analytics_data:
        # Productivity metrics
        st.subheader("Productivity Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Time-based productivity chart
            dates = pd.date_range(start=datetime.now() - timedelta(days=30), end=datetime.now(), freq='D')
            productivity_data = pd.DataFrame({
                'Date': dates,
                'Tasks Completed': [2, 3, 1, 4, 2, 3, 5, 2, 1, 3, 4, 2, 3, 1, 4, 2, 3, 5, 2, 1, 3, 4, 2, 3, 1, 4, 2, 3, 5, 2]  # Sample data
            })
            
            fig = px.line(productivity_data, x='Date', y='Tasks Completed', title='Daily Task Completion')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Priority distribution
            priority_data = {'High': 5, 'Medium': 8, 'Low': 3, 'Urgent': 2}
            fig = px.bar(
                x=list(priority_data.keys()),
                y=list(priority_data.values()),
                title="Tasks by Priority"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Behavioral insights
        st.subheader("Behavioral Insights")
        insights = analytics_data.get('recent_insights', [])
        
        if insights:
            for insight in insights:
                with st.expander(f"💡 {insight['title']}"):
                    st.write(insight['description'])
                    st.write(f"**Confidence Score:** {insight['confidence_score']:.2f}")
        else:
            st.info("No behavioral insights available yet.")

def main():
    """Main application"""
    # Sidebar navigation
    with st.sidebar:
        st.title("📋 Task Management Platform")
        
        if st.session_state.authenticated:
            st.write(f"Welcome, {st.session_state.user.get('first_name', 'User')}!")
            st.write(f"Role: {st.session_state.user.get('role', 'employee').title()}")
            
            if st.button("Logout"):
                make_api_request("/auth/logout/", method='POST')
                st.session_state.authenticated = False
                st.session_state.token = None
                st.session_state.user = None
                st.rerun()
            
            st.divider()
            
            # Navigation
            page = st.selectbox(
                "Navigate to:",
                ["Dashboard", "Tasks", "Analytics"]
            )
        else:
            page = st.selectbox(
                "Choose an option:",
                ["Login", "Register"]
            )
    
    # Main content
    if not st.session_state.authenticated:
        if page == "Login":
            login_page()
        elif page == "Register":
            register_page()
    else:
        if page == "Dashboard":
            dashboard_page()
        elif page == "Tasks":
            tasks_page()
        elif page == "Analytics":
            analytics_page()

if __name__ == "__main__":
    main()


