import sqlite3
import hashlib
import random
import string
from datetime import datetime, timedelta
import os

def create_database():
    """Create SQLite database with all necessary tables"""
    
    # Create database directory if it doesn't exist
    if not os.path.exists('data'):
        os.makedirs('data')
    
    # Connect to database
    conn = sqlite3.connect('data/taskflow.db')
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            phone VARCHAR(20),
            password_hash VARCHAR(255) NOT NULL,
            first_name VARCHAR(50) NOT NULL,
            last_name VARCHAR(50) NOT NULL,
            role VARCHAR(20) DEFAULT 'employee',
            is_active BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP,
            profile_picture TEXT,
            date_of_birth DATE,
            address TEXT,
            occupation VARCHAR(100),
            department VARCHAR(100),
            emergency_contact VARCHAR(20),
            bio TEXT,
            skills TEXT,
            linkedin_url TEXT,
            github_url TEXT,
            city VARCHAR(100),
            state VARCHAR(100),
            country VARCHAR(100),
            postal_code VARCHAR(20)
        )
    ''')
    
    # Add new columns to existing users table if they don't exist
    new_columns = [
        'date_of_birth DATE',
        'address TEXT',
        'occupation VARCHAR(100)',
        'department VARCHAR(100)',
        'emergency_contact VARCHAR(20)',
        'bio TEXT',
        'skills TEXT',
        'linkedin_url TEXT',
        'github_url TEXT',
        'city VARCHAR(100)',
        'state VARCHAR(100)',
        'country VARCHAR(100)',
        'postal_code VARCHAR(20)'
    ]
    
    for column in new_columns:
        column_name = column.split()[0]
        try:
            cursor.execute(f'ALTER TABLE users ADD COLUMN {column}')
        except sqlite3.OperationalError:
            # Column already exists, ignore
            pass
    
    # Create Teams table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS teams (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            description TEXT,
            team_lead_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (team_lead_id) REFERENCES users (id)
        )
    ''')
    
    # Create Team Members table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS team_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            role VARCHAR(50) DEFAULT 'member',
            joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (team_id) REFERENCES teams (id),
            FOREIGN KEY (user_id) REFERENCES users (id),
            UNIQUE(team_id, user_id)
        )
    ''')
    
    # Create Projects table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            description TEXT,
            status VARCHAR(20) DEFAULT 'active',
            priority VARCHAR(20) DEFAULT 'medium',
            start_date DATE,
            end_date DATE,
            progress_percentage INTEGER DEFAULT 0,
            team_id INTEGER,
            created_by INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (team_id) REFERENCES teams (id),
            FOREIGN KEY (created_by) REFERENCES users (id)
        )
    ''')
    
    # Create Tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(200) NOT NULL,
            description TEXT,
            status VARCHAR(20) DEFAULT 'todo',
            priority VARCHAR(20) DEFAULT 'medium',
            category VARCHAR(50),
            estimated_hours DECIMAL(5,2),
            actual_hours DECIMAL(5,2) DEFAULT 0,
            due_date DATE,
            assigned_to INTEGER,
            project_id INTEGER,
            created_by INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (assigned_to) REFERENCES users (id),
            FOREIGN KEY (project_id) REFERENCES projects (id),
            FOREIGN KEY (created_by) REFERENCES users (id)
        )
    ''')
    
    # Create Task Comments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS task_comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            comment TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (task_id) REFERENCES tasks (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create Task Attachments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS task_attachments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            filename VARCHAR(255) NOT NULL,
            file_path TEXT NOT NULL,
            file_size INTEGER,
            file_type VARCHAR(50),
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (task_id) REFERENCES tasks (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create Time Logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS time_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            hours_logged DECIMAL(5,2) NOT NULL,
            description TEXT,
            log_date DATE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (task_id) REFERENCES tasks (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create OTP Codes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS otp_codes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            contact_info VARCHAR(100) NOT NULL,
            otp_code VARCHAR(10) NOT NULL,
            purpose VARCHAR(50) DEFAULT 'password_reset',
            expires_at TIMESTAMP NOT NULL,
            is_used BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Notifications table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title VARCHAR(200) NOT NULL,
            message TEXT NOT NULL,
            type VARCHAR(50) DEFAULT 'info',
            is_read BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create User Sessions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            token VARCHAR(255) UNIQUE NOT NULL,
            expires_at TIMESTAMP NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create User Activity Log table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_activity_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            activity_type VARCHAR(100) NOT NULL,
            details TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # Create indexes for better performance
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_users_username ON users(username)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_tasks_assigned_to ON tasks(assigned_to)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_tasks_project_id ON tasks(project_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_tasks_status ON tasks(status)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_otp_contact ON otp_codes(contact_info)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_otp_expires ON otp_codes(expires_at)')
    
    conn.commit()
    return conn

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def generate_otp():
    """Generate 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=6))

def insert_sample_data(conn):
    """Insert sample data for testing"""
    cursor = conn.cursor()
    
    # Sample users
    users_data = [
        ('admin', 'admin@taskflow.com', '+1234567890', 'admin123', 'Admin', 'User', 'admin'),
        ('demo', 'demo@taskflow.com', '+1234567891', 'demo123', 'Demo', 'User', 'employee'),
        ('john_doe', 'john@taskflow.com', '+1234567892', 'password123', 'John', 'Doe', 'manager'),
        ('jane_smith', 'jane@taskflow.com', '+1234567893', 'password123', 'Jane', 'Smith', 'employee'),
        ('bob_wilson', 'bob@taskflow.com', '+1234567894', 'password123', 'Bob', 'Wilson', 'employee')
    ]
    
    for user_data in users_data:
        username, email, phone, password, first_name, last_name, role = user_data
        password_hash = hash_password(password)
        
        cursor.execute('''
            INSERT OR IGNORE INTO users (username, email, phone, password_hash, first_name, last_name, role)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (username, email, phone, password_hash, first_name, last_name, role))
    
    # Sample teams
    teams_data = [
        ('Development Team', 'Main development team for web applications', 1),
        ('Design Team', 'UI/UX design and graphics team', 3),
        ('QA Team', 'Quality assurance and testing team', 2)
    ]
    
    for team_data in teams_data:
        cursor.execute('''
            INSERT OR IGNORE INTO teams (name, description, team_lead_id)
            VALUES (?, ?, ?)
        ''', team_data)
    
    # Sample projects
    projects_data = [
        ('TaskFlow Pro', 'Advanced task management platform', 'active', 'high', '2024-01-01', '2024-12-31', 75, 1, 1),
        ('Mobile App', 'Mobile application development', 'active', 'medium', '2024-02-01', '2024-10-31', 45, 1, 1),
        ('UI Redesign', 'Complete UI/UX redesign project', 'planning', 'medium', '2024-03-01', '2024-08-31', 20, 2, 3)
    ]
    
    for project_data in projects_data:
        cursor.execute('''
            INSERT OR IGNORE INTO projects (name, description, status, priority, start_date, end_date, progress_percentage, team_id, created_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', project_data)
    
    # Sample tasks
    tasks_data = [
        ('Setup Database', 'Create and configure the database schema', 'done', 'high', 'development', 8.0, 7.5, '2024-01-15', 1, 1, 1),
        ('User Authentication', 'Implement user login and registration', 'in_progress', 'high', 'development', 12.0, 6.0, '2024-01-20', 1, 1, 1),
        ('Dashboard Design', 'Design the main dashboard interface', 'todo', 'medium', 'design', 16.0, 0, '2024-01-25', 3, 2, 3),
        ('API Development', 'Develop REST API endpoints', 'in_progress', 'high', 'development', 20.0, 8.0, '2024-01-30', 2, 1, 1),
        ('Testing Framework', 'Setup automated testing framework', 'todo', 'medium', 'testing', 10.0, 0, '2024-02-05', 4, 3, 2)
    ]
    
    for task_data in tasks_data:
        cursor.execute('''
            INSERT OR IGNORE INTO tasks (title, description, status, priority, category, estimated_hours, actual_hours, due_date, assigned_to, project_id, created_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', task_data)
    
    # Sample team members
    team_members_data = [
        (1, 1, 'lead'),
        (1, 2, 'member'),
        (1, 4, 'member'),
        (2, 3, 'lead'),
        (2, 5, 'member'),
        (3, 2, 'lead'),
        (3, 4, 'member')
    ]
    
    for member_data in team_members_data:
        cursor.execute('''
            INSERT OR IGNORE INTO team_members (team_id, user_id, role)
            VALUES (?, ?, ?)
        ''', member_data)
    
    # Sample time logs
    time_logs_data = [
        (1, 1, 7.5, 'Database setup and configuration', '2024-01-10'),
        (2, 1, 6.0, 'Authentication system development', '2024-01-15'),
        (4, 1, 8.0, 'API endpoint development', '2024-01-18')
    ]
    
    for log_data in time_logs_data:
        cursor.execute('''
            INSERT OR IGNORE INTO time_logs (task_id, user_id, hours_logged, description, log_date)
            VALUES (?, ?, ?, ?, ?)
        ''', log_data)
    
    # Sample notifications
    notifications_data = [
        (1, 'Welcome to TaskFlow Pro!', 'Your account has been created successfully. Start by exploring the dashboard.', 'success'),
        (2, 'New Task Assigned', 'You have been assigned a new task: Dashboard Design', 'info'),
        (3, 'Project Update', 'The TaskFlow Pro project is 75% complete.', 'info'),
        (4, 'Deadline Reminder', 'Your task "API Development" is due in 3 days.', 'warning')
    ]
    
    for notif_data in notifications_data:
        cursor.execute('''
            INSERT OR IGNORE INTO notifications (user_id, title, message, type)
            VALUES (?, ?, ?, ?)
        ''', notif_data)
    
    conn.commit()
    print("✅ Sample data inserted successfully!")

def main():
    """Main function to setup database"""
    print("🚀 Setting up TaskFlow Pro Database...")
    
    # Create database and tables
    conn = create_database()
    print("✅ Database and tables created successfully!")
    
    # Insert sample data
    insert_sample_data(conn)
    
    # Close connection
    conn.close()
    
    print("🎉 Database setup completed!")
    print("\n📊 Database Summary:")
    print("- Users: 5 sample users")
    print("- Teams: 3 teams")
    print("- Projects: 3 projects")
    print("- Tasks: 5 tasks")
    print("- Team Members: 7 memberships")
    print("- Time Logs: 3 entries")
    print("- Notifications: 4 notifications")
    print("\n🔑 Default Login Credentials:")
    print("- Username: admin, Password: admin123")
    print("- Username: demo, Password: demo123")
    print("- Username: john_doe, Password: password123")

if __name__ == "__main__":
    main()
