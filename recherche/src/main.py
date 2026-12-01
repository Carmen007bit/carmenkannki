"""CLI: Social-Media-Daten über Apify holen und nach Trends filtern.

Beispiele:
    python src/main.py --platform tiktok --hashtags fitness ernaehrung
    python src/main.py --platform instagram --hashtags reisen --limit 50
    python src/main.py --platform both --hashtags ki marketing --limit 80
"""
from __future__ import annotations

import argparse
import csv
import sys
from datetime import datetime
from pathlib import Path

import fetch
from trends import rank_hashtags, rank_posts

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"


def _write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def run(platform: str, hashtags: list[str], limit: int) -> None:
    posts: list[dict] = []

    if platform in ("tiktok", "both"):
        print("🎵 TikTok:")
        posts += fetch.fetch_tiktok(hashtags, limit)
    if platform in ("instagram", "both"):
        print("📸 Instagram:")
        posts += fetch.fetch_instagram(hashtags, limit)

    if not posts:
        print("⚠️  Keine Daten erhalten. Prüfe Hashtags/Token/Actor-Limits.")
        sys.exit(1)

    top_posts = rank_posts(posts)
    top_tags = rank_hashtags(posts)

    # --- Konsolen-Report ---
    print(f"\n{'='*60}\n🔥 TOP 10 TREND-HASHTAGS\n{'='*60}")
    for i, t in enumerate(top_tags[:10], 1):
        print(
            f"{i:>2}. {t['hashtag']:<25} "
            f"Score {t['trend_score']:>10,.0f}  "
            f"({t['posts']} Posts)"
        )

    print(f"\n{'='*60}\n🚀 TOP 5 POSTS\n{'='*60}")
    for i, p in enumerate(top_posts[:5], 1):
        text = (p["text"] or "").replace("\n", " ")[:70]
        print(
            f"{i}. [{p['platform']}] @{p['author']}  Score {p['score']:,.0f}\n"
            f"   👍 {p['likes']:,}  💬 {p['comments']:,}  🔁 {p['shares']:,}\n"
            f"   {text}\n   {p['url']}"
        )

    # --- CSV-Export ---
    OUTPUT_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    tags_csv = OUTPUT_DIR / f"trends_hashtags_{stamp}.csv"
    posts_csv = OUTPUT_DIR / f"trends_posts_{stamp}.csv"

    _write_csv(tags_csv, top_tags, ["hashtag", "posts", "trend_score", "total_likes"])
    _write_csv(
        posts_csv,
        top_posts,
        ["platform", "author", "score", "likes", "comments", "shares",
         "views", "hashtags", "url", "timestamp", "text"],
    )
    print(f"\n💾 Gespeichert:\n   {tags_csv}\n   {posts_csv}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Social-Media-Trends via Apify filtern (TikTok & Instagram)."
    )
    parser.add_argument(
        "--platform",
        choices=["tiktok", "instagram", "both"],
        default="both",
        help="Welche Plattform(en) abfragen (Standard: both).",
    )
    parser.add_argument(
        "--hashtags",
        nargs="+",
        required=True,
        help="Ein oder mehrere Hashtags/Suchbegriffe (ohne #).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=100,
        help="Max. Ergebnisse pro Plattform (Standard: 100).",
    )
    args = parser.parse_args()
    run(args.platform, args.hashtags, args.limit)


if __name__ == "__main__":
    main()
