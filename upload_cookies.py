#!/usr/bin/env python3
"""
Helper script to upload your local YouTube cookies to Render's persistent disk.
Run this locally after getting cookies from browser extension.
"""

import os
import requests
import sys

def upload_cookies(render_url, cookie_file_path):
    """Upload cookies.txt to your Render service"""
    
    if not os.path.exists(cookie_file_path):
        print(f"❌ Cookie file not found: {cookie_file_path}")
        return False
    
    try:
        with open(cookie_file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{render_url}/update_cookies", files=files)
        
        if response.status_code == 200:
            print("✅ Cookies uploaded successfully!")
            print(f"Response: {response.json()}")
            return True
        else:
            print(f"❌ Upload failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error uploading cookies: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python upload_cookies.py <render_url> <cookie_file_path>")
        print("Example: python upload_cookies.py https://your-app.onrender.com youtube_cookies.txt")
        sys.exit(1)
    
    render_url = sys.argv[1].rstrip('/')
    cookie_file = sys.argv[2]
    
    upload_cookies(render_url, cookie_file)