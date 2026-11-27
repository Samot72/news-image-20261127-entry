#!/usr/bin/env python3
"""Render the 27 November 2026 world-news broadsheet as a deterministic
1024x1024 PNG.

Pure Pillow, standard library only, no network, no clock, no randomness:
rendering twice produces byte-identical output. Run:  python3 render.py
[out.png]
"""
import math
import sys

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (172, 32, 28)
GRAY = (96, 91, 82)
RULE = (18, 18, 18)
LIGHT_RULE = (180, 172, 156)
NAVY = (16, 34, 64)
SKY = (120, 170, 220)
GOLD = (232, 176, 48)
WHITE = (245, 245, 240)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    """Greedy word wrap measured with the real font."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def trunc(d, text, f, width):
    if d.textlength(text, font=f) <= width:
        return text
    while text and d.textlength(text + "\u2026", font=f) > width:
        text = text[:-1]
    return text + "\u2026"


def starburst(d, cx, cy, r_out, r_in, n=12, fill=GOLD):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def draw_lead_visual(d, x, y, w, h):
    """Kuwait drone-strike scene: night sky, radar arcs, a drone, a burst."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    # radar arcs from bottom-left
    for r in (34, 58, 82):
        d.arc([x - r, y + h - r, x + r, y + h + r], start=270, end=360,
              fill=SKY, width=2)
    d.line([(x, y + h), (x + 90, y + h - 90)], fill=SKY, width=2)
    # drone silhouette top-right
    dx, dy = x + w - 78, y + 34
    d.rectangle([dx - 16, dy - 5, dx + 16, dy + 5], fill=WHITE)
    d.line([(dx - 22, dy - 14), (dx - 22, dy + 14)], fill=WHITE, width=3)
    d.line([(dx + 22, dy - 14), (dx + 22, dy + 14)], fill=WHITE, width=3)
    d.ellipse([dx - 30, dy - 20, dx - 14, dy - 8], outline=WHITE, width=2)
    d.ellipse([dx + 14, dy - 20, dx + 30, dy - 8], outline=WHITE, width=2)
    d.ellipse([dx - 30, dy + 8, dx - 14, dy + 20], outline=WHITE, width=2)
    d.ellipse([dx + 14, dy + 8, dx + 30, dy + 20], outline=WHITE, width=2)
    # explosion burst bottom-right
    starburst(d, x + w - 52, y + h - 46, 30, 14)
    starburst(d, x + w - 52, y + h - 46, 16, 7, fill=RED)
    # caption
    f_cap = font(SANSB, 12)
    d.text((x + 10, y + h - 22), "KUWAIT \u00b7 DRONE STRIKE",
           font=f_cap, fill=WHITE)


def draw_flags(d, x, y, w, h):
    """Two facing flag bars: US stripes and Russian tricolour."""
    d.rectangle([x, y, x + w // 2 - 4, y + h], fill=(178, 34, 34))
    for i in range(4):
        d.rectangle([x, y + i * h // 4, x + w // 2 - 4,
                     y + (i + 1) * h // 4], fill=(255, 255, 255)
                    if i % 2 else (178, 34, 34))
    d.rectangle([x, y, x + 26, y + h // 2], fill=(40, 60, 140))
    d.rectangle([x + w // 2 + 4, y, x + w, y + h // 3], fill=WHITE)
    d.rectangle([x + w // 2 + 4, y + h // 3, x + w, y + 2 * h // 3],
                fill=(40, 60, 140))
    d.rectangle([x + w // 2 + 4, y + 2 * h // 3, x + w, y + h],
                fill=(200, 40, 40))


def draw_bars(d, x, y, w, h):
    """Tariff bar chart: three bars, one falling."""
    heights = [0.95, 0.62, 0.38]
    bw = w // 4
    for i, frac in enumerate(heights):
        bx = x + i * bw + 4
        bh = int(h * frac)
        d.rectangle([bx, y + h - bh, bx + bw - 8, y + h],
                    fill=RED if i == 0 else INK)
    d.line([(x, y + h), (x + w, y + h)], fill=RULE, width=2)


def draw_storm(d, x, y, w, h):
    """Storm cloud with rain and a lightning bolt."""
    d.ellipse([x + 6, y + 6, x + 44, y + 34], fill=GRAY)
    d.ellipse([x + 26, y + 2, x + 66, y + 32], fill=GRAY)
    d.ellipse([x + 48, y + 10, x + 82, y + 36], fill=GRAY)
    d.rectangle([x + 8, y + 26, x + 80, y + 36], fill=GRAY)
    for i, rx in enumerate((x + 16, x + 38, x + 60)):
        d.line([(rx, y + 37), (rx - 2, y + 41)], fill=(60, 90, 160),
               width=3)
    d.polygon([(x + w - 24, y + 4), (x + w - 12, y + 4),
               (x + w - 20, y + 18), (x + w - 10, y + 18),
               (x + w - 24, y + 36), (x + w - 19, y + 18),
               (x + w - 28, y + 18)], fill=GOLD)


# --- the 50 stories ---
# (number, kicker, headline, body) for the lead (1) and secondary (2-4)
LEAD = (
    "GULF \u00b7 LEAD STORY",
    "Drone attack in Kuwait kills two Italians as Gulf war widens",
    "Two Italian technicians died when drones hit an air-defence site in "
    "Kuwait; Iran denies any role and calls the incident suspicious, while "
    "Italy vows a formal complaint and the Gulf Cooperation Council calls it "
    "a dangerous escalation.",
)

SECONDARY = [
    ("DIPLOMACY", "Trump urges Putin to pull back; Kyiv warns of new mass strike",
     "Trump says he pressed Putin to end aggression across Europe. Zelenskyy "
     "warns Russia is preparing a new mass strike on Ukraine's power grid.",
     draw_flags),
    ("TRADE WAR", "Partners reject new US tariffs; markets slide as AI rally fades",
     "US trading partners reject the tariff plan's justification. Global "
     "markets drop and the AI rally loses momentum.",
     draw_bars),
    ("WEATHER", "Thanksgiving storms cut power to nearly a million in the US",
     "Strong winds and heavy storms left homes and businesses dark across "
     "the US, and forced the rare postponement of Macy's parade.",
     draw_storm),
]

# (number, headline) for the numbered index (5..50)
INDEX = [
    (5, "Houthi attacks test Saudi image of security"),
    (6, "Iran says two tankers hit mines near Hormuz"),
    (7, "EU leaders fail to bridge budget splits; \u20ac45bn loan stalls"),
    (8, "Eurozone picks Hern\u00e1ndez de Cos as next ECB chief"),
    (9, "UK net migration falls to 77,000, lowest since 1997"),
    (10, "UK contacts 100,000 reservists over readiness"),
    (11, "Spain's leaders clash in final debate; vote on Sunday"),
    (12, "New Zealand coalition falls one seat short of majority"),
    (13, "Guinea-Bissau rulers delay civilian rule until 2028"),
    (14, "Uganda to pull troops from DR Congo's Lubero amid row"),
    (15, "At least 13 Niger soldiers killed in Sanam attack"),
    (16, "Israel's Katz threatens to displace one million Gazans"),
    (17, "Israeli strikes in Gaza kill 10"),
    (18, "News agency AFP hit by cyberattack; platform offline"),
    (19, "Hackers breach US Air Force Cloud One platform"),
    (20, "US judge blocks Trump's birthright citizenship rules"),
    (21, "Nvidia halts server shipments to Southeast Asia"),
    (22, "China pledges market support; chip stocks soar"),
    (23, "China tests new Taiwan landing tactics in drills"),
    (24, "Kim urges wider deployment of tactical nukes"),
    (25, "South Korea repatriates six North Koreans"),
    (26, "Taiwan candidates campaign on final day before votes"),
    (27, "Bangladesh garment workers clash with police"),
    (28, "Hasina sets 16 December return to Bangladesh"),
    (29, "Indonesia arrests three over share manipulation"),
    (30, "Nickel tycoon linked to treason probe; may have fled"),
    (31, "Indonesia gold mine flood toll rises to 13"),
    (32, "Indonesia daycare chief jailed nine years over abuse"),
    (33, "Argentina bars central bank from printing money"),
    (34, "Colombia halts bid to join BRICS bank"),
    (35, "Floods leave parts of Ecuador under water"),
    (36, "Brazilian footballer arrested in drug probe"),
    (37, "Erdogan completes ratification of Mecca defence pact"),
    (38, "EU fines three perfume makers $517m in cartel case"),
    (39, "Germany arrests two over alleged synagogue plot"),
    (40, "French cyber chief warns of 'unprecedented' threat"),
    (41, "Italy's ex-police chief defends record in suicide note"),
    (42, "UK MoD lacks emails for half its reservists"),
    (43, "NHS boss warns of 'horrible spike' in flu"),
    (44, "England seal T20 series lead in Brisbane"),
    (45, "Europa League: Palace, Bournemouth win; Salah scores"),
    (46, "MotoGP: Marquez to retire after final race of 2026"),
    (47, "Depardieu ordered to stand trial for rape, assault"),
    (48, "Gukesh draws second World Championship game"),
    (49, "India women beat Japan 4-0 in hockey"),
    (50, "WeSports to buy HSNG for SEK 600m"),
]

FOOTER_SOURCES = (
    "Sources: Reuters, BBC News, Al Jazeera, AFP, Associated Press, "
    "Financial Times, Xinhua, NPR, The Kyiv Independent, TBS News, "
    "Inderes, Jagran Josh, 10things.news, Daily Summary of World. "
    "Full story list with sources: STORIES.md"
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin
    x0, x1 = mx, W - mx

    # --- dateline bar ---
    f_bar = font(SANSB, 15)
    d.text((x0, 20), "FRIDAY 27 NOVEMBER 2026", font=f_bar, fill=RED)
    right = "50 STORIES \u00b7 ONE DAY \u00b7 ONE IMAGE"
    d.text((x1 - d.textlength(right, font=f_bar), 20), right,
           font=f_bar, fill=INK)
    d.line([(x0, 46), (x1, 46)], fill=RULE, width=2)

    # --- masthead ---
    f_mast = font(SERIFB, 58)
    title = "THE WORLD TODAY"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 52), title,
           font=f_mast, fill=INK)
    f_sub = font(SERIF, 17)
    sub = "The world's news of Friday 27 November 2026 \u2014 in one image"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 122), sub,
           font=f_sub, fill=GRAY)
    d.line([(x0, 152), (x1, 152)], fill=RULE, width=3)
    d.line([(x0, 157), (x1, 157)], fill=RULE, width=1)

    # --- lead story: text left, drawn scene right ---
    y = 172
    vis_w, vis_h = 296, 176
    vis_x = x1 - vis_w
    draw_lead_visual(d, vis_x, y + 4, vis_w, vis_h)
    text_w = vis_x - x0 - 24
    f_kick = font(SANSB, 15)
    d.text((x0, y), LEAD[0], font=f_kick, fill=RED)
    y += 24
    f_lead = font(SERIFB, 32)
    for line in wrap(d, LEAD[1], f_lead, text_w):
        d.text((x0, y), line, font=f_lead, fill=INK)
        y += 38
    y += 4
    f_deck = font(SERIF, 15)
    for line in wrap(d, LEAD[2], f_deck, text_w):
        d.text((x0, y), line, font=f_deck, fill=INK)
        y += 20
    y = max(y, 172 + 4 + vis_h) + 8
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 10

    # --- three secondary stories, each with a drawn icon ---
    col_w = (x1 - x0 - 2 * 24) // 3
    top = y
    bottom = top
    for i, (kick, head, body, draw_icon) in enumerate(SECONDARY):
        cx = x0 + i * (col_w + 24)
        cy = top
        draw_icon(d, cx, cy, col_w, 36)
        cy += 42
        d.text((cx, cy), kick, font=font(SANSB, 13), fill=RED)
        cy += 19
        for line in wrap(d, head, font(SERIFB, 17), col_w):
            d.text((cx, cy), line, font=font(SERIFB, 17), fill=INK)
            cy += 21
        cy += 2
        for line in wrap(d, body, font(SANS, 12), col_w):
            d.text((cx, cy), line, font=font(SANS, 12), fill=INK)
            cy += 16
        bottom = max(bottom, cy)
    y = bottom + 10
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 8

    # --- numbered index: stories 5..50, two columns ---
    f_sec = font(SANSB, 16)
    d.text((x0, y), "THE DAY IN 50 STORIES", font=f_sec, fill=INK)
    d.text((x1 - d.textlength("Stories 5\u201350 below; 1\u20134 above",
                               font=font(SANS, 13)), y + 2),
           "Stories 5\u201350 below; 1\u20134 above", font=font(SANS, 13),
           fill=GRAY)
    y += 24
    d.line([(x0, y), (x1, y)], fill=LIGHT_RULE, width=1)
    y += 6

    f_num = font(SANSB, 12)
    f_item = font(SANS, 12)
    rows = (len(INDEX) + 1) // 2
    row_h = 14
    col2_x = x0 + (x1 - x0) // 2 + 12
    for r in range(rows):
        for c, x in enumerate((x0, col2_x)):
            idx = r + c * rows
            if idx >= len(INDEX):
                continue
            num, head = INDEX[idx]
            num_s = f"{num:02d}"
            d.text((x, y + r * row_h), num_s, font=f_num, fill=RED)
            num_w = d.textlength(num_s + "  ", font=f_num)
            avail = (x1 - x0) // 2 - 12 - num_w - 6
            d.text((x + num_w, y + r * row_h),
                   trunc(d, head, f_item, avail), font=f_item, fill=INK)
    y += rows * row_h + 6

    # --- footer ---
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 6
    f_foot = font(SANS, 11)
    for line in wrap(d, FOOTER_SOURCES, f_foot, x1 - x0):
        d.text((x0, y), line, font=f_foot, fill=GRAY)
        y += 15
    assert y <= H - 8, f"layout overflow: bottom y={y}"
    img.save(out, "PNG")
    print(f"wrote {out} ({W}x{H}), bottom y={y}")


if __name__ == "__main__":
    main()
