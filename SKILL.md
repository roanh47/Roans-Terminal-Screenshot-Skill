---
name: roans-terminal-screenshot-skill
description: "Maakt terminal-screenshots van commando's die je echt hebt gedraaid, als PNG die eruitziet als een crop uit een terminalvenster. Voor bewijs bij practica waar een screenshot verplicht is en er geen GUI in de buurt is."
version: 1.0.0
author: Roan
license: personal
metadata:
  hermes:
    tags: [screenshot, terminal, cli, bewijs, png, pillow, docker]
    trigger: "Als er een screenshot van terminal-output nodig is, of als een opdracht vraagt om bewijs van uitgevoerde commando's"
---

# Roans Terminal Screenshot Skill

Maakt een PNG die op een terminal-screenshot lijkt, van output die je zelf hebt
gedraaid. Handig bij practica waar een screenshot verplicht is als bewijs en je
alleen een shell hebt, zoals de Linux-opdrachten.

## De regel die voor alles gaat

Deze skill rendert, hij verzint niets. Wat in het plaatje staat moet de echte
stdout en stderr zijn van een commando dat je hebt uitgevoerd. Verzin nooit
output om een opdracht af te maken, dat is hetzelfde als liegen op je inleverwerk.

Zeg bij oplevering ook hoe het plaatje gemaakt is. Een docent mag weten dat het
een rendering van echte output is en geen screencapture van je scherm.

## Stap 1: draaien en transcript opslaan

Draai het commando en schrijf stdout en stderr samen naar een tekstbestand. Zet
de prompt zelf in het bestand, anders mist het plaatje de context.

```bash
{
  echo '$ ./foto_organiseer.sh "random fotos" maand'
  ./foto_organiseer.sh "random fotos" maand
} > /tmp/transcript.txt 2>&1
```

Moet het in een Linux-omgeving draaien en heb je alleen een Mac, gebruik dan een
container:

```bash
docker run --rm -v "$PWD:/src:ro" ubuntu:24.04 bash -lc '
  cp /src/script.sh /tmp/ && chmod 755 /tmp/script.sh
  cd /tmp
  { echo "\$ ./script.sh"; ./script.sh; } 2>&1
' > /tmp/transcript.txt
```

Regels die te breed worden zijn een probleem. Houd ze onder ongeveer 110 tekens,
anders wordt het plaatje breder dan een scherm en valt de opmaak weg.

## Stap 2: renderen

```bash
python3 scripts/render_transcript.py /tmp/transcript.txt screenshot.png
```

Opties:

- `--seed 7` kiest een andere margecombinatie, handig als je meerdere plaatjes maakt
- `--font-size 19` en `--line-height 29` zijn de standaardwaarden
- `--font /pad/Menlo.ttc` als het script het juiste font niet vindt
- `--no-prompt` laat de prompt met cursor weg, voor een lopend commando

Het script print de bestandsnaam en de afmetingen. Controleer daarna het plaatje
met de image-read tool: geen afgekapte regels, geen lege ruimte links, en de
tekst moet kloppen met het transcript.

## Stap 3: controleren

Loop deze punten langs voor je het plaatje inlevert:

- de output is echt gedraaid en niet nagetypt
- de prompt staat erin, met cursor, zoals een echte terminal
- geen regel is afgekapt of afgebroken
- de marges zijn niet rondom gelijk, dat ziet er anders uit als een generator
- de kleuren komen overeen met je andere screenshots

## Visuele spec

De standaardwaarden staan in `references/visuele-spec.md`. Kort: achtergrond
`#222632`, tekst `#e7e7e7`, Menlo 19 met regelafstand 29, links 12 tot 20 pixels,
rechts 70 tot 150, boven 10 tot 15, onder 28 tot 46. Die ongelijke marges zijn
express, want een echte crop uit een venster is ook niet gecentreerd.

## Als er wel een GUI is

Heb je een echt scherm, maak dan een echte screencapture. Dat is altijd beter
dan een rendering.

macOS, één venster:

```bash
screencapture -l "$(osascript -e 'tell app "Terminal" to id of window 1')" -o shot.png
```

macOS, een rechthoek:

```bash
screencapture -R 0,0,1200,400 -o shot.png
```

Linux met X11:

```bash
import -window root shot.png
```

## Valkuuren

- Docker op colima mount alleen je home, niet `/tmp`. Zet testbestanden dus in een
  map onder je home of mount expliciet wat je nodig hebt.
- Permissiefouten testen lukt niet als root in de container. Maak het bestand
  onleesbaar en draai als `65534` met `setpriv --reuid=65534 --regid=65534
  --clear-groups`.
- Een script dat met `cp` werkt geeft bij een gebrek aan rechten een andere
  melding dan je verwacht. Lees het transcript na, niet alleen het plaatje.
- ANSI-kleuren komen niet mee. Wil je kleur in het beeld, dan moet je die zelf
  per regel toevoegen. Standaard is alles één kleur.
- `md5sum` bestaat niet op macOS, daar heet het `md5`. Voor renders maakt dat
  niets uit, voor de transcripten wel.

## Checklist bij inleveren

- [ ] transcript bewaard, zodat het plaatje na te trekken is
- [ ] plaatje geopend en visueel gecontroleerd
- [ ] prompt met cursor zichtbaar
- [ ] zelfde thema als de andere screenshots van dat vak
- [ ] in de tekst gezegd dat het een rendering van echte output is
