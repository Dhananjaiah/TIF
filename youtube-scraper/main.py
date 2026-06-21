"""
YouTube Testimonial Extractor — CLI entry point.

Usage:
    python main.py --channel https://www.youtube.com/@TechITFactory \
                   --api-key YOUR_KEY \
                   --output-dir output \
                   --max-videos 200 \
                   --max-comments 500
"""

import argparse
import logging
import os
import sys
from pathlib import Path

import colorlog
from dotenv import load_dotenv

from src.classifier import TestimonialClassifier
from src.deduplicator import Deduplicator
from src.extractor import EntityExtractor
from src.fetcher import YouTubeFetcher
from src.reporter import Reporter
from src.sentiment import SentimentAnalyzer


def _setup_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    handler = colorlog.StreamHandler()
    handler.setFormatter(
        colorlog.ColoredFormatter(
            "%(log_color)s%(levelname)-8s%(reset)s %(message)s",
            log_colors={
                "DEBUG": "cyan",
                "INFO": "green",
                "WARNING": "yellow",
                "ERROR": "red",
                "CRITICAL": "bold_red",
            },
        )
    )
    root = logging.getLogger()
    root.setLevel(level)
    root.addHandler(handler)


def _parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Extract YouTube testimonials and placement stories from a channel.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --channel https://www.youtube.com/@TechITFactory
  python main.py --channel https://www.youtube.com/@TechITFactory --max-videos 50
  python main.py --channel https://www.youtube.com/@TechITFactory --resume
        """,
    )
    p.add_argument(
        "--channel",
        required=True,
        help="YouTube channel URL (e.g. https://www.youtube.com/@TechITFactory)",
    )
    p.add_argument(
        "--api-key",
        default=None,
        help="YouTube Data API v3 key. Falls back to YOUTUBE_API_KEY env var.",
    )
    p.add_argument(
        "--output-dir",
        default="output",
        help="Directory to write output files (default: output/)",
    )
    p.add_argument(
        "--max-videos",
        type=int,
        default=None,
        help="Maximum number of videos to scan (default: all)",
    )
    p.add_argument(
        "--max-comments",
        type=int,
        default=500,
        help="Maximum comments to fetch per video (default: 500)",
    )
    p.add_argument(
        "--workers",
        type=int,
        default=4,
        help="Parallel worker threads for fetching (default: 4)",
    )
    p.add_argument(
        "--resume",
        action="store_true",
        help="Resume from last checkpoint if available",
    )
    p.add_argument(
        "--verbose",
        action="store_true",
        help="Enable debug logging",
    )
    return p.parse_args()


def main() -> None:
    load_dotenv()
    args = _parse_args()
    _setup_logging(args.verbose)
    log = logging.getLogger(__name__)

    api_key = args.api_key or os.getenv("YOUTUBE_API_KEY")
    if not api_key:
        log.error(
            "No API key found. Pass --api-key or set YOUTUBE_API_KEY in your .env file."
        )
        sys.exit(1)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint_dir = output_dir / "checkpoints"
    checkpoint_dir.mkdir(parents=True, exist_ok=True)

    log.info(f"Channel  : {args.channel}")
    log.info(f"Output   : {output_dir.resolve()}")
    log.info(f"Workers  : {args.workers}")
    log.info(f"Max videos  : {args.max_videos or 'all'}")
    log.info(f"Max comments: {args.max_comments} per video")

    # ── 1. Fetch ──────────────────────────────────────────────────────────────
    fetcher = YouTubeFetcher(api_key=api_key, max_workers=args.workers)
    channel_info, videos, comments = fetcher.run(
        channel_url=args.channel,
        max_videos=args.max_videos,
        max_comments_per_video=args.max_comments,
        checkpoint_dir=checkpoint_dir if args.resume else None,
    )

    if not comments:
        log.warning("No comments fetched. Check the channel URL and API key.")
        sys.exit(0)

    log.info(f"Fetched {len(comments)} raw comments from {len(videos)} videos.")

    # ── 2. Deduplicate ────────────────────────────────────────────────────────
    comments = Deduplicator().deduplicate(comments)

    # ── 3. Classify ───────────────────────────────────────────────────────────
    classifier = TestimonialClassifier()
    for c in comments:
        category, is_testimonial, confidence_base = classifier.classify(
            c.get("comment_text", "")
        )
        c["category"] = category
        c["is_testimonial"] = is_testimonial
        c["_confidence_base"] = confidence_base

    testimonial_count = sum(1 for c in comments if c.get("is_testimonial"))
    log.info(f"Classifier found {testimonial_count} potential testimonials.")

    # ── 4. Sentiment ──────────────────────────────────────────────────────────
    comments = SentimentAnalyzer().analyze_all(comments)

    # ── 5. Entity extraction + confidence ─────────────────────────────────────
    comments = EntityExtractor().extract_all(comments)

    # ── 6. Report ─────────────────────────────────────────────────────────────
    Reporter(output_dir).generate(channel_info, videos, comments)

    strong = sum(
        1 for c in comments
        if c.get("is_testimonial") and c.get("placement_confidence", 0) >= 0.5
    )
    log.info("─" * 60)
    log.info(f"Done! Output written to: {output_dir.resolve()}")
    log.info(f"  testimonials.csv   — {testimonial_count} rows")
    log.info(f"  all_comments.csv   — {len(comments)} rows")
    log.info(f"  testimonials.json  — {testimonial_count} entries")
    log.info(f"  placement_report.md — top {strong} strong testimonials (conf ≥ 0.5)")
    log.info("─" * 60)
    log.info("Run the dashboard:  streamlit run dashboard.py")


if __name__ == "__main__":
    main()
