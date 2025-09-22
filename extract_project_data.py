import pandas as pd
import json
import os

def extract_project_specification(file_path):
    """Extract project specification from Excel file"""
    try:
        # Read the Excel file
        df = pd.read_excel(file_path, sheet_name='Sheet1')
        
        # Initialize project data structure
        project_data = {
            "project_name": "",
            "problem_statement": "",
            "project_objective": "",
            "requirements": [],
            "features": [],
            "user_management": [],
            "task_features": [],
            "development_status": {}
        }
        
        # Extract project information
        for idx, row in df.iterrows():
            col1 = str(row.iloc[1]) if pd.notna(row.iloc[1]) else ""
            col2 = str(row.iloc[2]) if pd.notna(row.iloc[2]) else ""
            col3 = str(row.iloc[3]) if pd.notna(row.iloc[3]) else ""
            col4 = str(row.iloc[4]) if pd.notna(row.iloc[4]) else ""
            
            # Extract project name
            if "Project Name" in col1:
                project_data["project_name"] = col2
            
            # Extract problem statement
            elif "Problem Statement" in col1:
                project_data["problem_statement"] = col2
            
            # Extract project objective
            elif "Project Objective" in col1:
                project_data["project_objective"] = col2
            
            # Extract requirements
            elif "Requirement" in col1:
                if col2 and col2 != "nan":
                    project_data["requirements"].append(col2)
            
            # Extract user management features
            elif "User Management" in col1 or "User Registration" in col2 or "Profile Management" in col2 or "Access" in col2:
                if col2 and col2 != "nan":
                    feature = {
                        "name": col2,
                        "description": col3 if col3 != "nan" else "",
                        "status": col4 if col4 != "nan" else "Not_Started"
                    }
                    project_data["user_management"].append(feature)
            
            # Extract task features
            elif "Task" in col1 or "Task" in col2:
                if col2 and col2 != "nan":
                    feature = {
                        "name": col2,
                        "description": col3 if col3 != "nan" else "",
                        "status": col4 if col4 != "nan" else "Not_Started"
                    }
                    project_data["task_features"].append(feature)
            
            # Extract other features
            elif col2 and col2 != "nan" and col2 not in ["App Development Status", "Not_Started"]:
                if any(keyword in col2.lower() for keyword in ["dashboard", "analytics", "insight", "report", "notification"]):
                    feature = {
                        "name": col2,
                        "description": col3 if col3 != "nan" else "",
                        "status": col4 if col4 != "nan" else "Not_Started"
                    }
                    project_data["features"].append(feature)
        
        # Clean up the data
        project_data["requirements"] = [req for req in project_data["requirements"] if req and req != "nan"]
        
        return project_data
        
    except Exception as e:
        print(f"Error extracting project data: {e}")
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
    """Print a summary of the project"""
    print("=" * 60)
    print("PROJECT SPECIFICATION SUMMARY")
    print("=" * 60)
    
    print(f"\nProject Name: {project_data['project_name']}")
    
    print(f"\nProblem Statement:")
    print("-" * 40)
    print(project_data['problem_statement'])
    
    print(f"\nProject Objective:")
    print("-" * 40)
    print(project_data['project_objective'])
    
    print(f"\nRequirements:")
    print("-" * 40)
    for i, req in enumerate(project_data['requirements'], 1):
        print(f"{i}. {req}")
    
    print(f"\nUser Management Features:")
    print("-" * 40)
    for feature in project_data['user_management']:
        print(f"• {feature['name']}")
        if feature['description']:
            print(f"  Description: {feature['description']}")
        print(f"  Status: {feature['status']}")
        print()
    
    print(f"\nTask Features:")
    print("-" * 40)
    for feature in project_data['task_features']:
        print(f"• {feature['name']}")
        if feature['description']:
            print(f"  Description: {feature['description']}")
        print(f"  Status: {feature['status']}")
        print()
    
    print(f"\nAdditional Features:")
    print("-" * 40)
    for feature in project_data['features']:
        print(f"• {feature['name']}")
        if feature['description']:
            print(f"  Description: {feature['description']}")
        print(f"  Status: {feature['status']}")
        print()

if __name__ == "__main__":
    file_path = "Project.xlsx"
    if os.path.exists(file_path):
        project_data = extract_project_specification(file_path)
        if project_data:
            print_project_summary(project_data)
            save_project_data(project_data)
    else:
        print(f"File {file_path} not found!")

