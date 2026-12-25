#!/usr/bin/env python3
"""Terminal Rickroll: play a local video as ASCII art with original audio."""

import argparse
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from ascii_converter import DEFAULT_CHARSET  # noqa: E402
from audio_player import AudioError, ffplay_available  # noqa: E402
from video_player import VideoError, play  # noqa: E402


def parse_args():
    parser = argparse.ArgumentParser(
        description="Play a local video file as green ASCII art in the terminal, with audio.",
    )
    parser.add_argument(
        "video",
        help="Path to a local video file (for example assets\\clip.mp4)",
    )
    parser.add_argument(
        "--charset",
        default=DEFAULT_CHARSET,
        help="ASCII palette from dark to bright (default: ' .:-=+*#%%@')",
    )
    return parser.parse_args()


def validate_video_path(raw_path):
    path = Path(raw_path).expanduser()
    if not path.exists():
        raise FileNotFoundError(f"Video file not found: {path}")
    if not path.is_file():
        raise FileNotFoundError(f"Not a file: {path}")
    return path


def check_dependencies():
    try:
        import cv2  # noqa: F401
        import numpy  # noqa: F401
    except ImportError as exc:
        raise RuntimeError(
            "Missing Python package. Install dependencies with:\n"
            "  python -m pip install -r requirements.txt"
        ) from exc

    if not ffplay_available():
        raise RuntimeError(
            "FFplay is not on PATH. Install FFmpeg (includes ffplay) and restart "
            "your terminal so Windows can see the updated PATH."
        )


def main():
    args = parse_args()
    try:
        check_dependencies()
        video_path = validate_video_path(args.video)
        play(video_path, args.charset)
    except KeyboardInterrupt:
        return 0
    except (FileNotFoundError, AudioError, VideoError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    # Help Windows consoles print Unicode ASCII output consistently.
    if os.name == "nt":
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
            sys.stderr.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, OSError):
            pass
    sys.exit(main())
