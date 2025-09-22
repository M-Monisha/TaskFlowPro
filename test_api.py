import requests
import json
import time

def test_api():
    """Test the API endpoints"""
    base_url = "http://localhost:8000/api"
    
    print("Testing Task Management Platform API...")
    print("=" * 50)
    
    # Test 1: Check if server is running
    try:
        response = requests.get(f"{base_url}/auth/users/", timeout=5)
        if response.status_code == 401:  # Unauthorized is expected without token
            print("✓ Server is running and API is accessible")
        else:
            print(f"✓ Server is running (Status: {response.status_code})")
    except requests.exceptions.ConnectionError:
        print("✗ Server is not running. Please start the Django server first.")
        return False
    except Exception as e:
        print(f"✗ Error connecting to server: {e}")
        return False
    
    # Test 2: Test user registration
    print("\nTesting user registration...")
    test_user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "first_name": "Test",
        "last_name": "User",
        "password": "testpassword123",
        "password_confirm": "testpassword123",
        "role": "employee"
    }
    
    try:
        response = requests.post(f"{base_url}/auth/register/", json=test_user_data)
        if response.status_code == 201:
            print("✓ User registration successful")
            user_data = response.json()
            token = user_data.get('token')
            if token:
                print("✓ Authentication token received")
                
                # Test 3: Test authenticated requests
                headers = {'Authorization': f'Token {token}'}
                
                # Test user dashboard
                response = requests.get(f"{base_url}/auth/dashboard/", headers=headers)
                if response.status_code == 200:
                    print("✓ User dashboard accessible")
                else:
                    print(f"✗ User dashboard failed (Status: {response.status_code})")
                
                # Test tasks endpoint
                response = requests.get(f"{base_url}/tasks/tasks/", headers=headers)
                if response.status_code == 200:
                    print("✓ Tasks endpoint accessible")
                else:
                    print(f"✗ Tasks endpoint failed (Status: {response.status_code})")
                
                # Test analytics endpoint
                response = requests.get(f"{base_url}/analytics/dashboard/", headers=headers)
                if response.status_code == 200:
                    print("✓ Analytics dashboard accessible")
                else:
                    print(f"✗ Analytics dashboard failed (Status: {response.status_code})")
                
            else:
                print("✗ No authentication token received")
        else:
            print(f"✗ User registration failed (Status: {response.status_code})")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"✗ Error during registration test: {e}")
    
    print("\n" + "=" * 50)
    print("API testing completed!")
    return True

if __name__ == "__main__":
    test_api()


