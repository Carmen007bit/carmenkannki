"""Daten von Apify-Actors holen und in ein einheitliches Format bringen.

Jeder Actor liefert leicht unterschiedliche Feldnamen. Hier normalisieren wir
alles auf ein gemeinsames Schema, damit die Trend-Analyse plattformübergreifend
funktioniert.
"""
from __future__ import annotations

from typing import Any

from apify_client import ApifyClient

from config import ACTORS, require_token


def _client() -> ApifyClient:
    return ApifyClient(require_token())


# --- gemeinsames Schema ------------------------------------------------------
# Jeder Post wird auf folgende Felder reduziert:
#   platform, url, author, text, hashtags (list[str]),
#   likes, comments, shares, views, timestamp
# ---------------------------------------------------------------------------


def _norm_tiktok(item: dict[str, Any]) -> dict[str, Any]:
    stats = item.get("authorStats") or {}
    return {
        "platform": "tiktok",
        "url": item.get("webVideoUrl") or item.get("url", ""),
        "author": (item.get("authorMeta") or {}).get("name")
        or item.get("authorName", ""),
        "text": item.get("text", ""),
        "hashtags": [h.get("name", "") for h in item.get("hashtags", []) if h],
        "likes": item.get("diggCount", 0) or 0,
        "comments": item.get("commentCount", 0) or 0,
        "shares": item.get("shareCount", 0) or 0,
        "views": item.get("playCount", 0) or 0,
        "timestamp": item.get("createTimeISO") or item.get("createTime", ""),
        "_followers": stats.get("followerCount", 0) or 0,
    }


def _norm_instagram(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "platform": "instagram",
        "url": item.get("url", ""),
        "author": item.get("ownerUsername", ""),
        "text": item.get("caption", "") or "",
        "hashtags": item.get("hashtags", []) or [],
        "likes": item.get("likesCount", 0) or 0,
        "comments": item.get("commentsCount", 0) or 0,
        "shares": 0,  # Instagram liefert Shares nicht öffentlich
        "views": item.get("videoViewCount", 0) or item.get("videoPlayCount", 0) or 0,
        "timestamp": item.get("timestamp", ""),
        "_followers": 0,
    }


def fetch_tiktok(hashtags: list[str], limit: int = 100) -> list[dict[str, Any]]:
    """Holt TikTok-Videos zu einem oder mehreren Hashtags."""
    run_input = {
        "hashtags": hashtags,
        "resultsPerPage": limit,
        "shouldDownloadVideos": False,
        "shouldDownloadCovers": False,
    }
    return _run(ACTORS["tiktok"], run_input, _norm_tiktok)


def fetch_instagram(hashtags: list[str], limit: int = 100) -> list[dict[str, Any]]:
    """Holt Instagram-Posts zu einem oder mehreren Hashtags."""
    run_input = {
        "search": hashtags[0] if hashtags else "",
        "searchType": "hashtag",
        "hashtags": hashtags,
        "resultsType": "posts",
        "resultsLimit": limit,
    }
    return _run(ACTORS["instagram"], run_input, _norm_instagram)


def _run(actor: str, run_input: dict, normalizer) -> list[dict[str, Any]]:
    """Startet einen Actor synchron und normalisiert die Ergebnisse."""
    client = _client()
    print(f"  ▶ Starte Actor '{actor}' … (das kann 1–3 Minuten dauern)")
    run = client.actor(actor).call(run_input=run_input)
    dataset_id = run["defaultDatasetId"]
    items = list(client.dataset(dataset_id).iterate_items())
    print(f"  ✓ {len(items)} Datensätze erhalten")
    return [normalizer(it) for it in items]
