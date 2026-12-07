#!/usr/bin/env python3
"""Pair Codex syntax and diff colors with the active Rex terminal."""

import argparse
import os
import re
import select
import sys
import termios
import time
import tty

from blocklands import APPEARANCES, load_palette

OSC_BACKGROUND = re.compile(
    rb"\x1b\]11;rgb:([0-9a-f]{1,4})/([0-9a-f]{1,4})/"
    rb"([0-9a-f]{1,4})(?:\x07|\x1b\\)",
    re.IGNORECASE,
)


def terminal_background():
    """Query the terminal's default background through OSC 11."""
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        return None

    try:
        with open("/dev/tty", "r+b", buffering=0) as terminal:
            fd = terminal.fileno()
            original = termios.tcgetattr(fd)
            try:
                tty.setcbreak(fd, termios.TCSANOW)
                terminal.write(b"\033]11;?\033\\")
                deadline = time.monotonic() + 0.5
                response = bytearray()
                while len(response) < 128 and time.monotonic() < deadline:
                    remaining = max(0, deadline - time.monotonic())
                    if not select.select([fd], [], [], remaining)[0]:
                        break
                    byte = terminal.read(1)
                    if not byte:
                        break
                    response.extend(byte)
                    match = OSC_BACKGROUND.search(response)
                    if match:
                        return "#" + "".join(
                            f"{round(255 * int(ch, 16) / (16 ** len(ch) - 1)):02X}"
                            for ch in match.groups()
                        )
            finally:
                termios.tcsetattr(fd, termios.TCSANOW, original)
    except (OSError, termios.error):
        pass
    return None


def appearance_for(background):
    if background is None:
        return None
    for appearance in APPEARANCES:
        colors, _ = load_palette(appearance)
        if background == colors["background"]:
            return appearance
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--appearance", choices=("auto", *APPEARANCES), default="auto"
    )
    parser.add_argument("--print-theme", action="store_true")
    parser.add_argument("codex_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    appearance = args.appearance
    if appearance == "auto":
        appearance = appearance_for(terminal_background())
    theme = f"blocklands-{appearance}" if appearance else None

    if args.print_theme:
        print(theme or "no Blocklands theme detected")
        return 0 if theme else 1

    command = ["codex"]
    if theme:
        command += ["-c", f'tui.theme="{theme}"']
    codex_args = args.codex_args
    if codex_args[:1] == ["--"]:
        codex_args = codex_args[1:]
    try:
        os.execvp("codex", command + codex_args)
    except OSError as error:
        parser.exit(1, f"Could not start Codex: {error}\n")


if __name__ == "__main__":
    sys.exit(main())
