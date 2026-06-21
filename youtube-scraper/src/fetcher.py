"""
YouTube API fetcher — videos, comments, replies with retry + quota handling.
"""

import json
import logging
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Optional

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)
from tqdm import tqdm

log = logging.getLogger(__name__)

QUOTA_EXCEEDED_REASONS = {"quotaExceeded", "dailyLimitExceeded"}
COMMENTS_DISABLED_REASONS = {"commentsDisabled", "forbidden"}


def _is_quota_error(exc: HttpError) -> bool:
    try:
        reason = exc.error_details[0].get("reason", "")
        return reason in QUOTA_EXCEEDED_REASONS
    except Exception:
        return exc.status_code in (429, 403)


def _is_comments_disabled(exc: HttpError) -> bool:
    try:
        reason = exc.error_details[0].get("reason", "")
        return reason in COMMENTS_DISABLED_REASONS
    except Exception:
        return False


class YouTubeFetcher:
    def __init__(self, api_key: str, max_workers: int = 3):
        self.api_key = api_key
        self.max_workers = max_workers
        self.youtube = build("youtube", "v3", developerKey=api_key)
        self._request_count = 0

    def _throttle(self, seconds: float = 0.1):
        """Small sleep between requests to avoid burst rate limits."""
        self._request_count += 1
        if self._request_count % 50 == 0:
            log.debug(f"API requests so far: {self._request_count}")
        time.sleep(seconds)

    # ── Channel info ──────────────────────────────────────────────────────────

    def _parse_channel_url(self, url: str) -> dict:
        url = url.strip().rstrip("/")
        handle = re.search(r"/@([^/?&]+)", url)
        if handle:
            return {"type": "handle", "value": handle.group(1)}
        channel_id = re.search(r"/channel/([UC][^/?&]+)", url)
        if channel_id:
            return {"type": "id", "value": channel_id.group(1)}
        c_url = re.search(r"/c/([^/?&]+)", url)
        if c_url:
            return {"type": "custom", "value": c_url.group(1)}
        user_url = re.search(r"/user/([^/?&]+)", url)
        if user_url:
            return {"type": "username", "value": user_url.group(1)}
        if url.startswith("@"):
            return {"type": "handle", "value": url[1:]}
        raise ValueError(f"Cannot parse YouTube channel URL: {url}")

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=2, min=2, max=30),
        retry=retry_if_exception_type(HttpError),
        reraise=True,
    )
    def _get_channel_info(self, parsed: dict) -> dict:
        self._throttle()
        ptype = parsed["type"]
        value = parsed["value"]

        if ptype == "id":
            resp = self.youtube.channels().list(part="snippet,contentDetails", id=value).execute()
        elif ptype == "handle":
            # forHandle is not available in all client versions — try forUsername first,
            # then fall back to search to resolve the channel ID
            resp = self.youtube.channels().list(part="snippet,contentDetails", forUsername=value).execute()
            if not resp.get("items"):
                search_resp = self.youtube.search().list(
                    part="snippet", q=value, type="channel", maxResults=1
                ).execute()
                search_items = search_resp.get("items", [])
                if not search_items:
                    raise RuntimeError(f"Channel not found for handle: @{value}")
                channel_id = search_items[0]["snippet"]["channelId"]
                resp = self.youtube.channels().list(
                    part="snippet,contentDetails", id=channel_id
                ).execute()
        elif ptype in ("username", "custom"):
            resp = self.youtube.channels().list(part="snippet,contentDetails", forUsername=value).execute()
        else:
            raise ValueError(f"Unknown parsed type: {ptype}")

        items = resp.get("items", [])
        if not items:
            raise RuntimeError(f"Channel not found for: {parsed}")

        item = items[0]
        return {
            "channel_id": item["id"],
            "channel_name": item["snippet"]["title"],
            "description": item["snippet"].get("description", ""),
            "uploads_playlist_id": item["contentDetails"]["relatedPlaylists"]["uploads"],
        }

    # ── Videos ────────────────────────────────────────────────────────────────

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=2, min=2, max=30),
        retry=retry_if_exception_type(HttpError),
        reraise=True,
    )
    def _fetch_playlist_page(self, playlist_id: str, page_token: Optional[str]):
        self._throttle()
        params = dict(part="snippet", playlistId=playlist_id, maxResults=50)
        if page_token:
            params["pageToken"] = page_token
        return self.youtube.playlistItems().list(**params).execute()

    def _get_all_video_ids(self, playlist_id: str, max_videos: Optional[int]) -> list:
        video_ids = []
        page_token = None
        while True:
            resp = self._fetch_playlist_page(playlist_id, page_token)
            for item in resp.get("items", []):
                vid_id = item["snippet"]["resourceId"]["videoId"]
                title = item["snippet"]["title"]
                published = item["snippet"]["publishedAt"]
                if title not in ("[Deleted video]", "[Private video]"):
                    video_ids.append({"video_id": vid_id, "title": title, "published_at": published})
            page_token = resp.get("nextPageToken")
            if not page_token:
                break
            if max_videos and len(video_ids) >= max_videos:
                break
        if max_videos:
            video_ids = video_ids[:max_videos]
        log.info(f"Found {len(video_ids)} videos")
        return video_ids

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=2, min=2, max=30),
        retry=retry_if_exception_type(HttpError),
        reraise=True,
    )
    def _get_video_stats_batch(self, video_ids: list) -> dict:
        self._throttle()
        resp = self.youtube.videos().list(
            part="statistics,snippet", id=",".join(video_ids)
        ).execute()
        stats = {}
        for item in resp.get("items", []):
            vid_id = item["id"]
            s = item.get("statistics", {})
            stats[vid_id] = {
                "view_count": int(s.get("viewCount", 0)),
                "like_count": int(s.get("likeCount", 0)),
                "comment_count": int(s.get("commentCount", 0)),
            }
        return stats

    def _enrich_videos_with_stats(self, videos: list) -> list:
        all_ids = [v["video_id"] for v in videos]
        stats_map = {}
        for i in range(0, len(all_ids), 50):
            batch = all_ids[i : i + 50]
            stats_map.update(self._get_video_stats_batch(batch))
        for v in videos:
            v.update(stats_map.get(v["video_id"], {"view_count": 0, "like_count": 0, "comment_count": 0}))
        return videos

    # ── Comments ──────────────────────────────────────────────────────────────

    def _fetch_comments_for_video(
        self, video: dict, max_comments: int, channel_name: str
    ) -> list:
        video_id = video["video_id"]
        comments = []
        page_token = None

        while len(comments) < max_comments:
            try:
                self._throttle(0.15)
                params = dict(
                    part="snippet,replies",
                    videoId=video_id,
                    maxResults=100,
                    order="relevance",
                    textFormat="plainText",
                )
                if page_token:
                    params["pageToken"] = page_token

                resp = self.youtube.commentThreads().list(**params).execute()

                for thread in resp.get("items", []):
                    top = thread["snippet"]["topLevelComment"]["snippet"]
                    base = {
                        "channel_name": channel_name,
                        "video_id": video_id,
                        "video_title": video["title"],
                        "video_url": f"https://www.youtube.com/watch?v={video_id}",
                        "comment_author": top.get("authorDisplayName", ""),
                        "author_channel_id": top.get("authorChannelId", {}).get("value", ""),
                        "comment_text": top.get("textDisplay", ""),
                        "comment_date": top.get("publishedAt", ""),
                        "likes": top.get("likeCount", 0),
                        "is_reply": False,
                        "parent_comment_id": "",
                    }
                    comments.append(base)

                    # Inline replies (up to 5 included in thread response)
                    for reply in thread.get("replies", {}).get("comments", []):
                        rs = reply["snippet"]
                        comments.append({
                            **base,
                            "comment_author": rs.get("authorDisplayName", ""),
                            "author_channel_id": rs.get("authorChannelId", {}).get("value", ""),
                            "comment_text": rs.get("textDisplay", ""),
                            "comment_date": rs.get("publishedAt", ""),
                            "likes": rs.get("likeCount", 0),
                            "is_reply": True,
                            "parent_comment_id": thread["id"],
                        })

                page_token = resp.get("nextPageToken")
                if not page_token:
                    break

            except HttpError as exc:
                if _is_comments_disabled(exc):
                    log.debug(f"Comments disabled: {video_id}")
                    break
                if _is_quota_error(exc):
                    log.error("YouTube API quota exceeded. Try again tomorrow.")
                    raise
                log.warning(f"HTTP error for {video_id}: {exc.status_code} — skipping")
                break
            except Exception as exc:
                log.warning(f"Error fetching comments for {video_id}: {exc}")
                break

        return comments

    # ── Checkpoint helpers ────────────────────────────────────────────────────

    def _save_checkpoint(self, path: Path, done_ids: list, comments: list):
        data = {"done_ids": done_ids, "comments": comments}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)

    def _load_checkpoint(self, path: Path) -> Optional[dict]:
        if path.exists():
            with open(path, encoding="utf-8") as f:
                return json.load(f)
        return None

    # ── Main orchestrator ─────────────────────────────────────────────────────

    def run(
        self,
        channel_url: str,
        max_videos: Optional[int] = None,
        max_comments_per_video: int = 500,
        checkpoint_dir: Optional[Path] = None,
    ) -> tuple:
        parsed = self._parse_channel_url(channel_url)
        log.info(f"Parsed channel: {parsed}")

        channel_info = self._get_channel_info(parsed)
        log.info(f"Channel: {channel_info['channel_name']} (ID: {channel_info['channel_id']})")

        videos = self._get_all_video_ids(channel_info["uploads_playlist_id"], max_videos)
        videos = self._enrich_videos_with_stats(videos)

        checkpoint_path = checkpoint_dir / "checkpoint.json" if checkpoint_dir else None
        all_comments = []
        done_ids = set()

        if checkpoint_path:
            cp = self._load_checkpoint(checkpoint_path)
            if cp:
                done_ids = set(cp["done_ids"])
                all_comments = cp["comments"]
                log.info(f"Resuming from checkpoint — {len(done_ids)} videos already done")

        pending = [v for v in videos if v["video_id"] not in done_ids]
        log.info(f"Fetching comments for {len(pending)} videos with {self.max_workers} workers...")

        with ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            futures = {
                pool.submit(
                    self._fetch_comments_for_video,
                    v,
                    max_comments_per_video,
                    channel_info["channel_name"],
                ): v
                for v in pending
            }
            with tqdm(total=len(futures), desc="Videos", unit="video") as pbar:
                for future in as_completed(futures):
                    v = futures[future]
                    try:
                        result = future.result()
                        all_comments.extend(result)
                        done_ids.add(v["video_id"])
                        pbar.set_postfix({"comments": len(all_comments), "video": v["title"][:30]})
                    except Exception as exc:
                        log.warning(f"Failed {v['video_id']}: {exc}")
                    finally:
                        pbar.update(1)
                        if checkpoint_path and len(done_ids) % 10 == 0:
                            self._save_checkpoint(checkpoint_path, list(done_ids), all_comments)

        if checkpoint_path:
            self._save_checkpoint(checkpoint_path, list(done_ids), all_comments)

        log.info(f"Total API requests made: {self._request_count}")
        return channel_info, videos, all_comments
