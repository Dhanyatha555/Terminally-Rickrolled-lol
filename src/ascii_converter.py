"""Convert video frames into ASCII art."""

import cv2
import numpy as np

# Dark-to-bright palette. Override from the CLI if you want denser or lighter art.
DEFAULT_CHARSET = " .:-=+*#%@"

# Terminal glyphs are roughly twice as tall as they are wide.
CHAR_ASPECT = 2.0


def target_size(frame_width, frame_height, term_cols, term_rows):
    """Pick ASCII width/height that fits the terminal and keeps video aspect ratio."""
    if frame_width <= 0 or frame_height <= 0 or term_cols <= 0 or term_rows <= 0:
        return 1, 1

    width = term_cols
    height = max(1, int(frame_height / frame_width * width / CHAR_ASPECT))
    if height > term_rows:
        height = term_rows
        width = max(1, int(frame_width / frame_height * height * CHAR_ASPECT))

    return max(1, min(width, term_cols)), max(1, min(height, term_rows))


def frame_to_ascii(frame, cols, rows, charset=DEFAULT_CHARSET):
    """Resize a BGR/gray OpenCV frame and map brightness to ASCII characters."""
    if not charset:
        charset = DEFAULT_CHARSET

    gray = frame if frame.ndim == 2 else cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, (cols, rows), interpolation=cv2.INTER_AREA)

    scale = (len(charset) - 1) / 255.0
    indices = np.clip((resized.astype(np.float32) * scale).astype(np.int32), 0, len(charset) - 1)
    glyphs = np.array(list(charset))[indices]
    return "\n".join("".join(row) for row in glyphs)
