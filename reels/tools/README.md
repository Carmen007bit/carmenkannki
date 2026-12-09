# Werkzeuge für Talking-Head-Reels

- `transcribe.py <wav…>`: Abschrift mit Wort-Zeitstempeln (faster-whisper, Modell small). WAV vorher mit ffmpeg erzeugen: `-map 0:a:1 -ac 1 -ar 16000` (iPhone-Videos haben zwei Tonspuren, die AAC-Spur ist die zweite).
- `masks.py <frames> <masks> <schritt> [max]`: Personen-Masken mit rembg (birefnet-portrait). Braucht viel Speicher, deshalb pro Prozess nur 1 Bild: in einer Schleife mit `max=1` aufrufen, z. B. jedes 3. Bild.
- `composite.py <frames> <masks> <hintergrund.png> <out>`: setzt Carmen vor einen neuen Hintergrund, Masken dazwischen werden überblendet, leichter Schatten auf der Wand.
- `wand_hell.png`: ruhige helle Wand, 1080 × 1920.
