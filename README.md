# Video Downloader Website

A beautiful web application that allows you to download videos from any URL, including YouTube and direct video links.

## Features

- 🎬 Download videos from YouTube
- 📹 Support for direct video URLs (.mp4, .webm, etc.)
- 🎨 Modern, responsive UI
- ⚡ Fast and efficient downloads
- 📱 Mobile-friendly design

## Installation

1. **Clone or navigate to the project directory**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   On Windows, if `pip` doesn't work, try:
   ```bash
   python -m pip install -r requirements.txt
   ```
   
   Or if you have Python 3 specifically:
   ```bash
   python3 -m pip install -r requirements.txt
   ```

3. **Verify your setup (optional):**
   ```bash
   python test_setup.py
   ```

## Usage

1. **Start the Flask server:**
   ```bash
   python app.py
   ```
   
   Or on Windows if `python` doesn't work:
   ```bash
   py app.py
   ```
   
   Or using Flask directly:
   ```bash
   flask run
   ```

2. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```
   
   Or if running on a different machine:
   ```
   http://YOUR_IP_ADDRESS:5000
   ```

3. **Paste a video URL and click Download!**
   - YouTube URLs
   - Direct video links
   - Most video sharing platforms

## How It Works

- **Direct video URLs**: Downloaded directly using HTTP requests
- **Platform videos (YouTube, etc.)**: Uses `yt-dlp` to extract and download the video

## Project Structure

```
linkdownload/
├── app.py                 # Flask backend server
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Frontend HTML
├── static/
│   ├── style.css         # Styling
│   └── script.js         # Frontend JavaScript
└── downloads/            # Downloaded videos (created automatically)
```

## Troubleshooting

### Server won't start
- Make sure Python 3.7+ is installed: `python --version`
- Verify all dependencies are installed: `pip list`
- Check if port 5000 is already in use

### Downloads not working
- Check your internet connection
- For YouTube videos, make sure the URL is valid
- Check the browser console for error messages
- Verify `yt-dlp` is installed correctly: `pip show yt-dlp`

### Common Issues
- **"Module not found" errors**: Run `pip install -r requirements.txt` again
- **Port already in use**: Change the port in `app.py` (last line) or close the application using port 5000
- **Permission errors**: Make sure the app has write permissions in the project folder

## Notes

- Downloaded videos are stored in the `downloads/` folder (created automatically)
- The application automatically cleans up old files when you click "Clear"
- Maximum file size: 1GB (configurable in `app.py`)
- For YouTube videos, downloads may take time depending on video length and quality

## Requirements

- Python 3.7+
- Internet connection
- Modern web browser

