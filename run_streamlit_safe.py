#!/usr/bin/env python3
"""
Safe runner for the Streamlit Resume Analyzer app.
This script ensures the app is run with proper Streamlit context.
"""

import os
import subprocess
import sys


def main():
    """Run the Streamlit app safely."""

    # Change to the project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)

    # Path to the streamlit app
    app_path = "src/ui/streamlit_app.py"

    # Check if the app file exists
    if not os.path.exists(app_path):
        print(f"Error: Streamlit app not found at {app_path}")
        sys.exit(1)

    # Run streamlit
    try:
        print("Starting Resume Analyzer...")
        print(f"Running: streamlit run {app_path}")
        subprocess.run([sys.executable, "-m", "streamlit", "run", app_path], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running Streamlit: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nShutting down...")
        sys.exit(0)


if __name__ == "__main__":
    main()
