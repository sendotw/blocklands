#!/usr/bin/env python3
"""Preview the Rex palette and Codex syntax and diff colors."""

import argparse
import plistlib
from shutil import get_terminal_size

from blocklands import APPEARANCES, BASE_DIR, load_palette

TERRAIN = (
    "                               yy ",
    "                              yyyy",
    "     GGG                       yy ",
    "    GgGGG             GGG         ",
    "   GGgGGGG           GGgGG        ",
    "     oi             GGgGGGG       ",
    "     oi    ggg         oi         ",
    "gggggoiggggGGGggg      oiggggggggg",
    "ooioooiiooooiiioiggggggoiiioooiioo",
    "iooiiooooiioooiiiBBBBBBiiooioooiii",
    "..ii...oo...ii..iibbbbi.....ii....",
    "......i..cC......iibbii....o......",
    ".....rr...c...i......i..mM........",
    "..i...r......i..y...i....m......i.",
)

PIXELS = {
    " ": None, ".": 8, "i": 7, "o": 3, "g": 2, "G": 10,
    "b": 4, "B": 12, "c": 6, "C": 14, "r": 1, "m": 5,
    "M": 13, "y": 11,
}
RESET = "\033[0m"


def foreground(index):
    return f"\033[{30 + index if index < 8 else 90 + index - 8}m"


def background(index):
    if index is None:
        return "\033[49m"
    return f"\033[{40 + index if index < 8 else 100 + index - 8}m"


def truecolor(hex_color, channel):
    rgb = ";".join(str(component) for component in bytes.fromhex(hex_color[1:]))
    return f"\033[{channel};2;{rgb}m"


def show_diff(appearance, columns):
    theme_path = BASE_DIR / "codex-themes" / f"blocklands-{appearance}.tmTheme"
    with theme_path.open("rb") as source:
        defaults, *rules = plistlib.load(source)["settings"]
    by_scope = {rule["scope"].split(",")[0]: rule["settings"] for rule in rules}
    foreground_color = defaults["settings"]["foreground"]
    code_color = truecolor(foreground_color, 38)
    comment_color = truecolor(by_scope["comment"]["foreground"], 38)
    string_color = truecolor(by_scope["string"]["foreground"], 38)

    path = "world/terrain.py" if columns >= 29 else "terrain.py"
    print(f"\n  {comment_color}diff -- {path}{RESET}")
    rows = (
        ("-", "markup.deleted", "stone"),
        ("+", "markup.inserted", "mossy_stone"),
    )
    variable = "material" if columns >= 28 else "tile"
    width = min(columns - 2, 43)
    for marker, scope, message in rows:
        fill = truecolor(by_scope[scope]["background"], 48)
        prefix = f"{marker} {variable} = "
        literal = f'"{message}"'
        print(f"  {fill}{code_color}{prefix}{string_color}"
              f"{literal:<{max(0, width - len(prefix))}}{RESET}")


def show_selection(colors):
    for label, text_key, fill_key in (
        ("selected text", "selection-foreground", "selection-background"),
        ("cursor", "cursor-text", "cursor-color"),
    ):
        fill = truecolor(colors[fill_key], 48)
        text = truecolor(colors[text_key], 38)
        print(f"  {fill}{text} {label} {RESET}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--appearance", choices=APPEARANCES, help="Render this palette in truecolor."
    )
    args = parser.parse_args()
    columns = max(24, get_terminal_size().columns)
    if args.appearance:
        colors, slots = load_palette(args.appearance)
        page = truecolor(colors["background"], 48) + truecolor(colors["foreground"], 38)

        def ink(index):
            return truecolor(slots[index], 38)

        def fill(index):
            return truecolor(colors["background"] if index is None else slots[index], 48)
    else:
        page = ""
        ink = foreground
        fill = background

    title = args.appearance.title() if args.appearance else "Live ANSI"
    print(f"\n  {page}\033[1mBlocklands{RESET}  {title}\n")
    pixel = "  " if columns >= 2 * max(map(len, TERRAIN)) + 2 else " "
    for row in TERRAIN:
        visible_row = row[: max(0, (columns - 2) // len(pixel))]
        print("  " + "".join(fill(PIXELS[tile]) + pixel for tile in visible_row) + RESET)

    print()
    per_row = max(1, min(8, (columns - 13) // 6))
    for first in range(0, 16, per_row):
        slots_in_row = range(first, min(first + per_row, 16))
        chips = " ".join(
            fill(index) + "  " + RESET + f"{page} {index:02d}"
            for index in slots_in_row
        )
        print(f"  {page}ANSI {first:02d}–{slots_in_row[-1]:02d}  {chips}{RESET}")

    print()
    samples = (
        ((2, "+ new terrain"), (1, "− removed tile"), (3, "! low torchlight")),
        ((4, "world/grassland"), (6, "ore: crystal")),
    )
    for row in samples:
        if 2 + sum(len(label) for _, label in row) + 4 * (len(row) - 1) <= columns:
            print("  " + "    ".join(page + ink(slot) + label + RESET for slot, label in row))
        else:
            for slot, label in row:
                print("  " + page + ink(slot) + label + RESET)
    if args.appearance:
        show_diff(args.appearance, columns)
        print()
        show_selection(colors)
    else:
        print("  Select this text.")
    print()


if __name__ == "__main__":
    main()
