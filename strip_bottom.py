import os, re

covers_dir = r"C:\Users\DhananjaiahMaroju\Downloads\TIF\covers"
branding = '  <text x="300" y="388" font-family="Arial, sans-serif" font-size="10" fill="rgba(255,255,255,0.12)" text-anchor="middle">trietreeinfo.graphy.com · Tech IT Factory</text>\n</svg>'

for fname in os.listdir(covers_dir):
    if not fname.endswith(".svg"):
        continue
    path = os.path.join(covers_dir, fname)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Remove bottom strip — handle both comment variants
    new_content = re.sub(
        r'\s*<!-- (?:Divider|Bottom strip) -->.*</svg>',
        '\n' + branding,
        content,
        flags=re.DOTALL
    )

    if new_content == content:
        print(f"SKIP (no match): {fname}")
        continue

    with open(path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"OK: {fname}")
