#!/usr/bin/env python3
"""
Test script for the new username/password authentication
"""
import requests
import json

# Test login endpoint
url = "http://127.0.0.1:8010/auth/login"
headers = {"Content-Type": "application/json"}
data = {
    "username": "test@example.com",
    "password": "password123"
}

try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")
