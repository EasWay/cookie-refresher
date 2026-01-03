# OneTap Cookie Refresher

Automated YouTube cookie refreshing service for Render deployment.

## Quick Setup Guide

### Step 1: Get Seed Cookies (Local Machine)

1. Install "Get cookies.txt LOCALLY" browser extension
2. Go to YouTube and sign in
3. Export cookies and save as `youtube_cookies.txt`

### Step 2: Deploy Cookie Refresher to Render

1. Push this `cookie-refresher` folder to a GitHub repo
2. Create a Render Disk:
   - Name: `onetap-data`
   - Size: 1GB
3. Create a Render Cron Job:
   - Type: Cron Job
   - Runtime: Docker
   - Schedule: `0 */6 * * *` (every 6 hours)
   - Mount disk at `/data`

### Step 3: Upload Initial Cookies

```bash
python upload_cookies.py https://your-refresher.onrender.com youtube_cookies.txt
```

### Step 4: Update Main Backend

1. Mount the same `onetap-data` disk to your main OneTap server at `/data`
2. Your server.py is already updated to use `/data/youtube_cookies.txt`

## Architecture

- **Local**: Get seed cookies manually
- **Render Cron**: Refreshes cookies every 6 hours using headless Chrome
- **Persistent Disk**: Shared storage between refresher and main backend
- **Main Backend**: Uses fresh cookies for social media downloads

## Troubleshooting

- If cookies expire completely, repeat Step 1 and Step 3
- Check Render logs for Chrome/Selenium errors
- Ensure both services mount the same disk at `/data`