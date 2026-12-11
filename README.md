# Roans Terminal Screenshot Skill

Turns terminal output into a PNG that looks like a screenshot.

Used for practical reports that require screenshot proof, like the Linux
assignments. The output in the image is always really executed, the script only
renders it.

## Contents

- `SKILL.md` - the skill itself, with the workflow and the rules
- `scripts/render_transcript.py` - transcript to PNG
- `references/visual-spec.md` - colours, font, margins and why

## Quick use

```bash
{
  echo '$ ls -la'
  ls -la
} > /tmp/transcript.txt 2>&1

python3 scripts/render_transcript.py /tmp/transcript.txt shot.png
```

Requires Python 3 and Pillow.

## What it does not do

The script does not run your commands and it does not invent output. That stays
manual work, precisely because the point is proof.
