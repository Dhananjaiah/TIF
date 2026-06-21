"""
Comment deduplicator — removes exact duplicates by (author_channel_id + cleaned_text).
"""

import hashlib
import logging
import re

log = logging.getLogger(__name__)


def _clean(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s]", "", text)
    return text


def _make_key(comment: dict) -> str:
    author_id = comment.get("author_channel_id", "") or comment.get("comment_author", "")
    cleaned = _clean(comment.get("comment_text", ""))
    raw = f"{author_id}||{cleaned}"
    return hashlib.md5(raw.encode("utf-8")).hexdigest()


class Deduplicator:
    def deduplicate(self, comments: list) -> list:
        seen = set()
        unique = []
        for c in comments:
            key = _make_key(c)
            if key not in seen:
                seen.add(key)
                unique.append(c)
        removed = len(comments) - len(unique)
        log.info(f"Deduplication removed {removed} duplicates — {len(unique)} unique comments remain")
        return unique
