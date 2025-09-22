import sqlite3
import hashlib
import random
import string
from datetime import datetime, timedelta
import os

class DatabaseManager:
    def __init__(self, db_path='data/taskflow.db'):
        self.db_path = db_path
        self.ensure_db_exists()
    
    def ensure_db_exists(self):
        """Ensure database file exists"""
        if not os.path.exists(self.db_path):
            # Import and run database setup
            import database_setup
            database_setup.main()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def hash_password(self, password):
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def generate_otp(self):
        """Generate 6-digit OTP"""
        return ''.join(random.choices(string.digits, k=6))
    
    # User Management
    def create_user(self, username, email, phone, password, first_name, last_name, role='employee'):
        """Create a new user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            password_hash = self.hash_password(password)
            cursor.execute('''
                INSERT INTO users (username, email, phone, password_hash, first_name, last_name, role)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (username, email, phone, password_hash, first_name, last_name, role))
            conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False
        finally:
            conn.close()
    
    def authenticate_user(self, username_or_email, password):
        """Authenticate user login"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            password_hash = self.hash_password(password)
            
            # Try username first, then email
            cursor.execute('''
                SELECT id, username, email, first_name, last_name, role, phone, date_of_birth, 
                       address, occupation, department, emergency_contact, bio, skills, 
                       linkedin_url, github_url
                FROM users 
                WHERE (username = ? OR email = ?) AND password_hash = ? AND is_active = 1
            ''', (username_or_email, username_or_email, password_hash))
            
            user = cursor.fetchone()
            
            if user:
                return {
                    'id': user[0],
                    'username': user[1],
                    'email': user[2],
                    'first_name': user[3],
                    'last_name': user[4],
                    'role': user[5],
                    'phone': user[6],
                    'date_of_birth': user[7],
                    'address': user[8],
                    'occupation': user[9],
                    'department': user[10],
                    'emergency_contact': user[11],
                    'bio': user[12],
                    'skills': user[13],
                    'linkedin_url': user[14],
                    'github_url': user[15]
                }
            return None
        except Exception as e:
            print(f"Authentication error: {e}")
            return None
        finally:
            conn.close()
    
    def update_user_profile(self, user_id, **kwargs):
        """Update user profile information"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Build dynamic update query
            update_fields = []
            values = []
            
            allowed_fields = [
                'first_name', 'last_name', 'email', 'phone', 'date_of_birth',
                'address', 'occupation', 'department', 'emergency_contact',
                'bio', 'skills', 'linkedin_url', 'github_url'
            ]
            
            for field, value in kwargs.items():
                if field in allowed_fields and value is not None:
                    update_fields.append(f"{field} = ?")
                    values.append(value)
            
            if not update_fields:
                return False
            
            values.append(user_id)
            query = f"UPDATE users SET {', '.join(update_fields)} WHERE id = ?"
            
            cursor.execute(query, values)
            conn.commit()
            return cursor.rowcount > 0
            
        except Exception as e:
            print(f"Profile update error: {e}")
            return False
        finally:
            conn.close()
    
    def delete_task(self, task_id, user_id):
        """Delete a task"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Check if user has permission to delete (created by or assigned to)
            cursor.execute('''
                SELECT id FROM tasks 
                WHERE id = ? AND (created_by = ? OR assigned_to = ?)
            ''', (task_id, user_id, user_id))
            
            if cursor.fetchone():
                cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
                conn.commit()
                return cursor.rowcount > 0
            return False
        except Exception as e:
            print(f"Delete task error: {e}")
            return False
        finally:
            conn.close()
    
    def delete_team_member(self, team_id, user_id, admin_user_id):
        """Delete a team member (admin only)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Check if user is admin
            cursor.execute('SELECT role FROM users WHERE id = ?', (admin_user_id,))
            user_role = cursor.fetchone()
            
            if user_role and user_role[0] in ['admin', 'manager']:
                cursor.execute('''
                    DELETE FROM team_members 
                    WHERE team_id = ? AND user_id = ?
                ''', (team_id, user_id))
                conn.commit()
                return cursor.rowcount > 0
            return False
        except Exception as e:
            print(f"Delete team member error: {e}")
            return False
        finally:
            conn.close()
    
    def update_task_status(self, task_id, new_status, user_id):
        """Update task status (for drag and drop)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Check if user has permission to update (created by or assigned to)
            cursor.execute('''
                SELECT id FROM tasks 
                WHERE id = ? AND (created_by = ? OR assigned_to = ?)
            ''', (task_id, user_id, user_id))
            
            if cursor.fetchone():
                cursor.execute('''
                    UPDATE tasks 
                    SET status = ?, updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                ''', (new_status, task_id))
                conn.commit()
                return cursor.rowcount > 0
            return False
        except Exception as e:
            print(f"Update task status error: {e}")
            return False
        finally:
            conn.close()
    
    def get_user_by_contact(self, contact_info, method):
        """Get user by email or phone"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if method == "📧 Email":
            cursor.execute('SELECT id, username, email, first_name, last_name, role FROM users WHERE email = ?', (contact_info,))
        else:
            cursor.execute('SELECT id, username, email, first_name, last_name, role FROM users WHERE phone = ?', (contact_info,))
        
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return {
                'id': user[0],
                'username': user[1],
                'email': user[2],
                'first_name': user[3],
                'last_name': user[4],
                'role': user[5]
            }
        return None
    
    def update_user_password(self, user_id, new_password):
        """Update user password"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        password_hash = self.hash_password(new_password)
        cursor.execute('UPDATE users SET password_hash = ? WHERE id = ?', (password_hash, user_id))
        conn.commit()
        conn.close()
        
        return cursor.rowcount > 0
    
    # OTP Management
    def create_otp(self, contact_info, purpose='password_reset'):
        """Create OTP code"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Clean old OTPs for this contact
        cursor.execute('DELETE FROM otp_codes WHERE contact_info = ? AND purpose = ?', (contact_info, purpose))
        
        # Generate new OTP
        otp_code = self.generate_otp()
        expires_at = datetime.now() + timedelta(minutes=10)  # 10 minutes expiry
        
        cursor.execute('''
            INSERT INTO otp_codes (contact_info, otp_code, purpose, expires_at)
            VALUES (?, ?, ?, ?)
        ''', (contact_info, otp_code, purpose, expires_at))
        
        conn.commit()
        conn.close()
        
        return otp_code
    
    def verify_otp(self, contact_info, otp_code, purpose='password_reset'):
        """Verify OTP code"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id FROM otp_codes 
            WHERE contact_info = ? AND otp_code = ? AND purpose = ? 
            AND expires_at > ? AND is_used = 0
        ''', (contact_info, otp_code, purpose, datetime.now()))
        
        otp_record = cursor.fetchone()
        
        if otp_record:
            # Mark OTP as used
            cursor.execute('UPDATE otp_codes SET is_used = 1 WHERE id = ?', (otp_record[0],))
            conn.commit()
            conn.close()
            return True
        
        conn.close()
        return False
    
    # Task Management
    def get_user_tasks(self, user_id):
        """Get tasks for a specific user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT t.id, t.title, t.description, t.status, t.priority, t.category,
                   t.estimated_hours, t.actual_hours, t.due_date, t.created_at,
                   u.first_name || ' ' || u.last_name as assigned_to_name,
                   p.name as project_name
            FROM tasks t
            LEFT JOIN users u ON t.assigned_to = u.id
            LEFT JOIN projects p ON t.project_id = p.id
            WHERE t.assigned_to = ? OR t.created_by = ?
            ORDER BY t.created_at DESC
        ''', (user_id, user_id))
        
        tasks = cursor.fetchall()
        conn.close()
        
        return [{
            'id': task[0],
            'title': task[1],
            'description': task[2],
            'status': task[3],
            'priority': task[4],
            'category': task[5],
            'estimated_hours': task[6],
            'actual_hours': task[7],
            'due_date': task[8],
            'created_at': task[9],
            'assigned_to': task[10],
            'project_name': task[11]
        } for task in tasks]
    
    def get_user_projects(self, user_id):
        """Get projects for a specific user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT DISTINCT p.id, p.name, p.description, p.status, p.priority,
                   p.progress_percentage, p.start_date, p.end_date, p.created_at,
                   t.name as team_name
            FROM projects p
            LEFT JOIN teams t ON p.team_id = t.id
            LEFT JOIN team_members tm ON t.id = tm.team_id
            WHERE p.created_by = ? OR tm.user_id = ?
            ORDER BY p.created_at DESC
        ''', (user_id, user_id))
        
        projects = cursor.fetchall()
        conn.close()
        
        return [{
            'id': project[0],
            'name': project[1],
            'description': project[2],
            'status': project[3],
            'priority': project[4],
            'progress_percentage': project[5],
            'start_date': project[6],
            'end_date': project[7],
            'created_at': project[8],
            'team_name': project[9]
        } for project in projects]
    
    def get_dashboard_metrics(self, user_id):
        """Get dashboard metrics for a user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Total tasks
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE assigned_to = ?', (user_id,))
        total_tasks = cursor.fetchone()[0]
        
        # Completed tasks
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE assigned_to = ? AND status = "done"', (user_id,))
        completed_tasks = cursor.fetchone()[0]
        
        # Overdue tasks
        cursor.execute('SELECT COUNT(*) FROM tasks WHERE assigned_to = ? AND due_date < ? AND status != "done"', (user_id, datetime.now().date()))
        overdue_tasks = cursor.fetchone()[0]
        
        # Completion rate
        completion_rate = (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        
        conn.close()
        
        return {
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'overdue_tasks': overdue_tasks,
            'completion_rate': round(completion_rate, 1)
        }
    
    def create_task(self, title, description, priority, category, estimated_hours, due_date, assigned_to, project_id, created_by):
        """Create a new task"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO tasks (title, description, priority, category, estimated_hours, due_date, assigned_to, project_id, created_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (title, description, priority, category, estimated_hours, due_date, assigned_to, project_id, created_by))
        
        conn.commit()
        conn.close()
        
        return True
    
    def get_team_members(self, team_id=None):
        """Get team members"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if team_id:
            cursor.execute('''
                SELECT u.id, u.username, u.first_name, u.last_name, u.email, u.role, tm.role as team_role
                FROM users u
                JOIN team_members tm ON u.id = tm.user_id
                WHERE tm.team_id = ?
                ORDER BY u.first_name
            ''', (team_id,))
        else:
            cursor.execute('''
                SELECT u.id, u.username, u.first_name, u.last_name, u.email, u.role
                FROM users u
                WHERE u.is_active = 1
                ORDER BY u.first_name
            ''')
        
        members = cursor.fetchall()
        conn.close()
        
        return [{
            'id': member[0],
            'username': member[1],
            'first_name': member[2],
            'last_name': member[3],
            'email': member[4],
            'role': member[5],
            'team_role': member[6] if len(member) > 6 else None
        } for member in members]
    
    def get_notifications(self, user_id):
        """Get notifications for a user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, message, type, is_read, created_at
            FROM notifications
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT 10
        ''', (user_id,))
        
        notifications = cursor.fetchall()
        conn.close()
        
        return [{
            'id': notif[0],
            'title': notif[1],
            'message': notif[2],
            'type': notif[3],
            'is_read': notif[4],
            'created_at': notif[5]
        } for notif in notifications]

# Global database manager instance
db = DatabaseManager()
