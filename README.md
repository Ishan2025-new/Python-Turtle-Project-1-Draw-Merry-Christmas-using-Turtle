# Draw Merry Christmas using Turtle

A Python script that uses the built-in `turtle` module to draw a festive **Merry Christmas** greeting with a decorated Christmas tree, brown trunk, yellow star topper, and colorful ornaments on a black background.

## Demo

Watch the recorded output in [Output_demo.mp4](Output_demo.mp4).

## Features

- **Festive Greeting**: Writes `"Merry"` (red) and `"Christmas"` (green) centered at the top using the bold `Harrington` font (`30pt`).
- **Layered Christmas Tree**: Draws two stacked, filled green triangles using `draw_triangle()`.
- **Tree Trunk**: Adds a filled brown rectangular trunk (`20 × 40`) beneath the tree.
- **Star Topper**: Draws a 5-pointed yellow star at the top using `draw_star()`.
- **Colorful Ornaments**: Places 7 decorative dots (`red`, `blue`, `purple`, `white`, `orange`, `yellow`) around the tree and base.

## Project Structure

```text
Draw Merry Christmas using Turtle/
├── merry_christmas_25_12_2026.py   # Main Turtle graphics script
├── Output_demo.mp4                 # Demo recording of the output
└── README.md                       # Project documentation
```

## Prerequisites

- **Python 3.x** (uses only the standard library `turtle` module, which requires `tkinter` — included with standard Python installers on Windows and macOS).
- No third-party packages are required.

> **Note:** On systems where the `Harrington` font is not installed, `turtle` automatically falls back to a default font.

## How to Run

### Using Python IDLE

1. Open **Python IDLE**.
2. Go to **File → Open...** and select `merry_christmas_25_12_2026.py`.
3. Press **F5** (or choose **Run → Run Module**).

### Using the Terminal

```bash
python merry_christmas_25_12_2026.py
```

The Turtle window stays open until you close it manually (`turtle.done()`).

## Code Overview

| Element | Turtle Name | Details |
| --- | --- | --- |
| Background | `screen` | Black (`screen.bgcolor("black")`) |
| Greeting Text | `tirkamaan` | `"Merry"` at `(0, 150)` in red, `"Christmas"` at `(0, 110)` in green |
| Tree & Trunk | `pedh` | Two green triangles (sizes `100` and `140`) plus a `20 × 40` brown trunk at `(-10, -120)` |
| Star Topper | `tara` | 5-pointed yellow star (size `20`) starting at `(-10, 50)` |
| Ornaments | `ornaments` | Seven `10px` dots positioned using `position_and_colors` |

## Customization

- **Text & font**: Update the strings, colors, or `style = ("Harrington", 30, "bold")` tuple in `merry_christmas_25_12_2026.py`.
- **Ornaments**: Add, remove, or recolor `((x, y), "color")` entries in the `position_and_colors` list.
- **Tree size**: Adjust the initial `size` value or loop count (`range(2)`) to change the number of tiers.
- **Drawing speed**: Add `<turtle_name>.speed(...)` (e.g., `0` for fastest or `1` for slowest) to adjust animation speed.
