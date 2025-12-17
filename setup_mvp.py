#!/usr/bin/env python3
"""
Setup script for the Textbook Generation API
This script helps set up the environment for the full deployment
"""
import sys
import subprocess
import os
from pathlib import Path

def check_python_version():
    """Check if we're using a compatible Python version"""
    major, minor, patch = sys.version_info[:3]
    print(f"Python version: {major}.{minor}.{patch}")

    if major == 3 and minor >= 8:
        if minor >= 12:
            print(f"Warning: Python {major}.{minor} may have compatibility issues with some packages")
            print("For full functionality, Python 3.11 is recommended")
        return True
    else:
        print(f"Python {major}.{minor} is not supported. Please use Python 3.8 or higher.")
        return False

def install_requirements():
    """Install the required packages"""
    print("Installing required packages...")

    # Use the compatible requirements
    requirements_file = "requirements-compatible.txt" if Path("requirements-compatible.txt").exists() else "requirements.txt"

    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", requirements_file])
        print("Requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing requirements: {e}")
        return False

def create_env_file():
    """Create a sample .env file if it doesn't exist"""
    env_file = Path(".env")
    if not env_file.exists():
        with open(env_file, "w") as f:
            f.write("# Textbook Generation API Environment Variables\n")
            f.write("# Get your OpenAI API key from https://platform.openai.com/api-keys\n")
            f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
            f.write("DATABASE_URL=sqlite:///./textbook_generation.db\n")
            f.write("DEBUG=False\n")
            f.write("# ALLOWED_ORIGINS=http://localhost,http://localhost:3000,https://yourdomain.com\n")
        print("Created .env file with default values. Please update with your actual API key.")
    else:
        print(".env file already exists")

def main():
    print("Setting up Textbook Generation API...")

    # Check Python version
    if not check_python_version():
        return False

    # Create .env file
    create_env_file()

    # Install requirements
    if not install_requirements():
        print("Failed to install requirements. Please check the error above.")
        return False

    print("\nSetup completed successfully!")
    print("\nTo start the application, run:")
    print("  cd backend")
    print("  uvicorn src.main:app --reload --host 0.0.0.0 --port 8000")
    print("\nOr use the startup script:")
    print("  ./startup.sh")

    return True

if __name__ == "__main__":
    success = main()
    if not success:
        sys.exit(1)