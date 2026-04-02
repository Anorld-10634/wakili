"""Superserver launcher for the Django project.

Usage:
    python superserver.py [host] [port]

Examples:
    python superserver.py
    python superserver.py 127.0.0.1 8000
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
MANAGE_PY = ROOT_DIR / 'manage.py'

DEFAULT_HOST = '127.0.0.1'
DEFAULT_PORT = '8000'


def run_command(args: list[str]) -> None:
    print(f"Running: {' '.join(args)}")
    result = subprocess.run(args, cwd=ROOT_DIR)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main() -> None:
    host = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_HOST
    port = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_PORT

    python = sys.executable

    run_command([python, str(MANAGE_PY), 'makemigrations'])
    run_command([python, str(MANAGE_PY), 'migrate'])
    print(f"Starting Django development server at http://{host}:{port}/")
    run_command([python, str(MANAGE_PY), 'runserver', f'{host}:{port}'])


if __name__ == '__main__':
    main()
