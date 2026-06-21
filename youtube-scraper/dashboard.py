"""
Streamlit dashboard — browse, filter, and export extracted testimonials.

Run:
    streamlit run dashboard.py
"""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

OUTPUT_DIR = Path("output")
TESTIMONIALS_CSV = OUTPUT_DIR / "testimonials.csv"
ALL_COMMENTS_CSV = OUTPUT_DIR / "all_comments.csv"
TESTIMONIALS_JSON = OUTPUT_DIR / "testimonials.json"
REPORT_MD = OUTPUT_DIR / "placement_report.md"

CATEGORY_LABELS = {
    "A": "Placement Success",
    "B": "Salary Hike",
    "C": "Interview Success",
    "D": "Positive Feedback",
}

BRAND_RED = "#e84118"
BRAND_GREEN = "#9dcf40"
BRAND_GOLD = "#fbbf24"
BRAND_DARK = "#070711"

st.set_page_config(
    page_title="TIF Testimonial Dashboard",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    f"""
    <style>
        .main {{ background-color: {BRAND_DARK}; }}
        .metric-card {{
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 12px;
            padding: 20px;
            text-align: center;
        }}
        .stDataFrame {{ border-radius: 10px; }}
        h1, h2, h3 {{ color: #ffffff; }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ── Helpers ───────────────────────────────────────────────────────────────────

@st.cache_data
def load_data():
    if not TESTIMONIALS_CSV.exists():
        return None, None
    t_df = pd.read_csv(TESTIMONIALS_CSV, encoding="utf-8-sig")
    all_df = pd.read_csv(ALL_COMMENTS_CSV, encoding="utf-8-sig") if ALL_COMMENTS_CSV.exists() else t_df
    return t_df, all_df


def confidence_badge(score: float) -> str:
    if score >= 0.75:
        color = BRAND_GREEN
        label = "HIGH"
    elif score >= 0.5:
        color = BRAND_GOLD
        label = "MED"
    else:
        color = "#64748b"
        label = "LOW"
    return (
        f'<span style="background:{color}22;border:1px solid {color}55;'
        f'color:{color};font-size:11px;font-weight:700;padding:2px 10px;'
        f'border-radius:20px;">{label} {score:.0%}</span>'
    )


# ── Sidebar ───────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown(
        f'<h2 style="color:{BRAND_RED};margin:0;">🏭 TIF Extractor</h2>',
        unsafe_allow_html=True,
    )
    st.caption("YouTube Testimonial Dashboard")
    st.divider()

    st.subheader("Filters")

    min_conf = st.slider(
        "Min Confidence Score", min_value=0.0, max_value=1.0, value=0.4, step=0.05
    )

    category_filter = st.multiselect(
        "Category",
        options=list(CATEGORY_LABELS.keys()),
        default=list(CATEGORY_LABELS.keys()),
        format_func=lambda k: f"{k} — {CATEGORY_LABELS[k]}",
    )

    sentiment_filter = st.multiselect(
        "Sentiment",
        options=["positive", "neutral", "negative"],
        default=["positive", "neutral"],
    )

    st.divider()
    st.subheader("Run Extractor")
    st.code("python main.py --channel <URL>", language="bash")
    st.caption("Results auto-load after each run.")


# ── Main ─────────────────────────────────────────────────────────────────────

st.markdown(
    f'<h1 style="color:#ffffff;">Tech IT Factory — <span style="color:{BRAND_RED};">Placement Stories</span></h1>',
    unsafe_allow_html=True,
)

t_df, all_df = load_data()

if t_df is None:
    st.warning(
        "No output found. Run the extractor first:\n\n"
        "```bash\npython main.py --channel https://www.youtube.com/@TechITFactory\n```"
    )
    st.stop()

# ── KPI metrics ──────────────────────────────────────────────────────────────

col1, col2, col3, col4, col5 = st.columns(5)

total_comments = len(all_df) if all_df is not None else 0
total_testimonials = len(t_df)
strong_count = len(t_df[t_df["placement_confidence"] >= 0.5]) if "placement_confidence" in t_df.columns else 0
with_company = t_df["mentioned_company"].notna().sum() if "mentioned_company" in t_df.columns else 0
salary_hike = len(t_df[t_df["category"] == "B"]) if "category" in t_df.columns else 0

col1.metric("Total Comments", f"{total_comments:,}")
col2.metric("Testimonials", f"{total_testimonials:,}")
col3.metric("High Confidence", f"{strong_count:,}")
col4.metric("Company Mentions", f"{with_company:,}")
col5.metric("Salary Hike Stories", f"{salary_hike:,}")

st.divider()

# ── Charts row ───────────────────────────────────────────────────────────────

chart_col1, chart_col2, chart_col3 = st.columns(3)

with chart_col1:
    st.subheader("By Category")
    if "category" in t_df.columns:
        vc = t_df["category"].map(CATEGORY_LABELS).value_counts()
        st.bar_chart(pd.DataFrame({"Count": vc}))

with chart_col2:
    st.subheader("By Sentiment")
    if "sentiment" in t_df.columns:
        vc = t_df["sentiment"].value_counts()
        st.bar_chart(pd.DataFrame({"Count": vc}))

with chart_col3:
    st.subheader("Top Companies")
    if "mentioned_company" in t_df.columns:
        co_series = (
            t_df[t_df["mentioned_company"].notna() & (t_df["mentioned_company"] != "")]
            ["mentioned_company"]
            .value_counts()
            .head(8)
        )
        if not co_series.empty:
            st.bar_chart(pd.DataFrame({"Mentions": co_series}))

st.divider()

# ── Filtered table ────────────────────────────────────────────────────────────

st.subheader("Testimonials")

filtered = t_df.copy()
if "placement_confidence" in filtered.columns:
    filtered = filtered[filtered["placement_confidence"] >= min_conf]
if category_filter and "category" in filtered.columns:
    filtered = filtered[filtered["category"].isin(category_filter)]
if sentiment_filter and "sentiment" in filtered.columns:
    filtered = filtered[filtered["sentiment"].isin(sentiment_filter)]

# Sort by confidence desc
if "placement_confidence" in filtered.columns:
    filtered = filtered.sort_values("placement_confidence", ascending=False)

st.caption(f"Showing {len(filtered):,} of {total_testimonials:,} testimonials after filters")

# Search
search = st.text_input("Search comments", placeholder="e.g. Capgemini, AWS, placed, hike...")
if search:
    mask = filtered["comment_text"].str.contains(search, case=False, na=False)
    filtered = filtered[mask]
    st.caption(f'→ {len(filtered):,} matches for "{search}"')

# Display cards for top results; full table below
if not filtered.empty:
    top_n = min(9, len(filtered))
    st.markdown(f"#### Top {top_n} Results")

    card_cols = st.columns(3)
    for idx, (_, row) in enumerate(filtered.head(top_n).iterrows()):
        col = card_cols[idx % 3]
        conf = row.get("placement_confidence", 0)
        cat_label = CATEGORY_LABELS.get(row.get("category", "D"), "")
        text = str(row.get("comment_text", ""))[:320]
        author = row.get("comment_author", "Unknown")
        company = row.get("mentioned_company", "")
        role = row.get("mentioned_role", "")
        salary = row.get("mentioned_salary", "")
        video_url = row.get("video_url", "")
        video_title = row.get("video_title", "")

        extra = ""
        if company:
            extra += f'<span style="background:rgba(157,207,64,0.12);border:1px solid rgba(157,207,64,0.3);color:{BRAND_GREEN};font-size:11px;padding:2px 8px;border-radius:12px;margin-right:4px;">{company}</span>'
        if role:
            extra += f'<span style="background:rgba(232,65,24,0.1);border:1px solid rgba(232,65,24,0.25);color:{BRAND_RED};font-size:11px;padding:2px 8px;border-radius:12px;margin-right:4px;">{role}</span>'
        if salary:
            extra += f'<span style="background:rgba(251,191,36,0.12);border:1px solid rgba(251,191,36,0.3);color:{BRAND_GOLD};font-size:11px;padding:2px 8px;border-radius:12px;">{salary}</span>'

        video_link = f'<a href="{video_url}" target="_blank" style="color:#475569;font-size:11px;text-decoration:none;">▶ {video_title[:50]}</a>' if video_url else ""

        col.markdown(
            f"""
            <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.08);
                        border-radius:14px;padding:18px;margin-bottom:16px;min-height:220px;">
                <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
                    <span style="font-size:12px;color:#64748b;font-weight:600;">{cat_label}</span>
                    {confidence_badge(conf)}
                </div>
                <p style="font-size:13px;color:#94a3b8;line-height:1.75;margin:0 0 12px;">{text}</p>
                <div style="margin-bottom:8px;">{extra}</div>
                <div style="border-top:1px solid rgba(255,255,255,0.06);padding-top:10px;
                            font-family:Poppins,sans-serif;">
                    <div style="font-size:13px;font-weight:700;color:#ffffff;margin-bottom:2px;">{author}</div>
                    {video_link}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Full table
    st.markdown("#### Full Data Table")
    display_cols = [c for c in [
        "comment_author", "comment_text", "category", "sentiment",
        "placement_confidence", "mentioned_company", "mentioned_role",
        "mentioned_salary", "likes", "video_title",
    ] if c in filtered.columns]
    st.dataframe(
        filtered[display_cols].reset_index(drop=True),
        use_container_width=True,
        height=400,
    )

st.divider()

# ── Export ────────────────────────────────────────────────────────────────────

st.subheader("Export")
export_col1, export_col2, export_col3 = st.columns(3)

with export_col1:
    csv_bytes = filtered.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
    st.download_button(
        label="Download Filtered CSV",
        data=csv_bytes,
        file_name="filtered_testimonials.csv",
        mime="text/csv",
    )

with export_col2:
    if TESTIMONIALS_JSON.exists():
        json_bytes = TESTIMONIALS_JSON.read_bytes()
        st.download_button(
            label="Download All Testimonials JSON",
            data=json_bytes,
            file_name="testimonials.json",
            mime="application/json",
        )

with export_col3:
    if REPORT_MD.exists():
        md_bytes = REPORT_MD.read_bytes()
        st.download_button(
            label="Download Placement Report MD",
            data=md_bytes,
            file_name="placement_report.md",
            mime="text/markdown",
        )

st.divider()

# ── Top roles ─────────────────────────────────────────────────────────────────

if "mentioned_role" in t_df.columns:
    roles = (
        t_df[t_df["mentioned_role"].notna() & (t_df["mentioned_role"] != "")]
        ["mentioned_role"]
        .value_counts()
        .head(10)
    )
    if not roles.empty:
        st.subheader("Top Roles Mentioned")
        st.bar_chart(pd.DataFrame({"Mentions": roles}))

st.caption("Tech IT Factory · YouTube Testimonial Extractor · Powered by YouTube Data API v3")
