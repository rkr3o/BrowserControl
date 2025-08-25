#!/usr/bin/env python3
"""
Setup and test script for the Browser Control Web Service.
Handles project setup, running the server, and testing endpoints.
"""

import os
import sys
import subprocess
import time
import requests
import json
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Django setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()


def run_command(command, description=""):
    """Run a shell command and handle errors."""
    print(f"\n🔄 {description}")
    print(f"Running: {command}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        if result.stdout:
            print(f"Output: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed")
        print(f"Error: {e.stderr}")
        return False


def setup_project():
    """Setup the Django project."""
    print("🚀 Setting up Browser Control Web Service...")
    
    # Install dependencies
    if not run_command("pip install -r requirements.txt", "Installing dependencies"):
        return False
    
    # Run migrations
    if not run_command("python manage.py migrate", "Running database migrations"):
        return False
    
    # Create superuser (optional)
    print("\n📝 Creating superuser (optional - press Ctrl+C to skip)")
    try:
        run_command("python manage.py createsuperuser --noinput", "Creating superuser")
    except KeyboardInterrupt:
        print("Skipping superuser creation")
    
    print("✅ Project setup completed!")
    return True


def run_server():
    """Run the Django development server."""
    print("🌐 Starting Django development server...")
    print("Server will be available at: http://localhost:8000")
    print("Press Ctrl+C to stop the server")
    
    try:
        subprocess.run("python manage.py runserver 0.0.0.0:8000", shell=True)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")


def test_endpoints():
    """Test the browser control endpoints."""
    print("🧪 Testing Browser Control Endpoints...")
    
    base_url = "http://localhost:8000/api/browser"
    
    # Test data
    test_browser = "chrome"
    test_url = "https://www.google.com"
    
    endpoints = [
        {
            "name": "Start Browser",
            "url": f"{base_url}/start/?browser={test_browser}&url={test_url}",
            "method": "GET"
        },
        {
            "name": "Get Active Tab URL",
            "url": f"{base_url}/geturl/?browser={test_browser}",
            "method": "GET"
        },
        {
            "name": "Browser Status",
            "url": f"{base_url}/status/?browser={test_browser}",
            "method": "GET"
        },
        {
            "name": "Cleanup Browser",
            "url": f"{base_url}/cleanup/?browser={test_browser}",
            "method": "GET"
        },
        {
            "name": "Stop Browser",
            "url": f"{base_url}/stop/?browser={test_browser}",
            "method": "GET"
        }
    ]
    
    for endpoint in endpoints:
        print(f"\n🔍 Testing: {endpoint['name']}")
        print(f"URL: {endpoint['url']}")
        
        try:
            response = requests.get(endpoint['url'], timeout=10)
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                print("✅ Success!")
                try:
                    data = response.json()
                    print(f"Response: {json.dumps(data, indent=2)}")
                except:
                    print(f"Response: {response.text}")
            else:
                print("❌ Failed!")
                print(f"Error: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Request failed: {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
    
    print("\n🎉 Endpoint testing completed!")


def test_invalid_requests():
    """Test invalid requests to ensure proper error handling."""
    print("\n🧪 Testing Invalid Requests...")
    
    base_url = "http://localhost:8000/api/browser"
    
    invalid_tests = [
        {
            "name": "Missing Browser Parameter",
            "url": f"{base_url}/start/?url=https://www.google.com",
            "expected_error": "Browser parameter is required"
        },
        {
            "name": "Missing URL Parameter",
            "url": f"{base_url}/start/?browser=chrome",
            "expected_error": "URL parameter is required"
        },
        {
            "name": "Unsupported Browser",
            "url": f"{base_url}/start/?browser=invalid&url=https://www.google.com",
            "expected_error": "Unsupported browser"
        },
        {
            "name": "Invalid URL",
            "url": f"{base_url}/start/?browser=chrome&url=invalid-url",
            "expected_error": "Invalid URL"
        }
    ]
    
    for test in invalid_tests:
        print(f"\n🔍 Testing: {test['name']}")
        print(f"URL: {test['url']}")
        
        try:
            response = requests.get(test['url'], timeout=10)
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 400:
                print("✅ Correctly returned 400 Bad Request!")
                try:
                    data = response.json()
                    print(f"Error: {data.get('error', 'Unknown error')}")
                except:
                    print(f"Response: {response.text}")
            else:
                print("❌ Expected 400 but got different status code!")
                print(f"Response: {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Request failed: {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
    
    print("\n🎉 Invalid request testing completed!")


def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/setup_and_test.py [setup|run|test|test-invalid]")
        print("\nCommands:")
        print("  setup        - Setup the project (install dependencies, run migrations)")
        print("  run          - Run the development server")
        print("  test         - Test the browser control endpoints")
        print("  test-invalid - Test invalid requests for error handling")
        print("  all          - Run setup, then test endpoints")
        return
    
    command = sys.argv[1].lower()
    
    if command == "setup":
        setup_project()
    elif command == "run":
        run_server()
    elif command == "test":
        test_endpoints()
    elif command == "test-invalid":
        test_invalid_requests()
    elif command == "all":
        if setup_project():
            print("\n⏳ Waiting 3 seconds before testing...")
            time.sleep(3)
            test_endpoints()
            test_invalid_requests()
    else:
        print(f"Unknown command: {command}")
        print("Available commands: setup, run, test, test-invalid, all")


if __name__ == "__main__":
    main()
