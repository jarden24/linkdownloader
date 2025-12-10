"""
Quick test script to verify the setup is correct
"""
import sys
import os

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("Checking dependencies...")
    required = ['flask', 'flask_cors', 'requests', 'yt_dlp']
    missing = []
    
    for package in required:
        try:
            if package == 'flask_cors':
                __import__('flask_cors')
            elif package == 'yt_dlp':
                __import__('yt_dlp')
            else:
                __import__(package)
            print(f"✓ {package} is installed")
        except ImportError:
            print(f"✗ {package} is NOT installed")
            missing.append(package)
    
    return len(missing) == 0

def check_folders():
    """Check if required folders exist"""
    print("\nChecking folder structure...")
    folders = ['static', 'templates', 'downloads']
    all_exist = True
    
    for folder in folders:
        if os.path.exists(folder):
            print(f"✓ {folder}/ exists")
        else:
            print(f"✗ {folder}/ is missing")
            if folder != 'downloads':
                all_exist = False
    
    if not os.path.exists('downloads'):
        print("Creating downloads/ folder...")
        os.makedirs('downloads')
        print("✓ downloads/ created")
    
    return all_exist

def check_files():
    """Check if required files exist"""
    print("\nChecking files...")
    files = ['app.py', 'static/style.css', 'static/script.js', 'templates/index.html']
    all_exist = True
    
    for file in files:
        if os.path.exists(file):
            print(f"✓ {file} exists")
        else:
            print(f"✗ {file} is missing")
            all_exist = False
    
    return all_exist

if __name__ == '__main__':
    print("=" * 50)
    print("Video Downloader - Setup Check")
    print("=" * 50)
    
    deps_ok = check_dependencies()
    folders_ok = check_folders()
    files_ok = check_files()
    
    print("\n" + "=" * 50)
    if deps_ok and folders_ok and files_ok:
        print("✓ All checks passed! You're ready to go.")
        print("\nTo start the server, run:")
        print("  python app.py")
        print("  or")
        print("  flask run")
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        if not deps_ok:
            print("\nInstall missing dependencies with:")
            print("  pip install -r requirements.txt")
    print("=" * 50)

