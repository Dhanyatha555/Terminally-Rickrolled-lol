# Terminal Rickroll

Because getting Rickrolled wasn't chaotic enough — now you can experience it entirely in your terminal, in glorious ASCII art with synchronized audio.

Play a **local** video as green ASCII art in Windows Terminal or PowerShell, with the original audio via FFplay.

This project does **not** include any video or music. You supply a file you have the right to play.

## Requirements

- Python 3.12 or later
- [FFmpeg](https://ffmpeg.org/download.html) with **FFplay** on PATH (`ffplay -version` should work)
- Windows Terminal or a modern PowerShell console (ANSI color support)

FFmpeg is used only for audio. OpenCV draws the ASCII frames.

## Install

```powershell
cd terminal-rickroll
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If execution policy blocks the venv script:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Run

Put a video in `assets` (or anywhere else) and pass the path:

```powershell
python main.py .\assets\your-video.mp4
```

Optional darker-to-brighter character palette:

```powershell
python main.py --charset " .:-=+*#%@" .\assets\your-video.mp4
```

Press **Ctrl+C** to stop. The terminal is restored and FFplay is terminated.

## How it works

| File | Role |
| --- | --- |
| `main.py` | CLI (`argparse`), path checks, dependency errors |
| `src/ascii_converter.py` | Grayscale, resize for the terminal, brightness → ASCII |
| `src/video_player.py` | OpenCV frames, FPS timing, audio/video start, skip-if-behind |
| `src/audio_player.py` | Audio-only FFplay subprocess |
| `src/terminal_ui.py` | ANSI colors, cursor, boot animation, cleanup |

## Tips

- Use a reasonably sized window. Very small terminals still work but look blocky.
- If you hear audio but see no green text, run inside **Windows Terminal**, not a host that strips ANSI.
- If playback is choppy, shrink the window or use a lower-resolution source file.

## License

Code is yours to use for this project. Do not redistribute copyrighted media with the repo.
