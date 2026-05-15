"""Project setup script.

Running ``python setup.py`` will:
* Install Python requirements from ``requirements.txt`` (if the file exists).
* Install Playwright browsers.
* Optionally run any additional project‑specific initialization steps.

The script is deliberately simple because the virtual environment is assumed to
be already activated (as per the user's note).
"""

import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]):
    subprocess.check_call(cmd, stdout=sys.stdout, stderr=sys.stderr)


def main():
    root = Path(__file__).parent
    req_file = root / "requirements.txt"
    if req_file.is_file():
        print("Installing Python requirements…")
        run([sys.executable, "-m", "pip", "install", "-r", str(req_file)])
    else:
        print("No requirements.txt found – skipping pip install.")

    print("Installing Playwright browsers…")
    run([sys.executable, "-m", "playwright", "install"])


if __name__ == "__main__":
    main()
