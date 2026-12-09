# Reel „Vorstellung“ (09.12.2026)

20 Sek., 1080 × 1920, 30 fps, ohne Ton (Musik in der App).

| Zeit | Inhalt |
| --- | --- |
| 0–3,5 s | Clip A (Comic-Carmen winkt, Higgsfield Seedance 2.0 Fast aus `start_comic.png`) + Hook |
| 3,5–9 s | Setup: drei Schritte |
| 9–13,5 s | Clip B (Schreibtisch-B-Roll, Seedance 2.0 Fast) + Textzeile |
| 13,5–17 s | Beweis: 20 Sek. / 21 Min. / 25 Credits |
| 17–20 s | Ende: „Mein Setup als Spickzettel: Kommentier SETUP.“ |

Bauen (im Ordner mit `clips/clipA.mp4`, `clips/clipB.mp4`):

    node frames.js scenes.html f_hook hook 3.5 1
    node frames.js scenes.html f_setup setup 5.5 0
    node frames.js scenes.html f_broll broll 4.5 1
    node frames.js scenes.html f_proof proof 3.5 0 <MIN> <CREDITS>
    node frames.js scenes.html f_ende ende 3 0
    ./assemble.sh
    # danach seg/1–5 per ffmpeg concat zusammenfügen

Higgsfield-Prompt Clip B: „Cinematic vertical shot, slow dolly-in toward a tidy home desk in the evening. An open laptop whose screen glows soft coral pink, a smartphone on a small tripod next to it, a mug of tea with gentle steam. Moody dark aubergine purple ambient light with warm golden fairy-light bokeh in the background, shallow depth of field. Calm, cozy, creative workspace. No people, no hands, no readable text, no logos, no brand names.“
