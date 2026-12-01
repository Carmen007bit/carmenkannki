"""Trend-Analyse: Posts bewerten und Hashtags ranken.

Idee:
- Jeder Post bekommt einen Engagement-Score (Likes/Kommentare/Shares gewichtet).
- Neuere Posts zählen mehr (Zeitgewichtung), denn "Trend" = gerade jetzt heiß.
- Pro Hashtag summieren wir die Scores -> die Summe zeigt, welche Themen
  aktuell am stärksten laufen.
"""
from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timezone
from typing import Any

# Gewichtung der Engagement-Signale. Kommentare & Shares sind "teurer" als
# Likes und daher ein stärkeres Trend-Signal.
WEIGHTS = {"likes": 1.0, "comments": 3.0, "shares": 5.0, "views": 0.05}


def _parse_time(value: str) -> datetime | None:
    if not value:
        return None
    try:
        # ISO-8601, evtl. mit 'Z'
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None


def _recency_factor(ts: datetime | None, now: datetime, half_life_days: float = 7.0) -> float:
    """Exponentieller Abfall: nach `half_life_days` zählt ein Post nur noch halb."""
    if ts is None:
        return 1.0
    if ts.tzinfo is None:
        ts = ts.replace(tzinfo=timezone.utc)
    age_days = max((now - ts).total_seconds() / 86400.0, 0.0)
    return 0.5 ** (age_days / half_life_days)


def score_post(post: dict[str, Any], now: datetime | None = None) -> float:
    """Berechnet den gewichteten, zeitkorrigierten Engagement-Score eines Posts."""
    now = now or datetime.now(timezone.utc)
    raw = sum(WEIGHTS[k] * (post.get(k, 0) or 0) for k in WEIGHTS)
    return raw * _recency_factor(_parse_time(post.get("timestamp", "")), now)


def rank_posts(posts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Sortiert Posts nach Score (höchster zuerst) und hängt 'score' an."""
    now = datetime.now(timezone.utc)
    scored = []
    for p in posts:
        p = {**p, "score": round(score_post(p, now), 1)}
        scored.append(p)
    return sorted(scored, key=lambda x: x["score"], reverse=True)


def rank_hashtags(posts: list[dict[str, Any]], min_count: int = 2) -> list[dict[str, Any]]:
    """Aggregiert Scores pro Hashtag -> Trend-Ranking der Themen."""
    now = datetime.now(timezone.utc)
    agg: dict[str, dict[str, float]] = defaultdict(
        lambda: {"count": 0, "score": 0.0, "likes": 0}
    )
    for p in posts:
        s = score_post(p, now)
        for tag in p.get("hashtags", []):
            tag = (tag or "").lower().lstrip("#")
            if not tag:
                continue
            agg[tag]["count"] += 1
            agg[tag]["score"] += s
            agg[tag]["likes"] += p.get("likes", 0) or 0

    rows = [
        {
            "hashtag": f"#{tag}",
            "posts": int(v["count"]),
            "trend_score": round(v["score"], 1),
            "total_likes": int(v["likes"]),
        }
        for tag, v in agg.items()
        if v["count"] >= min_count
    ]
    return sorted(rows, key=lambda x: x["trend_score"], reverse=True)
