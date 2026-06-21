"""
Report generator — CSV, JSON, and Markdown placement report.
"""

import json
import logging
from pathlib import Path

import pandas as pd

log = logging.getLogger(__name__)

CSV_COLUMNS = [
    "channel_name", "video_title", "video_url",
    "comment_author", "author_channel_id", "comment_text",
    "comment_date", "likes", "category", "sentiment",
    "placement_confidence", "mentioned_company", "mentioned_salary",
    "mentioned_role", "is_testimonial",
]

CATEGORY_LABELS = {
    "A": "Placement Success",
    "B": "Salary Hike",
    "C": "Interview Success",
    "D": "Positive Feedback",
}


class Reporter:
    def __init__(self, output_dir: Path):
        self.out = output_dir

    def generate(self, channel_info: dict, videos: list, comments: list):
        df = pd.DataFrame(comments)

        # Ensure all expected columns exist
        for col in CSV_COLUMNS:
            if col not in df.columns:
                df[col] = ""

        df = df[CSV_COLUMNS].copy()
        df["category_label"] = df["category"].map(CATEGORY_LABELS)

        # All testimonials CSV
        testimonials_df = df[df["is_testimonial"] == True].copy()
        testimonials_df.to_csv(self.out / "testimonials.csv", index=False, encoding="utf-8-sig")
        log.info(f"Written: testimonials.csv ({len(testimonials_df)} rows)")

        # All comments CSV
        df.to_csv(self.out / "all_comments.csv", index=False, encoding="utf-8-sig")
        log.info(f"Written: all_comments.csv ({len(df)} rows)")

        # JSON
        testimonials_json = testimonials_df.to_dict(orient="records")
        with open(self.out / "testimonials.json", "w", encoding="utf-8") as f:
            json.dump(testimonials_json, f, ensure_ascii=False, indent=2)
        log.info("Written: testimonials.json")

        # Markdown report
        self._write_markdown(channel_info, videos, df, testimonials_df)
        log.info("Written: placement_report.md")

    def _write_markdown(
        self,
        channel_info: dict,
        videos: list,
        df: pd.DataFrame,
        t_df: pd.DataFrame,
    ):
        cat_counts = t_df["category"].value_counts()
        sentiment_counts = df["sentiment"].value_counts()
        top50 = (
            t_df[t_df["placement_confidence"] >= 0.5]
            .sort_values("placement_confidence", ascending=False)
            .head(50)
        )

        company_counts = (
            t_df[t_df["mentioned_company"] != ""]["mentioned_company"]
            .value_counts()
            .head(10)
        )
        role_counts = (
            t_df[t_df["mentioned_role"] != ""]["mentioned_role"]
            .value_counts()
            .head(10)
        )

        lines = [
            f"# Placement Report — {channel_info.get('channel_name', 'YouTube Channel')}",
            "",
            "## Summary",
            "",
            f"| Metric | Count |",
            f"|--------|-------|",
            f"| Total Videos Analyzed | {len(videos)} |",
            f"| Total Comments Fetched | {len(df)} |",
            f"| Unique Testimonials Found | {len(t_df)} |",
            f"| Placement Success (Cat A) | {cat_counts.get('A', 0)} |",
            f"| Salary Hike Stories (Cat B) | {cat_counts.get('B', 0)} |",
            f"| Interview Success (Cat C) | {cat_counts.get('C', 0)} |",
            f"| Positive Feedback (Cat D) | {cat_counts.get('D', 0)} |",
            f"| Positive Sentiment | {sentiment_counts.get('positive', 0)} |",
            f"| Negative Sentiment | {sentiment_counts.get('negative', 0)} |",
            "",
            "## Top Companies Mentioned",
            "",
        ]

        if not company_counts.empty:
            lines.append("| Company | Mentions |")
            lines.append("|---------|----------|")
            for company, count in company_counts.items():
                lines.append(f"| {company} | {count} |")
        else:
            lines.append("No companies detected.")

        lines += ["", "## Top Roles Mentioned", ""]
        if not role_counts.empty:
            lines.append("| Role | Mentions |")
            lines.append("|------|----------|")
            for role, count in role_counts.items():
                lines.append(f"| {role} | {count} |")
        else:
            lines.append("No roles detected.")

        lines += ["", f"## Top 50 Strongest Testimonials (confidence ≥ 0.5)", ""]

        for i, (_, row) in enumerate(top50.iterrows(), 1):
            conf = row.get("placement_confidence", 0)
            cat = CATEGORY_LABELS.get(row.get("category", "D"), "")
            company = row.get("mentioned_company", "")
            role = row.get("mentioned_role", "")
            salary = row.get("mentioned_salary", "")
            text = str(row.get("comment_text", ""))[:400]
            author = row.get("comment_author", "")
            video = row.get("video_title", "")
            url = row.get("video_url", "")
            date = str(row.get("comment_date", ""))[:10]

            lines += [
                f"### {i}. {author} — confidence: {conf}",
                f"**Category:** {cat}  ",
                f"**Video:** [{video}]({url})  ",
                f"**Date:** {date}  ",
            ]
            if company:
                lines.append(f"**Company:** {company}  ")
            if role:
                lines.append(f"**Role:** {role}  ")
            if salary:
                lines.append(f"**Salary:** {salary}  ")
            lines += ["", f"> {text}", ""]

        with open(self.out / "placement_report.md", "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
