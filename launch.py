"""Smart silent launcher for IELTS AI Studio at http://giasuielts.localhost."""

from __future__ import annotations

import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
PRIMARY_PORT = 80
FALLBACK_PORT = 8765
DOMAIN = "giasuielts.localhost"


def _is_alive(port: int) -> bool:
    url = f"http://127.0.0.1:{port}/api/health"
    try:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(url, timeout=0.6) as resp:
            return resp.status == 200
    except Exception:
        return False


def _start_server(port: int) -> bool:
    python_exe = APP_DIR / ".venv" / "Scripts" / "pythonw.exe"
    if not python_exe.exists():
        python_exe = Path(sys.executable)

    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(subprocess, "DETACHED_PROCESS", 0)
    subprocess.Popen(
        [
            str(python_exe),
            "-m",
            "uvicorn",
            "app.server:app",
            "--app-dir",
            str(APP_DIR),
            "--host",
            "127.0.0.1",
            "--port",
            str(port),
        ],
        cwd=str(APP_DIR),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=creationflags,
    )

    for _ in range(32):
        if _is_alive(port):
            return True
        time.sleep(0.25)
    return False


def main() -> None:
    if _is_alive(PRIMARY_PORT):
        webbrowser.open(f"http://{DOMAIN}")
        return
    if _is_alive(FALLBACK_PORT):
        webbrowser.open(f"http://{DOMAIN}:{FALLBACK_PORT}")
        return

    if _start_server(PRIMARY_PORT):
        webbrowser.open(f"http://{DOMAIN}")
        return

    if _start_server(FALLBACK_PORT):
        webbrowser.open(f"http://{DOMAIN}:{FALLBACK_PORT}")


if __name__ == "__main__":
    main()
