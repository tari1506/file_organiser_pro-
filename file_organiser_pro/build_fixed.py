#!/usr/bin/env python3
"""
FIXED Build Script for File Organizer Pro
Resolves matplotlib/unittest import issues
"""

import sys
import os
import shutil
import platform
import subprocess

def get_platform_name():
    """Get current platform name"""
    system = platform.system()
    if system == 'Windows':
        return 'windows'
    elif system == 'Darwin':
        return 'macos'
    elif system == 'Linux':
        return 'linux'
    else:
        return 'unknown'

def check_pyinstaller():
    """Check if PyInstaller is installed"""
    try:
        import PyInstaller
        return True
    except ImportError:
        return False

def install_pyinstaller():
    """Install PyInstaller"""
    print("PyInstaller not found. Installing...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyinstaller'])
        print("✓ PyInstaller installed successfully\n")
        return True
    except Exception as e:
        print(f"✗ Failed to install PyInstaller: {e}")
        return False

def clean_build():
    """Clean previous build artifacts"""
    print("Cleaning previous build artifacts...")
    
    dirs_to_remove = ['build', 'dist', '__pycache__']
    files_to_remove = ['FileOrganizerPro.spec']
    
    for dir_name in dirs_to_remove:
        if os.path.exists(dir_name):
            print(f"  Removing {dir_name}/...")
            shutil.rmtree(dir_name)
    
    for file_name in files_to_remove:
        if os.path.exists(file_name):
            print(f"  Removing {file_name}...")
            os.remove(file_name)
    
    print("✓ Cleanup complete\n")

def build_executable():
    """Build executable for current platform"""
    import PyInstaller.__main__
    
    platform_name = get_platform_name()
    print(f"\n{'='*70}")
    print(f"   BUILDING FILE ORGANIZER PRO FOR {platform_name.upper()}")
    print(f"   (FIXED VERSION - Includes all required modules)")
    print(f"{'='*70}\n")
    
    # Clean previous builds
    clean_build()
    
    # Base arguments - FIXED to include unittest and all matplotlib dependencies
    args = [
        'src/main.py',
        '--name=FileOrganizerPro',
        '--windowed',  # No console window
        '--onefile',   # Single executable file
        
        # Add data files
        '--add-data', f'config.sample.json{os.pathsep}.',
        
        # Hidden imports - INCLUDING unittest (needed by matplotlib)
        '--hidden-import=numpy',
        '--hidden-import=pandas',
        '--hidden-import=matplotlib',
        '--hidden-import=matplotlib.backends',
        '--hidden-import=matplotlib.backends.backend_tkagg',
        '--hidden-import=matplotlib.figure',
        '--hidden-import=matplotlib.pyplot',
        '--hidden-import=seaborn',
        '--hidden-import=cv2',
        '--hidden-import=PIL',
        '--hidden-import=PIL._tkinter_finder',
        '--hidden-import=pyparsing',
        '--hidden-import=unittest',  # FIX: Don't exclude this!
        '--hidden-import=unittest.mock',
        '--hidden-import=tkinter',
        '--hidden-import=tkinter.ttk',
        '--hidden-import=tkinter.filedialog',
        '--hidden-import=tkinter.messagebox',
        '--hidden-import=tkinter.scrolledtext',
        
        # Collect all matplotlib and seaborn data files
        '--collect-all=matplotlib',
        '--collect-all=seaborn',
        
        # Only exclude pytest (not unittest!)
        '--exclude-module=pytest',
        
        # Clean build
        '--clean',
        
        # Directories
        '--distpath=dist',
        '--workpath=build',
        '--specpath=.',
        
        # Optimize
        '--optimize=2',
    ]
    
    # Platform-specific settings
    if platform_name == 'windows':
        print("Windows build configuration:")
        print("  - Adding Windows-specific settings")
        if os.path.exists('assets/icon.ico'):
            args.extend(['--icon', 'assets/icon.ico'])
            print("  - Using custom icon")
    
    elif platform_name == 'macos':
        print("macOS build configuration:")
        print("  - Adding macOS-specific settings")
        if os.path.exists('assets/icon.icns'):
            args.extend(['--icon', 'assets/icon.icns'])
            print("  - Using custom icon")
        args.extend(['--osx-bundle-identifier', 'com.fileorganizerpro.app'])
    
    else:  # Linux
        print("Linux build configuration:")
        print("  - Adding Linux-specific settings")
    
    print()
    print("IMPORTANT FIXES APPLIED:")
    print("  ✓ Including unittest module (required by matplotlib)")
    print("  ✓ Including pyparsing (required by matplotlib)")
    print("  ✓ Collecting all matplotlib data files")
    print("  ✓ Including all tkinter submodules")
    print()
    
    # Build
    print("Starting PyInstaller build process...")
    print("This will take 3-5 minutes...\n")
    print("-" * 70)
    
    try:
        PyInstaller.__main__.run(args)
    except Exception as e:
        print(f"\n✗ Build failed: {e}")
        return False
    
    print("-" * 70)
    
    # Success message
    print(f"\n{'='*70}")
    print("   BUILD COMPLETED SUCCESSFULLY!")
    print(f"{'='*70}\n")
    
    # Show output location
    print("Output location:")
    if platform_name == 'windows':
        exe_path = 'dist\\FileOrganizerPro.exe'
        print(f"  📦 {exe_path}")
        print(f"\nTo run:")
        print(f"  {exe_path}")
    elif platform_name == 'macos':
        app_path = 'dist/FileOrganizerPro.app'
        print(f"  📦 {app_path}")
        print(f"\nTo run:")
        print(f"  open \"{app_path}\"")
    else:
        exe_path = 'dist/FileOrganizerPro'
        print(f"  📦 {exe_path}")
        print(f"\nTo run:")
        print(f"  ./{exe_path}")
    
    # Get file size
    try:
        if platform_name == 'windows':
            size = os.path.getsize('dist/FileOrganizerPro.exe')
        elif platform_name == 'macos':
            # For .app, get total size
            total = 0
            for dirpath, dirnames, filenames in os.walk('dist/FileOrganizerPro.app'):
                for f in filenames:
                    fp = os.path.join(dirpath, f)
                    total += os.path.getsize(fp)
            size = total
        else:
            size = os.path.getsize('dist/FileOrganizerPro')
        
        size_mb = size / (1024 * 1024)
        print(f"\nFile size: {size_mb:.1f} MB")
    except:
        pass
    
    print("\nBuild artifacts:")
    print("  dist/     - Final executable (ready to distribute)")
    print("  build/    - Temporary build files (can be deleted)")
    print("  *.spec    - Build specification (can be deleted)")
    
    print(f"\n{'='*70}\n")
    
    return True

def main():
    """Main entry point"""
    print("\n" + "="*70)
    print("   FILE ORGANIZER PRO - FIXED BUILD SCRIPT")
    print("   Resolves matplotlib/unittest import issues")
    print("="*70 + "\n")
    
    print(f"Platform: {platform.system()} {platform.machine()}")
    print(f"Python: {sys.version.split()[0]}")
    print()
    
    # Check PyInstaller
    if not check_pyinstaller():
        print("PyInstaller is required to build executables.")
        response = input("Install PyInstaller now? (y/n): ").lower().strip()
        
        if response == 'y':
            if not install_pyinstaller():
                print("\n✗ Cannot proceed without PyInstaller")
                return 1
        else:
            print("\nTo install manually, run:")
            print("  pip install pyinstaller")
            return 1
    else:
        import PyInstaller
        print(f"✓ PyInstaller {PyInstaller.__version__} is installed\n")
    
    # Confirm build
    print("This will create a standalone executable of File Organizer Pro.")
    print("Previous matplotlib/unittest issues have been FIXED!\n")
    response = input("Continue with build? (y/n): ").lower().strip()
    
    if response != 'y':
        print("Build cancelled.")
        return 0
    
    # Build
    success = build_executable()
    
    if success:
        print("\n" + "="*70)
        print("   NEXT STEPS")
        print("="*70)
        print("\n1. Test the executable:")
        if platform.system() == 'Windows':
            print("   dist\\FileOrganizerPro.exe")
        else:
            print("   ./dist/FileOrganizerPro")
        print("\n2. If it works, test on a computer WITHOUT Python")
        print("\n3. Distribute to users!")
        print()
        return 0
    else:
        print("\n✗ Build failed. Check error messages above.")
        return 1

if __name__ == '__main__':
    try:
        exit_code = main()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nBuild cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
