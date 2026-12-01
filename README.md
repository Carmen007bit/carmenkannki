# Carmen kann KI (@carmenkannki)

Arbeitsrepo für Social-Media-Inhalte. Die Zentrale ist der Notion-Hub, siehe `CLAUDE.md`.

- `karussells/`: Folien-Renderer und alle Karussells
- `recherche/`: Apify-Werkzeug für Trend-Recherche auf TikTok und Instagram (Anleitung in `recherche/README.md`, braucht einen Apify-Token)

## Karussells bauen

```bash
python3 karussells/src/<wochendatei>.py      # schreibt spec.json je Ordner
node karussells/src/render.js karussells/<ordner>/spec.json karussells/<ordner>
```

Ergebnis: Folien als JPEG (1080 × 1350) im Ordner. JPEG, weil TikTok-Fotobeiträge kein PNG annehmen.
Benötigt Node mit Playwright und Python mit Pillow.
