#!/usr/bin/env python3
"""Press Ctrl+Q to capture the screen and save it locally.

A small personal screenshot tool. It listens for a global hotkey,
grabs the current screen with Pillow, and writes a timestamped PNG
into the output folder. Nothing is sent anywhere; files stay on disk.

Quit with Ctrl+Shift+Q (or Ctrl+C in this terminal).
"""

from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

from PIL import ImageGrab
from pynput import keyboard

# Where screenshots are written. Change this if you like.
OUTPUT_DIR = Path(__file__).resolve().parent / "screenshots"


def capture() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
    path = OUTPUT_DIR / f"screenshot_{stamp}.png"
    try:
        image = ImageGrab.grab()
        image.save(path)
        print(f"[saved] {path}  ({image.width}x{image.height})")
    except Exception as exc:  # keep the listener alive on any single failure
        print(f"[error] capture failed: {exc}", file=sys.stderr)


def quit_tool() -> None:
    print("\n[exit] stopping listener.")
    # Returning False from the listener callback stops it.
    raise keyboard.Listener.StopException


def main() -> int:
    print("Screenshot tool running.")
    print("  Ctrl+Q        -> capture screen and save")
    print("  Ctrl+Shift+Q  -> quit")
    print(f"  Saving to     -> {OUTPUT_DIR}")
    print("Leave this window open. Press Ctrl+C to stop.\n")

    hotkeys = {
        "<ctrl>+q": capture,
        "<ctrl>+<shift>+q": quit_tool,
    }
    try:
        with keyboard.GlobalHotKeys(hotkeys) as listener:
            listener.join()
    except keyboard.Listener.StopException:
        pass
    except KeyboardInterrupt:
        print("\n[exit] interrupted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
