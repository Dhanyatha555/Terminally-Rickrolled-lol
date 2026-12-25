"""Retro terminal setup, rendering, and cleanup."""

import shutil
import sys
import time

if sys.platform == "win32":
    import ctypes
    import ctypes.wintypes

ESC = "\033"
GREEN = f"{ESC}[32m"
RESET = f"{ESC}[0m"
HIDE_CURSOR = f"{ESC}[?25l"
SHOW_CURSOR = f"{ESC}[?25h"
ALT_SCREEN = f"{ESC}[?1049h"
MAIN_SCREEN = f"{ESC}[?1049l"
HOME = f"{ESC}[H"
CLEAR = f"{ESC}[2J"
ERASE_DOWN = f"{ESC}[J"
BLACK_BG = f"{ESC}[40m"


def enable_windows_ansi():
    """Turn on Virtual Terminal processing so ANSI colors work in Windows consoles."""
    if sys.platform != "win32":
        return

    handle = ctypes.windll.kernel32.GetStdHandle(-11)
    mode = ctypes.wintypes.DWORD()
    if not ctypes.windll.kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
        return
    ctypes.windll.kernel32.SetConsoleMode(handle, mode.value | 0x0004)


def terminal_size():
    size = shutil.get_terminal_size(fallback=(80, 24))
    cols = max(20, size.columns)
    rows = max(10, size.lines - 1)
    return cols, rows


def setup_terminal():
    enable_windows_ansi()
    sys.stdout.write(ALT_SCREEN + HIDE_CURSOR + BLACK_BG + GREEN + CLEAR + HOME)
    sys.stdout.flush()


def restore_terminal():
    sys.stdout.write(RESET + SHOW_CURSOR + MAIN_SCREEN)
    sys.stdout.flush()


def write_screen(text):
    """Redraw the screen from the top-left. One flush keeps flicker low."""
    sys.stdout.write(HOME + BLACK_BG + GREEN + text + ERASE_DOWN)
    sys.stdout.flush()


def show_startup():
    """Short retro boot sequence before playback starts."""
    banner = [
        "========================================",
        "   TERMINAL RICKROLL  //  ASCII VIDEO   ",
        "========================================",
        "",
        "> initializing decoder...",
        "> mapping luminance to glyph palette...",
        "> syncing audio stream...",
    ]
    write_screen("\n".join(banner))
    time.sleep(0.25)

    bar_width = 28
    for step in range(bar_width + 1):
        filled = "#" * step
        empty = "-" * (bar_width - step)
        percent = int(step / bar_width * 100)
        boot = "\n".join(banner + ["", f"> loading  [{filled}{empty}] {percent:3d}%"])
        write_screen(boot)
        time.sleep(0.035)

    write_screen("\n".join(banner + ["", "> ready.  press Ctrl+C to abort."]))
    time.sleep(0.3)
