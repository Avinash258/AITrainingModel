#!/usr/bin/env python3
"""
Startup script for ChartBot
Checks LLM server status and starts the web application
"""

import requests
import subprocess
import sys
import time
import os

def check_llm_server():
    """Check if the LLM server is running"""
    try:
        response = requests.get("http://localhost:1234/v1/models", timeout=5)
        if response.status_code == 200:
            print("LLM server is running")
            models = response.json()
            print(f"Available models: {[model.get('id', 'unknown') for model in models.get('data', [])]}")
            return True
        else:
            print(f"LLM server returned status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Cannot connect to LLM server: {e}")
        return False

def install_requirements():
    """Install required Python packages"""
    print("Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Failed to install requirements: {e}")
        return False

def start_chartbot():
    """Start the ChartBot application"""
    print("Starting ChartBot...")
    try:
        # Import and run the Flask app
        from chartbot_app import app
        app.run(debug=True, host='0.0.0.0', port=6000)
    except ImportError as e:
        print(f"Failed to import ChartBot: {e}")
        return False
    except Exception as e:
        print(f"Failed to start ChartBot: {e}")
        return False

def main():
    print("ChartBot - RPG Guild Assistant")
    print("=" * 50)
    
    # Check if requirements are installed
    try:
        import flask
        import requests
    except ImportError:
        print("Installing required packages...")
        if not install_requirements():
            print("Failed to install requirements. Please install manually:")
            print("   pip install -r requirements.txt")
            return
    
    # Check LLM server
    print("\nChecking LLM server...")
    if not check_llm_server():
        print("\nLLM server is not running!")
        print("Please start your LLM server first:")
        print("   - Make sure your LLM is running on http://localhost:1234")
        print("   - Check that the gemma-3-1b-it-qat model is available")
        return
    
    # Start ChartBot
    print("\nStarting web interface...")
    print("ChartBot will be available at: http://localhost:6000")
    print("Press Ctrl+C to stop the server")
    print("-" * 50)
    
    start_chartbot()

if __name__ == "__main__":
    main()
