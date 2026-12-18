"""Low-fidelity wireframes as SVG (generated so they stay diff-able in git)."""
from pathlib import Path

W, H = 300, 600
OUT = Path(__file__).parent
STYLE = ('<style>text{font-family:Helvetica,Arial,sans-serif;fill:#333}'
         '.t{font-size:13px;font-weight:bold}.s{font-size:10px;fill:#666}.b{fill:#fff;stroke:#999}'
         '.g{fill:#e9e9e9;stroke:#bbb}.a{fill:#333}.at{fill:#fff;font-size:11px;font-weight:bold}</style>')


def frame(title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{STYLE}'
            f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="22" class="b" stroke-width="2"/>'
            f'<rect x="1" y="1" width="{W-2}" height="46" rx="22" class="g"/>'
            f'<text x="20" y="30" class="t">{title}</text>{body}'
            f'<rect x="1" y="{H-56}" width="{W-2}" height="55" class="g"/>'
            + "".join(f'<text x="{30+i*68}" y="{H-24}" class="s">{t}</text>'
                      for i, t in enumerate(["Explore", "Map", "Saved", "Profile"])) + "</svg>")


def card(y, name, meta, tag=""):
    return (f'<rect x="16" y="{y}" width="268" height="78" rx="8" class="b"/>'
            f'<rect x="24" y="{y+8}" width="62" height="62" rx="6" class="g"/>'
            f'<text x="96" y="{y+24}" class="t">{name}</text><text x="96" y="{y+42}" class="s">{meta}</text>'
            + (f'<rect x="96" y="{y+50}" width="88" height="18" rx="9" class="g"/>'
               f'<text x="104" y="{y+63}" class="s">{tag}</text>' if tag else ""))


def button(y, label):
    return (f'<rect x="16" y="{y}" width="268" height="40" rx="8" class="a"/>'
            f'<text x="{150-len(label)*3.2}" y="{y+25}" class="at">{label}</text>')


screens = {
    "01_home_explore.svg": frame("Street Food Finder", (
        '<rect x="16" y="60" width="268" height="34" rx="17" class="g"/><text x="32" y="82" class="s">Search dish, stall or area…</text>'
        + "".join(f'<rect x="{16+i*68}" y="104" width="62" height="24" rx="12" class="g"/><text x="{24+i*68}" y="120" class="s">{c}</text>'
                  for i, c in enumerate(["Chaat", "Dosa", "Momos", "Biryani"]))
        + '<text x="16" y="152" class="t">Near you · hygiene-verified</text>'
        + card(162, "Ram ki Chaat", "0.4 km · ★ 4.6 (212) · Rs 40–80", "✓ Hygiene check")
        + card(248, "Anna Dosa Corner", "0.9 km · ★ 4.4 (98) · Rs 30–70", "✓ Hygiene check")
        + card(334, "Tibet Momo Point", "1.2 km · ★ 4.3 (61) · Rs 60–120", "Open now")
        + '<text x="16" y="440" class="t">Trending on social</text>'
        + card(450, "Irani Chai &amp; Bun", "2.1 km · ★ 4.7 (430)", "Reels · 12k"))),
    "02_map_search.svg": frame("Map", (
        '<rect x="16" y="60" width="268" height="34" rx="17" class="g"/><text x="32" y="82" class="s">Charminar ▾   Filters: open now, veg</text>'
        '<rect x="16" y="104" width="268" height="300" rx="8" class="g"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="9" class="a"/>' for x, y in
                  [(70, 160), (140, 220), (210, 180), (110, 300), (230, 330), (180, 270)])
        + '<circle cx="150" cy="250" r="6" fill="#4a90d9"/><text x="160" y="254" class="s">you</text>'
        + card(416, "Ram ki Chaat", "0.4 km · open till 11 pm", "Directions →"))),
    "03_vendor_detail.svg": frame("Ram ki Chaat", (
        '<rect x="16" y="60" width="268" height="130" rx="8" class="g"/><text x="120" y="130" class="s">stall photos</text>'
        '<text x="16" y="212" class="t">★ 4.6 · 212 reviews · Rs 40–80</text>'
        '<text x="16" y="230" class="s">Open 4 pm – 11 pm · 0.4 km · cash / UPI</text>'
        '<rect x="16" y="242" width="268" height="44" rx="8" class="b"/>'
        '<text x="26" y="260" class="t">✓ Hygiene check · 12 Oct</text><text x="26" y="277" class="s">gloves · covered food · RO water · photo-verified</text>'
        '<text x="16" y="310" class="t">Menu</text>'
        + "".join(f'<text x="16" y="{330+i*18}" class="s">{m}</text>' for i, m in
                  enumerate(["Pani puri (6) ........ Rs 40", "Dahi papdi chaat ..... Rs 60", "Aloo tikki ............ Rs 50"]))
        + '<text x="16" y="402" class="t">Reviews</text>'
        '<rect x="16" y="410" width="268" height="60" rx="8" class="b"/><text x="26" y="430" class="s">"Clean setup, best pani puri near Charminar"</text>'
        '<text x="26" y="448" class="s">★★★★★ · Aditi · photo</text>'
        + button(482, "Order via delivery partner"))),
    "04_vendor_onboarding.svg": frame("List your stall", (
        '<text x="16" y="74" class="s">Step 2 of 4 · Stall details</text>'
        '<rect x="16" y="82" width="268" height="6" rx="3" class="g"/><rect x="16" y="82" width="134" height="6" rx="3" class="a"/>'
        + "".join(f'<text x="16" y="{116+i*58}" class="s">{lab}</text><rect x="16" y="{122+i*58}" width="268" height="32" rx="6" class="b"/>'
                  for i, lab in enumerate(["Stall name", "Phone (OTP verified)", "Location (drop pin)", "Timings", "Cuisine tags"]))
        + '<text x="16" y="424" class="s">Upload 3 photos: stall, food, prep area</text>'
        + "".join(f'<rect x="{16+i*92}" y="432" width="84" height="60" rx="6" class="g"/>' for i in range(3))
        + button(502, "Continue"))),
}

if __name__ == "__main__":
    for name, svg in screens.items():
        (OUT / name).write_text(svg)
    print("wrote", ", ".join(screens))
