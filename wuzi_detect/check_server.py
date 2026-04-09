# -*- coding: utf-8 -*-
import requests

print("=" * 60)
print("Testing Web Interface")
print("=" * 60)

# Test 1: Homepage
print("\nTest 1: Homepage (http://localhost:8888/)")
try:
    response = requests.get("http://localhost:8888/", timeout=5)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("SUCCESS: Homepage is accessible")
        if "<!DOCTYPE html>" in response.text or "<html" in response.text:
            print("OK: Returns HTML content")
    else:
        print(f"FAILED: Got status {response.status_code}")
except Exception as e:
    print(f"ERROR: {e}")

# Test 2: Dashboard
print("\nTest 2: Dashboard (http://localhost:8888/dashboard)")
try:
    response = requests.get("http://localhost:8888/dashboard", timeout=5)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("SUCCESS: Dashboard is accessible")
        if "<!DOCTYPE html>" in response.text or "<html" in response.text:
            print("OK: Returns HTML content")
    else:
        print(f"FAILED: Got status {response.status_code}")
except Exception as e:
    print(f"ERROR: {e}")

# Test 3: API
print("\nTest 3: API (http://localhost:8888/Detect_wuzi)")
test_image = r"D:\24考研课\项目\wuzi_detect\wuzi_detect\img\IMG_20220703_211407.jpg"
import os
if os.path.exists(test_image):
    print(f"Test image: {test_image}")
    try:
        response = requests.post(
            "http://localhost:8888/Detect_wuzi",
            data={"wuzi": test_image},
            timeout=30
        )
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("SUCCESS: API is working")
            result = response.json()
            print(f"Response status: {result.get('status')}")
            print(f"Response message: {result.get('message')}")
        else:
            print(f"FAILED: Got status {response.status_code}")
    except Exception as e:
        print(f"ERROR: {e}")
else:
    print(f"ERROR: Test image not found: {test_image}")

print("\n" + "=" * 60)
print("Test Complete")
print("=" * 60)
