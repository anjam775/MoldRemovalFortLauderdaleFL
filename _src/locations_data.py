"""Location page content. Each page is written from local research, not from a template swap."""
from common import U, ext

SEN = "https://flsenate.gov/Committees/BillSummaries/2026/html/803"
MED = "https://movewithmomentum.com/what-500k-buys-in-broward-county-fl"
PF = "https://pompanobeachfl.gov/government/sustainability/flood-information"
PX = "https://www.pompanobeachfl.gov/government/development-services/news/house-bill-803-building-permit-exemption-for-projects-under-7-500"
HK = "https://www.local10.com/news/local/2025/10/07/all-hands-on-deck-king-tides-return-as-hollywood-works-to-stay-above-water"
HC = "https://climateaction.hollywoodfl.org/sap-information/unique-challenges"
WP = "https://wiltonmanors.gov/572/Island-City-Profile"
WS = "https://wiltonmanors.gov/DocumentCenter/View/6425/Master-Plan-Section-4---Stormwater-Analysis---Final-Report"
WH = "https://wmhistory.org/wp-content/uploads/2022/10/Vintage-Images-of-WM-2022-Pioneer-Day-upload.pdf"
WF = "https://wiltonmanors.gov/875/Flood-Preparedness"
OG = "https://www.oaklandparkfl.gov/DocumentCenter/View/15407"
OS = "https://oaklandparkfl.gov/CivicAlerts.asp?AID=588"
OB = "https://oaklandparkfl.gov/166"
LB = "https://lauderdalebythesea-fl.gov/152/Building-Division"
LS = "https://www.broward.org/Climate/Toolbox/Documents/ResilientCoastalComm/laudbtsea_slr.pdf"
S_CENSUS = ("Broward County: 2020 Census population by city (PDF)", U["census"])
S_SEN = ("Florida Senate: House Bill 803 summary", SEN)
S_MED = ("Momentum Realty: Broward homes for sale by build year", MED)
S_DEF = ("Florida Statutes § 468.8411: mold definitions", U["s8411"])
W_BRO = ("Broward County, Florida", "https://en.wikipedia.org/wiki/Broward_County,_Florida")
BRO_N = {"@type": "AdministrativeArea", "name": "Broward County, Florida"}


def L(s, t):
    return f'<a href="/locations/{s}/">{t}</a>'


def V(s, t):
    return f'<a href="/services/{s}/">{t}</a>'


def city(n, w, t="City"):
    return {"@type": t, "name": f"{n}, Florida", "sameAs": w, "containedInPlace": BRO_N}


W_POM = "https://en.wikipedia.org/wiki/Pompano_Beach,_Florida"
W_HOL = "https://en.wikipedia.org/wiki/Hollywood,_Florida"
W_WIL = "https://en.wikipedia.org/wiki/Wilton_Manors,_Florida"
W_OAK = "https://en.wikipedia.org/wiki/Oakland_Park,_Florida"
W_LBS = "https://en.wikipedia.org/wiki/Lauderdale-by-the-Sea,_Florida"

POMPANO = {
    "slug": "pompano-beach", "short": "Pompano Beach",
    "title": "Mold Removal Pompano Beach, FL | Lauderdale Mold Pros",
    "desc": "Mold removal in Pompano Beach, FL: canal and tide flooding, beach condos, permit limits and what to save.",
    "h1": "Mold Removal in Pompano Beach, FL",
    "card": "Canal flooding, beach condos and 1960s and 1970s homes.",
    "lead": "Pompano Beach can flood from the canals, the tide, the sky or the sea. What got wet, and with what kind of water, shapes the whole mold job. One call connects you with an independent local provider.",
    "chips": ["33060, 33062, 33064, 33069", "Houses, condos & shops", "Broward County", "Independent local providers"],
    "quick": "Mold removal in Pompano Beach starts by asking where the water came from. Canal, street and storm water is dirty, so soaked drywall, padding and insulation usually come out. A clean pipe leak caught early may need far less. Homes in flood zones also can't use the state's small-job permit exemption for the rebuild.",
    "why_h": "Four ways water gets into Pompano Beach homes",
    "why_intro": f'<p>Pompano Beach had {ext(U["census"], "112,046 residents in 2020")}. The city lists several kinds of flooding, and each leaves a different trail.</p>',
    "why": [
        ("Canals that carry other cities' rain", f'The Pompano Canal and Cypress Creek Canal {ext(PF, "drain large areas that include other cities")}. Water can rise here after a storm that fell mostly to the west. Homes near a canal bank should check garages, low closets and the AC pad after any big rain in the county.'),
        ("Heavy rain at high tide", 'When the tide is up, storm drains empty slowly and water stands in the street. It may enter through a garage door or a low threshold, then soak the bottom few inches of drywall. The wall looks fine until the baseboard swells.'),
        ("Storm surge near the beach", f'The city points to {ext(PF, "greater risk east of State Road A1A")}. Salt water is hard on metal studs, screws and AC cabinets, so rinse and drying plans differ from an inland leak.'),
        ("Older roofs, pipes and slabs", f'In one 2026 review of listings near $500,000, the {ext(MED, "typical Pompano Beach home dated from 1972")}. In ZIP code 33064 it was 1961. Drain lines and shower pans from that time are common sources of slow leaks.')],
    "problems": [
        ("Swollen baseboards along one wall", "Homes near canals and low streets", V("mold-after-water-damage", "Check for wicking and cut above the wet line")),
        ("Ceiling ring below another unit", "Beach and Intracoastal condos in 33062", V("condo-mold-removal", "Report it, trace the riser, then remove")),
        ("Black specks around vents", "Block homes with older ductwork", V("ac-mold-removal", "Shut the AC off and inspect")),
        ("Musty stock room", "Shops and warehouses in 33069", V("commercial-mold-remediation", "Move goods, dry and set a work plan")),
        ("Dark patch behind a shower", "1960s and 1970s bathrooms", V("bathroom-mold-removal", "Fix the valve or pan first"))],
    "tips_h": "After high water in Pompano Beach",
    "tips": ["Treat canal and street water as dirty, even if it looks clear", "Mark the high-water line on the wall before you clean", "Open the lowest cabinets and pull out the drawers", "Keep the AC off if water reached the air handler or ducts", "Photograph appliances, model labels and the outside of the house", "Do not lift a sewer manhole cover to drain the street; it can cause backups"],
    "topic_h": "Permits and the flood rules for repairs",
    "topic": f"""<p>Florida's 2026 law lets some small repairs on single-family homes skip a building permit. Pompano Beach spells out the limits. The home {ext(PX, "can't be in a flood hazard zone such as AE, AH or VE, and condos, duplexes and shops don't qualify")}. You must ask before work starts and wait for a written letter.</p>
<p>A second rule matters after a serious flood. If repairs or changes cost {ext(PF, "more than 49 percent of the building's market value, the whole building must meet the rules for new construction")}. Get the full repair estimate before you agree to the first stage, because the mold work and the rebuild may both count.</p>
<p>Flood policies often have a 30-day wait before they start, so buying one as a storm nears is too late.</p>""",
    "cta": ("Water line on the wall in Pompano Beach?", "Call to be connected with an independent mold remediation provider who covers your ZIP code."),
    "faqs": [
        ("Which Pompano Beach ZIP codes are covered?", "Requests are taken for 33060, 33062, 33064 and 33069. Parts of those ZIP codes sit in other cities, so the provider confirms your address."),
        ("Is canal water safe to clean up myself?", "Small splashes on hard floors can be cleaned with gloves, boots and disinfectant. If it soaked drywall, carpet or cabinets, call for help, since the water may carry sewage and chemicals."),
        ("My condo is on the beach. Do I call the association first?", "Yes, if the water came from a shared pipe, roof, window wall or another unit. Send photos and the time you found it, then arrange your own inside work."),
        ("How do I find my flood zone?", "Search your address on FEMA's flood map site or ask the city's building department. Your zone affects permits, insurance and how high new wall material should be."),
        ("Can a mold job wait until the tide drops?", "Cleanup of the room can start once the water is out and the power is safe. Closing the walls should wait until readings stay dry through the next high tide."),
    ],
    "sources": [("City of Pompano Beach: flood information", PF), ("City of Pompano Beach: House Bill 803 exemption", PX), S_CENSUS, S_MED, S_DEF],
    "nearby": ["lauderdale-by-the-sea", "oakland-park"],
    "near_text": f'Just south along the coast, {L("lauderdale-by-the-sea", "Lauderdale-by-the-Sea")} has many of the same condo leaks but far less canal flooding.',
    "place": city("Pompano Beach", W_POM),
    "mentions": [("Pompano Beach, Florida", W_POM), W_BRO, ("Flood", "https://en.wikipedia.org/wiki/Flood")],
}

HOLLYWOOD = {
    "slug": "hollywood", "short": "Hollywood",
    "title": "Mold Removal Hollywood, FL | Lauderdale Mold Pros",
    "desc": "Mold removal in Hollywood, FL: king tides, salt water, older homes near downtown and closed-up winter units.",
    "h1": "Mold Removal in Hollywood, FL",
    "card": "King tides near the beach and older homes near downtown.",
    "lead": "In Hollywood, water can come up through a street drain on a sunny day. It can also drip for months behind a 1950s kitchen. One call connects you with an independent local provider for either problem.",
    "chips": ["33019, 33020, 33021, 33024", "Beach, lakes & inland", "Broward County", "Independent local providers"],
    "quick": "Mold removal in Hollywood depends on which side of town you're on. Near the beach and the lakes, repeat tidal water and salt keep ground floors damp. Inland, old pipes, roofs and tight AC closets are more common causes. Each needs its own fix before moldy material comes out, or the growth will return.",
    "why_h": "What makes Hollywood homes damp",
    "why_intro": f'<p>Hollywood is a large city, with {ext(U["census"], "153,067 people counted in 2020")}. It runs from the ocean to well past the turnpike, so two mold jobs here can have nothing in common.</p>',
    "why": [
        ("King tides that arrive from below", f'King tides are the highest of the year and come with new or full moons. A 2020 study of State Road A1A found {ext(HK, "“back-flow through the storm sewer system onto the streets”")}, even without rain. A garage that takes on a little water each fall never dries fully, and its lowest drywall pays for it.'),
        ("Salt that holds moisture", 'Salt left in block, grout and wood pulls water from the air. A wall can read damp weeks after it seems dry. After tidal water, the surfaces need a fresh-water rinse before drying, or the readings will not settle.'),
        ("Homes from the 1950s and 1960s", f'Among listings near $500,000 in 2026, the middle build year was {ext(MED, "1955 in ZIP code 33020 and 1963 in 33024")}. Many have been remodeled more than once. New drywall may cover old wet framing, so ask what was opened last time.'),
        ("Winter residents and visitors", f'The city notes a {ext(HC, "large population of seasonal residents and tourists")} across the region. Units that sit shut from May to October are prone to mold on shoes, sofas and closet walls.')],
    "problems": [
        ("Damp garage wall every fall", "Streets near the lakes and Intracoastal", "Block the water path, rinse salt, then replace low drywall"),
        ("Fuzz on furniture after summer", "Seasonal beach condos in 33019", V("closet-furniture-mold-removal", "Dry the air and sort the contents")),
        ("Stain under a flat roof", "Older homes around downtown", V("drywall-ceiling-mold-removal", "Find the roof leak, then cut the ceiling")),
        ("Mold behind kitchen cabinets", "Remodeled homes in 33020 and 33021", V("black-mold-removal", "Open the back panel and check the pipe")),
        ("Musty AC closet", "Condos and townhomes citywide", V("ac-mold-removal", "Clear the drain and check the walls"))],
    "tips_h": "Living with tides: a Hollywood checklist",
    "tips": ["Look up king tide dates each fall and move items off the garage floor", "Store in plastic bins on shelves, not in cardboard boxes", "Rinse salt water off floors and lower walls with fresh water", "Ask for tile and cement board, not drywall, on the lowest part of a garage wall", "Check behind the refrigerator and washer twice a year", "If you leave for summer, keep the AC cycling and have someone visit"],
    "topic_h": "Fix the water path before you pay for mold work",
    "topic": f"""<p>For tidal water, a mold job alone is money spent twice. Pump stations are planned at four spots on A1A, and {ext(HK, "that work was expected to run until summer 2028")}. Until then, simple steps at your own door count: a threshold seal, a raised shelf line and wall material that can get wet.</p>
<p>Ask the provider to split the quote in two. The first part removes what is moldy now. The second lists changes that let the space get wet and dry again without growing mold.</p>
<p>Check the permit rules as well. State law gives small single-family jobs a break, {ext(SEN, "but not in flood hazard areas")}. Much of coastal Hollywood should assume a permit is needed and ask the city's building office before walls are closed.</p>""",
    "cta": ("Mold after a tide or a leak in Hollywood?", "Call to be connected with an independent provider and say how close you are to the water."),
    "faqs": [
        ("Do you cover Hollywood Beach and inland Hollywood?", "Requests are accepted for 33019, 33020, 33021 and 33024, among others. The provider checks your street before setting a visit."),
        ("Does flood insurance cover king tide mold?", "Do not count on it. The federal flood program says its policies do not cover mold damage in most cases, and flooding has its own definition. Ask your agent about your address."),
        ("How do I know if damp in my wall is salt?", "White, powdery crust on block or grout is a clue. A provider can compare readings before and after a rinse. If numbers drop, salt was part of the problem."),
        ("I own a rental near the beach. What should I do first?", "Stop the water, tell the guests or tenant in writing and close the room. Take photos before any cleaning, and keep the space empty while material is removed."),
        ("Is Hollywood too far from Fort Lauderdale for service?", "No. It is in the same county, a short drive south. Coverage still depends on which local provider is available."),
    ],
    "sources": [("Local 10 News: king tides and A1A in Hollywood", HK), ("City of Hollywood: climate challenges", HC), S_CENSUS, S_SEN, S_MED, ("National Flood Insurance Program: document damage and start cleanup", U["nfip"])],
    "nearby": ["pompano-beach", "oakland-park"],
    "near_text": f'North of Fort Lauderdale, {L("pompano-beach", "Pompano Beach")} also sees tidal flooding, with large canals adding to it.',
    "place": city("Hollywood", W_HOL),
    "mentions": [("Hollywood, Florida", W_HOL), W_BRO, ("King tide", "https://en.wikipedia.org/wiki/King_tide")],
}

WILTON = {
    "slug": "wilton-manors", "short": "Wilton Manors",
    "title": "Mold Removal Wilton Manors, FL | Lauderdale Mold Pros",
    "desc": "Mold removal in Wilton Manors, FL: river-side homes, postwar block walls, additions and renovated kitchens.",
    "h1": "Mold Removal in Wilton Manors, FL",
    "card": "River-side streets and remodeled postwar cottages.",
    "lead": "The Island City is small, green and nearly wrapped by a tidal river. Many of its homes are postwar cottages that have been opened up, added to and redone. One call connects you with an independent local provider.",
    "chips": ["33305, 33311 & 33334", "Cottages, duplexes & condos", "Broward County", "Independent local providers"],
    "quick": "Mold removal in Wilton Manors often turns up at the seams of older houses: where an addition meets the first roof, where a porch became a bedroom, or where a new kitchen hides old pipes. River-side lots add ground moisture. A good job finds the seam or source first, then removes and dries.",
    "why_h": "Why mold shows up on the Island City",
    "why_intro": f'<p>About {ext(WP, "11,426 people live in 1.96 square miles")} here. Lots are tight and shaded, and many houses have had several owners with several ideas.</p>',
    "why": [
        ("A tidal river on two sides", f'The city sits between the north and south branches of the Middle River. City engineers describe them as {ext(WS, "tidal, meeting west of Federal Highway")} before they reach the Intracoastal. Yards near the banks drain slowly at high tide, which keeps slabs and low walls damp.'),
        ("Postwar cottages with thin wall gaps", f'Local historians record that homes from the late 1940s and 1950s included {ext(WH, "trailers, homemade cottages, wood-frame houses and new concrete block homes")}. Block walls lined with drywall leave little room for air. Wood-frame walls hide leaks until a board softens.'),
        ("Additions, enclosed porches and flat roofs", 'A closed-in porch often has a slab lower than the main house and a roof with almost no slope. Rain finds the joint. Stains along the line where two ceilings meet are the classic sign.'),
        ("Shade and planting", 'Trees and hedges are part of the charm. Plants against a wall hold water on the stucco and hide cracks, and sprinklers that hit the house make it worse.')],
    "problems": [
        ("Stain where old and new roof meet", "Houses with a rear addition", V("drywall-ceiling-mold-removal", "Repair flashing, then replace the ceiling section")),
        ("Musty closed-in porch", "Cottages from the 1950s", "Check the slab height, door seal and AC supply"),
        ("Mold under a new vanity", "Recently flipped homes", V("bathroom-mold-removal", "Look for an old drain joined to a new pipe")),
        ("Growth on a shared wall", "Duplexes and small condo buildings", V("condo-mold-removal", "Tell the other owner and check both sides")),
        ("Damp closet on an outside wall", "Shaded, north-facing rooms", V("closet-furniture-mold-removal", "Clear, dry and leave space for air"))],
    "tips_h": "Before you buy or renovate in Wilton Manors",
    "tips": ["Ask for permits on every addition and enclosed porch", "Compare floor heights from room to room with a level", "Look at the ceiling line where two roofs join", "Run each tap, then check inside the cabinet below", "Trim plants back at least a foot from the walls", "Smell closets first; they give away what paint can hide"],
    "topic_h": "Fresh paint and quick flips",
    "topic": f"""<p>Homes here change hands often, and a fast remodel can bury a leak. One new wall in an older room, a patch of ceiling texture that doesn't match or a strong air freshener is worth a question. Ask the seller for photos of the open walls and the plumber's invoice.</p>
<p>If you find mold after closing, act on the water first and save everything you see. A real estate lawyer can tell you whether the seller should have disclosed it.</p>
<p>Check the flood zone too, since {ext(WF, "new county flood maps took effect on July 31, 2024")}. Homes inside a flood hazard area {ext(SEN, "can't use the state's exemption for small repair jobs")}, so replacing drywall may need a city permit.</p>""",
    "cta": ("Stain at the seam of an addition?", "Call to be connected with a local provider who can check both sides of the joint."),
    "faqs": [
        ("What ZIP codes does Wilton Manors use?", "Most addresses fall in 33305, 33311 or 33334, which are shared with nearby cities. Give your full address so the right building department is used."),
        ("Is mold common in older Wilton Manors homes?", "Age alone doesn't cause mold. Old roofs, patched pipes and enclosed porches give water more ways in, so older homes need closer checks after rain."),
        ("Who handles permits here?", "The City of Wilton Manors, through its Community Development Services office on Wilton Drive. A Fort Lauderdale permit does not cover work in the Island City."),
        ("Can river water cause mold if my house didn't flood?", "Indirectly. Wet ground next to the slab can keep lower walls and flooring damp. Look for loose tile, cupped wood floors or a white crust at the base of the wall."),
        ("Can I save original wood floors or trim?", "Often, if they dry quickly and the wood is still hard. Tell the provider early that they matter to you, so removal is planned around them."),
    ],
    "sources": [("City of Wilton Manors: Island City profile", WP), ("City of Wilton Manors: stormwater analysis", WS), ("Wilton Manors Historical Society: vintage images (PDF)", WH), ("City of Wilton Manors: flood preparedness", WF), S_SEN],
    "nearby": ["oakland-park", "lauderdale-by-the-sea"],
    "near_text": f'Across the north fork of the river, {L("oakland-park", "Oakland Park")} has similar houses and a much larger share of land in flood zones.',
    "place": city("Wilton Manors", W_WIL),
    "mentions": [("Wilton Manors, Florida", W_WIL), W_BRO],
}

OAKLAND = {
    "slug": "oakland-park", "short": "Oakland Park",
    "title": "Mold Removal Oakland Park, FL | Lauderdale Mold Pros",
    "desc": "Mold removal in Oakland Park, FL: street flooding, 1950s and 1960s homes, flood zones and repair permits.",
    "h1": "Mold Removal in Oakland Park, FL",
    "card": "Street flooding, flood zones and 1950s and 1960s homes.",
    "lead": "Rain is the main character in Oakland Park. When streets fill, the first few inches of wall take the hit. One call connects you with an independent local provider who can check what stayed wet.",
    "chips": ["33309, 33311 & 33334", "Houses, townhomes & shops", "Broward County", "Independent local providers"],
    "quick": "Mold removal in Oakland Park usually follows heavy rain, a low doorway or an aging pipe. If water came in from the street, the lowest drywall, insulation and flooring need checking even when the floor looks dry. Most of the city has been mapped in flood zones, so plan on a permit for the rebuild.",
    "why_h": "Why Oakland Park homes stay wet",
    "why_intro": f'<p>Oakland Park had {ext(U["census"], "44,229 residents in the last census")}. It lies west and north of Wilton Manors, on flat land with canals and small lakes between the blocks.</p>',
    "why": [
        ("Nearly the whole city was mapped as flood-prone", f'In a state grant request, the city wrote that {ext(OG, "nearly 90 percent of it lay in an AH or AE flood hazard zone")}. That document predates some map changes, so look up your own address. It also counted 393 flood claims through 2018.'),
        ("Drainage is better, but not finished", f'The city reports {ext(OS, "more than $60 million in stormwater work over 15 years")}, including an $11 million pump station that serves Lloyd Estates. A street that flooded in the past may be dry now. The walls from the earlier flood may never have been opened.'),
        ("Homes from the middle of the last century", f'Listings near $500,000 in 2026 had a {ext(MED, "median build year of 1959")}, older than in any other city covered here. Cast-iron drains from that time rust from the inside. A slab leak can feed mold under tile and cabinets with no puddle in sight.')],
    "problems": [
        ("Soft drywall just above the floor", "Low streets after a long storm", V("mold-after-water-damage", "Measure, mark and cut above the damp")),
        ("Loose tile and a sour smell", "Houses with original drains", "Camera check of the pipe, then open the floor"),
        ("Dark spots in a hall closet", "Block homes with one AC return", V("closet-furniture-mold-removal", "Move air and lower humidity")),
        ("Wet insulation above a bedroom", "Low-slope roofs with old flashing", V("attic-mold-removal", "Fix the roof and replace the insulation")),
        ("Moldy ceiling tile in a shop", "Commercial strips near Dixie Highway", V("commercial-mold-remediation", "Find the roof or AC drip and swap the tile"))],
    "tips_h": "First day after street flooding",
    "tips": ["Do not walk through water near outlets or cords", "Write down how long the water stood and how high it reached", "Pull baseboards in one hidden spot to see if the wall is wet", "Lift the edge of carpet and check the pad", "Empty the bottom shelf of every closet on an outside wall", "Clear leaves from the storm drain grate once the street is safe"],
    "topic_h": "Old floods can explain new mold",
    "topic": f"""<p>If mold keeps returning low on a wall and there is no leak now, ask what happened before you moved in. A past flood may have soaked insulation or furring strips that were never replaced. Neighbors usually remember which storms came inside.</p>
<p>A provider can open a small area behind a baseboard and compare readings at several heights. Wet at the bottom and dry above points to flood or ground moisture. Wet at the top points to a roof or window.</p>
<p>For repairs, start with the {ext(OB, "city's Building and Permitting office, which posts guidance and a form for exemption requests")}. The state law behind it {ext(SEN, "leaves out flood hazard areas")}. For many Oakland Park addresses, that means a normal permit.</p>""",
    "cta": ("Street water made it inside?", "Call to be connected with a provider who can check low walls and floors in Oakland Park."),
    "faqs": [
        ("Is my Oakland Park home in a flood zone?", "Quite possibly. The city has said most of its land was in one. Maps changed in 2024, so check the current FEMA map for your address."),
        ("The floor dried in a day. Can there still be mold?", "Yes. Drywall pulls water up like a wick, and insulation holds it. Check behind a baseboard within a day or two."),
        ("Is my address Oakland Park or Fort Lauderdale?", "Mailing addresses often say Fort Lauderdale. The Broward County Property Appraiser lists the actual city, which decides where permits are filed."),
        ("Can a slab leak cause mold?", "It can. Warm spots, a high water bill or loose tile are clues. The leak needs a plumber first, then the wet flooring and cabinets can be checked."),
        ("Do apartments and duplexes qualify for small-job permit relief?", "No. The state exemption is for single-family homes. Owners of rental buildings should ask the city what the repair needs."),
    ],
    "sources": [("City of Oakland Park: flood resilience grant application (PDF)", OG), ("City of Oakland Park: stormwater projects", OS), ("City of Oakland Park: Building and Permitting", OB), S_CENSUS, S_SEN, S_MED],
    "nearby": ["wilton-manors", "pompano-beach"],
    "near_text": f'Next door, {L("wilton-manors", "Wilton Manors")} shares the river and many of the same building styles on a smaller scale.',
    "place": city("Oakland Park", W_OAK),
    "mentions": [("Oakland Park, Florida", W_OAK), W_BRO],
}

LBTS = {
    "slug": "lauderdale-by-the-sea", "short": "Lauderdale-by-the-Sea",
    "title": "Mold Removal Lauderdale-by-the-Sea, FL | Mold Pros",
    "desc": "Mold removal in Lauderdale-by-the-Sea, FL: beach condos, vacation rentals, sea air and closed-up units.",
    "h1": "Mold Removal in Lauderdale-by-the-Sea, FL",
    "card": "Beach condos, vacation rentals and units left shut.",
    "lead": "A beach town brings sea air, sliding glass doors and homes that sit empty between visits. That mix grows mold quietly. One call connects you with an independent local provider for your condo, villa or rental.",
    "chips": ["ZIP code 33308", "Condos, villas & rentals", "Broward County", "Independent local providers"],
    "quick": "Mold removal in Lauderdale-by-the-Sea is mostly about condos and part-time homes. The usual sources are humid air in a closed unit, wind-driven rain at sliding doors, and leaks from the floor above. Check who owns the source, dry the unit, then remove what can't be cleaned. Rentals need the room kept empty meanwhile.",
    "why_h": "What the beach does to a building",
    "why_intro": f'<p>This is a small town, with {ext(U["census"], "6,198 residents counted in 2020")} on {ext(LS, "about 588 acres")}. Many owners live elsewhere for part of the year.</p>',
    "why": [
        ("Units that nobody checks", 'A failed AC in July can go unseen for weeks. By the time an owner returns, there may be growth on doors, blinds, shoes and sofas. The cause is often one tripped switch, and the fix is a visit every week or two.'),
        ("Rain that blows sideways", 'Sliding door tracks have small drain holes that clog with sand. In a storm, water fills the track and spills inside. It runs under tile or vinyl plank and comes up as mold along the wall, several feet from the door.'),
        ("Flooding is a smaller worry than you might think", f'A county study found only {ext(LS, "about 1.38 acres of the town at risk with two feet of sea level rise")}, all near Palm Club and Terra Mar Island. Storm surge is still a real threat in a hurricane. Day to day, though, most mold here starts inside the building.'),
        ("Buildings from around 1970", f'Recent listings near $500,000 show a {ext(MED, "median build year of 1971")}. Original drain risers, window seals and flat roofs of that age are due for close checks.')],
    "problems": [
        ("Musty unit after months away", "Seasonal condos", V("closet-furniture-mold-removal", "Dry the air, then sort soft items")),
        ("Mold beside a sliding door", "Ocean-facing units", "Clear the track, reseal, then lift wet flooring"),
        ("Dripping vent grille", "Units kept very cold for guests", V("ac-mold-removal", "Raise the setting and check the duct wrap")),
        ("Stain on a bathroom ceiling", "Stacked baths in older buildings", V("condo-mold-removal", "Call the manager about the riser")),
        ("Spotting on a shower ceiling", "Busy vacation rentals", V("bathroom-mold-removal", "Fix the fan and clean the surface"))],
    "tips_h": "Leaving your beach unit for the season",
    "tips": ["Set the AC to cycle and note the setting in writing", "Put a Wi-Fi humidity sensor in the main bedroom", "Shut the water valve and drain the ice maker", "Vacuum sand from the door tracks and test the drain holes", "Leave closet, cabinet and bedroom doors open", "Give the building manager a local contact with a key"],
    "topic_h": "Vacation rentals: guests, reviews and mold",
    "topic": f"""<p>Guests notice a smell before an owner does. If someone reports mold, move them, close the unit and look for the source the same day. Spraying fragrance or bleach between bookings makes the next complaint worse.</p>
<p>Block the calendar until the work is finished and dry. Keep dated photos, the contract and the final readings. They help with refunds, insurance and any later dispute.</p>
<p>Repairs may need a permit. The town's building services are run by a contractor, {ext(LB, "CAP Government, with staff at Town Hall")}. Florida's small-job exemption is meant for {ext(SEN, "single-family property outside flood hazard areas")}, so do not assume it covers a condo.</p>""",
    "cta": ("Came back to a musty beach unit?", "Call to be connected with a local provider before you open the windows or run the fan."),
    "faqs": [
        ("Can someone look at my unit while I'm away?", "Ask the provider. Many owners arrange access through a building manager or a trusted neighbor and review photos before they approve the work."),
        ("Is sea air the cause of my mold?", "It adds moisture and salt, but it rarely acts alone. Look for a weak AC, a door left open or a leaking track as the main cause."),
        ("Should I open the sliding doors to dry the unit?", "Usually not. Beach air is often more humid than the air inside. The AC or a dehumidifier will dry the unit faster."),
        ("Who issues permits in Lauderdale-by-the-Sea?", "The town does, through its Building Division at Town Hall. Fort Lauderdale permits do not apply, even though the ZIP code is shared."),
        ("What should go first, the sofa or the drywall?", "Seal the room and check the walls first. Then remove soft furnishings in wrapped pieces so they do not shed spores in the hallway."),
    ],
    "sources": [("Broward County: sea level report for Lauderdale-by-the-Sea (PDF)", LS), ("Town of Lauderdale-by-the-Sea: Building Division", LB), S_CENSUS, S_SEN, S_MED],
    "nearby": ["pompano-beach", "wilton-manors"],
    "near_text": f'Inland across the Intracoastal, {L("wilton-manors", "Wilton Manors")} has older houses with a different set of leaks.',
    "place": city("Lauderdale-by-the-Sea", W_LBS),
    "mentions": [("Lauderdale-by-the-Sea, Florida", W_LBS), W_BRO],
}

PAGES = [POMPANO, HOLLYWOOD, WILTON, OAKLAND, LBTS]
