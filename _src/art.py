"""Hand-drawn SVG diagrams for Lauderdale Mold Pros."""
INK, GREEN, AMBER, WATER, LINE = "#0d3322", "#1d5b3f", "#9a4a08", "#3f7fa6", "#d3e1d7"
MOLD = "#4c5a3a"


def fig(id_, h, title, inner, caption):
    return (f'<figure><svg viewBox="0 0 720 {h}" width="720" height="{h}" role="img" aria-labelledby="{id_}">'
            f'<title id="{id_}">{title}</title><rect x="1" y="1" width="718" height="{h - 2}" rx="14" fill="#f6faf6" stroke="{LINE}" stroke-width="2"/>'
            f'{inner}</svg><figcaption>{caption}</figcaption></figure>')


def t(x, y, s, size=15, bold=False, fill="#18212b", anchor="start"):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}"{w} font-family="system-ui,sans-serif" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def box(x, y, w, h, title, sub, fill="#fff", stroke=GREEN, ink=INK):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            + t(x + w / 2, y + h / 2 - 3, title, 15, True, ink, "middle") + t(x + w / 2, y + h / 2 + 17, sub, 13, False, ink, "middle"))


def arrow(x1, y1, x2, y2, c=INK):
    if y1 == y2:
        d = 9 if x2 > x1 else -9
        head = f"M{x2 - d} {y2 - 7} L{x2} {y2} L{x2 - d} {y2 + 7}"
    else:
        d = 9 if y2 > y1 else -9
        head = f"M{x2 - 7} {y2 - d} L{x2} {y2} L{x2 + 7} {y2 - d}"
    return f'<path d="M{x1} {y1} L{x2} {y2} {head}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'


def spots(cx, cy, s=1.0):
    pts = [(0, 0, 9), (15, 6, 6), (-13, 7, 5), (5, 15, 7), (-6, -13, 5), (18, -9, 4), (-18, -7, 4)]
    return "".join(f'<circle cx="{cx + a * s:.0f}" cy="{cy + b * s:.0f}" r="{r * s:.1f}" fill="{MOLD}"/>' for a, b, r in pts)


HERO = (f'<svg class="hero-art" viewBox="0 0 420 330" width="420" height="330" role="img" aria-labelledby="ha-t">'
        '<title id="ha-t">Cutaway of a house showing four places mold often starts: under a roof leak, at the AC unit, on a bathroom ceiling and at the base of a wet wall</title>'
        '<rect x="0" y="296" width="420" height="34" fill="#dfeae1"/>'
        f'<path d="M24 128 L210 34 L396 128" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
        f'<path d="M48 120 V296 H372 V120" fill="#fff" stroke="{INK}" stroke-width="6"/>'
        f'<path d="M48 206 H372 M210 120 V296" stroke="{INK}" stroke-width="4"/>'
        f'<path d="M286 60 v14 M300 70 v14 M272 74 v12" stroke="{WATER}" stroke-width="4" stroke-linecap="round"/>' + spots(290, 108, .7) +
        f'<rect x="78" y="140" width="50" height="62" rx="5" fill="#eff6f0" stroke="{GREEN}" stroke-width="4"/><path d="M86 156 h34 M86 168 h34 M86 180 h34" stroke="{GREEN}" stroke-width="3"/>' + spots(146, 192, .6) +
        f'<path d="M322 160 q0 -14 -16 -14 M306 146 v6 M300 158 v10 M306 160 v12 M312 158 v10" fill="none" stroke="{WATER}" stroke-width="4" stroke-linecap="round"/><path d="M288 196 h56 q0 8 -8 8 h-40 q-8 0 -8 -8" fill="{WATER}" opacity=".35"/>' + spots(236, 140, .7) +
        f'<path d="M52 288 h90" stroke="{WATER}" stroke-width="8" opacity=".6"/>' + spots(66, 264, .8) +
        f'<rect x="282" y="240" width="46" height="54" fill="#eff6f0" stroke="{GREEN}" stroke-width="4"/>'
        + t(224, 100, "Roof leak", 13, True, INK, "end") + t(134, 156, "AC unit", 13, True) + t(222, 196, "Bathroom", 13, True) + t(88, 262, "Wet wall", 13, True) + '</svg>')

CONTAIN = fig("ct-t", 250, "How a mold work area is contained: plastic sheeting seals the room, a HEPA fan pulls air out to the outside, and clean air flows in through a flap",
    f'<rect x="60" y="50" width="250" height="150" fill="#fff" stroke="{LINE}" stroke-width="3"/>'
    f'<rect x="330" y="50" width="250" height="150" fill="#fcf5e9" stroke="{AMBER}" stroke-width="4" stroke-dasharray="12 7"/>'
    + spots(500, 105, 1.3) +
    f'<rect x="420" y="146" width="70" height="44" rx="6" fill="{GREEN}"/>' + t(455, 173, "HEPA", 14, True, "#fff", "middle") +
    arrow(490, 168, 640, 168, GREEN) + arrow(270, 125, 372, 125, WATER) +
    t(76, 78, "Clean side of the home", 15, True) + t(346, 78, "Sealed work area", 15, True) + t(650, 150, "Out", 14, True, INK, "middle") +
    t(150, 130, "Clean air flows in", 14) + t(76, 226, "Plastic sheeting", 14) + f'<path d="M190 221 H326 V204" fill="none" stroke="{INK}" stroke-width="2"/>',
    "Lower air pressure inside the plastic keeps spores from drifting into clean rooms. The sheeting should pull inward, not bulge out.")

BLACK = fig("bm-t", 190, "Three questions that matter more than mold color: how large is the area, is the source of water fixed, and what material is it growing on",
    box(24, 42, 206, 74, "How large?", "Over 10 sq ft: call a pro") + box(257, 42, 206, 74, "Still wet?", "Fix the water first") + box(490, 42, 206, 74, "What is it on?", "Drywall usually comes out")
    + arrow(230, 79, 254, 79) + arrow(463, 79, 487, 79) + t(360, 156, "Color is not on the list. Any indoor mold growth should be removed.", 15, True, AMBER, "middle"),
    "Size, moisture and material decide the job. Color does not.")

AC = fig("ac-t", 230, "Where mold grows in an AC system: the cooling coil, the drain pan, damp duct liner and supply vents",
    f'<rect x="50" y="60" width="150" height="130" rx="8" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M80 150 l45 -64 l45 64" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linejoin="round"/>'
    f'<path d="M66 158 v16 h118 v-16" fill="none" stroke="{WATER}" stroke-width="6"/><rect x="70" y="166" width="110" height="6" fill="{WATER}" opacity=".6"/>'
    f'<path d="M200 84 H640 V130 H606 V112 H200 z" fill="#fcf5e9" stroke="{AMBER}" stroke-width="3"/><path d="M200 90 H634" stroke="{MOLD}" stroke-width="4" stroke-dasharray="3 9"/>'
    f'<path d="M596 136 h54 M602 144 h42" stroke="{INK}" stroke-width="4"/>' + spots(125, 112, .6) + spots(390, 97, .5) + spots(570, 128, .6) +
    t(125, 48, "1. Cooling coil", 14, True, INK, "middle") + t(125, 212, "2. Drain pan", 14, True, INK, "middle") + t(390, 70, "3. Damp duct liner", 14, True, INK, "middle") + t(620, 172, "4. Supply vent", 14, True, INK, "middle")
    + arrow(260, 150, 420, 150, WATER) + t(340, 174, "Air to the rooms", 13, False, "#18212b", "middle"),
    "A cold coil makes water all day in South Florida. If it does not drain and dry, mold can start at any of these four points.")

BATH = fig("bt-t", 200, "Bathroom mold test: surface mildew wipes off a hard surface, while mold that returns, soft drywall or a musty vanity points to hidden water",
    box(24, 60, 200, 74, "Clean and dry it", "Hard surfaces only") + f'<path d="M224 84 L296 57 M285 53 L298 56 L290 67 M224 110 L296 142 M291 131 L298 143 L284 145" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    + box(306, 22, 390, 66, "Stays gone", "Surface mildew: better airflow will control it") + box(306, 112, 390, 66, "Comes back, or the wall is soft", "Likely a hidden leak: have it checked", "#fcf5e9", AMBER),
    "What happens after a good cleaning tells you more than how the spot looks.")

WET = fig("wt-t", 190, "Timeline after a leak: first 24 hours stop water and start drying, 24 to 48 hours is the drying window, after that check for growth and odor",
    f'<path d="M50 96 H670" stroke="{LINE}" stroke-width="12" stroke-linecap="round"/><path d="M50 96 H250" stroke="{GREEN}" stroke-width="12" stroke-linecap="round"/><path d="M250 96 H450" stroke="{AMBER}" stroke-width="12"/><path d="M450 96 H670" stroke="{MOLD}" stroke-width="12" stroke-linecap="round"/>'
    + t(150, 60, "First 24 hours", 15, True, INK, "middle") + t(350, 60, "24 to 48 hours", 15, True, INK, "middle") + t(560, 60, "After 48 hours", 15, True, INK, "middle")
    + t(150, 134, "Stop the water,", 14, False, "#18212b", "middle") + t(150, 154, "take photos, start drying", 14, False, "#18212b", "middle")
    + t(350, 134, "Finish drying walls,", 14, False, "#18212b", "middle") + t(350, 154, "floors and padding", 14, False, "#18212b", "middle")
    + t(560, 134, "Look and smell for", 14, False, "#18212b", "middle") + t(560, 154, "growth behind surfaces", 14, False, "#18212b", "middle"),
    "The drying window follows EPA advice to dry wet materials within 24 to 48 hours.")
