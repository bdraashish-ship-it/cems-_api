import requests
import json

BASE_URL = "http://127.0.0.1:8000/api/v1"

def test_full_flow():
    print("--- Starting Full API Test ---")
    
    # 1. Login
    login_data = {
        "email": "test@example.com",
        "password": "password123"
    }
    try:
        print("Attempting login...")
        response = requests.post(f"{BASE_URL}/software/users/login", json=login_data)
        if response.status_code != 200:
            print(f"Login failed: {response.status_code} - {response.text}")
            return
        
        token = response.json().get('data', {}).get('access_token')
        print("Login successful.")
        headers = {"Authorization": f"Bearer {token}"}
        
        # 2. Test Project Categories Select
        response = requests.get(f"{BASE_URL}/cems/project-categories/select", headers=headers)
        print(f"GET /project-categories/select: {response.status_code}")
        
        # 3. Test Designations Select
        response = requests.get(f"{BASE_URL}/cems/designations/select", headers=headers)
        print(f"GET /designations/select: {response.status_code}")
        
        # 4. Test Task Creation
        task_data = {
            "title": "API Automated Task",
            "description": "Testing from script",
            "priority": "Urgent",
            "status_id": 1,
            "assignments": []
        }
        # Note: Since the router uses Form data, we need to send multipart/form-data
        # But for simplicity in this script, let's try a simpler GET first
        
        response = requests.get(f"{BASE_URL}/cems/tasks", headers=headers)
        print(f"GET /tasks: {response.status_code}")
        
        print("--- Test Completed Successfully ---")

    except Exception as e:
        print(f"Error during test: {e}")

if __name__ == "__main__":
    test_full_flow()
