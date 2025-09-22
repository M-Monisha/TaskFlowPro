import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import os

class TaskManagementAnalyzer:
    """Analyzer for task management data"""
    
    def __init__(self, excel_file_path):
        self.excel_file_path = excel_file_path
        self.project_data = None
        self.analysis_results = {}
        
    def load_project_data(self):
        """Load project data from Excel file"""
        try:
            # Read the Excel file
            df = pd.read_excel(self.excel_file_path, sheet_name='Sheet1')
            
            # Extract project information
            project_info = {
                'name': 'Behavior-Driven Task Management Platform',
                'problem_statement': '',
                'objective': '',
                'features': [],
                'requirements': []
            }
            
            # Parse the data to extract project details
            for idx, row in df.iterrows():
                col1 = str(row.iloc[1]) if pd.notna(row.iloc[1]) else ""
                col2 = str(row.iloc[2]) if pd.notna(row.iloc[2]) else ""
                col3 = str(row.iloc[3]) if pd.notna(row.iloc[3]) else ""
                col4 = str(row.iloc[4]) if pd.notna(row.iloc[4]) else ""
                
                if "Problem Statement" in col1:
                    project_info['problem_statement'] = col2
                elif "Project Objective" in col1:
                    project_info['objective'] = col2
                elif col2 and col2 != "nan" and "App Development Status" not in col2:
                    feature = {
                        'name': col2,
                        'description': col3 if col3 != "nan" else "",
                        'status': col4 if col4 != "nan" else "Not_Started"
                    }
                    project_info['features'].append(feature)
            
            self.project_data = project_info
            return True
            
        except Exception as e:
            print(f"Error loading project data: {e}")
            return False
    
    def analyze_project_complexity(self):
        """Analyze project complexity based on features and requirements"""
        if not self.project_data:
            return None
        
        features = self.project_data['features']
        
        # Categorize features
        feature_categories = {
            'user_management': 0,
            'task_management': 0,
            'analytics': 0,
            'collaboration': 0,
            'other': 0
        }
        
        for feature in features:
            name = feature['name'].lower()
            if any(keyword in name for keyword in ['user', 'registration', 'profile', 'access', 'login']):
                feature_categories['user_management'] += 1
            elif any(keyword in name for keyword in ['task', 'creation', 'deadline', 'notification', 'status']):
                feature_categories['task_management'] += 1
            elif any(keyword in name for keyword in ['dashboard', 'analytics', 'monitor', 'metric', 'progress']):
                feature_categories['analytics'] += 1
            elif any(keyword in name for keyword in ['collaboration', 'team', 'share', 'comment']):
                feature_categories['collaboration'] += 1
            else:
                feature_categories['other'] += 1
        
        # Calculate complexity score
        total_features = len(features)
        complexity_score = (total_features * 0.3) + (feature_categories['analytics'] * 0.4) + (feature_categories['user_management'] * 0.3)
        
        self.analysis_results['complexity'] = {
            'total_features': total_features,
            'feature_categories': feature_categories,
            'complexity_score': complexity_score,
            'complexity_level': 'High' if complexity_score > 15 else 'Medium' if complexity_score > 8 else 'Low'
        }
        
        return self.analysis_results['complexity']
    
    def generate_development_timeline(self):
        """Generate estimated development timeline"""
        if not self.analysis_results.get('complexity'):
            return None
        
        complexity = self.analysis_results['complexity']
        total_features = complexity['total_features']
        
        # Estimate development phases
        phases = {
            'Planning & Setup': 2,  # weeks
            'User Management': 3,
            'Task Management': 4,
            'Analytics & Reporting': 3,
            'Testing & Deployment': 2,
            'Documentation': 1
        }
        
        # Adjust based on complexity
        if complexity['complexity_level'] == 'High':
            for phase in phases:
                phases[phase] = int(phases[phase] * 1.5)
        elif complexity['complexity_level'] == 'Low':
            for phase in phases:
                phases[phase] = int(phases[phase] * 0.8)
        
        total_weeks = sum(phases.values())
        
        self.analysis_results['timeline'] = {
            'phases': phases,
            'total_weeks': total_weeks,
            'estimated_months': round(total_weeks / 4, 1)
        }
        
        return self.analysis_results['timeline']
    
    def analyze_technical_requirements(self):
        """Analyze technical requirements and recommendations"""
        if not self.project_data:
            return None
        
        # Technology stack recommendations
        tech_stack = {
            'frontend': {
                'framework': 'React.js',
                'reasoning': 'Modern, component-based UI framework with excellent ecosystem',
                'alternatives': ['Vue.js', 'Angular']
            },
            'backend': {
                'framework': 'Django (Python)',
                'reasoning': 'Rapid development, built-in admin, excellent for data-heavy applications',
                'alternatives': ['Node.js/Express', 'Spring Boot (Java)']
            },
            'database': {
                'primary': 'PostgreSQL',
                'reasoning': 'Robust, supports complex queries and analytics',
                'alternatives': ['MySQL', 'MongoDB']
            },
            'deployment': {
                'platform': 'AWS/Heroku',
                'reasoning': 'Scalable, managed services, good for rapid deployment',
                'alternatives': ['DigitalOcean', 'Google Cloud']
            }
        }
        
        # Infrastructure requirements
        infrastructure = {
            'servers': '2-3 (Web, Database, Analytics)',
            'storage': '50GB+ (for file attachments and analytics data)',
            'monitoring': 'Application monitoring, error tracking, performance metrics',
            'security': 'SSL certificates, authentication, data encryption'
        }
        
        self.analysis_results['technical'] = {
            'tech_stack': tech_stack,
            'infrastructure': infrastructure,
            'estimated_cost': '$200-500/month (depending on scale)'
        }
        
        return self.analysis_results['technical']
    
    def generate_risk_assessment(self):
        """Generate risk assessment for the project"""
        risks = [
            {
                'risk': 'Complex Analytics Requirements',
                'probability': 'Medium',
                'impact': 'High',
                'mitigation': 'Start with basic analytics, iterate based on user feedback'
            },
            {
                'risk': 'User Adoption',
                'probability': 'Medium',
                'impact': 'High',
                'mitigation': 'Focus on user experience, conduct user testing early'
            },
            {
                'risk': 'Data Privacy & Security',
                'probability': 'Low',
                'impact': 'High',
                'mitigation': 'Implement security best practices, regular audits'
            },
            {
                'risk': 'Performance with Large Datasets',
                'probability': 'Medium',
                'impact': 'Medium',
                'mitigation': 'Implement caching, database optimization, pagination'
            },
            {
                'risk': 'Integration Complexity',
                'probability': 'Low',
                'impact': 'Medium',
                'mitigation': 'Use well-documented APIs, plan integration early'
            }
        ]
        
        self.analysis_results['risks'] = risks
        return risks
    
    def create_visualizations(self):
        """Create visualizations for the analysis"""
        if not self.analysis_results:
            return None
        
        # Create output directory
        os.makedirs('analysis_output', exist_ok=True)
        
        # Feature categories pie chart
        if 'complexity' in self.analysis_results:
            categories = self.analysis_results['complexity']['feature_categories']
            
            fig = px.pie(
                values=list(categories.values()),
                names=list(categories.keys()),
                title="Feature Distribution by Category"
            )
            fig.write_html('analysis_output/feature_categories.html')
        
        # Development timeline Gantt chart
        if 'timeline' in self.analysis_results:
            phases = self.analysis_results['timeline']['phases']
            
            # Create Gantt chart data
            start_date = datetime.now()
            gantt_data = []
            current_date = start_date
            
            for phase, weeks in phases.items():
                gantt_data.append({
                    'Task': phase,
                    'Start': current_date,
                    'Finish': current_date + timedelta(weeks=weeks),
                    'Duration': weeks
                })
                current_date += timedelta(weeks=weeks)
            
            fig = px.timeline(
                gantt_data,
                x_start="Start",
                x_end="Finish",
                y="Task",
                title="Project Development Timeline"
            )
            fig.write_html('analysis_output/development_timeline.html')
        
        # Risk assessment matrix
        if 'risks' in self.analysis_results:
            risks = self.analysis_results['risks']
            
            # Create risk matrix data
            risk_data = []
            for risk in risks:
                prob_map = {'Low': 1, 'Medium': 2, 'High': 3}
                impact_map = {'Low': 1, 'Medium': 2, 'High': 3}
                
                risk_data.append({
                    'Risk': risk['risk'],
                    'Probability': prob_map[risk['probability']],
                    'Impact': impact_map[risk['impact']],
                    'Mitigation': risk['mitigation']
                })
            
            fig = px.scatter(
                risk_data,
                x='Probability',
                y='Impact',
                text='Risk',
                title='Risk Assessment Matrix'
            )
            fig.update_traces(textposition="top center")
            fig.write_html('analysis_output/risk_assessment.html')
    
    def generate_report(self):
        """Generate comprehensive analysis report"""
        if not self.analysis_results:
            return None
        
        report = {
            'project_name': self.project_data['name'] if self.project_data else 'Task Management Platform',
            'analysis_date': datetime.now().isoformat(),
            'summary': {
                'total_features': self.analysis_results.get('complexity', {}).get('total_features', 0),
                'complexity_level': self.analysis_results.get('complexity', {}).get('complexity_level', 'Unknown'),
                'estimated_duration': f"{self.analysis_results.get('timeline', {}).get('estimated_months', 0)} months",
                'total_risks': len(self.analysis_results.get('risks', []))
            },
            'detailed_analysis': self.analysis_results
        }
        
        # Save report to JSON
        with open('analysis_output/project_analysis_report.json', 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        return report
    
    def run_full_analysis(self):
        """Run complete analysis"""
        print("Starting project analysis...")
        
        # Load data
        if not self.load_project_data():
            print("Failed to load project data")
            return False
        
        print("✓ Project data loaded")
        
        # Run analyses
        self.analyze_project_complexity()
        print("✓ Complexity analysis completed")
        
        self.generate_development_timeline()
        print("✓ Development timeline generated")
        
        self.analyze_technical_requirements()
        print("✓ Technical requirements analyzed")
        
        self.generate_risk_assessment()
        print("✓ Risk assessment completed")
        
        # Generate visualizations
        self.create_visualizations()
        print("✓ Visualizations created")
        
        # Generate report
        report = self.generate_report()
        print("✓ Analysis report generated")
        
        print(f"\nAnalysis complete! Results saved in 'analysis_output' directory.")
        return report

def main():
    """Main function to run the analysis"""
    excel_file = "Project.xlsx"
    
    if not os.path.exists(excel_file):
        print(f"Excel file '{excel_file}' not found!")
        return
    
    analyzer = TaskManagementAnalyzer(excel_file)
    report = analyzer.run_full_analysis()
    
    if report:
        print("\n" + "="*50)
        print("ANALYSIS SUMMARY")
        print("="*50)
        print(f"Project: {report['project_name']}")
        print(f"Total Features: {report['summary']['total_features']}")
        print(f"Complexity Level: {report['summary']['complexity_level']}")
        print(f"Estimated Duration: {report['summary']['estimated_duration']}")
        print(f"Total Risks Identified: {report['summary']['total_risks']}")
        print("="*50)

if __name__ == "__main__":
    main()


