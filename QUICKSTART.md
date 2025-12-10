# Quick Start Guide

## Step 1: Install Python Dependencies

Open a terminal/PowerShell in this folder and run:

```bash
pip install -r requirements.txt
```

If that doesn't work, try:
```bash
python -m pip install -r requirements.txt
```

Or on Windows, you can double-click `start_server.bat` which will install dependencies automatically.

## Step 2: Start the Server

**Option A: Using the batch file (Windows)**
- Double-click `start_server.bat`

**Option B: Using command line**
```bash
python app.py
```

You should see output like:
```
 * Running on http://0.0.0.0:5000
```

## Step 3: Open the Website

Open your web browser and go to:
```
http://localhost:5000
```

## Step 4: Download a Video

1. Paste a YouTube URL (like: https://youtu.be/4NRXx6U8ABQ)
2. Click "Download"
3. Wait for processing (this may take a minute or two)
4. The video will automatically download to your Downloads folder

## Troubleshooting

### "Nothing happens when I click Download"

1. **Check if server is running**: Look at the terminal where you ran `python app.py`. You should see activity when you submit a URL.

2. **Check browser console**: 
   - Press F12 in your browser
   - Go to the "Console" tab
   - Look for any red error messages

3. **Check server terminal**: Errors will be shown in the terminal where the server is running.

4. **Verify dependencies are installed**:
   ```bash
   python -c "import yt_dlp; print('yt-dlp OK')"
   python -c "import flask; print('Flask OK')"
   ```

### "Module not found" errors

Run this to install all dependencies:
```bash
pip install Flask flask-cors requests yt-dlp
```

### "Port 5000 already in use"

Change the port in `app.py` (last line) from `port=5000` to `port=5001`, then access `http://localhost:5001` instead.

### YouTube downloads are slow

- This is normal! YouTube videos can be large files
- Check the server terminal for progress updates
- The download may take 1-5 minutes depending on video length

## Need More Help?

Check the main README.md for more detailed information.

