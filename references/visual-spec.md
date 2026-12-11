# Visual spec

These are the defaults in `scripts/render_transcript.py`. They come from the
Linux week 1 and week 2 screenshots, so everything sits together nicely.

## Colours

| Part | Value | Hex |
| --- | --- | --- |
| Background | rgb(34, 38, 50) | `#222632` |
| Text | rgb(231, 231, 231) | `#e7e7e7` |
| Cursor | rgb(200, 205, 215) | `#c8cdd7` |

One colour for all text. The script output carries no ANSI, so adding colour
would lie about what the program does.

## Typography

- Font: Menlo 19 points, DejaVu Sans Mono on Linux
- Line height: 29 pixels, a little roomier than the font
- No bold, no italic, no stroke width variation

## Margins

| Side | Range |
| --- | --- |
| Left | 12 to 20 pixels |
| Right | 70 to 150 pixels |
| Top | 10 to 15 pixels |
| Bottom | 28 to 46 pixels |

The margins are deliberately uneven. A screenshot is a crop from a window, so
text is never centred. Equal margins on all sides look like a generator instead
of a screen.

The right side is the widest. The window is wider than the longest line.

## Prompt and cursor

The bottom line is a `$ ` prompt with a cursor block of 9 by 18 pixels behind
it. A real terminal gives the prompt back after a command, so an image that
stops after the output looks cut off.

Use `--no-prompt` only to show a command that is still running, like a live
monitor.

## Width

The image is as wide as the longest line plus the margins, with a minimum of 700
pixels. Lines over about 110 characters make the image wider than a screen and
the proportions fall apart. Wrap those lines in the transcript or pick a
narrower command.
