#!/usr/bin/env python3
"""
Script to clear all test tasks from the database
"""

import sqlite3
import os

def clear_test_tasks():
    """Clear all test tasks from the database"""
    
    # Database path
    db_path = 'data/taskflow.db'
    
    if not os.path.exists(db_path):
        print("❌ Database not found!")
        return
    
    try:
        # Connect to database
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get count of tasks before deletion
        cursor.execute('SELECT COUNT(*) FROM tasks')
        task_count = cursor.fetchone()[0]
        
        print(f"📊 Found {task_count} tasks in database")
        
        if task_count > 0:
            # Delete all tasks
            cursor.execute('DELETE FROM tasks')
            conn.commit()
            
            print(f"✅ Successfully deleted {task_count} tasks")
        else:
            print("ℹ️ No tasks found to delete")
        
        # Also clear any related data
        cursor.execute('DELETE FROM task_comments')
        cursor.execute('DELETE FROM task_attachments')
        cursor.execute('DELETE FROM time_logs')
        
        conn.commit()
        print("✅ Cleared related task data (comments, attachments, time logs)")
        
        # Verify deletion
        cursor.execute('SELECT COUNT(*) FROM tasks')
        remaining_tasks = cursor.fetchone()[0]
        
        if remaining_tasks == 0:
            print("✅ All tasks successfully removed!")
        else:
            print(f"⚠️ Warning: {remaining_tasks} tasks still remain")
        
        conn.close()
        
    except Exception as e:
        print(f"❌ Error clearing tasks: {e}")

if __name__ == "__main__":
    print("🧹 TaskFlow Pro - Clear Test Data")
    print("=" * 40)
    
    # Ask for confirmation
    confirm = input("Are you sure you want to delete ALL tasks? (yes/no): ").lower()
    
    if confirm in ['yes', 'y']:
        clear_test_tasks()
    else:
        print("❌ Operation cancelled")


