from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
import requests
import yt_dlp
import uuid
from urllib.parse import urlparse
import tempfile
import shutil
import logging

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

# Configure upload folder
UPLOAD_FOLDER = 'downloads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 1024 * 1024 * 1024  # 1GB max file size


def is_direct_video_url(url):
    """Check if URL is a direct video link"""
    video_extensions = ['.mp4', '.webm', '.mkv', '.avi', '.mov', '.flv', '.wmv', '.m4v']
    parsed = urlparse(url)
    path = parsed.path.lower()
    return any(path.endswith(ext) for ext in video_extensions)


def download_direct_video(url, output_path):
    """Download video from direct URL"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, stream=True, timeout=60, headers=headers)
        response.raise_for_status()
        
        total_size = int(response.headers.get('content-length', 0))
        
        with open(output_path, 'wb') as f:
            downloaded = 0
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
        
        return True, None
    except Exception as e:
        return False, str(e)


def download_with_ytdlp(url, output_path):
    """Download video using yt-dlp (for YouTube, etc.)"""
    try:
        logging.info(f"Starting yt-dlp download for URL: {url}")
        
        # Get directory and base filename without extension
        output_dir = os.path.dirname(output_path)
        base_filename = os.path.splitext(os.path.basename(output_path))[0]
        output_template = os.path.join(output_dir, base_filename + '.%(ext)s')
        
        # Convert Windows path separators to forward slashes for yt-dlp
        if os.sep == '\\':
            output_template = output_template.replace('\\', '/')
        
        ydl_opts = {
            'outtmpl': output_template,
            'format': 'best[ext=mp4]/best[height<=720]/best',
            'quiet': False,  # Set to False to see progress
            'no_warnings': False,
            'noplaylist': True,
            'extract_flat': False,
        }
        
        logging.info(f"Output template: {output_template}")
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # Download the video
            ydl.download([url])
        
        logging.info("yt-dlp download completed, searching for file...")
        
        # Find the downloaded file - yt-dlp will add the extension
        # Check common extensions
        downloaded_file = None
        for ext in ['mp4', 'webm', 'mkv', 'm4a', 'mp3']:
            test_path = os.path.join(output_dir, base_filename + '.' + ext)
            if os.path.exists(test_path):
                downloaded_file = test_path
                logging.info(f"Found downloaded file: {test_path}")
                break
        
        # If we found a file, rename it to our expected path
        if downloaded_file:
            if downloaded_file != output_path:
                if os.path.exists(output_path):
                    os.remove(output_path)
                shutil.move(downloaded_file, output_path)
                logging.info(f"Moved file to: {output_path}")
            return True, None
        
        # Verify the file exists at expected path
        if os.path.exists(output_path):
            logging.info(f"File exists at expected path: {output_path}")
            return True, None
        
        # List all files in the directory for debugging
        if os.path.exists(output_dir):
            files = os.listdir(output_dir)
            logging.warning(f"Files in directory: {files}")
        
        return False, "File not found after download. Check server logs for details."
    except yt_dlp.utils.DownloadError as e:
        error_msg = f"YouTube download error: {str(e)}"
        logging.error(f"yt-dlp DownloadError: {error_msg}")
        return False, error_msg
    except Exception as e:
        import traceback
        error_msg = str(e)
        logging.error(f"yt-dlp error: {error_msg}\n{traceback.format_exc()}")
        return False, f"Error: {error_msg}"


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/download', methods=['POST'])
def download_video():
    try:
        data = request.get_json()
        video_url = data.get('url')
        
        logging.info(f"Download request received for URL: {video_url}")
        
        if not video_url:
            return jsonify({'error': 'URL is required'}), 400
        
        # Generate unique filename
        file_id = str(uuid.uuid4())
        
        # Determine if it's a direct video URL
        if is_direct_video_url(video_url):
            logging.info("Detected direct video URL")
            # Direct video download
            parsed = urlparse(video_url)
            extension = os.path.splitext(parsed.path)[1] or '.mp4'
            filename = f'{file_id}{extension}'
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            success, error = download_direct_video(video_url, output_path)
        else:
            logging.info("Detected platform video URL (YouTube, etc.)")
            # Use yt-dlp for platform videos (YouTube, etc.)
            filename = f'{file_id}.mp4'
            output_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            success, error = download_with_ytdlp(video_url, output_path)
            
            # If download succeeded but filename might have changed, find the actual file
            if success and not os.path.exists(output_path):
                base_name = file_id
                if os.path.exists(app.config['UPLOAD_FOLDER']):
                    for file in os.listdir(app.config['UPLOAD_FOLDER']):
                        if file.startswith(base_name):
                            actual_path = os.path.join(app.config['UPLOAD_FOLDER'], file)
                            if os.path.exists(actual_path):
                                filename = file
                                output_path = actual_path
                                logging.info(f"Found file with different name: {filename}")
                                break
        
        if not success:
            logging.error(f"Download failed: {error}")
            return jsonify({'error': f'Download failed: {error}'}), 500
        
        if not os.path.exists(output_path):
            logging.error(f"File not found at path: {output_path}")
            return jsonify({'error': 'Downloaded file not found'}), 500
        
        file_size = os.path.getsize(output_path)
        logging.info(f"Download successful: {filename} ({file_size} bytes)")
        
        return jsonify({
            'success': True,
            'filename': filename,
            'download_url': f'/api/file/{filename}'
        }), 200
        
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        logging.error(f"Server error: {str(e)}\n{error_details}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500


@app.route('/api/file/<filename>')
def serve_file(filename):
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return jsonify({'error': 'File not found'}), 404


@app.route('/api/cleanup', methods=['POST'])
def cleanup():
    """Clean up old downloaded files"""
    try:
        data = request.get_json()
        filename = data.get('filename')
        
        if filename:
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            if os.path.exists(file_path):
                os.remove(file_path)
                return jsonify({'success': True}), 200
        
        return jsonify({'error': 'Filename required'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'ok',
        'downloads_folder': app.config['UPLOAD_FOLDER'],
        'folder_exists': os.path.exists(app.config['UPLOAD_FOLDER'])
    }), 200


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

