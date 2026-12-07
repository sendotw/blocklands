# Blocklands for Rex

Blocklands is an original voxel terrain theme in two variants. Grassland uses a warm sand background with moss green and mineral blue. Deepstone uses mossy slate with ore and torchlight accents.

| Rex appearance | Rex theme | Codex syntax theme |
| --- | --- | --- |
| Light | [Blocklands - Grassland](<themes/Blocklands - Grassland>) | [blocklands-grassland](codex-themes/blocklands-grassland.tmTheme) |
| Dark | [Blocklands - Deepstone](<themes/Blocklands - Deepstone>) | [blocklands-deepstone](codex-themes/blocklands-deepstone.tmTheme) |

## blocklands-preview

Terminal captures from the Grassland and Deepstone tabs in the Rex `blocklands-preview` session. Both show the pixel terrain, all 16 ANSI colors, a sample diff, the selection, and the cursor.

### Grassland · Light

![Grassland preview with a warm sand background, green terrain, ANSI colors, and a light diff](docs/screenshots/blocklands-preview-grassland.png)

### Deepstone · Dark

![Deepstone preview with a dark slate background, bright terrain, ANSI colors, and a dark diff](docs/screenshots/blocklands-preview-deepstone.png)

Open the `blocklands-preview` session in Rex to switch between the two tabs, or run `python3 preview.py --appearance grassland` or `python3 preview.py --appearance deepstone` from this directory.

## Installation and use

Import the two files from `themes/` in Rex's Theme settings and select the corresponding light and dark themes. In the Interface settings, enable theme tinting to use the palette in the sidebar and tabs.

Copy the two `.tmTheme` files into `${CODEX_HOME:-$HOME/.codex}/themes/` and select one with `/theme`. The launcher also selects the matching theme when the terminal reports either Blocklands background color.

On this Mac, the launcher is available as `blocklands-codex` from any directory.

```sh
blocklands-codex resume
```

You can also run the script directly from this folder.

```sh
python3 blocklands-codex.py resume
```

After changing Rex appearance, reopen the Codex session to refresh its composer colors and select the matching diff theme. When the terminal returns a different color or cannot report its background, Codex uses its own configuration. Pass `--appearance grassland` or `--appearance deepstone` before the Codex arguments to select explicitly.

```sh
python3 blocklands-codex.py --appearance grassland resume
python3 preview.py
python3 preview.py --appearance grassland
```

Run the preview without an appearance to see the terminal's live ANSI palette. With an explicit appearance, it draws the selected palette in truecolor and adds selection, cursor, and diff samples, even when the terminal is using another theme. Use Codex's `/theme` preview to inspect its native diff rendering.
