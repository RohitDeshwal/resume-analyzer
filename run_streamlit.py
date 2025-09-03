import os
import subprocess
import sys


def run_streamlit():
    # Set environment variables
    os.environ["PYTHONPATH"] = "."

    # Run streamlit
    subprocess.run(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "src/ui/streamlit_app.py",
            "--server.port=8501",
            "--server.address=0.0.0.0",
        ]
    )


if __name__ == "__main__":
    run_streamlit()
