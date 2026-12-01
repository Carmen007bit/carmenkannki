# 🔥 Social-Media-Trends mit Apify

Filtert **TikTok** und **Instagram** über die [Apify](https://apify.com)-API nach
aktuellen Trends: rankt Hashtags und Top-Posts nach gewichtetem, zeitkorrigiertem
Engagement und exportiert alles als CSV.

Es gibt **zwei Wege**, Apify zu nutzen – du kannst beide parallel verwenden:

- **Weg A – Live über MCP:** Claude ruft Apify direkt im Chat auf (kein Code).
- **Weg B – Dieses Projekt:** Ein wiederholbares Python-Programm für Reports/Automatisierung.

---

## 0. Voraussetzung: Apify-Token

1. Kostenlos anmelden auf [apify.com](https://apify.com)
2. **Settings → Integrations → API tokens** → Token kopieren
   (beginnt mit `apify_api_…`)

> Der kostenlose Plan enthält monatliches Guthaben – zum Testen völlig ausreichend.

---

## Weg A – Live-Verbindung über MCP

So kann Claude (in Claude Code / Claude Desktop) Apify **direkt** aufrufen:

1. Kopiere `.mcp.json.example` zu `.mcp.json`.
2. Setze deinen Token als Umgebungsvariable, z. B.:
   ```bash
   export APIFY_TOKEN="apify_api_xxxxxxxx"
   ```
3. Claude Code neu starten. Danach kannst du einfach schreiben:
   > „Hol die Top-TikToks zum Hashtag #ki der letzten Woche und finde die Trends.“

Die Konfiguration zeigt auf den offiziellen Apify-MCP-Server
`https://mcp.apify.com`. Dort stehen fertige Actors für TikTok, Instagram,
YouTube, Reddit u. v. m. bereit.

> `.mcp.json` und `.env` stehen in `.gitignore` – dein Token wird **nie**
> mitgecommittet.

---

## Weg B – Das Python-Projekt

### Installation
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env      # dann Token in .env eintragen
```

### Nutzung
```bash
# TikTok + Instagram zu mehreren Hashtags
python src/main.py --platform both --hashtags fitness ernaehrung --limit 80

# Nur TikTok
python src/main.py --platform tiktok --hashtags ki

# Nur Instagram, weniger Ergebnisse
python src/main.py --platform instagram --hashtags reisen --limit 50
```

### Ergebnis
- **Konsole:** Top-10-Trend-Hashtags + Top-5-Posts
- **CSV** im Ordner `output/`:
  - `trends_hashtags_*.csv` – Ranking der Themen
  - `trends_posts_*.csv` – die stärksten Einzel-Posts

---

## Wie wird „Trend“ berechnet?

Jeder Post erhält einen **Score**:

```
Score = (Likes×1 + Kommentare×3 + Shares×5 + Views×0.05) × Aktualität
```

- **Kommentare & Shares** zählen mehr als Likes – sie sind das stärkere Signal.
- **Aktualität** ist ein exponentieller Abfall (Halbwertszeit 7 Tage): Ein Post
  von heute zählt voll, einer von vor zwei Wochen nur noch ein Viertel.
- Pro Hashtag werden die Post-Scores summiert → das ergibt das Themen-Ranking.

Gewichte und Halbwertszeit lassen sich in `src/trends.py` (`WEIGHTS`,
`half_life_days`) anpassen.

---

## Projektstruktur
```
├── .mcp.json.example    # Vorlage für die Live-MCP-Verbindung (Weg A)
├── .env.example         # Vorlage für den API-Token (Weg B)
├── requirements.txt
├── src/
│   ├── config.py        # Token & Actor-IDs
│   ├── fetch.py         # Daten holen + auf gemeinsames Schema normalisieren
│   ├── trends.py        # Scoring & Ranking
│   └── main.py          # CLI
└── output/              # CSV-Reports
```

## Verwendete Apify-Actors
| Plattform | Actor |
|-----------|-------|
| TikTok    | `clockworks/tiktok-scraper` |
| Instagram | `apify/instagram-scraper` |

Nutze Social-Media-Daten nur im Rahmen der jeweiligen Nutzungsbedingungen und des
Datenschutzrechts (DSGVO).
