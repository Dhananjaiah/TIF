"""
Generates two HTML files from testimonials.csv:
  output/testimonials_page.html  — full page to paste into a new Graphy page
  output/homepage_teaser.html    — teaser block to add to the existing home page

Run:
    python generate_page.py
"""

import csv
import html
import math
from pathlib import Path

INPUT_CSV = Path("output/testimonials.csv")
OUT_DIR   = Path("output")

BRAND_RED   = "#e84118"
BRAND_GREEN = "#9dcf40"
BRAND_GOLD  = "#fbbf24"
BRAND_DARK  = "#070711"

CATEGORY_LABELS = {
    "A": "🏆 Placement Success",
    "B": "💰 Salary Hike",
    "C": "✅ Interview Cleared",
    "D": "⭐ Positive Review",
}

CATEGORY_COLORS = {
    "A": BRAND_GREEN,
    "B": BRAND_GOLD,
    "C": BRAND_RED,
    "D": "#94a3b8",
}

# ── Load & score ──────────────────────────────────────────────────────────────

def load_and_rank(path: Path, limit: int = 60):
    rows = []
    with open(path, encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            text = row.get("comment_text", "").strip()
            # Skip very short generic thanks and channel owner replies
            if len(text) < 30:
                continue
            author_id = row.get("author_channel_id", "")
            if author_id == "UCHo1x5OtwF-2W2j-cSwkCZA":  # skip Jai's own comments
                continue
            rows.append(row)

    def score(r):
        cat_priority = {"A": 4, "B": 3, "C": 2, "D": 1}.get(r.get("category", "D"), 0)
        conf = float(r.get("placement_confidence", 0))
        likes = int(r.get("likes", 0) or 0)
        length_bonus = min(len(r.get("comment_text", "")) / 500, 0.3)
        has_company = 0.2 if r.get("mentioned_company") else 0
        has_role    = 0.1 if r.get("mentioned_role") else 0
        return cat_priority + conf + likes * 0.05 + length_bonus + has_company + has_role

    rows.sort(key=score, reverse=True)
    return rows[:limit]


def initials(name: str) -> str:
    name = name.lstrip("@")
    parts = name.replace("_", " ").split()
    if len(parts) >= 2:
        return (parts[0][0] + parts[1][0]).upper()
    return name[:2].upper() if len(name) >= 2 else name[0].upper()


def avatar_color(name: str) -> str:
    colors = [
        f"linear-gradient(135deg,{BRAND_RED},#c0392b)",
        f"linear-gradient(135deg,{BRAND_GREEN},#7ab828)",
        f"linear-gradient(135deg,{BRAND_GOLD},#d97706)",
        "linear-gradient(135deg,#326CE5,#4d87f5)",
        "linear-gradient(135deg,#7B42BC,#9f5fea)",
        "linear-gradient(135deg,#06b6d4,#22d3ee)",
    ]
    idx = sum(ord(c) for c in name) % len(colors)
    return colors[idx]


def avatar_text_color(name: str) -> str:
    colors = ["#ffffff", "#0a0a0f", "#0a0a0f", "#ffffff", "#ffffff", "#0a0a0f"]
    idx = sum(ord(c) for c in name) % len(colors)
    return colors[idx]


def card_html(row: dict, idx: int) -> str:
    author   = html.escape(row.get("comment_author", "Unknown").lstrip("@"))
    text     = html.escape(row.get("comment_text", ""))[:500]
    cat      = row.get("category", "D")
    conf     = float(row.get("placement_confidence", 0))
    company  = html.escape(row.get("mentioned_company", ""))
    role     = html.escape(row.get("mentioned_role", ""))
    salary   = html.escape(row.get("mentioned_salary", ""))
    video_url = row.get("video_url", "")
    date     = str(row.get("comment_date", ""))[:10]
    likes    = int(row.get("likes", 0) or 0)

    init = initials(author)
    bg   = avatar_color(author)
    tc   = avatar_text_color(author)
    cat_label = CATEGORY_LABELS.get(cat, "⭐ Review")
    cat_color = CATEGORY_COLORS.get(cat, "#94a3b8")
    border_color = cat_color + "44"

    tags = ""
    if company:
        tags += f'<span style="background:rgba(157,207,64,0.12);border:1px solid rgba(157,207,64,0.35);color:{BRAND_GREEN};font-family:Poppins,sans-serif;font-size:11px;font-weight:700;padding:3px 10px;border-radius:20px;margin-right:6px;">{company}</span>'
    if role:
        tags += f'<span style="background:rgba(232,65,24,0.1);border:1px solid rgba(232,65,24,0.3);color:{BRAND_RED};font-family:Poppins,sans-serif;font-size:11px;font-weight:600;padding:3px 10px;border-radius:20px;margin-right:6px;">{role}</span>'
    if salary:
        tags += f'<span style="background:rgba(251,191,36,0.12);border:1px solid rgba(251,191,36,0.35);color:{BRAND_GOLD};font-family:Poppins,sans-serif;font-size:11px;font-weight:700;padding:3px 10px;border-radius:20px;">{salary}</span>'

    likes_html = ""
    if likes > 0:
        likes_html = f'<span style="font-family:Poppins,sans-serif;font-size:11px;color:#475569;">👍 {likes}</span>'

    yt_link = ""
    if video_url:
        yt_link = f'<a href="{video_url}" target="_blank" style="font-family:Poppins,sans-serif;font-size:11px;color:#475569;text-decoration:none;">▶ Watch on YouTube</a>'

    return f"""
      <div style="background:rgba(255,255,255,0.03);border:1px solid {border_color};border-radius:16px;
                  padding:28px;display:flex;flex-direction:column;gap:14px;
                  transition:all 0.3s ease;break-inside:avoid;"
           onmouseover="this.style.borderColor='{cat_color}88';this.style.transform='translateY(-3px)';"
           onmouseout="this.style.borderColor='{border_color}';this.style.transform='translateY(0)';">
        <!-- Category badge -->
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <span style="font-family:Poppins,sans-serif;font-size:11px;font-weight:700;color:{cat_color};
                       background:{cat_color}18;border:1px solid {cat_color}33;
                       padding:3px 12px;border-radius:20px;">{cat_label}</span>
          <span style="color:{BRAND_GOLD};font-size:13px;">★★★★★</span>
        </div>
        <!-- Comment text -->
        <p style="font-family:Poppins,sans-serif;font-size:14px;color:#94a3b8;line-height:1.8;margin:0;flex:1;">"{text}"</p>
        <!-- Tags -->
        {f'<div style="display:flex;flex-wrap:wrap;gap:6px;">{tags}</div>' if tags else ''}
        <!-- Author row -->
        <div style="display:flex;align-items:center;gap:12px;padding-top:12px;
                    border-top:1px solid rgba(255,255,255,0.06);">
          <div style="width:38px;height:38px;border-radius:50%;background:{bg};
                      display:flex;align-items:center;justify-content:center;
                      font-family:Poppins,sans-serif;font-size:14px;font-weight:900;
                      color:{tc};flex-shrink:0;">{init}</div>
          <div style="flex:1;min-width:0;">
            <div style="font-family:Poppins,sans-serif;font-size:13px;font-weight:700;
                        color:#ffffff;margin-bottom:2px;">{author}</div>
            <div style="font-family:Poppins,sans-serif;font-size:11px;color:#475569;">{date}</div>
          </div>
          <div style="display:flex;align-items:center;gap:10px;flex-shrink:0;">
            {likes_html}
            {yt_link}
          </div>
        </div>
      </div>"""


# ── Full testimonials page ────────────────────────────────────────────────────

def build_testimonials_page(rows: list) -> str:
    total = len(rows)
    placement = sum(1 for r in rows if r.get("category") == "A")
    hike      = sum(1 for r in rows if r.get("category") == "B")
    interview = sum(1 for r in rows if r.get("category") == "C")

    cards = "\n".join(card_html(r, i) for i, r in enumerate(rows))

    return f"""<link href="//fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">

<div style="background:{BRAND_DARK};min-height:100vh;padding:60px 0 80px;">

  <!-- Header -->
  <div style="text-align:center;padding:0 24px;margin-bottom:48px;">
    <div style="display:inline-block;background:rgba(157,207,64,0.1);color:{BRAND_GREEN};
                font-family:Poppins,sans-serif;font-size:11px;font-weight:700;letter-spacing:3px;
                text-transform:uppercase;padding:7px 18px;border-radius:50px;
                border:1px solid rgba(157,207,64,0.25);margin-bottom:20px;">
      💬 Real YouTube Comments
    </div>
    <h1 style="font-family:Poppins,sans-serif;font-size:48px;font-weight:900;color:#ffffff;
               margin:0 0 8px;line-height:1.1;">1000+ Students Got
      <span style="color:{BRAND_RED};"> Hired</span>
    </h1>
    <p style="font-family:Poppins,sans-serif;font-size:16px;color:#475569;
              margin:0 auto 24px;max-width:520px;line-height:1.75;">
      Unfiltered comments from our Tech IT Factory YouTube community —
      real students, real results.
    </p>
    <div style="width:56px;height:3px;background:linear-gradient(90deg,{BRAND_RED},{BRAND_GREEN});
                border-radius:2px;margin:0 auto 36px;"></div>

    <!-- Stats strip -->
    <div style="display:flex;gap:20px;justify-content:center;flex-wrap:wrap;margin-bottom:16px;">
      <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(157,207,64,0.2);
                  border-radius:14px;padding:20px 28px;text-align:center;">
        <div style="font-family:Poppins,sans-serif;font-size:32px;font-weight:900;color:{BRAND_GREEN};line-height:1;">{total}+</div>
        <div style="font-family:Poppins,sans-serif;font-size:12px;color:#64748b;margin-top:4px;">Success Stories</div>
      </div>
      <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(232,65,24,0.2);
                  border-radius:14px;padding:20px 28px;text-align:center;">
        <div style="font-family:Poppins,sans-serif;font-size:32px;font-weight:900;color:{BRAND_RED};line-height:1;">{placement}+</div>
        <div style="font-family:Poppins,sans-serif;font-size:12px;color:#64748b;margin-top:4px;">Got Hired</div>
      </div>
      <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(251,191,36,0.2);
                  border-radius:14px;padding:20px 28px;text-align:center;">
        <div style="font-family:Poppins,sans-serif;font-size:32px;font-weight:900;color:{BRAND_GOLD};line-height:1;">{hike}+</div>
        <div style="font-family:Poppins,sans-serif;font-size:12px;color:#64748b;margin-top:4px;">Salary Hikes</div>
      </div>
      <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(157,207,64,0.2);
                  border-radius:14px;padding:20px 28px;text-align:center;">
        <div style="font-family:Poppins,sans-serif;font-size:32px;font-weight:900;color:{BRAND_GREEN};line-height:1;">{interview}+</div>
        <div style="font-family:Poppins,sans-serif;font-size:12px;color:#64748b;margin-top:4px;">Interviews Cleared</div>
      </div>
    </div>
  </div>

  <!-- Cards grid — 3 columns -->
  <div style="max-width:1200px;margin:0 auto;padding:0 24px;">
    <div style="columns:3;column-gap:20px;orphans:1;widows:1;">
      {cards}
    </div>

    <!-- YouTube CTA -->
    <div style="text-align:center;margin-top:48px;">
      <p style="font-family:Poppins,sans-serif;font-size:14px;color:#475569;margin:0 0 16px;">
        These are real comments from our YouTube channel. Read thousands more 👇
      </p>
      <a href="https://www.youtube.com/@TechITFactory" target="_blank"
         style="display:inline-flex;align-items:center;gap:10px;text-decoration:none;
                background:linear-gradient(135deg,{BRAND_RED},#ff6b35);color:#ffffff;
                border-radius:10px;padding:16px 36px;font-family:Poppins,sans-serif;
                font-size:14px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;
                box-shadow:0 8px 28px rgba(232,65,24,0.4);"
         onmouseover="this.style.transform='translateY(-2px)';"
         onmouseout="this.style.transform='translateY(0)';">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="white">
          <path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814z"/>
          <polygon points="9.545,15.568 15.818,12 9.545,8.432" fill="white"/>
        </svg>
        Visit Our YouTube Channel →
      </a>
    </div>
  </div>
</div>"""


# ── Homepage teaser block ─────────────────────────────────────────────────────

def build_homepage_teaser(total: int) -> str:
    return f"""<!-- ══ SUCCESS STORIES TEASER ══ -->
<div style="background:#0a0a0f;padding:48px 0;border-top:1px solid rgba(157,207,64,0.1);
            border-bottom:1px solid rgba(157,207,64,0.1);">
  <div class="is-container container" style="max-width:1100px;padding:0 24px;margin:0 auto;text-align:center;">

    <!-- Badge -->
    <div style="display:inline-block;background:rgba(157,207,64,0.1);color:{BRAND_GREEN};
                font-family:Poppins,sans-serif;font-size:11px;font-weight:700;letter-spacing:3px;
                text-transform:uppercase;padding:7px 18px;border-radius:50px;
                border:1px solid rgba(157,207,64,0.25);margin-bottom:20px;">
      🏆 Student Success
    </div>

    <h2 style="font-family:Poppins,sans-serif;font-size:42px;font-weight:900;
               color:#ffffff;margin:0 0 8px;line-height:1.15;">
      1000+ Students Got <span style="color:{BRAND_RED};">Hired</span>
    </h2>
    <p style="font-family:Poppins,sans-serif;font-size:16px;color:#475569;
              margin:0 auto 32px;max-width:500px;line-height:1.75;">
      Real placements. Real salary hikes. Real stories — straight from our
      <strong style="color:{BRAND_GREEN};">YouTube comments</strong>.
    </p>

    <!-- Preview cards — 3 hand-picked highlights -->
    <div style="display:flex;gap:16px;justify-content:center;flex-wrap:wrap;margin-bottom:36px;">

      <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(157,207,64,0.2);
                  border-radius:14px;padding:20px 22px;max-width:300px;text-align:left;">
        <div style="color:{BRAND_GOLD};font-size:12px;margin-bottom:10px;">★★★★★</div>
        <p style="font-family:Poppins,sans-serif;font-size:13px;color:#94a3b8;
                  line-height:1.7;margin:0 0 12px;">
          "Sir i got a job in devops as a fresher... trie tree technologies channel also helped me so much!"
        </p>
        <div style="font-family:Poppins,sans-serif;font-size:12px;font-weight:700;
                    color:{BRAND_GREEN};">@afrozbasha4047 · 👍 7</div>
      </div>

      <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(232,65,24,0.2);
                  border-radius:14px;padding:20px 22px;max-width:300px;text-align:left;">
        <div style="color:{BRAND_GOLD};font-size:12px;margin-bottom:10px;">★★★★★</div>
        <p style="font-family:Poppins,sans-serif;font-size:13px;color:#94a3b8;
                  line-height:1.7;margin:0 0 12px;">
          "Project buy chesi resume lo pettanu.. interview lo explain chesanu.. job vachindi.. I am joined 26 sept!"
        </p>
        <div style="font-family:Poppins,sans-serif;font-size:12px;font-weight:700;
                    color:{BRAND_RED};">@SURESHRAJUVETUKURI · 👍 3</div>
      </div>

      <div style="background:rgba(255,255,255,0.03);border:1px solid rgba(251,191,36,0.2);
                  border-radius:14px;padding:20px 22px;max-width:300px;text-align:left;">
        <div style="color:{BRAND_GOLD};font-size:12px;margin-bottom:10px;">★★★★★</div>
        <p style="font-family:Poppins,sans-serif;font-size:13px;color:#94a3b8;
                  line-height:1.7;margin:0 0 12px;">
          "nenu oka data center lo join ayyanu. my designation linux administrator ga echaru... AWS, loki move avvali anukuntunna"
        </p>
        <div style="font-family:Poppins,sans-serif;font-size:12px;font-weight:700;
                    color:{BRAND_GOLD};">@rudramurthygowrabathuni5975</div>
      </div>

    </div>

    <!-- CTA button -->
    <a href="/success-stories"
       style="display:inline-flex;align-items:center;gap:10px;text-decoration:none;
              background:linear-gradient(135deg,{BRAND_GREEN},#7ab828);color:#0a0a0f;
              border-radius:10px;padding:16px 40px;font-family:Poppins,sans-serif;
              font-size:14px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;
              box-shadow:0 8px 28px rgba(157,207,64,0.3);"
       onmouseover="this.style.transform='translateY(-2px)';"
       onmouseout="this.style.transform='translateY(0)';">
      Read All 1000+ Stories →
    </a>
    <p style="font-family:Poppins,sans-serif;font-size:12px;color:#334155;margin:12px 0 0;">
      Real YouTube comments · Updated regularly
    </p>

  </div>
</div>
<!-- ══ END SUCCESS STORIES TEASER ══ -->"""


# ── Main ─────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if not INPUT_CSV.exists():
        print(f"ERROR: {INPUT_CSV} not found. Run main.py first.")
        raise SystemExit(1)

    rows = load_and_rank(INPUT_CSV, limit=60)
    total = len(rows)
    print(f"Selected {total} testimonials from CSV")

    page_html = build_testimonials_page(rows)
    teaser_html = build_homepage_teaser(total)

    (OUT_DIR / "testimonials_page.html").write_text(page_html, encoding="utf-8")
    (OUT_DIR / "homepage_teaser.html").write_text(teaser_html, encoding="utf-8")

    print("Done!")
    print("  output/testimonials_page.html  - paste into new Graphy page")
    print("  output/homepage_teaser.html    - paste into home page (after ticker section)")
