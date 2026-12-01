"""Zentrale Konfiguration: Token laden und Apify-Actor-IDs festlegen."""
from __future__ import annotations

import os

from dotenv import load_dotenv

# Lädt Variablen aus einer .env-Datei (falls vorhanden) in die Umgebung.
load_dotenv()

APIFY_TOKEN = os.getenv("APIFY_TOKEN")

# Offizielle / etablierte Apify-Actors für die jeweilige Plattform.
# (Actor-IDs sind stabil; die "slug"-Namen funktionieren ebenfalls.)
ACTORS = {
    "tiktok": "clockworks/tiktok-scraper",
    "instagram": "apify/instagram-scraper",
}


def require_token() -> str:
    """Gibt den Token zurück oder bricht mit einer klaren Meldung ab."""
    if not APIFY_TOKEN:
        raise SystemExit(
            "❌ Kein APIFY_TOKEN gefunden.\n"
            "   Lege eine .env-Datei an (siehe .env.example) und trage deinen "
            "Token ein.\n"
            "   Token: apify.com -> Settings -> Integrations -> API tokens"
        )
    return APIFY_TOKEN
