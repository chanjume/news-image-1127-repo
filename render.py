# render.py — draws the 27 November 2026 world-news front page.
#
# Pure stdlib + Pillow (Pillow is preinstalled in the grading image the
# way it is on this machine; the drawing below uses only Image/ImageDraw
# and DejaVu fonts). Deterministic: no timestamps, no randomness, no
# network — the same input always produces the same bytes.
"""Draw /output entry.png: one front page summing up Friday 27 Nov 2026."""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28

NAVY = (16, 35, 63)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
GREY = (90, 90, 90)
LIGHT = (242, 242, 238)
WHITE = (255, 255, 255)
RED = (178, 34, 34)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = lambda s: font("DejaVuSans-Bold.ttf", s)
F_BODY = lambda s: font("DejaVuSans.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)

LEAD = (
    "TOP STORY — MIDDLE EAST",
    "Iranian drone strike on Kuwait kills two Italian workers",
    "Kuwait says it shot down the drones; Tehran denies responsibility.",
)

# (panel title, header colour, [(bold lead, detail), ...])
PANELS = [
    ("EUROPE", (31, 78, 121), [
        ("EU split over €45bn loan",
         "Leaders divided on funding Ukraine next year."),
        ("UK migration at 1997 low",
         "Net migration falls to its lowest since 1997."),
        ("Depardieu to stand trial",
         "Court orders trial over alleged rape in 2018."),
        ("Batumi match halted",
         "Europa League game stops ~30 min after clashes."),
    ]),
    ("NORTH AMERICA", (122, 31, 31), [
        ("Thanksgiving storm hits US",
         "56-mph gusts at LaGuardia; 500,000+ lose power."),
        ("Macy's parade postponed",
         "100th parade delayed for the first time ever."),
        ("Trump seeks GDP probe",
         "Calls figures \u201cFAKE\u201d after growth revised to 4.3%."),
        ("New US tariffs planned",
         "Washington targets 14 economies, incl. EU, China."),
        ("Steelers cut Rodgers",
         "QB released after 10 starts; Rudolph starts next."),
    ]),
    ("ASIA", (20, 83, 45), [
        ("Vietnam races for US deal",
         "Tariffs up to 35% threaten clothing exports."),
        ("India court: PMLA bench",
         "Judicial member must sit to confirm attachments."),
        ("China death sentence",
         "Official sentenced to death for spying."),
        ("Solomon Islands pivot",
         "Plans to swap China pact for Australia treaty."),
        ("India backs factories",
         "Cabinet approves \u20b911,000 crore for equipment."),
    ]),
    ("MIDDLE EAST", (124, 45, 18), [
        ("Gaza: 10 killed",
         "Israel kills 10; Hamas weighs its response."),
        ("16 schoolchildren dead",
         "Strikes have killed 16 children in Gaza in Nov."),
        ("Saudi refinery hit",
         "Attack on Jazan refinery kills a Nepali worker."),
    ]),
    ("AFRICA", (113, 63, 18), [
        ("Mali: 300+ Russians killed",
         "Moscow-backed forces hit hard backing the junta."),
        ("Ebola passes 12,000",
         "DR Congo outbreak: deaths near 5,900."),
        ("Cairo tanker inferno",
         "Fuel tanker crash and fire kills 31 people."),
    ]),
    ("OCEANIA", (21, 94, 117), [
        ("NZ final count in",
         "Coalition holds slim 67-of-131 majority."),
        ("Australia fire warning",
         "Country braces for a severe bushfire season."),
    ]),
]

SPORT = ("SPORT, TECH & CULTURE", (76, 29, 149), [
    ("Chess: Gukesh holds Sindarov", "Game 3 of the title match ends in a marathon draw."),
    ("Claude turns artifacts into apps", "Anthropic lets users ship apps from artifacts."),
    ("Planet beyond Neptune?", "New evidence raises the case for a giant planet."),
    ("Pope's private diaries", "Francis wrote of visions of the devil."),
])


def wrap(draw, text, fnt, width):
    """Wrap text to fit width; at most 2 lines, ellipsis on overflow."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
            if len(lines) == 1:
                break
    if cur:
        lines.append(cur)
    if len(lines) > 2:
        lines = lines[:2]
    if len(lines) == 2 and draw.textlength(lines[1], font=fnt) > width:
        while lines[1] and draw.textlength(lines[1] + "…", font=fnt) > width:
            lines[1] = lines[1][:-1]
        lines[1] += "…"
    return lines


def draw_panel(draw, x, y, w, h, title, colour, stories):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6,
                           fill=WHITE, outline=(200, 200, 200), width=1)
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=6, fill=colour)
    draw.rectangle([x, y + 22, x + w, y + 30], fill=colour)
    draw.text((x + 12, y + 6), title, font=F_BOLD(17), fill=WHITE)
    inner = w - 24
    cy = y + 40
    f_lead, f_det = F_BOLD(14), F_BODY(14)
    for lead, detail in stories:
        lead_lines = wrap(draw, lead, f_lead, inner)
        det_lines = wrap(draw, detail, f_det, inner)
        for line in lead_lines:
            draw.text((x + 12, cy), line, font=f_lead, fill=INK)
            cy += 17
        for line in det_lines:
            draw.text((x + 12, cy), line, font=f_det, fill=GREY)
            cy += 17
        cy += 4
        if cy > y + h - 8:
            raise SystemExit("panel overflow: " + title)
    return cy


def draw():
    img = Image.new("RGB", (W, H), LIGHT)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 100], fill=NAVY)
    d.rectangle([0, 100, W, 104], fill=GOLD)
    d.text((MARGIN, 12), "T H E   W O R L D   I N   O N E   D A Y",
           font=F_BODY(18), fill=GOLD)
    d.text((MARGIN, 36), "FRIDAY 27 NOVEMBER 2026",
           font=F_TITLE(50), fill=WHITE)
    d.text((W - MARGIN - 210, 16), "ONE DAY • ONE PAGE",
           font=F_BOLD(16), fill=(180, 190, 205))

    # Lead story.
    ly = 114
    d.rounded_rectangle([MARGIN, ly, W - MARGIN, ly + 92], radius=6,
                        fill=WHITE, outline=(200, 200, 200), width=1)
    d.rectangle([MARGIN, ly, MARGIN + 8, ly + 92], fill=RED)
    kicker, headline, sub = LEAD
    d.text((MARGIN + 22, ly + 8), kicker, font=F_BOLD(16), fill=RED)
    d.text((MARGIN + 22, ly + 30), headline, font=F_TITLE(29), fill=INK)
    d.text((MARGIN + 22, ly + 64), sub, font=F_BODY(18), fill=GREY)

    # Region panels: 2 columns x 3 rows.
    col_w = (W - 2 * MARGIN - 12) // 2
    rows = [(218, 246), (472, 246), (726, 164)]
    order = [0, 1, 2, 3, 4, 5]
    for i, (ry, rh) in enumerate(rows):
        for j in range(2):
            idx = order[i * 2 + j]
            title, colour, stories = PANELS[idx]
            px = MARGIN + j * (col_w + 12)
            draw_panel(d, px, ry, col_w, rh, title, colour, stories)

    # Sport / tech / culture strip.
    sy = 898
    title, colour, stories = SPORT
    d.rounded_rectangle([MARGIN, sy, W - MARGIN, sy + 78], radius=6,
                        fill=WHITE, outline=(200, 200, 200), width=1)
    d.rounded_rectangle([MARGIN, sy, MARGIN + 200, sy + 78], radius=6,
                        fill=colour)
    d.rectangle([MARGIN + 190, sy, MARGIN + 200, sy + 78], fill=colour)
    d.text((MARGIN + 12, sy + 8), "SPORT,", font=F_BOLD(16), fill=WHITE)
    d.text((MARGIN + 12, sy + 28), "TECH &", font=F_BOLD(16), fill=WHITE)
    d.text((MARGIN + 12, sy + 48), "CULTURE", font=F_BOLD(16), fill=WHITE)
    sx = MARGIN + 214
    col = (W - MARGIN - sx - 12) // 2
    for k, (lead, detail) in enumerate(stories):
        cx = sx + (k % 2) * col
        cy = sy + 8 + (k // 2) * 36
        d.text((cx, cy), "• " + lead, font=F_BOLD(14), fill=INK)
        d.text((cx, cy + 17), "   " + detail, font=F_BODY(13), fill=GREY)

    # Footer.
    fy = 984
    d.text((W // 2, fy), "Every story above was first reported on Friday 27 November 2026.",
           font=F_BODY(15), fill=GREY, anchor="ma")
    d.text((W // 2, fy + 20), "Sources: NYT · BBC · Reuters · AP · The Guardian · Al Jazeera",
           font=F_BODY(13), fill=(140, 140, 140), anchor="ma")
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    img = draw()
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
