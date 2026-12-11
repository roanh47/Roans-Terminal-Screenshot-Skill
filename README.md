# Roans Terminal Screenshot Skill

Een skill die van terminal-output een PNG maakt die op een screenshot lijkt.

Gebruikt voor practicumverslagen waar een screenshot verplicht is als bewijs,
zoals de Linux-opdrachten. De output in het plaatje is altijd echt gedraaid, het
script rendert alleen.

## Inhoud

- `SKILL.md` - de skill zelf, met de werkwijze en de regels
- `scripts/render_transcript.py` - transcript naar PNG
- `references/visuele-spec.md` - kleuren, font, marges en waarom

## Snel gebruiken

```bash
{
  echo '$ ls -la'
  ls -la
} > /tmp/transcript.txt 2>&1

python3 scripts/render_transcript.py /tmp/transcript.txt shot.png
```

Vereist Python 3 en Pillow.

## Wat het niet doet

Het script draait je commando's niet en verzint geen output. Dat blijft handwerk,
juist omdat het bewijs moet zijn.
