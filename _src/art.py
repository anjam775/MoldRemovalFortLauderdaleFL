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

CONDO = fig("cd-t", 230, "Condo leak path: water from an upper unit runs through a shared wall and shows up as mold on the ceiling below",
    f'<path d="M60 30 H420 V206 H60 z M60 88 H420 M60 146 H420 M240 30 V206" fill="#fff" stroke="{INK}" stroke-width="4"/>'
    f'<path d="M262 44 V146 M262 146 q0 6 -14 6 H190" fill="none" stroke="{WATER}" stroke-width="7" stroke-linecap="round" stroke-dasharray="12 7"/>' + spots(178, 160, .8)
    + t(300, 64, "Unit above", 14, True) + t(300, 122, "Next floor", 14, True) + t(76, 192, "Where you see it", 14, True)
    + t(446, 62, "1. Tell the manager", 15, True) + t(446, 92, "2. Tell the unit above", 15, True) + t(446, 122, "3. Tell your insurer", 15, True) + t(446, 152, "4. Stop water, then", 15, True) + t(464, 172, "remove the mold", 15, True),
    "Water follows pipes and gaps, so the stain may be a floor or a wall away from the leak.")

ATTIC = fig("at-t", 230, "Three common sources of attic mold in South Florida: a roof leak, a sweating AC duct and a bathroom fan that ends in the attic",
    f'<path d="M70 176 L360 26 L650 176 z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    f'<path d="M250 62 v18 M262 58 v18" stroke="{WATER}" stroke-width="4" stroke-linecap="round"/>' + spots(262, 104, .6)
    + f'<rect x="320" y="126" width="130" height="26" rx="13" fill="#fcf5e9" stroke="{AMBER}" stroke-width="3"/><path d="M340 160 v6 M370 160 v6 M400 160 v6 M430 160 v6" stroke="{WATER}" stroke-width="4" stroke-linecap="round"/>'
    + f'<path d="M530 176 v-34 M518 154 l12 -13 l12 13" fill="none" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    + t(180, 140, "Roof leak", 14, True) + t(385, 116, "Sweating duct", 14, True, INK, "middle") + t(530, 200, "Fan ends in attic", 14, True, INK, "middle") + t(200, 200, "Look here first after rain", 13),
    "Each source needs its own repair. Cleaning the wood without fixing the source will not last.")

DRYWALL = fig("dw-t", 220, "Cross section of a wall: a small stain on the painted side can sit in front of a much larger patch on the back paper",
    f'<rect x="150" y="30" width="26" height="150" fill="#f3efe6" stroke="{INK}" stroke-width="3"/><rect x="176" y="30" width="110" height="150" fill="#fff" stroke="{LINE}" stroke-width="3"/><rect x="286" y="30" width="44" height="150" fill="#d9d9d4" stroke="{INK}" stroke-width="3"/>'
    f'<path d="M180 70 V170" stroke="{MOLD}" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 12"/>' + spots(144, 142, .4)
    + f'<path d="M214 34 V120 M214 128 v8" stroke="{WATER}" stroke-width="5" stroke-linecap="round"/>'
    + t(134, 118, "Small stain", 14, True, INK, "end") + t(134, 136, "on the paint", 13, False, "#18212b", "end")
    + t(360, 66, "Leak inside the wall", 14, True) + t(360, 100, "Growth on the back paper", 14, True) + t(360, 134, "Block or framing behind", 14, True) + t(360, 164, "What you see is often the edge", 13),
    "Drywall is gypsum between two sheets of paper. Mold feeds on the paper, often on the side you cannot see.")

CLOSET = fig("cl-t", 200, "How a closet grows mold: still air, a cool outside wall and packed items hold moisture, while open doors and gaps let it dry",
    box(24, 34, 320, 62, "Holds moisture", "Closed door, packed shelves, items on the floor", "#fcf5e9", AMBER) + box(24, 116, 320, 62, "Lets it dry", "Open or slatted door, wire shelves, gaps")
    + arrow(344, 65, 420, 65) + arrow(344, 147, 420, 147) + box(424, 34, 272, 62, "Fuzz on leather and cloth", "Then on the wall behind", "#fcf5e9", AMBER) + box(424, 116, 272, 62, "Air moves, damp leaves", "Aim for humidity below 60%"),
    "Most closet mold is a moving-air and humidity problem, unless one spot on the wall is wet.")

COMM = fig("cm-t", 190, "OSHA groups workplace mold jobs by size: up to 10 square feet, 10 to 30, 30 to 100, and more than 100",
    box(16, 50, 164, 80, "Level I", "10 sq ft or less") + box(192, 50, 164, 80, "Level II", "10 to 30 sq ft") + box(368, 50, 164, 80, "Level III", "30 to 100 sq ft", "#fcf5e9", AMBER) + box(544, 50, 160, 80, "Level IV", "Over 100 sq ft", "#fcf5e9", AMBER)
    + t(186, 160, "Trained maintenance staff may be enough", 14, False, "#18212b", "middle") + t(536, 160, "Expert oversight advised", 14, False, "#18212b", "middle"),
    "Size bands from OSHA's mold guide. In Florida, the mold license law starts above 10 square feet.")
