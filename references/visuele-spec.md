# Visuele spec

De waarden hieronder zijn de standaard in `scripts/render_transcript.py`. Ze
komen uit de screenshots van Linux week 1 en week 2, zodat alles bij elkaar past.

## Kleuren

| Onderdeel | Waarde | Hex |
| --- | --- | --- |
| Achtergrond | rgb(34, 38, 50) | `#222632` |
| Tekst | rgb(231, 231, 231) | `#e7e7e7` |
| Cursor | rgb(200, 205, 215) | `#c8cdd7` |

Het is één kleur voor alle tekst. De script-output gebruikt geen ANSI, dus
kleuren toevoegen zou liegen over wat het programma doet.

## Typografie

- Font: Menlo 19 punten, op Linux DejaVu Sans Mono
- Regelafstand: 29 pixels, dus iets ruimer dan het font
- Geen vet, geen cursief, geen lijndikte variatie

## Marges

| Kant | Bereik |
| --- | --- |
| Links | 12 tot 20 pixels |
| Rechts | 70 tot 150 pixels |
| Boven | 10 tot 15 pixels |
| Onder | 28 tot 46 pixels |

De marges zijn bewust ongelijk. Een screenshot is een crop uit een venster, dus
de tekst staat nooit netjes gecentreerd. Zijn alle marges gelijk, dan ziet het
eruit als een generator in plaats van een scherm.

De rechterkant is het ruimst. Dat komt doordat het venster breder is dan de
langste regel.

## Prompt en cursor

Onderaan staat een promptregel `$ ` met daarachter een cursorblok van 9 bij 18
pixels. Een echte terminal geeft na een commando de prompt terug, dus een plaatje
dat na de output ophoudt ziet er afgekapt uit.

Gebruik `--no-prompt` alleen als je een commando wil laten zien dat nog loopt,
zoals een lopende monitor.

## Breedte

Het plaatje wordt zo breed als de langste regel plus de marges, met een minimum
van 700 pixels. Regels boven ongeveer 110 tekens maken het beeld breder dan een
scherm, en dan valt de verhouding weg. Breek zulke regels in het transcript of
kies een smaller commando.
