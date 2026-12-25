"""Play video audio with FFplay (no video window)."""

import shutil
import subprocess
import sys


class AudioError(RuntimeError):
    """Raised when FFplay cannot be started."""


def ffplay_available():
    return shutil.which("ffplay") is not None


def start_audio(video_path):
    """Start an audio-only FFplay subprocess for the given file."""
    if not ffplay_available():
        raise AudioError(
            "FFplay was not found on PATH. Install FFmpeg and confirm that "
            "ffplay.exe is available in Windows Terminal / PowerShell."
        )

    command = [
        "ffplay",
        "-nodisp",
        "-vn",
        "-autoexit",
        "-loglevel",
        "quiet",
        str(video_path),
    ]

    creationflags = 0
    if sys.platform == "win32":
        creationflags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP

    try:
        return subprocess.Popen(
            command,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=creationflags,
        )
    except OSError as exc:
        raise AudioError(f"Could not start FFplay: {exc}") from exc


def stop_audio(process):
    """Stop FFplay if it is still running."""
    if process is None or process.poll() is not None:
        return

    process.terminate()
    try:
        process.wait(timeout=2)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=1)
