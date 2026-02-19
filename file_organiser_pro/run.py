#!/usr/bin/env python3
"""
Quick launch script for File Organizer Pro
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'numpy',
        'pandas',
        'matplotlib',
        'seaborn',
        'cv2',
        'PIL'
    ]
    
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print("ERROR: Missing required packages:")
        for pkg in missing:
            print(f"  - {pkg}")
        print("\nPlease install dependencies:")
        print("  pip install -r requirements.txt")
        return False
    
    return True


def main():
    """Main entry point"""
    print("="*60)
    print("File Organizer Pro v1.0.0")
    print("="*60)
    print()
    
    # Check dependencies
    print("Checking dependencies...")
    if not check_dependencies():
        sys.exit(1)
    print("✓ All dependencies installed")
    print()
    
    # Create necessary directories
    dirs = ['logs', 'data', 'assets']
    for dir_name in dirs:
        os.makedirs(dir_name, exist_ok=True)
    
    # Launch application
    print("Launching application...")
    print()
    
    try:
        from main import main as app_main
        app_main()
    except Exception as e:
        print(f"ERROR: Failed to launch application: {e}")
        print("\nPlease check the logs directory for more details.")
        sys.exit(1)


if __name__ == '__main__':
    main()
