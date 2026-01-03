#!/usr/bin/env python3
"""
Simple health check script to verify cookie file status.
Can be run as a separate endpoint or integrated into main refresher.
"""

import os
import time
from datetime import datetime

COOKIE_FILE = "/data/youtube_cookies.txt"

def check_cookie_health():
    """Check if cookies exist and when they were last updated"""
    
    if not os.path.exists(COOKIE_FILE):
        return {
            "status": "ERROR",
            "message": "Cookie file not found",
            "file_exists": False
        }
    
    # Get file stats
    stat = os.stat(COOKIE_FILE)
    file_size = stat.st_size
    last_modified = datetime.fromtimestamp(stat.st_mtime)
    age_hours = (datetime.now() - last_modified).total_seconds() / 3600
    
    # Check if file is too old (more than 8 hours)
    status = "OK" if age_hours < 8 else "WARNING"
    
    return {
        "status": status,
        "file_exists": True,
        "file_size": file_size,
        "last_modified": last_modified.isoformat(),
        "age_hours": round(age_hours, 2),
        "message": f"Cookies last refreshed {round(age_hours, 1)} hours ago"
    }

if __name__ == "__main__":
    result = check_cookie_health()
    print(f"Cookie Health: {result}")