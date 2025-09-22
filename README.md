<<<<<<< HEAD
# Behavior-Driven Task Management Platform

A comprehensive task management application with integrated behavioral analytics, built based on the project specifications from the Excel file analysis.

## 🎯 Project Overview

This project implements a behavior-driven task management platform that goes beyond traditional task management by providing insights into user work patterns and productivity metrics. The platform addresses the gap in existing solutions like Jira, Trello, and GitHub Project Boards by offering built-in analytics and behavioral insights.

## 🚀 Key Features

### User Management
- User registration and authentication
- Role-based access control (Scrum Master/Employee/Admin)
- Profile management with team assignments
- User activity tracking

### Task Management
- Task creation, editing, and management
- Task status tracking (To Do, In Progress, Review, Done)
- Priority and category management
- Due date tracking and notifications
- File attachments and comments
- Time logging and tracking

### Analytics & Insights
- Real-time dashboard with key metrics
- User productivity reports
- Team performance analytics
- Behavioral insights and patterns
- Custom reporting and data visualization

### Collaboration
- Team management and member assignment
- Task assignment and delegation
- Activity logs and audit trails
- Notification system

## 🛠️ Technology Stack

### Backend
- **Framework**: Django 4.2.7
- **API**: Django REST Framework
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: Token-based authentication
- **File Storage**: Local storage with WhiteNoise

### Frontend
- **Framework**: Streamlit (for web interface)
- **Visualization**: Plotly, Matplotlib, Seaborn
- **Data Processing**: Pandas, NumPy

### Development Tools
- **Version Control**: Git
- **API Documentation**: Django REST Framework browsable API
- **Testing**: Django Test Framework

## 📁 Project Structure

```
task_management_platform/
├── task_management_platform/     # Django project settings
├── users/                        # User management app
│   ├── models.py                # User, Team, UserActivity models
│   ├── views.py                 # User API views
│   ├── serializers.py           # User serializers
│   └── admin.py                 # Admin configuration
├── tasks/                       # Task management app
│   ├── models.py                # Task, Project, TimeLog models
│   ├── views.py                 # Task API views
│   ├── serializers.py           # Task serializers
│   └── admin.py                 # Admin configuration
├── analytics/                   # Analytics app
│   ├── models.py                # Analytics models
│   ├── views.py                 # Analytics API views
│   ├── serializers.py           # Analytics serializers
│   └── admin.py                 # Admin configuration
├── streamlit_app.py             # Streamlit web interface
├── data_analysis.py             # Data analysis and insights
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd task_management_platform
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up the database**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the Django development server**
   ```bash
   python manage.py runserver
   ```

6. **Run the Streamlit web interface** (in a new terminal)
   ```bash
   streamlit run streamlit_app.py
   ```

### Access Points
- **Django Admin**: http://localhost:8000/admin/
- **API Endpoints**: http://localhost:8000/api/
- **Streamlit App**: http://localhost:8501/

## 📊 Data Analysis

The project includes comprehensive data analysis capabilities:

### Excel Analysis
- Automatic extraction of project specifications from Excel files
- Feature categorization and complexity analysis
- Development timeline estimation
- Risk assessment and mitigation strategies

### Behavioral Analytics
- User activity tracking and analysis
- Productivity pattern recognition
- Team performance metrics
- Custom insights generation

### Run Analysis
```bash
python data_analysis.py
```

This will generate:
- Project complexity analysis
- Development timeline estimates
- Technical requirements assessment
- Risk analysis matrix
- Interactive visualizations

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout

### Users
- `GET /api/auth/users/` - List users
- `GET /api/auth/users/{id}/` - User details
- `GET /api/auth/dashboard/` - User dashboard

### Tasks
- `GET /api/tasks/tasks/` - List tasks
- `POST /api/tasks/tasks/` - Create task
- `GET /api/tasks/tasks/{id}/` - Task details
- `PUT /api/tasks/tasks/{id}/` - Update task
- `POST /api/tasks/tasks/{id}/assign/` - Assign task

### Projects
- `GET /api/tasks/projects/` - List projects
- `POST /api/tasks/projects/` - Create project
- `GET /api/tasks/projects/{id}/` - Project details

### Analytics
- `GET /api/analytics/dashboard/` - Analytics dashboard
- `GET /api/analytics/metrics/` - Dashboard metrics
- `POST /api/analytics/generate-productivity-report/` - Generate report

## 📈 Features Implementation Status

### ✅ Completed
- [x] Project structure and setup
- [x] Database models and migrations
- [x] API endpoints and serializers
- [x] User authentication and management
- [x] Task management system
- [x] Analytics framework
- [x] Streamlit web interface
- [x] Data analysis tools
- [x] Excel data extraction

### 🚧 In Progress
- [ ] Advanced analytics algorithms
- [ ] Real-time notifications
- [ ] Mobile responsiveness
- [ ] Advanced reporting features

### 📋 Planned
- [ ] Machine learning insights
- [ ] Advanced collaboration features
- [ ] Integration with external tools
- [ ] Performance optimization
- [ ] Comprehensive testing suite

## 🎨 Web Interface Features

The Streamlit application provides:

### Dashboard
- Real-time metrics and KPIs
- Task status distribution
- Team performance overview
- Recent activities feed

### Task Management
- Task creation and editing
- Status updates and assignments
- File attachments and comments
- Time tracking

### Analytics
- Productivity trends
- Behavioral insights
- Custom reports
- Data visualizations

## 🔒 Security Features

- Token-based authentication
- Role-based access control
- Data validation and sanitization
- Secure file upload handling
- Activity logging and audit trails

## 📊 Analytics Capabilities

### User Analytics
- Login patterns and frequency
- Task completion rates
- Time spent on different activities
- Productivity trends

### Team Analytics
- Team performance metrics
- Collaboration patterns
- Workload distribution
- Project progress tracking

### Behavioral Insights
- Work pattern recognition
- Productivity optimization suggestions
- Risk identification
- Performance recommendations

## 🚀 Deployment

### Development
```bash
python manage.py runserver
streamlit run streamlit_app.py
```

### Production
- Use PostgreSQL for production database
- Configure environment variables
- Set up static file serving
- Enable HTTPS and security headers
- Use a production WSGI server (Gunicorn)

## 📝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Support

For support and questions:
- Create an issue in the repository
- Check the documentation
- Review the API endpoints

## 🔮 Future Enhancements

- Machine learning-powered insights
- Advanced reporting and dashboards
- Mobile application
- Third-party integrations
- Advanced workflow automation
- Real-time collaboration features

---

**Built with ❤️ using Django, Streamlit, and modern web technologies**


=======
# TaskFlowPro
>>>>>>> 54121ad621268ac3967d296fdf8c975be442ec97
