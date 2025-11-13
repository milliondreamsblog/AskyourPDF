import requests
import json

# Test script for the PDF Chat API

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_upload(file_path):
    """Test PDF upload"""
    print(f"Testing /upload endpoint with {file_path}...")
    try:
        with open(file_path, 'rb') as f:
            files = {'file': (file_path, f, 'application/pdf')}
            response = requests.post(f"{BASE_URL}/upload", files=files)
            print(f"Status: {response.status_code}")
            print(f"Response: {json.dumps(response.json(), indent=2)}")
            print()
            return response.status_code == 200
    except FileNotFoundError:
        print(f"Error: File {file_path} not found")
        print()
        return False

def test_query(question):
    """Test query endpoint"""
    print(f"Testing /query endpoint with: '{question}'")
    response = requests.post(
        f"{BASE_URL}/query",
        json={"question": question}
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_clear():
    """Test clear documents endpoint"""
    print("Testing /documents DELETE endpoint...")
    response = requests.delete(f"{BASE_URL}/documents")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

if __name__ == "__main__":
    print("=" * 60)
    print("PDF Chat API Test Script")
    print("=" * 60)
    print()
    
    # Test health
    test_health()
    
    # Test upload (you'll need to provide a PDF file)
    pdf_path = input("Enter path to a test PDF file (or press Enter to skip): ").strip()
    
    if pdf_path:
        if test_upload(pdf_path):
            # Test queries
            test_query("What is this document about?")
            test_query("Can you summarize the main points?")
            
            # Test clear
            clear = input("Clear all documents? (y/n): ").strip().lower()
            if clear == 'y':
                test_clear()
    else:
        print("Skipping upload and query tests")
        print()
    
    print("=" * 60)
    print("Tests complete!")
    print("=" * 60)

