#!/usr/bin/env python3
"""Draw the news-image-20261128 front page (1024x1024, deterministic).

A dense newspaper front page summing up Saturday 28 November 2026:
hero = Netanyahu offers to step aside; 20 further stories in 6 region
groups (Middle East, Europe & Ukraine, Asia, Americas, Markets & Tech,
World); 21 stories in total, plus a footer ticker. No network, no clock,
no randomness: same input -> byte-identical PNG.

Layout (all coordinates in px, canvas 1024x1024):
  outer double-rule border, masthead, red rule, dateline, hero panel,
  two columns of three group boxes each, black footer ticker bar.
Every headline and body line must fit its box on one line; the script
aborts instead of drawing overflowing text.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 26                      # outer margin (content spans M .. W-M)
PAPER = (248, 244, 233)
INK = (12, 12, 12)
RED = (178, 28, 28)
GREY = (70, 70, 70)
HERO_BG = (251, 233, 231)
RULE = (160, 155, 140)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def one_line(draw, text, fnt, max_w, label):
    """Return text if it fits on one line, else abort loudly."""
    if draw.textlength(text, font=fnt) > max_w:
        raise SystemExit(f"TEXT OVERFLOW ({label}): {text!r} "
                         f"is {draw.textlength(text, font=fnt):.0f}px, max {max_w}px")
    return text


def wrap(draw, text, fnt, max_w, max_lines, label):
    """Greedy word wrap, aborting if it needs more than max_lines."""
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        raise SystemExit(f"TEXT OVERFLOW ({label}): {text!r} -> {lines}")
    return lines


# ---------------------------------------------------------------- content

MASTHEAD = "THE WORLD TODAY"
DATELINE = "SATURDAY, 28 NOVEMBER 2026  \u2022  21 STORIES  \u2022  6 REGIONS"

HERO_KICKER = "ISRAEL  \u2014  JERUSALEM"
HERO_HEAD = "NETANYAHU OFFERS TO STEP ASIDE"
HERO_DECK = ("Caretaker PM says rival Gadi Eisenkot can lead a unity "
             "government first, with him as alternate, to end the deadlock "
             "after an inconclusive election.")

# (group title, [(headline, body), ...]) — left column first, then right.
GROUPS_LEFT = [
    ("MIDDLE EAST", [
        ("TANKER HITS MINE, CATCHES FIRE",
         "Iran says a tanker struck a mine east of Hormuz; drone downed."),
        ("US DISABLES SHIP IN GULF OF OMAN",
         "Merchant ship stopped for breaching Iran's port blockade."),
        ("SAUDIS INTERCEPT MISSILE AT RIYADH",
         "Houthi cruise missile downed; coalition strikes Sanaa, 13 hurt."),
        ("MECCA PACT TALKS OPEN IN ISLAMABAD",
         "Pakistan, Saudi Arabia and Turkey plan joint defence steps."),
    ]),
    ("EUROPE & UKRAINE", [
        ("ZELENSKYY GAGS WAR-DAMAGE REPORTS",
         "Media banned from reporting strikes on critical infrastructure."),
        ("DRONES KILL 10 ACROSS UKRAINE",
         "Seven die in Nizhyn; Moscow claims 1,246 drones downed."),
        ("EU SUMMIT FAILS ON BUDGET, UKRAINE",
         "No deal on 2028\u201334 budget or Kyiv loan; retry in 3 weeks."),
        ("TIRANA PROTESTS TURN VIOLENT",
         "Tear gas on Independence Day as crowds demand Rama resign."),
    ]),
    ("MARKETS & TECH", [
        ("HACKERS BREACH AIR FORCE CLOUD",
         "US Air Force's Cloud One platform hit; no details disclosed."),
        ("US EYES 15\u201320% TARIFFS ON CHINA",
         "Tariffs proposed on China and 13 other economies."),
    ]),
]

GROUPS_RIGHT = [
    ("ASIA", [
        ("MYANMAR JETS BOMB A WEDDING",
         "Strike in Moe Bye kills 21 and injures 35, rescuers say."),
        ("AFGHAN SCHOOL BLAST KILLS 10",
         "Depot blast beside Kunar school; 110 wounded, mostly children."),
        ("TAIWAN VOTES IN LOCAL ELECTIONS",
         "Ruling party gains as voters pick mayors across the island."),
        ("KAMCHATKA ROCKED BY 6.7 QUAKE",
         "Strong tremor near Yelizovo; no immediate damage reported."),
    ]),
    ("AMERICAS", [
        ("LA SHAKEN BY 5.0, STRONGEST IN 12 YEARS",
         "Quake off Manhattan Beach; no major damage, M4.5 aftershock."),
        ("BLACK FRIDAY SALES HIT $13.1BN",
         "US online spending up 11% to a record, Adobe reports."),
        ("TRUMP TOKEN HALVES OVERNIGHT",
         "World Liberty crypto falls about 50%, Reuters reports."),
        ("HONDURAS BUS CRASH KILLS 9",
         "Bus plunges into a ravine; 28 more injured."),
    ]),
    ("WORLD", [
        ("14 DIE IN CANARY BOAT TRAGEDY",
         "Migrant canoe reaches port; more than 80 survive."),
        ("EL NI\u00d1O FLOODS HIT PERU, ECUADOR",
         "Pacific coast swamped from Colombia's border into Peru."),
    ]),
]

FOOTER = ("16 HUNGER HOTSPOTS, SAY FAO\u2013WFP  \u2022  SOURCES: REUTERS "
          "\u2014 BBC \u2014 CNN \u2014 AL JAZEERA")


# ---------------------------------------------------------------- drawing

def draw_group(draw, x, y, w, title, items, fonts):
    """Draw one group box; return the y just below it."""
    head_f, body_f, title_f = fonts
    pad = 10
    # Header bar: black background, white title.
    draw.rectangle([x, y, x + w, y + 28], fill=INK)
    draw.text((x + pad, y + 5), title, font=title_f, fill=PAPER)
    y += 28
    top = y
    for i, (headline, body) in enumerate(items):
        one_line(draw, headline, head_f, w - 2 * pad, f"headline {headline!r}")
        one_line(draw, body, body_f, w - 2 * pad, f"body {body!r}")
        draw.text((x + pad, y + 5), headline, font=head_f, fill=INK)
        draw.text((x + pad, y + 25), body, font=body_f, fill=GREY)
        y += 46
        if i < len(items) - 1:
            draw.line([x + pad, y - 1, x + w - pad, y - 1], fill=RULE, width=1)
    # Box outline around header + items.
    draw.rectangle([x, top - 28, x + w, y], outline=INK, width=2)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer double-rule border.
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)
    d.rectangle([16, 16, W - 17, H - 17], outline=INK, width=1)

    # Masthead.
    mast_f = font(SERIF_B, 74)
    tw = d.textlength(MASTHEAD, font=mast_f)
    d.text(((W - tw) / 2, 26), MASTHEAD, font=mast_f, fill=INK)
    # Red rule + dateline.
    d.rectangle([M, 122, W - M, 126], fill=RED)
    date_f = font(SANS_B, 20)
    tw = d.textlength(DATELINE, font=date_f)
    d.text(((W - tw) / 2, 134), DATELINE, font=date_f, fill=INK)
    d.line([M, 164, W - M, 164], fill=INK, width=2)

    # Hero panel.
    hx0, hx1 = M, W - M
    hy0, hy1 = 176, 336
    d.rectangle([hx0, hy0, hx1, hy1], fill=HERO_BG, outline=INK, width=2)
    kick_f = font(SANS_B, 20)
    d.text((hx0 + 14, hy0 + 10), HERO_KICKER, font=kick_f, fill=RED)
    hero_f = font(SERIF_B, 42)
    one_line(d, HERO_HEAD, hero_f, hx1 - hx0 - 28, "hero headline")
    d.text((hx0 + 14, hy0 + 38), HERO_HEAD, font=hero_f, fill=INK)
    deck_f = font(SANS, 20)
    deck = wrap(d, HERO_DECK, deck_f, hx1 - hx0 - 28, 2, "hero deck")
    yy = hy0 + 100
    for line in deck:
        d.text((hx0 + 14, yy), line, font=deck_f, fill=INK)
        yy += 26

    # Group columns.
    col_w = (W - 2 * M - 16) // 2
    head_f = font(SANS_B, 17)
    body_f = font(SANS, 14)
    title_f = font(SANS_B, 18)
    fonts = (head_f, body_f, title_f)
    y_left = y_right = 350
    for title, items in GROUPS_LEFT:
        y_left = draw_group(d, M, y_left, col_w, title, items, fonts) + 10
    for title, items in GROUPS_RIGHT:
        y_right = draw_group(d, M + col_w + 16, y_right, col_w,
                             title, items, fonts) + 10
    groups_bottom = max(y_left, y_right) - 10
    if groups_bottom > 946:
        raise SystemExit(f"LAYOUT OVERFLOW: groups end at y={groups_bottom}, max 946")

    # Footer ticker bar.
    foot_f = font(SANS_B, 17)
    one_line(d, FOOTER, foot_f, W - 2 * M - 20, "footer")
    d.rectangle([M, 956, W - M, 994], fill=INK)
    tw = d.textlength(FOOTER, font=foot_f)
    d.text(((W - tw) / 2, 967), FOOTER, font=foot_f, fill=PAPER)

    img.save("entry.png", optimize=True)
    print(f"wrote entry.png ({W}x{H})")


if __name__ == "__main__":
    main()
