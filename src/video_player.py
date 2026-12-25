"""Read video frames and render them as timed ASCII art."""

import time

import cv2

from ascii_converter import frame_to_ascii, target_size
from audio_player import start_audio, stop_audio
from terminal_ui import restore_terminal, setup_terminal, show_startup, terminal_size, write_screen


class VideoError(RuntimeError):
    """Raised when a video file cannot be opened or read."""


def open_capture(video_path):
    capture = cv2.VideoCapture(str(video_path))
    if not capture.isOpened():
        raise VideoError(
            f"Could not open '{video_path}'. Check that the path is valid and "
            "that the file is a supported video format."
        )
    return capture


def play(video_path, charset):
    """Play ASCII video with FFplay audio, keeping wall-clock sync with FPS."""
    capture = open_capture(video_path)
    fps = capture.get(cv2.CAP_PROP_FPS)
    if fps is None or fps <= 1:
        fps = 24.0
    frame_duration = 1.0 / fps

    source_width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH)) or 1
    source_height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 1

    audio_process = None
    setup_terminal()
    try:
        show_startup()
        audio_process = start_audio(video_path)
        start_time = time.perf_counter()
        frame_index = 0

        while True:
            ok, frame = capture.read()
            if not ok:
                break

            cols, rows = terminal_size()
            ascii_cols, ascii_rows = target_size(source_width, source_height, cols, rows)
            art = frame_to_ascii(frame, ascii_cols, ascii_rows, charset)
            write_screen(art)

            frame_index += 1
            target = start_time + frame_index * frame_duration
            now = time.perf_counter()
            if now < target:
                time.sleep(target - now)
            else:
                skip = int((now - target) / frame_duration)
                for _ in range(skip):
                    if not capture.grab():
                        break
                    frame_index += 1
    finally:
        capture.release()
        stop_audio(audio_process)
        restore_terminal()
