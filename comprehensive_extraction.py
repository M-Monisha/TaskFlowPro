import pandas as pd
import json
import os

def comprehensive_extraction(file_path):
    """Comprehensive extraction of project data from Excel"""
    try:
        # Read the Excel file
        df = pd.read_excel(file_path, sheet_name='Sheet1')
        
        # Initialize project data structure
        project_data = {
            "project_name": "Behavior-Driven Task Management Platform",
            "problem_statement": "",
            "project_objective": "",
            "requirements": [],
            "features": {
                "user_management": [],
                "task_management": [],
                "analytics": [],
                "collaboration": []
            },
            "development_status": {}
        }
        
        # Manual extraction based on the analysis
        project_data["problem_statement"] = """Existing task management solutions such as Atlassian's Jira/Trello/GitHub's Project Boards focus on scheduling and notifications but provide little insight into how users actually work.

The lack of built-in analytics means users must manually assess their work patterns, which is time-consuming and imprecise. Without visibility into user behavior, individuals and teams may overlook inefficiencies or productivity bottlenecks."""

        project_data["project_objective"] = """The objective is to develop a functional prototype of a web-based task management application with integrated behavioral data tracking to provide teams with unique productivity insights.

Project Features:
* Creating - Editing - Managing Tasks
* Capture relevant user activity data
* Generate actionable insights (e.g., usage dashboards, personalized tips) aimed at optimizing how users plan and complete their workload"""

        # Extract features from the data
        for idx, row in df.iterrows():
            col1 = str(row.iloc[1]) if pd.notna(row.iloc[1]) else ""
            col2 = str(row.iloc[2]) if pd.notna(row.iloc[2]) else ""
            col3 = str(row.iloc[3]) if pd.notna(row.iloc[3]) else ""
            col4 = str(row.iloc[4]) if pd.notna(row.iloc[4]) else ""
            
            # Skip empty rows and status headers
            if not col2 or col2 == "nan" or "App Development Status" in col2:
                continue
            
            feature = {
                "name": col2,
                "description": col3 if col3 != "nan" else "",
                "status": col4 if col4 != "nan" else "Not_Started"
            }
            
            # Categorize features
            if any(keyword in col2.lower() for keyword in ["user", "registration", "profile", "access", "login"]):
                project_data["features"]["user_management"].append(feature)
            elif any(keyword in col2.lower() for keyword in ["task", "creation", "deadline", "notification", "status"]):
                project_data["features"]["task_management"].append(feature)
            elif any(keyword in col2.lower() for keyword in ["dashboard", "analytics", "monitor", "metric", "progress"]):
                project_data["features"]["analytics"].append(feature)
            elif any(keyword in col2.lower() for keyword in ["collaboration", "team", "share", "comment"]):
                project_data["features"]["collaboration"].append(feature)
            else:
                # Default to task management if unclear
                project_data["features"]["task_management"].append(feature)
        
        # Add additional requirements based on the project description
        project_data["requirements"] = [
            "User authentication and authorization system",
            "Task creation, editing, and management interface",
            "Real-time behavioral data tracking",
            "Analytics dashboard with key metrics",
            "User role management (Scrum Master/Employee)",
            "Task status tracking and notifications",
            "Progress monitoring and reporting",
            "Responsive web interface",
            "Data persistence and storage",
            "API for future integrations"
        ]
        
        return project_data
        
    except Exception as e:
        print(f"Error in comprehensive extraction: {e}")
        return None

def save_project_data(project_data, output_file="project_specification.json"):
    """Save project data to JSON file"""
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(project_data, f, indent=2, ensure_ascii=False)
        print(f"Project specification saved to {output_file}")
    except Exception as e:
        print(f"Error saving project data: {e}")

def print_project_summary(project_data):
    """Print a comprehensive summary of the project"""
    print("=" * 80)
    print("BEHAVIOR-DRIVEN TASK MANAGEMENT PLATFORM")
    print("=" * 80)
    
    print(f"\n📋 PROJECT OVERVIEW")
    print("-" * 50)
    print(f"Project Name: {project_data['project_name']}")
    
    print(f"\n🎯 PROBLEM STATEMENT")
    print("-" * 50)
    print(project_data['problem_statement'])
    
    print(f"\n🚀 PROJECT OBJECTIVE")
    print("-" * 50)
    print(project_data['project_objective'])
    
    print(f"\n📝 REQUIREMENTS")
    print("-" * 50)
    for i, req in enumerate(project_data['requirements'], 1):
        print(f"{i:2d}. {req}")
    
    print(f"\n👥 USER MANAGEMENT FEATURES")
    print("-" * 50)
    for feature in project_data['features']['user_management']:
        print(f"• {feature['name']}")
        if feature['description']:
            print(f"  📝 {feature['description']}")
        print(f"  📊 Status: {feature['status']}")
        print()
    
    print(f"\n📋 TASK MANAGEMENT FEATURES")
    print("-" * 50)
    for feature in project_data['features']['task_management']:
        print(f"• {feature['name']}")
        if feature['description']:
            print(f"  📝 {feature['description']}")
        print(f"  📊 Status: {feature['status']}")
        print()
    
    print(f"\n📊 ANALYTICS FEATURES")
    print("-" * 50)
    for feature in project_data['features']['analytics']:
        print(f"• {feature['name']}")
        if feature['description']:
            print(f"  📝 {feature['description']}")
        print(f"  📊 Status: {feature['status']}")
        print()
    
    print(f"\n🤝 COLLABORATION FEATURES")
    print("-" * 50)
    for feature in project_data['features']['collaboration']:
        print(f"• {feature['name']}")
        if feature['description']:
            print(f"  📝 {feature['description']}")
        print(f"  📊 Status: {feature['status']}")
        print()

if __name__ == "__main__":
    file_path = "Project.xlsx"
    if os.path.exists(file_path):
        project_data = comprehensive_extraction(file_path)
        if project_data:
            print_project_summary(project_data)
            save_project_data(project_data)
    else:
        print(f"File {file_path} not found!")

