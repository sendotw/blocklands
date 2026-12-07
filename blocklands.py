"""Read the Blocklands palettes from the files imported by Rex."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
APPEARANCES = ("grassland", "deepstone")


def load_palette(appearance):
    colors = {}
    slots = {}
    path = BASE_DIR / "themes" / f"Blocklands - {appearance.title()}"
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, value = (part.strip() for part in line.split("=", 1))
        if key == "palette":
            index, color = value.split("=", 1)
            slots[int(index)] = color.strip().upper()
        else:
            colors[key] = value.upper()
    return colors, slots
