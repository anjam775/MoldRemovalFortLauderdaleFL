"""Build 2 service pages: condo, attic, drywall and ceiling, closet and furniture, commercial."""
from common import U, ext, PHONE_DISPLAY
from services_data import (FTL, W_REM, W_HEPA, W_WATER, S_DEF, S_PRO, S_INS, S_CLAIM, S_CONDO, S_DBPR, S_DOH, S_HOME,
                           S_BRIEF, S_CH3, S_DUCT, S_CIT, S_803, S_CDC, S_LAND)
import art

S_MAINT = ("Florida Statutes § 718.113: condominium maintenance", U["condomaint"])
S_ACCESS = ("Florida Statutes § 718.111(5): access to condominium units", U["condoaccess"])
S_OSHA = ("OSHA: a brief guide to mold in the workplace", U["osha"])
S_GUIDE = ("U.S. EPA: mold prevention in schools and commercial buildings", U["epaguide"])
S_COURSE = ("U.S. EPA mold course, chapter 4", U["epacourse"])
S_FSEC = ("Florida Solar Energy Center: mold growth in Florida homes", U["fsec"])
S_BSC = ("Building Science Corporation: duct condensation and mold in attics", U["bsc"])
S_CLOSE = ("UF/IFAS Extension: closing your seasonal home", U["ifasclose"])
S_MILDEW = ("UF/IFAS Extension: mildew in the home", U["ifasmildew"])
S_ROOMS = ("UF/IFAS Extension: moisture control, room by room (PDF)", U["ifasrooms"])

CONDO = {
    "slug": "condo-mold-removal",
    "related": ["mold-after-water-damage", "drywall-ceiling-mold-removal", "ac-mold-removal"],
    "title": "Condo Mold Removal in Fort Lauderdale, FL | Mold Pros",
    "desc": f"Condo mold removal in Fort Lauderdale, FL: leaks between units, who repairs what and how to work with the board. Call {PHONE_DISPLAY}.",
    "h1": "Condo Mold Removal in Fort Lauderdale, FL",
    "lead": "In a condo, the mold may be yours while the leak is not. That changes who you call, what you put in writing and who repairs which part. One call connects you with an independent local provider.",
    "chips": ["Leaks between units", "Shared walls & risers", "Work with your board", "Independent local providers"],
    "quick": "Condo mold removal in Fort Lauderdale works best in this order: report the water to the manager, find which unit or pipe it comes from, stop it, then remove the mold. Florida law makes the association maintain the common elements. Your declaration decides many of the finer points, so read it early.",
    "table_h": "Where the water starts, and who usually acts",
    "table": {"head": ["Source of the water", "Who often repairs the source", "Your first move"], "rows": [
        ["Pipe riser inside a shared wall", "Association", "Report it to the manager in writing"],
        ["Tub, toilet or washer in the unit above", "The owner of that unit", "Tell the neighbor and the manager"],
        ["Your own sink, toilet or water heater", "You", "Shut the valve and call a plumber"],
        ["Roof or outside wall", "Association", "Send photos and the date it rained"],
        ["Balcony door or window track", "Depends on the declaration", "Ask for the exact clause"],
        ["AC unit that serves only your home", "Often you", 'See <a href="/services/ac-mold-removal/">AC mold removal</a>'],
        ["Humidity in a closed unit", "You", "Run the AC or a dehumidifier"]]},
    "art": art.CONDO,
    "cta1": ("Stain spreading on a ceiling below another unit?", "Report it to the manager, then call to be connected with a local provider."),
    "included_h": "What a condo mold job may include",
    "included": ["Tracing water through shared walls, floors and pipe chases", "Photos and readings you can share with the board and insurers", "Sealing the entry, vents and any path to the hallway", "Protected routes for tools and waste through lobbies and elevators", "Removal of moldy drywall, trim, cabinets or flooring inside the unit", "HEPA filtration sized for smaller rooms", "A clear line between your work and the association's work"],
    "process_h": "From first notice to repair",
    "process": [
        ("Report the water", "Email the manager with the unit number, photos and the time you first saw it."),
        ("Ask for access above and beside you", "The leak can't be stopped until someone looks in the right unit."),
        ("Call your insurer", "Do it even if you think a neighbor is at fault. Your policy has its own notice rules."),
        ("Get the building's work rules", "Ask about work hours, elevator booking, insurance papers and floor protection."),
        ("Contain and remove", "Small rooms and shared air make tight sealing more important than in a house."),
        ("Agree on the rebuild", "Put in writing who replaces drywall, paint, flooring and cabinets.")],
    "sections": [
        ("What Florida condo law says about repairs",
         f"""<p>State law says {ext(U["condomaint"], "the association maintains the common elements")}. Limited common elements, such as some balconies, may be the owner's job if the declaration says so. That document is the first thing to check.</p>
<p>Insurance follows a different line. The association's policy covers {ext(U["condo"], "the building as first installed")}. It leaves out wall, floor and ceiling coverings, cabinets, counters, appliances, water heaters and your belongings. When an insured event damages something the association must insure, the association repairs it as a shared cost.</p>
<p>There is an exception. An owner may have to pay when the damage came from that owner's carelessness, or from a guest or tenant. If no insured event took place, the maintenance rules in the declaration apply.</p>"""),
        ("When the association can enter a unit",
         f"""<p>Owners sometimes refuse access, and the leak runs on. Florida gives the association {ext(U["condoaccess"], "a right of access during reasonable hours")} when it is needed to maintain shared parts or to prevent damage to the building or another unit.</p>
<p>Empty units have their own rule. If a unit counts as abandoned under the law, the board may enter after two days' notice, make repairs and treat mold. Faster entry is allowed in an emergency. The cost can be charged to the owner.</p>
<p>If the unit above yours is empty and leaking, ask the manager to use this rule. Quote section 718.111(5) in your email.</p>"""),
        ("Seasonal owners: the mold you find in October",
         f"""<p>A closed unit with the AC off can grow mold on walls, shoes and sofas in one summer. The University of Florida advises setting the AC {ext(U["ifasclose"], "no higher than 85 degrees")} so it still cycles and dries the air. It also suggests shutting off the water and having someone check the home.</p>
<p>Ask your building whether it requires visits to empty units. Some do. For growth on clothing and furniture, use the steps on <a href="/services/closet-furniture-mold-removal/">closet and furniture mold removal</a>.</p>"""),
        ("Buying, selling or renting a condo with past mold",
         """<p>Ask for paperwork and not just a promise. Useful records include the plumber's invoice, the mold contract, photos of the open wall and any report from an independent assessor. Then ask the manager if the same riser has leaked before. One repaired unit on a failing pipe may not be the last.</p>
<p>Renters should report damp to both the owner and the building. The owner may not know which wall the pipe is in.</p>""")],
    "cta2": ("Board, neighbor and insurer all pointing at each other?", "Protect your unit first. Call to be connected with a local remediation provider."),
    "cost_h": "What affects the price in a condo",
    "cost": [("Building rules", "limited work hours stretch a two-day job into three."), ("Elevators and parking", "moving gear and bagged waste takes longer in a tower."), ("Shared walls", "opening one side may need consent from the other."), ("Finishes", "matching stone, tile or built-in cabinets can cost more than removal."), ("Who pays for what", "ask for separate totals for the source, the mold work and the rebuild.")],
    "cost_note": "Request one scope with the association's part and your part shown apart. It saves a second visit when the insurers ask.",
    "diy_h": "What you can do as an owner",
    "diy_ok": ["Photograph the stain daily with a date", "Move furniture and rugs away from the damp area", "Shut off your own fixtures to rule them out", "Read the maintenance section of your declaration"],
    "diy_pro": ["Water is coming from another unit", "The wall is shared or holds a pipe riser", "Growth covers more than about 10 square feet", "The building asks for contractor insurance and license papers", "The unit sat closed for weeks and smells musty"],
    "legal_h": "Contractor licenses, permits and claims in a condo",
    "legal": f"""<p>Ask the board whether contractors must be approved. Then check the mold remediator's license through the {ext(U["dbprfaq"], "state's license lookup")}. Law sets a floor of {ext(U["s8421"], "$1 million in liability cover")}, though many buildings ask for more and want to be named on the certificate.</p>
<p>The city's newer permit break for small jobs is written for {ext(U["hb803"], "single-family residential property")}. Do not assume it covers a condo. Ask the building department before drywall goes back up.</p>
<p>Claims have a clock. Florida allows {ext(U["claims"], "one year from the date of loss for a new claim")}, but a slow report can still hurt you.</p>""",
    "local": 'Along Galt Ocean Drive and the beach, many towers were built decades ago, and older pipe risers can fail floor by floor. If your neighbors have had wall repairs, ask the manager for the riser history. Beach condos to the north have their own page: <a href="/locations/lauderdale-by-the-sea/">Lauderdale-by-the-Sea</a>.',
    "cta3": ("Need someone who can work in your building?", "Call to be connected with an independent mold remediation provider serving Fort Lauderdale condos."),
    "faqs": [
        ("Is the condo association responsible for mold in my unit?", "Sometimes. It maintains the common elements, so a failed shared pipe is often its problem. Mold from your own fixtures or humidity is usually yours. The declaration and the cause decide."),
        ("Can mold spread from one condo to another?", "Water spreads more easily than mold does. A leak can wet several units, and each can then grow its own mold. Shared gaps and ducts may also carry odor and spores."),
        ("What if my upstairs neighbor won't let anyone in?", "Tell the manager in writing. The association has a legal right of access when it is needed to prevent damage to other units."),
        ("Does my condo policy cover mold?", "Many policies set a separate, smaller limit for mold and only cover it when a covered leak was the cause. Look for the fungi section, and ask your agent for the dollar amount."),
        ("Can I hire my own contractor for a shared wall?", "Get written consent first. Work on common elements usually belongs to the association, and opening its wall without approval can cause a dispute."),
    ],
    "sources": [S_MAINT, S_CONDO, S_ACCESS, S_INS, S_CLAIM, S_CLOSE, S_803, S_DBPR],
    "service_type": "Condo mold removal",
    "about_thing": W_REM,
    "mentions": [("Condominium", "https://en.wikipedia.org/wiki/Condominium"), W_WATER, FTL],
}

ATTIC = {
    "slug": "attic-mold-removal",
    "related": ["ac-mold-removal", "drywall-ceiling-mold-removal", "black-mold-removal"],
    "title": "Attic Mold Removal in Fort Lauderdale, FL | Mold Pros",
    "desc": f"Attic mold removal in Fort Lauderdale, FL: roof leaks, sweating ducts and bad fan vents, and how each is fixed. Call {PHONE_DISPLAY}.",
    "h1": "Attic Mold Removal in Fort Lauderdale, FL",
    "lead": "Attic mold in South Florida has different causes than it does up north. Think roof leaks, cold AC ducts and bathroom fans that stop short. One call connects you with an independent local provider.",
    "chips": ["Roof decking", "Wet insulation", "Sweating ducts", "Independent local providers"],
    "quick": "Attic mold removal in Fort Lauderdale means finding the water source, sealing the attic from the rooms below, taking out wet insulation and cleaning the wood. The usual sources are a roof leak, a sweating AC duct or a bathroom fan that ends in the attic. Fix that first, or the growth comes back.",
    "table_h": "Read the pattern to find the cause",
    "table": {"head": ["What you see", "Likely cause", "Who fixes the cause"], "rows": [
        ["One dark patch below a vent, valley or chimney", "Roof leak", "Roofer"],
        ["Damp or stained insulation under a duct", "Duct sweating", "AC contractor"],
        ["Spots on white duct sealant", "Cold joints in humid air", "AC contractor"],
        ["Growth fanning out above a bathroom", "Exhaust fan ending in the attic", "Electrician or handyman, by scope"],
        ["Rust and drips at an attic air handler", "Full pan or clogged drain", 'AC contractor. See <a href="/services/ac-mold-removal/">AC mold removal</a>'],
        ["Light speckling across all the wood", "Old event or steady humidity", "Check for active moisture first"],
        ["Dark stain with crisp edges, fully dry", "Past leak", "Confirm the roof repair held"]]},
    "art": art.ATTIC,
    "cta1": ("Seen dark spots on the roof boards?", "Take a photo from the hatch, then call to reach a local provider."),
    "included_h": "What attic mold removal can include",
    "included": ["A check of the roof deck, framing, insulation and ducts", "Moisture readings on wood near each stain", "Sealing the hatch, light fixtures and gaps to the rooms below", "Bagging and removing wet or moldy insulation", "Sanding, wire brushing or media blasting of stained wood", "HEPA vacuuming of framing and the attic floor", "New insulation once the wood and ducts are dry"],
    "process_h": "How the work usually runs",
    "process": [
        ("Go up early", "Attics here get dangerously hot by midday. Good crews plan short sessions and morning starts."),
        ("Name the source", "Look for a trail: nail tips, vent pipes, duct joints and the end of each fan duct."),
        ("Seal off the house", "The hatch is covered and an exhaust fan pulls air out of the attic, not down into bedrooms."),
        ("Clear the insulation", "Wet loose-fill and batts hold water against the ceiling below."),
        ("Clean the wood", "Surface growth on sound lumber can be removed. Soft or crumbling decking needs a roofer."),
        ("Fix, dry and refill", "The leak, duct or fan is corrected before new insulation hides the area.")],
    "sections": [
        ("Why ducts sweat in a South Florida attic",
         f"""<p>Vented attics are full of hot, wet outdoor air. An AC duct running through one can be 40 or more degrees colder than that air. Water forms on the duct, just as it does on a cold drink. Building scientists note that {ext(U["bsc"], "cold ducts and air handlers in vented attics in hot, humid climates sweat")}, and that mold often shows on the white sealant at the joints.</p>
<p>The remedy is an AC job more than a mold job. Common steps are better duct insulation, sealed joints and an air handler moved inside the home. The EPA also lists {ext(U["epaducts"], "sealing and insulating ducts that run through attics")} as a way to prevent growth.</p>"""),
        ("The advice that does not travel south",
         """<p>Many attic mold articles are written for cold states. They blame warm indoor air rising in winter, and they tell you to add roof vents. In Fort Lauderdale, more outdoor air can mean more moisture.</p>
<p>Before you pay for new vents or a powered attic fan, ask what the evidence is. A fan can also pull cooled air out of your rooms through ceiling gaps. Get the leak, duct and exhaust questions settled first.</p>"""),
        ("Check where your bathroom and dryer vents end",
         f"""<p>Shine a light along each duct. It should reach a roof cap or wall cap. The Florida Solar Energy Center says exhaust fans and dryers should vent {ext(U["fsec"], "fully outside, and not into the attic, a crawl space or the house")}.</p>
<p>A loose joint is just as bad as a missing cap. If the wood above the bathroom is stained, the fan duct is the first suspect. The room below may have its own signs, covered in <a href="/services/bathroom-mold-removal/">bathroom mold removal</a>.</p>"""),
        ("After a hurricane or heavy rain",
         """<p>Wind can lift tiles and flashing without leaving a hole you can see from the street. Check the attic within a day or two of a big storm, once it is safe and the roof has stopped dripping. Look at the underside of the deck, then press the insulation with a gloved hand.</p>
<p>A tarp buys time but does not dry anything. Wet insulation under a tarp can grow mold while you wait for a roofer. If water reached the ceiling, read <a href="/services/drywall-ceiling-mold-removal/">drywall and ceiling mold removal</a> next.</p>""")],
    "cta2": ("Home inspector flagged the attic?", "Call to be connected with a provider who can look at the wood and explain the scope."),
    "cost_h": "What changes the cost of attic work",
    "cost": [("Headroom", "low-slope roofs leave little space to work, so labor climbs."), ("Insulation", "removing and replacing it can be the largest line."), ("Wood condition", "cleaning is cheaper than new decking."), ("Heat", "summer work moves slowly for safety reasons."), ("Other trades", "roof, AC and vent repairs are quoted on their own.")],
    "cost_note": "Be careful with quotes that only fog or paint the attic. Coating wood without cleaning it, or before the source is fixed, hides the problem from you and from the next buyer.",
    "diy_h": "Safe checks from the hatch",
    "diy_ok": ["Look from the hatch with a flashlight, early in the day", "Photograph stains, ducts and fan outlets", "Check bedroom ceilings for rings or sagging", "Make sure the hatch closes tightly"],
    "diy_pro": ["Stains cover more than a few boards", "Insulation is wet, matted or smelly", "You would need to walk on framing", "Wiring, animal waste or old pipe wrap is present", "The decking feels soft"],
    "legal_h": "Licensing and insurance for attic mold",
    "legal": f"""<p>An attic patch passes {ext(U["s8411"], "10 square feet")} quickly, since that is about a third of one sheet of roof decking. Past that size, Florida's mold license rules apply. Roof and AC repairs need their own licensed contractors.</p>
<p>Insurers look closely at attic claims. Sudden storm damage and slow wear are treated differently, and mold may have {ext(U["citizens"], "its own dollar cap")}. Keep the weather date, photos and the roofer's notes together. For a storm loss, the state's claim clock starts on {ext(U["claims"], "the date of the verified weather event")}.</p>
<p>If the roofer and the mold firm are the same business, ask for two contracts. It keeps each scope clear.</p>""",
    "local": "Many Fort Lauderdale homes have low-slope or flat roofs with only a few inches of space above the ceiling. There may be no attic to enter, so a provider might need to open the ceiling or lift roofing to see the wood.",
    "cta3": ("Want the attic checked before the next storm?", "Call to be connected with an independent local mold remediation provider."),
    "faqs": [
        ("Is mold in the attic a health risk if I never go up there?", "The risk is lower when the attic is well sealed from the rooms. Gaps around lights, hatches and ducts can let air through. The larger concern is often damaged wood and wet insulation."),
        ("Can attic mold be cleaned without replacing the roof deck?", "Yes, if the wood is still solid. Surface growth can be sanded, brushed or blasted off. Soft, split or crumbling boards should be replaced."),
        ("Will adding attic vents stop mold here?", "Not reliably. Outdoor air in South Florida is humid for much of the year. Find the moisture source before you change the airflow."),
        ("Do I need to replace all the insulation?", "Usually only what got wet or moldy. Dry, clean insulation in another part of the attic can often stay."),
        ("How do I know attic mold is old and not active?", "Dry wood readings, no odor and no change after several rains suggest an old event. A provider can take readings, but time and dry weather checks tell you more than color."),
        ("Does attic mold have to be fixed before I sell?", "No single rule forces it, but buyers' inspectors often find it. A repair with photos and dry readings is easier to explain than a stain with no history."),
    ],
    "sources": [S_BSC, S_FSEC, S_DUCT, S_HOME, S_DEF, S_CLAIM, S_CIT],
    "service_type": "Attic mold removal",
    "about_thing": W_REM,
    "mentions": [("Attic", "https://en.wikipedia.org/wiki/Attic"), ("Duct", "https://en.wikipedia.org/wiki/Duct_(flow)"), FTL],
}

DRYWALL = {
    "slug": "drywall-ceiling-mold-removal",
    "related": ["black-mold-removal", "mold-after-water-damage", "attic-mold-removal"],
    "title": "Drywall & Ceiling Mold Removal in Fort Lauderdale, FL",
    "desc": f"Drywall and ceiling mold removal in Fort Lauderdale, FL: when to cut, how far and what must dry before patching. Call {PHONE_DISPLAY}.",
    "h1": "Drywall & Ceiling Mold Removal in Fort Lauderdale, FL",
    "lead": "Most moldy drywall gets cut out, not cleaned. The real questions are how far to cut, what is wet behind it and when it is safe to close. One call connects you with an independent local provider.",
    "chips": ["Walls & baseboards", "Ceiling stains", "Popcorn ceilings", "Independent local providers"],
    "quick": "Drywall and ceiling mold removal in Fort Lauderdale usually means cutting out the moldy section, cleaning and drying the framing, and patching only when readings are normal. Drywall has a paper face that mold feeds on. Light spotting on firm, painted drywall may be cleanable, but soft or stained board should come out.",
    "table_h": "Clean, watch or cut?",
    "table": {"head": ["What the drywall is like", "What it suggests", "Usual choice"], "rows": [
        ["Firm, painted, a few surface specks", "Humidity on the paint", "Clean, dry and watch"],
        ["Firm, but specks return within weeks", "Damp behind or poor airflow", "Check with a moisture meter"],
        ["Paint bubbled or tape lifting", "Water in the board", "Open and look"],
        ["Soft, swollen or crumbling", "Paper and core have failed", "Cut out"],
        ["Brown ring on a ceiling", "Leak above, active or past", "Find the source, then cut if damp"],
        ["Sagging ceiling", "Held water, can fall", "Keep out of the room and call"],
        ["Dark line above the baseboard", "Water wicked up from the floor", 'Treat as <a href="/services/mold-after-water-damage/">water damage mold</a>']]},
    "art": art.DRYWALL,
    "cta1": ("Ceiling sagging or wall gone soft?", "Stay clear of it and call to reach a local provider."),
    "included_h": "What the job usually covers",
    "included": ["A meter check to find the edge of the damp area", "Plastic sheeting over doors, vents and furniture", "Careful cuts that avoid wires and pipes", "Removal of moldy board, insulation and baseboard", "Cleaning of studs, furring strips, block or joists", "Drying equipment aimed into the open cavity", "A photo of the clean, dry cavity before it is closed"],
    "process_h": "How moldy drywall comes out",
    "process": [
        ("Find the wet edge", "The damp area is often larger than the stain. Mark it on the wall in pencil."),
        ("Protect the room", "Cutting makes dust, so sheeting and a HEPA fan go up before the first cut."),
        ("Cut beyond the damage", "Many crews go at least a foot or two past visible growth, or until the paper is clean and dry."),
        ("Bag it at the wall", "Pieces go straight into sealed bags and out by the shortest route."),
        ("Clean what is behind", "Wood is scrubbed or sanded. Block is brushed and vacuumed."),
        ("Dry, test and close", "Compare readings with a dry wall elsewhere in the home. Then patch, prime and paint.")],
    "sections": [
        ("Why you can't just wash moldy drywall",
         f"""<p>Drywall is chalky gypsum between two layers of paper. The paper is food, and the core holds water like a sponge. Scrubbing wets both. The EPA says absorbent materials {ext(U["epahome"], "may have to be thrown away if they become moldy")}, and its training course names {ext(U["epacourse"], "drywall, ceiling tiles and insulation among items that may need to be discarded")}.</p>
<p>Painted drywall is a little more forgiving. If the board is hard and the spots sit on the paint, a damp cloth with detergent may be enough. Dry it at once.</p>"""),
        ("Ceiling mold: look up, then look above",
         """<p>A ceiling is the last stop for water that began somewhere else. In a house, that can be the roof, a pipe or an air handler pan. In a condo, it is often the unit above. A stain can sit several feet from the leak, because water runs along framing first.</p>
<p>Specks spread across a whole bathroom or bedroom ceiling, with no ring, point to humidity instead. If you have an attic, check it early. <a href="/services/attic-mold-removal/">Attic mold removal</a> explains what to look for. Unit owners should start with the <a href="/services/condo-mold-removal/">condo mold guide</a>.</p>"""),
        ("Popcorn ceilings and old joint compound",
         """<p>Textured ceilings and joint compound from before the 1980s may contain asbestos. Do not scrape, sand or cut them to see what is underneath. Have a sample checked by a qualified lab or surveyor first. If it is positive, a licensed asbestos contractor handles that part.</p>
<p>This matters in Fort Lauderdale, where many homes and towers date from the 1950s through the 1970s. Tell the provider the year the building went up, and mention any earlier remodels.</p>"""),
        ("When is the wall ready to close?",
         f"""<p>Too many jobs fail at this step. A fan runs overnight, the surface feels dry and new board goes up over wet wood. Ask for numbers. The framing should read close to a dry part of the same building.</p>
<p>The EPA's finish line is simple. {ext(U["epach3"], "The water problem is fixed, and there is no visible mold, damaged material or moldy smell")}. Take your own photos of the open wall. They help with claims, a sale or a later leak.</p>
<p>Mold-resistant board is a sensible upgrade near bathrooms, kitchens and AC closets. It slows growth but does not make a leak harmless.</p>""")],
    "cta2": ("Wall already open and still damp?", "Hold off on new drywall. Call to be connected with a provider who can dry and clean the cavity."),
    "cost_h": "What moves the price",
    "cost": [("Height", "ceilings need staging and more cleanup than walls."), ("Texture", "matching popcorn, knockdown or level five finishes takes skill."), ("What is behind", "pipes, wiring and tile on the other side slow the cut."), ("Asbestos", "a positive test adds a specialist and a separate plan."), ("Rebuild", "patch, primer and paint may not be in the mold quote.")],
    "cost_note": "Compare quotes by square feet of drywall removed and by the drying plan. Two prices for the same room can hide very different amounts of cutting.",
    "diy_h": "Small jobs and stop signs",
    "diy_ok": ["Wiping light specks off firm, painted drywall", "Pressing gently to see if the wall is soft", "Pulling furniture and art away from the area", "Marking the edge of a stain to see if it grows"],
    "diy_pro": ["The damp area is larger than about 10 square feet", "A ceiling bulges, drips or cracks", "The home was built before 1980", "You can see insulation or wires", "The leak has not been found"],
    "legal_h": "Permits and contractor licenses for wall repair",
    "legal": f"""<p>Removing more than {ext(U["s8411"], "10 square feet of moldy material")} calls for a Florida mold remediator. One standard drywall sheet is 32 square feet, so many wall jobs pass that line.</p>
<p>Replacing the board is a building question. In a single-family home, minor drywall repair valued under $7,500 may be exempt, {ext(U["hb803"], "unless any part of the property is in a flood hazard area")}. You also need the city's written approval before work begins. Condos, shops and rental buildings do not qualify.</p>
<p>The person who removes the mold should not also be the one who {ext(U["s8419"], "assesses the same building within 12 months")}. If you want an outside check before the wall is closed, hire the assessor yourself.</p>""",
    "local": 'Outside walls in many Fort Lauderdale homes are concrete block with drywall over thin wood strips. There is almost no gap to dry through, so the board often has to come off even when the leak was small. Houses in <a href="/locations/wilton-manors/">Wilton Manors</a> and <a href="/locations/oakland-park/">Oakland Park</a> are built much the same way.',
    "cta3": ("Ready to find out what is behind it?", "Call to be connected with an independent mold remediation provider in Fort Lauderdale."),
    "faqs": [
        ("Can mold on drywall be cleaned, or must it be replaced?", "Clean it only if the board is hard, painted and dry, and the spots are on the surface. Replace it when it is soft, stained through or moldy on unpainted paper."),
        ("How far past the mold should drywall be cut?", "There is no single legal distance. Crews often go one to two feet beyond visible growth and stop when the paper is clean and the reading is dry."),
        ("What does mold behind drywall smell like?", "Earthy or musty, like a damp basement. It may be stronger after rain, when the AC stops or when a door has been shut."),
        ("Is a brown ceiling stain always mold?", "No. Many rings are minerals and dirt left by water. The damp that caused the ring can still feed mold above it, so check."),
        ("Can I paint over mold on a ceiling?", "No. Paint will likely peel, and growth can go on underneath. Clean and dry the surface first, or replace it."),
        ("Should I hire a drywall company or a mold company first?", "Start with whoever can stop the water. Then have the mold removed. The drywall finisher comes last."),
    ],
    "sources": [S_HOME, S_COURSE, S_CH3, S_BRIEF, S_DEF, S_PRO, S_803],
    "service_type": "Drywall and ceiling mold removal",
    "about_thing": W_REM,
    "mentions": [("Drywall", "https://en.wikipedia.org/wiki/Drywall"), W_WATER, FTL],
}

CLOSET = {
    "slug": "closet-furniture-mold-removal",
    "related": ["condo-mold-removal", "drywall-ceiling-mold-removal", "ac-mold-removal"],
    "title": "Closet & Furniture Mold Removal | Fort Lauderdale, FL",
    "desc": f"Closet and furniture mold removal in Fort Lauderdale, FL: shoes, clothes, sofas and closed-up homes. Call {PHONE_DISPLAY}.",
    "h1": "Closet & Furniture Mold Removal in Fort Lauderdale, FL",
    "lead": "Green fuzz on shoes, a gray film on a sofa or a musty closet usually means damp, still air. Some of it you can clean today. If the walls are involved, one call connects you with an independent local provider.",
    "chips": ["Shoes & clothing", "Sofas & mattresses", "Closed-up homes", "Independent local providers"],
    "quick": "Closet and furniture mold removal in Fort Lauderdale starts by drying the air, then sorting what can be saved. Hard furniture wipes clean, most clothing can be washed, and moldy mattresses or soaked cushions are often thrown out. If the closet wall is wet or soft, treat it as a leak and not a cleaning job.",
    "table_h": "What to save and what to let go",
    "table": {"head": ["Item", "Often worth saving", "Often not"], "rows": [
        ["Washable clothing", "Yes: brush outside, then wash", "Fabric that has rotted or still smells"],
        ["Leather shoes and bags", "Light surface growth", "Cracked, stained through or moldy inside"],
        ["Solid wood furniture", "Yes: wipe and dry quickly", "Loose veneer or swollen joints"],
        ["Pressed-wood shelves", "Surface dust only", "Swollen or fuzzy edges"],
        ["Upholstered sofa", "A small, dry surface spot", "Growth in cushions or frame"],
        ["Mattress", "Rarely", "Any growth inside or from floodwater"],
        ["Books and papers", "Valuable items, with expert help", "Wet stacks and cardboard boxes"]]},
    "art": art.CLOSET,
    "cta1": ("Whole home smells musty after months away?", "Call to be connected with a provider who can check walls, AC and contents."),
    "included_h": "What a provider may do",
    "included": ["Measure humidity and check closet walls for damp", "Look for a leak on the other side of the wall", "Seal the closet or room before items are moved", "HEPA vacuum hard furniture, shelves and surfaces", "Remove moldy shelving, trim, carpet or drywall", "List items to clean, store or discard", "Suggest changes to airflow, AC use and storage"],
    "process_h": "Clear a moldy closet without spreading it",
    "process": [
        ("Close the bedroom door", "Turn off ceiling fans so dust does not travel."),
        ("Bag items inside the closet", "Carry them out in closed bags, not in your arms."),
        ("Check the walls first", "Feel for soft or cool, damp spots. Look along the baseboard and up in the corners."),
        ("Clean hard surfaces", "Wipe shelves, rods and doors with detergent and water. Dry them well."),
        ("Treat clothing outdoors", "Brush off loose growth in the open air, then wash and dry fully."),
        ("Let the closet rest open", "Leave it empty with the door open for a few days, then check again.")],
    "sections": [
        ("Why closets grow mold before the rest of the room",
         f"""<p>Closets get little cool, dry air. The Florida Solar Energy Center points out that {ext(U["fsec"], "closets rarely receive conditioned air, so mold can form there, mostly on leather")}. Locals call it green shoe syndrome.</p>
<p>A closet on an outside wall is worse. The wall is cooler, the clothes block the airflow, and boxes on the floor trap damp. University of Florida housing experts suggest {ext(U["ifasrooms"], "slatted doors, wire shelving and keeping items off the floor")}. A solid door on a musty closet should stay open.</p>"""),
        ("Cleaning clothes, shoes and leather",
         f"""<p>Take items outside before you brush them. For washable fabrics, UF/IFAS lists {ext(U["ifasmildew"], "one cup of chlorine bleach in a full washer load, or a non-chlorine bleach soak of 30 minutes or more for fabrics that bleach would harm")}. Read the care label first.</p>
<p>Wipe leather with a barely damp cloth and mild soap, then dry it in moving air away from strong sun. Condition it once it is fully dry. Dry-clean-only pieces should go to a cleaner, and you should say that they had mold.</p>
<p>Wear gloves and a mask. Never mix bleach with ammonia or other cleaners.</p>"""),
        ("Sofas, mattresses and upholstered chairs",
         """<p>Foam and padding hold spores deep inside, where a surface wipe can't reach. Light film on a dry frame or tight fabric may be vacuumed with a HEPA filter and cleaned. If the smell comes back when you sit down, the padding is likely affected.</p>
<p>Throw out anything soaked by floodwater or sewage. Wrap it before you carry it through the home. Before you buy new pieces, find out why the room was damp. A new couch in a wet room will not stay new.</p>"""),
        ("Closing a Florida home for the season",
         f"""<p>Many Fort Lauderdale owners leave from spring to fall, right through the wettest months. A little setup prevents most closet mold:</p>
<ul class="checks"><li>Set the AC {ext(U["ifasclose"], "no higher than 85 degrees, since humidity can climb past safe levels above that")}.</li><li>Store only clean, dry clothes, with space between hangers.</li><li>Skip tight plastic covers, which can trap damp.</li><li>Leave interior and closet doors open.</li><li>Pull furniture a few inches off outside walls.</li><li>Shut off the water, and ask someone to check in.</li></ul>
<p>A Wi-Fi humidity sensor costs little and warns you if the AC fails. If you return to specks near the vents, read about <a href="/services/ac-mold-removal/">AC and air duct mold</a> before you turn the system on.</p>""")],
    "cta2": ("Mold on the closet wall, not just the clothes?", "That may be a leak. Call to reach a local mold remediation provider."),
    "cost_h": "What affects the cost",
    "cost": [("Contents", "sorting, bagging and cleaning belongings is slow, hands-on work."), ("Walls", "a clean closet wall keeps the job small."), ("How long it sat", "a closed home may have growth in several rooms."), ("Storage", "off-site cleaning or storage is billed separately."), ("Replacement", "compare the cleaning price with the item's value before you agree.")],
    "cost_note": "Make a photo list of damaged items with rough age and price. Contents and building repairs are often handled as separate parts of a claim.",
    "diy_h": "Handle it yourself or call?",
    "diy_ok": ["A few shoes, bags or garments", "Film on hard furniture", "A musty smell that fades once the AC and doors are set right", "Swapping boxes for open shelves"],
    "diy_pro": ["Walls, ceiling or carpet are damp or moldy", "Several rooms are affected", "The home flooded or the AC failed for weeks", "You find a hidden leak", "Handling items sets off asthma or allergy symptoms"],
    "legal_h": "Rentals, insurance and Florida rules",
    "legal": f"""<p>Cleaning belongings is not the same as remediating a building. The license law speaks of {ext(U["s8411"], "removing or treating mold and mold-contaminated matter over 10 square feet")}. If growth covers walls as well as items, ask for a licensed remediator.</p>
<p>Renters should tell the landlord about a wet closet wall right away. Owners must keep {ext(U["landlord"], "roofs, windows and plumbing in good repair or meet the local housing code")}. Your own belongings usually fall under your renters policy, not the landlord's.</p>
<p>Homeowners policies often cap mold and leave out damage from long-term humidity. Ask your agent how a home left empty is treated, since some policies limit cover after a set number of days.</p>""",
    "local": "Walk-in closets that back onto a shower or an AC closet are common in Fort Lauderdale condos and newer townhomes. If only one wall smells, look at what is on the other side of it.",
    "cta3": ("Came home to mold everywhere?", "Leave the windows shut, take photos and call to be connected with a local provider."),
    "faqs": [
        ("Is mold in a closet dangerous?", "A little fuzz on shoes is mostly a nuisance. It can still bother people with allergies or asthma. Growth on the walls is a bigger concern, because it may point to a leak."),
        ("Can I wear clothes that had mold on them?", "Usually, after a full wash and dry. If the smell or stain stays, wash them again before heat drying, or let them go."),
        ("What is the white fuzz on my clothes and shoes?", "Often mold, since many kinds look white at first. It brushes off as powder. Mineral or detergent residue feels gritty and does not smell musty."),
        ("Do moisture absorber buckets work in closets?", "They help in a small, closed space. They can't keep up with a leak or a home with no AC, and they need emptying."),
        ("Should I open the windows to air out a musty home?", "Only when the outside air is dry, which is rare here in summer. Running the AC usually dries a home better."),
        ("How do I stop mold behind furniture?", "Leave a gap of a few inches at outside walls, keep humidity down and avoid pushing beds or dressers against cool block walls."),
    ],
    "sources": [S_FSEC, S_ROOMS, S_MILDEW, S_CLOSE, S_DOH, S_DEF, S_LAND],
    "service_type": "Closet and contents mold removal",
    "about_thing": W_REM,
    "mentions": [("Relative humidity", "https://en.wikipedia.org/wiki/Humidity"), ("Furniture", "https://en.wikipedia.org/wiki/Furniture"), FTL],
}

COMMERCIAL = {
    "slug": "commercial-mold-remediation",
    "related": ["ac-mold-removal", "mold-after-water-damage", "condo-mold-removal"],
    "title": "Commercial Mold Remediation in Fort Lauderdale, FL",
    "desc": f"Commercial mold remediation in Fort Lauderdale, FL for offices, shops and rentals: planning, staff safety and records. Call {PHONE_DISPLAY}.",
    "h1": "Commercial Mold Remediation in Fort Lauderdale, FL",
    "lead": "Mold in a workplace is a building problem and a people problem. You need the water stopped, staff informed and the doors open again. One call connects you with an independent local provider.",
    "chips": ["Offices & shops", "Restaurants & hotels", "Rental buildings", "Independent local providers"],
    "quick": "Commercial mold remediation in Fort Lauderdale follows the same basic steps as a home, with more planning. Size sets the level of control, staff need clear notice and the AC may serve several tenants. OSHA has no mold standard, but employers must still provide a safe workplace. Florida's mold license law applies above 10 square feet.",
    "table_h": "How job size changes the plan",
    "table": {"head": ["Moldy area", "OSHA level", "What the guide suggests"], "rows": [
        ["10 square feet or less", "Level I", "Trained maintenance staff, N95, gloves and eye protection"],
        ["10 to 30 square feet", "Level II", "Add plastic over nearby surfaces and HEPA vacuuming"],
        ["30 to 100 square feet", "Level III", "Expert oversight, with vents and surfaces sealed"],
        ["More than 100 square feet", "Level IV", "Full isolation, HEPA exhaust, airlock and full protective gear"],
        ["Any size, in the AC", "Treat as its own case", "Keep it off and review before restarting"]]},
    "art": art.COMM,
    "cta1": ("Staff reporting a smell or stains?", "Call to be connected with a local provider and describe the building and the hours you operate."),
    "included_h": "What a commercial project may include",
    "included": ["A site walk with your facility manager and floor plans", "A written scope with areas, methods and a schedule", "Work after closing or in phases, where the provider offers it", "Isolation of shared air systems and return paths", "Removal of moldy ceiling tile, drywall, carpet and insulation", "HEPA filtration and daily site logs", "A closeout file with photos, dry readings and waste records"],
    "process_h": "A practical plan for managers",
    "process": [
        ("Record the complaint", "Log who noticed it, where and when. Take photos and note recent leaks."),
        ("Stop the water and limit access", "Close the room, turn off local air supply and put up a simple sign."),
        ("Tell people early", "Share what was found, what happens next and who to ask. Silence breeds rumors."),
        ("Bring in the right roles", "Use an independent assessor for the plan and a remediator for the work."),
        ("Protect operations", "Move desks, stock or services before the area is sealed."),
        ("Verify and file", "Keep the scope, the remediator's license details, readings and photos with the building records.")],
    "sections": [
        ("What OSHA does and does not require",
         f"""<p>OSHA's mold guide is advice. In its own words, it is {ext(U["osha"], "“not a standard or regulation”")}. There is also no federal limit for mold in workplace air. That does not remove an employer's duty to deal with known hazards, and respirator rules still apply to anyone who wears one on the job.</p>
<p>The guide says the work area should be empty during cleanup. Nearby staff may be able to stay for small and mid-size jobs. It suggests moving people who recently had surgery, have weak immune systems or have chronic lung disease.</p>"""),
        ("Talking to staff, tenants and customers",
         """<p>Send one short notice before work starts. Cover five points: where it is, what caused it, what will be done, when it will finish and who to contact. Do not promise that the air is safe or guess at health effects. Refer health questions to a doctor.</p>
<p>Hold a brief meeting for larger jobs, and another when the work is done. Share the results in plain words. People worry less when they can see the plan.</p>"""),
        ("Restaurants, hotels, medical offices and shops",
         """<ul><li><strong>Restaurants:</strong> check behind ice machines, sinks and walk-in coolers. Seal food and prep areas before any cutting, and ask your state inspector what must close.</li><li><strong>Hotels and short-term rentals:</strong> vinyl wallpaper, room AC units and long-empty rooms are common trouble spots.</li><li><strong>Medical and care settings:</strong> patients may be at higher risk, so bring in infection control staff before the first cut.</li><li><strong>Retail:</strong> stock rooms with boxes on the floor stay damp after a roof or drain leak.</li><li><strong>Offices:</strong> stained ceiling tiles often mark a slow roof or AC drain leak. Replace the tile and find the drip.</li></ul>
<p>In multi-tenant buildings, the source may be in a space you don't control. The approach is much like the one in the <a href="/services/condo-mold-removal/">condo mold removal</a> guide: written notice, access and a clear split of duties.</p>"""),
        ("Prevention that fits a maintenance schedule",
         f"""<p>The EPA calls moisture control the key to preventing mold. Its building guide lists {ext(U["epaguide"], "quick leak repair, humidity under 60 percent and drying wet spots within 48 hours")}. Put these on a calendar:</p>
<ul class="checks"><li>Monthly: look above ceiling tiles near roof drains and AC units.</li><li>Quarterly: clear condensate lines and check drain pans.</li><li>Before June: inspect the roof, gutters and door seals ahead of hurricane season.</li><li>After each storm: walk every room, closets included, within a day.</li><li>Always: do not shut the AC off fully in empty suites.</li></ul>
<p>Mold on vents or in an air handler needs its own plan. Start with <a href="/services/ac-mold-removal/">AC and air duct mold removal</a>.</p>""")],
    "cta2": ("Need the work done around business hours?", "Call to be connected with a provider and ask about phasing and scheduling."),
    "cost_h": "What affects a commercial price",
    "cost": [("Downtime", "night or weekend work costs more, but closing may cost you more still."), ("Air systems", "a shared air handler can widen the work area."), ("Finishes and stock", "protecting or moving goods adds labor."), ("Paperwork", "site safety plans, insurance certificates and tenant notices take time."), ("Oversight", "an independent assessor or industrial hygienist bills on their own.")],
    "cost_note": "Give each bidder the same floor plan and scope. Ask what happens to the price if hidden mold is found, and get that rate in writing before work begins.",
    "diy_h": "In-house task or outside help?",
    "diy_ok": ["Replacing a few stained ceiling tiles once the leak is fixed", "Drying a small spill the same day", "Cleaning hard surfaces under 10 square feet with trained staff", "Logging humidity in storage rooms and empty suites"],
    "diy_pro": ["The area is larger than 10 square feet", "The AC or ducts are involved", "Employees report symptoms", "The space holds patients, children or food", "A tenant, insurer or lender wants records"],
    "legal_h": "Florida licensing, permits and leases",
    "legal": f"""<p>The state's mold license law covers {ext(U["s8411"], "remediation of more than 10 square feet")}, in business space as well as homes. The assessor who writes the plan and the remediator who does the work {ext(U["s8419"], "generally can't be the same company on the same building within 12 months")}.</p>
<p>Permit rules differ from homes. The city's small-job exemption is limited to {ext(U["hb803"], "single-family residential property")}, so ask Development Services before you rebuild walls in a commercial space.</p>
<p>Check your lease. It may say who repairs the roof, plumbing and AC, how fast you must report damage and whether rent changes while a space is closed. A lawyer can explain what applies to you.</p>""",
    "local": "Older low-rise offices and shops along Federal Highway and Commercial Boulevard often have flat roofs with rooftop AC units. After heavy rain, check the ceiling below each unit before you look at the walls.",
    "cta3": ("Ready to plan the job?", "Call to be connected with an independent commercial mold remediation provider in Broward County."),
    "faqs": [
        ("Does a business have to close during mold remediation?", "Not always. OSHA's guide says the work area should be empty, while nearby spaces can often stay open if the area is well contained. Larger jobs may need a partial closure."),
        ("Is there a legal limit for mold in a workplace?", "No. There are no federal limits for mold in indoor air. The practical test is whether the moisture is fixed and visible growth is gone."),
        ("Can maintenance staff remove mold?", "OSHA's guide allows trained staff to handle small areas with the right protection. In Florida, work on more than 10 square feet calls for a licensed mold remediator."),
        ("Who pays, the landlord or the tenant?", "The lease usually decides, along with the cause. Roof and structure often sit with the landlord. Send notice in writing right away, whichever side you are on."),
        ("What records should a business keep?", "Keep the complaint log, photos, cause of the leak, contracts, license details, dry readings and any assessor's report. Store them with the lease and roof files."),
        ("What if an employee says mold is making them sick?", "Take it seriously, record it and suggest they see a doctor. Look for the moisture source, and do not try to judge the medical cause yourself."),
    ],
    "sources": [S_OSHA, S_GUIDE, S_CH3, S_DEF, S_PRO, S_803, S_CDC],
    "service_type": "Commercial mold remediation",
    "about_thing": W_REM,
    "mentions": [("Occupational Safety and Health Administration", "https://en.wikipedia.org/wiki/Occupational_Safety_and_Health_Administration"), W_HEPA, FTL],
}

PAGES = [CONDO, ATTIC, DRYWALL, CLOSET, COMMERCIAL]
