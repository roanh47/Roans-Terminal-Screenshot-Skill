---
name: roans-terminal-screenshot-skill
description: "Turns real terminal output into a PNG that looks like a cropped terminal screenshot. For assignments that require screenshot proof on a machine without a GUI."
version: 1.1.0
author: Roan
license: personal
metadata:
  hermes:
    tags: [screenshot, terminal, cli, proof, png, pillow, docker]
    trigger: "When a screenshot of terminal output is needed, or an assignment asks for proof of executed commands"
---

# Roans Terminal Screenshot Skill

Turns terminal output into a PNG that looks like a screenshot. Built for
practicals that require a screenshot as proof and where the only thing on hand
is a shell, like the Linux assignments.

## The one rule that beats everything

This skill renders, it never invents. Everything in the image has to be the real
stdout and stderr of a command you ran. Do not type output by hand to finish an
assignment, that is the same as lying on your submission.

Say how the image was made when you hand it in. A teacher is allowed to know it
is a rendering of real output, not a capture of your screen.

## Step 1: run it and save the transcript

Run the command and write stdout and stderr to one text file. Put the prompt
line in the file yourself, otherwise the image loses its context.

```bash
{
  echo '$ ./organize_photos.sh "random photos" month'
  ./organize_photos.sh "random photos" month
} > /tmp/transcript.txt 2>&1
```

If it has to run on Linux and you only have a Mac, use a container:

```bash
docker run --rm -v "$PWD:/src:ro" ubuntu:24.04 bash -lc '
  cp /src/script.sh /tmp/ && chmod 755 /tmp/script.sh
  cd /tmp
  { echo "\$ ./script.sh"; ./script.sh; } 2>&1
' > /tmp/transcript.txt
```

Keep lines under about 110 characters. Longer lines make the image wider than a
screen and the composition falls apart.

## Step 2: render

```bash
python3 scripts/render_transcript.py /tmp/transcript.txt screenshot.png
```

Options:

- `--seed 7` picks another set of margins, useful when making several images
- `--font-size 19` and `--line-height 29` are the defaults
- `--font /path/Menlo.ttc` when the script cannot find a monospace font
- `--no-prompt` leaves out the prompt and cursor, for a command that is still running

The script prints the file name and the dimensions. Open the image with the
image read tool afterwards: no cut off lines, no empty band on the left, and the
text has to match the transcript.

## Step 3: check the result

- the output is really executed, not typed by hand
- the prompt is there, with a cursor, like a real terminal
- no line is cut off or wrapped
- the margins are not equal on all sides, equal margins look generated
- the colours match your other screenshots

## Visual spec

The defaults live in `references/visual-spec.md`. Short version: background
`#222632`, text `#e7e7e7`, Menlo 19 with 29 pixel line height, left 12 to 20
pixels, right 70 to 150, top 10 to 15, bottom 28 to 46. The uneven margins are
on purpose, a real crop from a window is not centred either.

## When there is a real screen

A real screenshot beats a rendering. Use one whenever you have a GUI.

macOS, single window:

```bash
screencapture -l "$(osascript -e 'tell app "Terminal" to id of window 1')" -o shot.png
```

macOS, rectangle:

```bash
screencapture -R 0,0,1200,400 -o shot.png
```

Linux with X11:

```bash
import -window root shot.png
```

## Pitfalls

- Docker on colima mounts your home, not `/tmp`. Keep test files under your home or mount them explicitly.
- Permission errors cannot be tested as root inside a container. Make the file unreadable and run as `65534` with `setpriv --reuid=65534 --regid=65534 --clear-groups`.
- A script that uses `cp` returns a different message than you expect when permissions are wrong. Read the transcript, not just the image.
- ANSI colours are not carried over. Everything is one colour by default.
- `md5sum` does not exist on macOS, it is `md5` there.

## Delivery checklist

- [ ] transcript kept, so the image can be traced back
- [ ] image opened and checked by eye
- [ ] prompt with cursor visible
- [ ] same theme as the other screenshots of that course
- [ ] stated in the text that it is a rendering of real output
