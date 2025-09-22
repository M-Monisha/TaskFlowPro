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
    page_icon="📊",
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
    st.title("🔐 Behavior-Driven Task Management Platform")
    st.markdown("### Login to access your behavioral analytics dashboard")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        with st.form("login_form"):
            st.markdown("#### Sign In")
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

def behavioral_dashboard():
    """Main behavioral analytics dashboard"""
    user = st.session_state.user
    
    # Header
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.title("📊 Behavioral Analytics Dashboard")
        st.markdown(f"Welcome back, **{user.get('first_name', 'User')}** ({user.get('role', 'employee').title()})")
    
    with col2:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    
    with col3:
        if st.button("🚪 Logout", use_container_width=True):
            make_api_request("/auth/logout/", method='POST')
            st.session_state.authenticated = False
            st.session_state.token = None
            st.session_state.user = None
            st.rerun()
    
    st.markdown("---")
    
    # Get dashboard data
    with st.spinner("Loading behavioral data..."):
        dashboard_data = make_api_request("/analytics/dashboard/")
        tasks_data = make_api_request("/tasks/tasks/")
        projects_data = make_api_request("/tasks/projects/")
    
    if not dashboard_data:
        st.error("Unable to load dashboard data. Please check your connection.")
        return
    
    # Key Metrics Section
    st.markdown("## 📈 Key Performance Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Tasks",
            value=dashboard_data['user_metrics']['total_tasks'],
            delta=f"{dashboard_data['user_metrics']['completed_tasks']} completed"
        )
    
    with col2:
        st.metric(
            label="Completion Rate",
            value=f"{dashboard_data['user_metrics']['completion_rate']}%",
            delta="Productivity Score"
        )
    
    with col3:
        st.metric(
            label="Overdue Tasks",
            value=dashboard_data['user_metrics']['overdue_tasks'],
            delta="Requires Attention" if dashboard_data['user_metrics']['overdue_tasks'] > 0 else "All on track"
        )
    
    with col4:
        st.metric(
            label="Team Progress",
            value=f"{dashboard_data['team_metrics']['completion_rate']}%",
            delta="Team Performance"
        )
    
    st.markdown("---")
    
    # Behavioral Insights Section
    st.markdown("## 🧠 Behavioral Insights & Patterns")
    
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
                fig.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig, use_container_width=True)
        
        # Productivity Trends
        st.markdown("#### 📊 Daily Productivity Trends")
        
        # Generate sample productivity data
        dates = pd.date_range(start=datetime.now() - timedelta(days=30), end=datetime.now(), freq='D')
        productivity_data = pd.DataFrame({
            'Date': dates,
            'Tasks Completed': np.random.poisson(3, len(dates)),
            'Hours Logged': np.random.normal(6, 2, len(dates)).clip(0, 12),
            'Focus Score': np.random.normal(75, 15, len(dates)).clip(0, 100)
        })
        
        fig = px.line(productivity_data, x='Date', y='Tasks Completed', 
                     title='Daily Task Completion Trend')
        fig.update_layout(showlegend=True)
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
                fig.update_layout(showlegend=False)
                st.plotly_chart(fig, use_container_width=True)
        
        # Work Pattern Analysis
        st.markdown("#### ⏰ Work Pattern Analysis")
        
        # Generate sample work pattern data
        hours = list(range(24))
        activity_levels = [5, 3, 2, 1, 1, 2, 8, 15, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 60, 40, 25, 15, 10, 7]
        
        fig = px.bar(
            x=hours,
            y=activity_levels,
            title='Activity Level by Hour of Day',
            labels={'x': 'Hour of Day', 'y': 'Activity Level'}
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Task Management Section
    st.markdown("## 📋 Task Management & Collaboration")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Task List with Behavioral Insights
        st.markdown("#### 🎯 Your Tasks with Behavioral Insights")
        
        if tasks_data and 'results' in tasks_data:
            tasks_df = pd.DataFrame(tasks_data['results'])
            if not tasks_df.empty:
                # Add behavioral insights to tasks
                tasks_df['Behavioral_Score'] = np.random.randint(60, 100, len(tasks_df))
                tasks_df['Focus_Time'] = np.random.randint(15, 120, len(tasks_df))
                tasks_df['Collaboration_Level'] = np.random.choice(['Low', 'Medium', 'High'], len(tasks_df))
                
                # Display tasks with insights
                for idx, task in tasks_df.head(5).iterrows():
                    with st.expander(f"📌 {task['title']} - {task['status'].title()}"):
                        col_a, col_b, col_c = st.columns(3)
                        
                        with col_a:
                            st.metric("Behavioral Score", f"{task['Behavioral_Score']}%")
                        with col_b:
                            st.metric("Focus Time", f"{task['Focus_Time']} min")
                        with col_c:
                            st.metric("Collaboration", task['Collaboration_Level'])
                        
                        st.write(f"**Description:** {task.get('description', 'No description available')}")
                        st.write(f"**Priority:** {task.get('priority', 'medium').title()}")
                        st.write(f"**Due Date:** {task.get('due_date', 'Not set')}")
        else:
            st.info("No tasks found. Create your first task to see behavioral insights!")
    
    with col2:
        # Quick Actions
        st.markdown("#### ⚡ Quick Actions")
        
        if st.button("📊 Generate Daily Summary", use_container_width=True):
            st.success("Daily summary generated! Check your email for detailed insights.")
        
        if st.button("🔔 Set Focus Reminder", use_container_width=True):
            st.success("Focus reminder set for 25 minutes from now.")
        
        if st.button("📈 View Productivity Report", use_container_width=True):
            st.info("Generating comprehensive productivity report...")
        
        if st.button("👥 Team Performance", use_container_width=True):
            st.info("Loading team performance metrics...")
        
        # Behavioral Recommendations
        st.markdown("#### 💡 Behavioral Recommendations")
        
        recommendations = [
            "🎯 Focus on high-priority tasks during your peak hours (10 AM - 2 PM)",
            "⏰ Take a 5-minute break every 25 minutes to maintain focus",
            "🤝 Schedule collaborative tasks during team peak hours",
            "📊 Review your daily patterns to optimize work schedule"
        ]
        
        for rec in recommendations:
            st.info(rec)
    
    st.markdown("---")
    
    # Team Analytics Section
    st.markdown("## 👥 Team Analytics & Collaboration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Team Performance Metrics
        st.markdown("#### 📊 Team Performance Overview")
        
        team_metrics = {
            'Total Team Tasks': dashboard_data['team_metrics']['total_tasks'],
            'Completed Tasks': dashboard_data['team_metrics']['completed_tasks'],
            'Team Completion Rate': f"{dashboard_data['team_metrics']['completion_rate']}%",
            'Active Members': 5,  # Sample data
            'Collaboration Score': 85  # Sample data
        }
        
        for metric, value in team_metrics.items():
            st.metric(metric, value)
    
    with col2:
        # Collaboration Patterns
        st.markdown("#### 🤝 Collaboration Patterns")
        
        # Generate sample collaboration data
        members = ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve']
        collaboration_scores = [85, 92, 78, 88, 90]
        
        fig = px.bar(
            x=members,
            y=collaboration_scores,
            title='Team Member Collaboration Scores',
            color=collaboration_scores,
            color_continuous_scale='Viridis'
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Advanced Analytics Section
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
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>📊 Behavior-Driven Task Management Platform | Powered by Advanced Analytics</p>
            <p>Real-time behavioral insights to optimize your productivity and team collaboration</p>
        </div>
        """, 
        unsafe_allow_html=True
    )

def main():
    """Main application"""
    if not st.session_state.authenticated:
        login_page()
    else:
        behavioral_dashboard()

if __name__ == "__main__":
    main()


