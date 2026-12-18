"""Small helper to start the project.

    python run.py api         start the FastAPI backend
    python run.py dashboard   start the Streamlit dashboard
    python run.py train       train the sentiment model
    python run.py test        run the tests
"""
import subprocess
import sys

COMMANDS = {
    "api": [sys.executable, "-m", "uvicorn", "app.main:app", "--reload"],
    "dashboard": [sys.executable, "-m", "streamlit", "run", "app/dashboard/Home.py"],
    "train": [sys.executable, "-m", "app.modules.sentiment_analysis.train"],
    "test": [sys.executable, "-m", "pytest"],
}

if len(sys.argv) != 2 or sys.argv[1] not in COMMANDS:
    print(__doc__)
    sys.exit(1)

subprocess.run(COMMANDS[sys.argv[1]])
