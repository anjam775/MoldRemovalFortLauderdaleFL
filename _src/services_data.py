"""Service page content. One keyword cluster per page (see PLAN.md)."""
from common import U, ext, PHONE_DISPLAY
import art

FTL = ("Fort Lauderdale, Florida", "https://en.wikipedia.org/wiki/Fort_Lauderdale,_Florida")
W_REM = ("Mold remediation", "https://en.wikipedia.org/wiki/Mold_growth,_assessment,_and_remediation")
W_HEPA = ("HEPA", "https://en.wikipedia.org/wiki/HEPA")
W_WATER = ("Water damage", "https://en.wikipedia.org/wiki/Water_damage")
S_DEF = ("Florida Statutes § 468.8411: mold definitions", U["s8411"])
S_PRO = ("Florida Statutes § 468.8419: mold prohibitions", U["s8419"])
S_INS = ("Florida Statutes § 468.8421: insurance for mold professionals", U["s8421"])
S_CLAIM = ("Florida Statutes § 627.70132: notice of property insurance claims", U["claims"])
S_CONDO = ("Florida Statutes § 718.111: condominium associations", U["condo"])
S_LAND = ("Florida Statutes § 83.51: landlord duties", U["landlord"])
S_DBPR = ("Florida DBPR: mold-related services FAQs", U["dbprfaq"])
S_DOH = ("Florida Department of Health: indoor mold and your health", U["doh"])
S_STACHY = ("Florida Department of Health in Duval County: mold and your health", U["dohstachy"])
S_FACT = ("Florida Department of Health: storm mold fact sheet (PDF)", U["dohfacts"])
S_HOME = ("U.S. EPA: mold cleanup in your home", U["epahome"])
S_BRIEF = ("U.S. EPA: a brief guide to mold, moisture and your home", U["epabrief"])
S_CH3 = ("U.S. EPA: mold remediation guide, chapter 3", U["epach3"])
S_DUCT = ("U.S. EPA: should you have your air ducts cleaned?", U["epaducts"])
S_NIOSH = ("CDC/NIOSH: mold testing and remediation", U["niosh"])
S_CDC = ("CDC: about mold and health", U["cdc"])
S_NFIP = ("National Flood Insurance Program: document damage and start cleanup", U["nfip"])
S_CIT = ("Citizens Property Insurance: HO-3 coverage comparison form (PDF)", U["citizens"])
S_803 = ("City of Fort Lauderdale: House Bill 803 permit guide", U["hb803"])
S_FLOOD = ("Broward County: April 12, 2023 flooding", U["flood23"])

BLACK = {
    "slug": "black-mold-removal",
    "related": ["bathroom-mold-removal", "ac-mold-removal", "mold-after-water-damage"],
    "title": "Black Mold Removal in Fort Lauderdale, FL | Mold Pros",
    "desc": f"Black mold removal in Fort Lauderdale, FL: what the color means, when to call and how it comes out safely. Call {PHONE_DISPLAY}.",
    "h1": "Black Mold Removal in Fort Lauderdale, FL",
    "lead": "Dark mold on drywall or a ceiling is alarming, but color is not the measure of danger. What matters is how much there is, what is still wet and what it is growing on. One call connects you with an independent local provider.",
    "chips": ["Drywall & ceilings", "Closets & cabinets", "Sealed work areas", "Independent local providers"],
    "quick": "Black mold removal in Fort Lauderdale follows the same steps as any mold job: fix the water, seal the area, take out moldy porous material, clean hard surfaces and dry. Many molds look black, and only a lab can name the type. Health agencies advise removing all indoor mold, whatever its color.",
    "table_h": "Is it black mold, or something else?",
    "table": {"head": ["What you see", "What it may be", "What to do"], "rows": [
        ["Slimy or sooty black patch on drywall that got wet", "Mold on soaked paper, sometimes Stachybotrys", "Leave it alone and call"],
        ["Thin black specks on tile grout or caulk", "Common surface mold", 'Clean it, then see <a href="/services/bathroom-mold-removal/">bathroom mold removal</a>'],
        ["Dark dust fanning out from a vent", "Dust stuck to damp paint, or mold", 'Turn the AC off and check for <a href="/services/ac-mold-removal/">mold in the AC</a>'],
        ["Gray streaks above candles or a stove", "Soot", "Wipe a small spot with detergent"],
        ["Straight dark lines on a ceiling", "Dust along cool framing", "Check for damp above it"],
        ["White, powdery crust on concrete", "Mineral salts left by water", "Find where the water gets in"],
        ["Black stain on the bottom of a wall", "Growth after a leak or flood", 'Follow the steps for <a href="/services/mold-after-water-damage/">mold after water damage</a>']]},
    "art": art.BLACK,
    "cta1": ("Dark patch bigger than a cereal box top?", "Call to be connected with a local provider before you scrub, cut or paint it."),
    "included_h": "What black mold removal usually includes",
    "included": ["Tracing the water that fed the growth", "Mapping the damp area with a moisture meter", "Plastic sheeting, sealed vents and a HEPA-filtered fan", "Cutting out moldy drywall, insulation or trim past the visible edge", "Double-bagging waste before it leaves the sealed space", "Scrubbing, HEPA vacuuming and wiping studs and hard surfaces", "Drying the cavity and recording the final readings"],
    "process_h": "How black mold is removed, step by step",
    "process": [
        ("Leave it undisturbed", "Dry mold sheds spores when it is brushed or scraped. Close the door and keep fans pointed elsewhere."),
        ("Stop the moisture", "Shut off a leaking valve, cover a roof gap or lower the humidity. Black growth on drywall means the paper stayed wet."),
        ("Seal and vent", "Workers close off the space and keep it under lower air pressure so dust stays inside."),
        ("Cut out porous material", "Paper-faced drywall, insulation and pressed-wood shelves are rarely worth saving once mold has rooted."),
        ("Clean the structure", "Wood framing and block walls are scrubbed or sanded, then HEPA vacuumed."),
        ("Dry and confirm", "The space should look clean, smell normal and read dry before new drywall goes up.")],
    "sections": [
        ("Is black mold more dangerous than other mold?",
         f"""<p>The name usually refers to <em>Stachybotrys chartarum</em>, a dark greenish-black mold that likes wet paper and cardboard. Some molds, including this one, can make toxins. The federal workplace health agency says such molds {ext(U["niosh"], "should be treated the same as other molds in a home or workplace")}. It adds that color does not tell you how dangerous a mold is.</p>
<p>Florida's health department takes the same line: {ext(U["dohstachy"], "all indoor mold growth should be removed, regardless of type")}. So the plan does not change with the lab result. A small green patch in a baby's room can matter more than a black one in a garage.</p>"""),
        ("Who should stay out of the area",
         f"""<p>Mold can bring on sneezing, a cough, itchy eyes or a rash. The state lists {ext(U["doh"], "babies, children, older adults, people with asthma or other lung problems, and people with weakened immune systems")} as those who may react sooner and more strongly. Keep them, and pets, away from the room until the work is finished.</p>
<p>See a doctor about any symptoms, and mention the mold. A contractor or a mold test cannot tell you what is making you ill.</p>"""),
        ("Why bleach and paint are poor fixes",
         f"""<p>Bleach is mostly water. On drywall it wets the paper that fed the mold in the first place. The EPA does {ext(U["epabrief"], "not recommend bleach or other biocides as a routine part of mold cleanup")}, and it warns that dead mold can still cause allergic reactions. Removal is the goal, not killing.</p>
<p>Stain-blocking paint hides the evidence. It can also void a later claim or cause trouble when you sell. If a contractor offers to spray and paint with no removal, get another opinion.</p>"""),
        ("Hidden black mold: where it sits in local homes",
         """<p>The patch you see may be the edge of a larger one. In Fort Lauderdale, the usual hiding places are:</p>
<ul><li>Behind baseboards in ground-floor rooms that took on storm water</li><li>Inside the wall behind a shower valve or refrigerator line</li><li>Under sliding door tracks and older windows</li><li>On the back of drywall next to a cold AC closet</li><li>Behind furniture pushed flat against an outside wall, or in a <a href="/services/closet-furniture-mold-removal/">packed closet</a></li><li>Under vinyl wallpaper, which traps damp air</li></ul>
<p>Cutting test holes can spread spores, so let a provider or assessor open the wall. See how <a href="/services/drywall-ceiling-mold-removal/">moldy drywall</a> is cut out.</p>""")],
    "cta2": ("Smell it but can't see it?", "Call and describe where the odor is strongest and what has leaked nearby."),
    "cost_h": "What changes the price of black mold removal",
    "cost": [("Square footage", "the 10 square foot line decides whether Florida's licensing rules apply."), ("What it grew on", "a stained tile wall costs less to restore than soaked drywall and cabinets."), ("How far it traveled", "growth on both sides of a wall doubles the work area."), ("Access", "high-rise elevators, tight closets and occupied homes slow the job."), ("Final check", "an independent clearance visit is billed by the assessor, not the remover.")],
    "cost_note": 'Color should never raise a price. If a quote charges extra for "toxic" or "black" mold, ask what is different about the work. Compare it with the cost factors on the <a href="/">Fort Lauderdale mold removal</a> page.',
    "diy_h": "Clean it yourself or call?",
    "diy_ok": ["A patch under about 10 square feet on tile, metal or glass", "Scrubbing with detergent while wearing gloves, goggles and an N95 mask", "Throwing out a moldy shower curtain, box or bath mat", "Lowering humidity and moving furniture off the wall"],
    "diy_pro": ["Mold covers more than about 10 square feet", "It is on drywall, insulation, carpet or ceiling tile", "It returns after you clean it", "The water was sewage or floodwater", "Anyone at home has asthma or a weak immune system"],
    "legal_h": "Florida rules for black mold work",
    "legal": f"""<p>State law makes no separate category for black mold. The trigger is size: {ext(U["s8411"], "mold growth greater than 10 square feet")}. Above that, the person in charge needs a mold remediator license. You can check it by name or number, as the {ext(U["dbprfaq"], "DBPR mold FAQ")} explains.</p>
<p>Be wary of anyone who offers a free test and then a same-day removal contract. Florida {ext(U["s8419"], "bars a remediator from assessing a building it worked on within 12 months")}, and the reverse, with a narrow contractor exception.</p>
<p>If a landlord or condo association controls the leak, put your notice in writing with photos. Ask for a date when the water will be stopped, since cleanup before that is wasted.</p>""",
    "local": "Older block homes in Fort Lauderdale often have drywall set on thin furring strips. That narrow gap dries slowly after a leak, so dark growth can run the length of a wall while the paint looks normal.",
    "cta3": ("Ready to have it looked at?", "Call to be connected with an independent mold remediation provider in Broward County."),
    "faqs": [
        ("How can I tell if mold is Stachybotrys?", "You can't by eye. It takes a microscope or a culture. The result rarely changes the job, since any indoor growth should come out."),
        ("Should I leave my home if I find black mold?", "Most people can stay if the area is small and closed off. Leave and ask a doctor if someone has trouble breathing, or if the growth is widespread and a person at home is at higher risk."),
        ("Can black mold come back after removal?", "Yes, if the water returns. Mold spores are always in the air. Keeping materials dry is what stops new growth."),
        ("Does black mold always mean a leak?", "Not always. High humidity and cold AC surfaces can wet drywall enough. A dark patch in one spot does usually point to a leak."),
        ("Do I have to tell a buyer about past mold?", "Florida sellers are generally expected to disclose known problems that affect value and are not easy to see. Keep the contract, photos and dry readings, and ask a real estate lawyer about your case."),
    ],
    "sources": [S_NIOSH, S_STACHY, S_DOH, S_BRIEF, S_HOME, S_DEF, S_PRO, S_DBPR],
    "service_type": "Black mold removal",
    "about_thing": W_REM,
    "mentions": [("Stachybotrys chartarum", "https://en.wikipedia.org/wiki/Stachybotrys_chartarum"), FTL, W_HEPA],
}

AC = {
    "slug": "ac-mold-removal",
    "related": ["black-mold-removal", "bathroom-mold-removal", "mold-after-water-damage"],
    "title": "AC & Air Duct Mold Removal in Fort Lauderdale, FL",
    "desc": f"AC and air duct mold removal in Fort Lauderdale, FL: when to shut the system off and what gets cleaned or replaced. Call {PHONE_DISPLAY}.",
    "h1": "AC & Air Duct Mold Removal in Fort Lauderdale, FL",
    "lead": "Black specks around a vent or a sour smell when the AC starts can mean mold in the system. Turn it off first. Then call to be connected with an independent local provider.",
    "chips": ["Coils & drain pans", "Supply vents", "Damp duct liner", "Independent local providers"],
    "quick": "AC mold removal in Fort Lauderdale means cleaning mold from coils, pans, metal ducts and vents, replacing wet or moldy fiberglass liner, and fixing the moisture behind it. The EPA advises against running a system you suspect is contaminated, because moving air can spread mold through the home.",
    "table_h": "Signs of mold in an AC system",
    "table": {"head": ["What you notice", "Where to look", "What it often means"], "rows": [
        ["Black dots on the vent and the ceiling next to it", "Supply vents", "Cold metal is sweating in humid air"],
        ["Sour or dirty-sock smell at startup", "Cooling coil", "Film on a damp coil"],
        ["Water around the indoor unit", "Drain pan and line", "A clog is keeping the pan full"],
        ["Fuzzy patches on dark fabric-like lining", "Duct liner or air handler walls", "Damp fiberglass that likely needs replacing"],
        ["Wet, stained drywall in the AC closet", "Closet walls and floor", '<a href="/services/black-mold-removal/">Dark mold on drywall</a> fed by the unit'],
        ["Clammy rooms, even when cool", "System size and fan setting", "Short cycles that leave moisture behind"],
        ["Dust streaks only, dry and gray", "Vent face and filter", "Often dirt, not mold"]]},
    "art": art.AC,
    "cta1": ("Specks spreading around your vents?", "Switch the system off, then call to reach a local provider."),
    "included_h": "What AC mold removal can include",
    "included": ["Opening the air handler and checking the coil, pan, fan and insulation", "Taking photos so you can see what was found", "Sealing vents and rooms before anything is disturbed", "Cleaning the coil, pan, blower and bare metal surfaces", "Removing wet or moldy fiberglass liner and flexible duct", "Clearing the condensate drain and checking its slope", "Cleaning moldy drywall or framing in the AC closet", "Finding the cause: humidity, sizing, leaks or missing insulation"],
    "process_h": "What happens during the job",
    "process": [
        ("System off", "The fan stays off so air does not carry debris to clean rooms."),
        ("Find out what it is", "Gray dust and mold can look alike. The EPA suggests having suspect growth confirmed before paying for duct work."),
        ("Protect the rooms", "Vents are covered and floors are sheeted. A HEPA vacuum collects loose material."),
        ("Clean metal, replace liner", "Hard surfaces can be scrubbed. Porous insulation that got wet comes out."),
        ("Fix the moisture", "An AC contractor may need to clear the drain, seal ducts, add insulation or correct the airflow."),
        ("Restart and watch", "Run the system and check the vents and the humidity for a few weeks.")],
    "sections": [
        ("When duct cleaning helps, and when it is a waste",
         f"""<p>Duct cleaning is not a routine need. The EPA says to think about it when there is {ext(U["epaducts"], "substantial visible mold growth inside hard ducts or on other parts of the system")}. Ask to see it, in person or in photos. If the cause is not fixed, the growth will be back.</p>
<p>Whole-house duct cleaning sold by phone or mail, with a low price and a surprise mold finding, is an old sales trick. Take the photo, pay for nothing on the spot and get a second view.</p>"""),
        ("Why moldy duct liner has to go",
         f"""<p>Many South Florida systems use fiberglass duct board or lined metal. Once it is wet or moldy, it cannot be cleaned well. The EPA and two industry groups {ext(U["epaducts"], "recommend replacing wet or moldy insulated duct material")}.</p>
<p>Fogging or coating the inside of a duct is not a shortcut. No biocide is registered with the EPA for fiberglass duct board or lined ducts. Sealants should never cover active mold or wet liner. If a quote relies on a spray, ask for the product label and where it says duct liner is allowed.</p>"""),
        ("Why AC mold is so common in Broward County",
         f"""<p>An AC coil pulls water from the air all day, most of the year. That water should drain outside. When it can't, the unit becomes the wettest place in the house.</p>
<ul><li><strong>Oversized systems.</strong> They cool the room fast, then stop before they dry the air.</li><li><strong>Fan set to On.</strong> It blows moisture off the coil and back into the rooms. Auto is usually the better setting.</li><li><strong>Very low thermostats.</strong> Cold vents sweat when humid air leaks in around them.</li><li><strong>Hot attics.</strong> Gaps in duct insulation let warm air reach cold metal. That can also start <a href="/services/attic-mold-removal/">mold in the attic</a>.</li><li><strong>Months of vacancy.</strong> A closed condo with the AC off can grow mold on every soft surface.</li></ul>
<p>If the air stays above 60 percent humidity with the AC running, the state health department says to {ext(U["doh"], "have the cooling system checked")} instead of just adding a dehumidifier.</p>"""),
        ("After a flood or roof leak",
         f"""<p>If water reached the air handler or ducts, leave the power off. Florida's storm guidance says a flooded system should be {ext(U["dohfacts"], "checked and cleaned by a professional with mold experience before you turn it on")}. Running it can spread mold to rooms that stayed dry. The wider cleanup is covered in <a href="/services/mold-after-water-damage/">mold removal after water damage</a>.</p>""")],
    "cta2": ("Told your ducts are full of mold?", "Get another opinion. Call to be connected with an independent local provider."),
    "cost_h": "What affects the cost of AC mold removal",
    "cost": [("Where the mold is", "a vent cover is a small job. A lined duct run is not."), ("Duct type", "bare metal can be cleaned, while duct board and flex are replaced."), ("Access", "attic runs and tight condo closets add labor."), ("The trades involved", "a mold remediator and an AC contractor may each send a bill."), ("Age of the unit", "on an old air handler, replacement can cost less than deep cleaning.")],
    "cost_note": "Ask for two separate lines on the quote: mold removal, and the AC repair that stops the moisture. Without the second, you may pay for the first twice.",
    "diy_h": "What you can do and what to leave alone",
    "diy_ok": ["Switch the fan to Auto and change the filter", "Wipe dust and light spotting off a removed metal vent cover", "Check the drain pan for standing water", "Track indoor humidity with a low-cost meter"],
    "diy_pro": ["Mold is inside the air handler or ducts", "The liner looks fuzzy, dark or damp", "Spots return on the ceiling around a vent", "Water keeps collecting at the unit", "Someone feels worse when the AC runs"],
    "legal_h": "Who is allowed to do this work in Florida",
    "legal": f"""<p>Two licenses can apply. Removing more than 10 square feet of mold falls under the {ext(U["s8411"], "state's mold remediation law")}. The same law says any part of the job that needs a contractor's license, such as opening or replacing AC equipment, must follow the contractor rules too.</p>
<p>Check both on the {ext(U["dbpr"], "DBPR license search")}. A mold remediator must also hold {ext(U["s8421"], "$1 million in liability insurance that covers mold claims")}.</p>
<p>In a condo, find out who owns the ducts and the drain before work starts. Equipment that serves only your unit is often yours to repair, while a shared drain riser usually belongs to the association. Your declaration has the answer.</p>""",
    "local": "Many Fort Lauderdale condos keep the air handler in a small closet beside a bedroom or bath. When the shared drain line backs up, water spreads under the wall and into the next room, so check the baseboards on both sides.",
    "cta3": ("AC off and the house warming up?", "Call now to be connected with a local provider and ask about timing."),
    "faqs": [
        ("Can I run the AC if I think it has mold?", "It is better not to. The EPA warns that a contaminated system can spread mold through the building. If it is dangerously hot, move to a cooler place while you arrange a visit."),
        ("Is the black dust on my vents mold?", "It may be dirt held by damp metal. Wipe one vent clean and watch it. Fast return, fuzz or a musty smell are better clues than color."),
        ("How often should ducts be cleaned?", "There is no fixed schedule. The EPA suggests cleaning only as needed, such as for visible mold, pests or heavy debris."),
        ("Will a UV light stop AC mold?", "It may limit growth on the coil surface it shines on. It does nothing for wet liner, leaks or a clogged drain, so treat it as an extra."),
        ("What humidity should I aim for?", "Keep it below 60 percent, and closer to 50 percent if the system can manage it. A meter in the main bedroom gives a fair reading."),
        ("Does insurance cover mold in the AC?", 'Slow drips and poor upkeep are often excluded. A sudden, covered leak may be treated differently, so read your policy. The <a href="/">main mold removal page</a> covers limits and deadlines.'),
    ],
    "sources": [S_DUCT, S_DOH, S_FACT, S_HOME, S_DEF, S_INS],
    "service_type": "HVAC mold removal",
    "about_thing": W_REM,
    "mentions": [("Air conditioning", "https://en.wikipedia.org/wiki/Air_conditioning"), ("Duct", "https://en.wikipedia.org/wiki/Duct_(flow)"), FTL],
}

BATH = {
    "slug": "bathroom-mold-removal",
    "related": ["black-mold-removal", "ac-mold-removal", "mold-after-water-damage"],
    "title": "Bathroom Mold Removal in Fort Lauderdale, FL | Mold Pros",
    "desc": f"Bathroom mold removal in Fort Lauderdale, FL: tell surface mildew from a hidden leak and know when to call. Call {PHONE_DISPLAY}.",
    "h1": "Bathroom Mold Removal in Fort Lauderdale, FL",
    "lead": "Some bathroom mold is a cleaning job. Some is the first sign of a leak inside the wall. This page helps you tell them apart, and one call connects you with an independent local provider.",
    "chips": ["Shower ceilings", "Grout & caulk", "Vanities & toilets", "Independent local providers"],
    "quick": "Bathroom mold removal in Fort Lauderdale starts with one question: is the water coming from steam or from a leak? Surface mold on tile, grout and paint can be cleaned and held back with better airflow. Mold that returns, or sits on soft drywall, usually needs the wall opened, dried and repaired.",
    "table_h": "Where the mold is tells you why",
    "table": {"head": ["Where it shows", "Usual cause", "What it needs"], "rows": [
        ["Ceiling above the shower", "Steam and a weak or missing fan", "Clean, dry and improve airflow"],
        ["Grout lines and caulk", "Water that sits after a shower", "Scrub, then replace old caulk"],
        ["Wall around the shower valve", "Leaking valve or pipe", "Plumber, then remediation"],
        ["Floor beside the tub or shower", "Failed pan, grout or door seal", "Open and dry the area under it"],
        ["Base of the toilet", "Worn seal under the toilet", "Reset the toilet and check the floor"],
        ["Inside the vanity", "Slow supply or drain leak", "Fix the leak and remove swollen panels"],
        ["Ceiling with no shower above it", "Leak from the unit or floor above", 'Treat it as <a href="/services/mold-after-water-damage/">water damage mold</a>']]},
    "art": art.BATH,
    "cta1": ("Bathroom wall soft or bubbling?", "Stop using that shower, then call to reach a local mold remediation provider."),
    "included_h": "What a bathroom mold job may cover",
    "included": ["Moisture readings on the walls, ceiling and floor", "A check of the fan, the duct and where the duct ends", "Plastic sheeting over the door and the vent", "Removal of moldy drywall, trim, vanity panels or subfloor", "Scrubbing and HEPA vacuuming of framing and tile backing", "Drying until the readings match a dry part of the home", "Notes for the plumber, tile setter or painter who follows"],
    "process_h": "From first look to dry wall",
    "process": [
        ("Rule out steam", "Run the fan, wipe the surfaces dry and watch for a week. Mold that stays away was likely a humidity problem."),
        ("Rule in a leak", "A meter reading behind the tile, or a stain on the other side of the wall, points to plumbing."),
        ("Repair the plumbing", "A plumber fixes the valve, drain or pan before anything is closed up."),
        ("Close off the room", "Bathrooms are small, so one sheet across the doorway often contains the work."),
        ("Take out and clean", "Wet drywall and swollen wood leave in bags. Tile and glass are cleaned in place."),
        ("Dry, then rebuild", "Moisture-resistant board, new caulk and a working fan help stop a repeat.")],
    "sections": [
        ("Mildew or mold: does the name matter?",
         """<p>Mildew is an everyday word for thin, flat mold on a surface. It wipes off tile and glass. Mold that has grown into drywall, wood or old caulk leaves a stain and a smell after you clean. The word matters less than the material underneath.</p>
<p>Press the wall gently with a thumb. A firm wall with spots on the paint is a good sign. A soft one is not, and scrubbing it will only make the paper wetter.</p>"""),
        ("Why paint and caulk keep failing",
         f"""<p>New caulk over old mold traps water and turns dark again in weeks. Cut the old bead out, dry the joint and then seal it. The same goes for paint. The EPA says {ext(U["epahome"], "not to paint or caulk over moldy surfaces")}, since the coating will likely peel.</p>
<p>Mold-resistant paint can help after the surface is clean and dry. It is the last step and will not rescue a damp wall.</p>"""),
        ("Fix the airflow in a humid city",
         f"""<p>Opening a window does not always help in Fort Lauderdale, because the air outside may be wetter than the air inside. A fan that vents outdoors is the better tool. The state health department advises {ext(U["doh"], "sending shower moisture outside and keeping carpet out of bathrooms")}.</p>
<ul class="checks"><li>Hold a tissue to the fan. If it does not stick, the fan or duct is weak.</li><li>Check that the duct ends outdoors. Some stop in the attic, which moves the mold upstairs.</li><li>Run the fan during the shower and for about 20 minutes after.</li><li>Leave the door and the shower curtain open so surfaces can dry.</li><li>Squeegee the tile. It takes half a minute and removes most of the water.</li></ul>
<p>Mold on the ceiling near the AC vent is a different case. See <a href="/services/ac-mold-removal/">AC and air duct mold removal</a>.</p>"""),
        ("Bathrooms in condos and rentals",
         f"""<p>In a condo, stains on a bathroom ceiling often start in the unit above. Tell the manager and the neighbor the same day, and follow the steps for <a href="/services/condo-mold-removal/">condo mold</a>. Under state law, the association's policy covers {ext(U["condo"], "the building as first installed, but not the tile, paint, cabinets or fixtures inside your unit")}.</p>
<p>In a rental, report leaks and a dead fan in writing. Landlords must follow the housing code or, where none applies, keep {ext(U["landlord"], "plumbing in reasonable working condition")}. Tenants are expected to use the fan and report damp early. For dark growth that keeps coming back, read about <a href="/services/black-mold-removal/">black mold removal</a>.</p>""")],
    "cta2": ("Same spot, third time this year?", "Repeat mold means water. Call to be connected with a provider who can look behind it."),
    "cost_h": "What a bathroom mold job depends on",
    "cost": [("Surface or structure", "cleaning a ceiling is minor. Opening a shower wall is not."), ("Tile", "matching old tile can cost more than the mold work."), ("The leak", "plumbing repair is a separate trade and bill."), ("The floor", "a wet subfloor may mean pulling the toilet, vanity or tub."), ("Shared walls", "condo rules may set work hours, permits and elevator use.")],
    "cost_note": "Ask whether the quote ends at bare, dry framing or includes new drywall, tile and paint. That single line explains most gaps between two prices.",
    "diy_h": "Bathroom mold you can handle",
    "diy_ok": ["Spots on tile, glass, tubs and sound paint", "Grout, with a stiff brush and detergent", "Swapping out moldy caulk once the joint is dry", "Washing or replacing the shower curtain and bath mats"],
    "diy_pro": ["Drywall is soft, swollen or crumbling", "Mold spreads across more than about 10 square feet", "The floor gives or tiles are loose", "There is a smell with no visible source", "Water is coming from another unit"],
    "legal_h": "Permits, licenses and small jobs",
    "legal": f"""<p>Most bathroom mold falls below the 10 square foot line, so Florida's {ext(U["s8411"], "mold licensing definitions")} may not apply. Skill still matters. Ask how the room will be sealed and what happens if the mold turns out to be larger behind the wall.</p>
<p>Replacing a small piece of drywall in a single-family home may be exempt from a city permit, but {ext(U["hb803"], "only outside flood hazard areas and only with written approval first")}. Moving pipes or adding a fan circuit is plumbing or electrical work with its own rules.</p>""",
    "local": "Beachside high-rises in Fort Lauderdale often stack bathrooms on a shared vent shaft. If several units on one line have weak fans, the fix may sit with the association and not inside your bathroom.",
    "cta3": ("Want someone to check behind the tile?", "Call to be connected with an independent local mold remediation provider."),
    "faqs": [
        ("Is bathroom mold dangerous?", "It can bother people with allergies or asthma, and it can rot walls and floors. A few spots on grout are a cleaning task. A large or returning patch deserves a closer look."),
        ("What kills mold on bathroom grout?", "Scrubbing with detergent removes it from hard surfaces, which matters more than killing it. If you use a bleach product, open the room to fresh air and never mix it with ammonia or other cleaners."),
        ("Why does mold grow on my bathroom ceiling?", "Warm steam rises and turns to water on the cooler ceiling. A weak fan leaves it wet. If the fan works well, check for a leak above."),
        ("Can I just replace the moldy drywall?", "Only after the leak is fixed and the framing is dry and clean. New board over wet studs will grow mold again."),
        ("How long should the bathroom fan run?", "About 20 minutes after a shower is a good habit. In very humid weather, run it longer or use a timer switch."),
        ("Is mold under the vanity a bigger problem?", "Often, yes. Cabinet bases hide slow leaks for months. Empty the cabinet, dry it and check the wall and floor behind it."),
    ],
    "sources": [S_HOME, S_BRIEF, S_DOH, S_DEF, S_CONDO, S_LAND, S_803],
    "service_type": "Bathroom mold removal",
    "about_thing": W_REM,
    "mentions": [("Bathroom", "https://en.wikipedia.org/wiki/Bathroom"), W_WATER, FTL],
}

WATER = {
    "slug": "mold-after-water-damage",
    "related": ["black-mold-removal", "ac-mold-removal", "bathroom-mold-removal"],
    "title": "Mold Removal After Water Damage | Fort Lauderdale, FL",
    "desc": f"Mold removal after water damage in Fort Lauderdale, FL: drying window, what to save and claim deadlines. Call {PHONE_DISPLAY}.",
    "h1": "Mold Removal After Water Damage in Fort Lauderdale, FL",
    "lead": "A burst pipe, roof leak or street flood can turn into mold within days. Stop the water, take photos and start drying. Then call to be connected with an independent local provider.",
    "chips": ["Pipe & appliance leaks", "Roof & window leaks", "Storm flooding", "Independent local providers"],
    "safety": '<p class="localnote"><strong>Before you step in:</strong> stay out of standing water if outlets, cords or the electrical panel may be wet. Turn the power off only if you can reach the panel safely and dry. Treat street flooding and sewage as contaminated, and keep children and pets away.</p>',
    "quick": "Mold removal after water damage in Fort Lauderdale is a race to dry, then a careful cleanup. The EPA advises drying wet materials within 24 to 48 hours. Past that point, expect to check behind walls and under floors, remove what stayed wet, clean the rest and record it all for your insurer.",
    "table_h": "Save it or remove it?",
    "table": {"head": ["Material", "Clean water, dried fast", "Dirty water, or wet for days"], "rows": [
        ["Drywall", "May be dried in place", "Cut out above the wet line"],
        ["Fiberglass or cellulose insulation", "Usually replaced", "Remove"],
        ["Carpet", "Sometimes saved", "Remove"],
        ["Carpet pad", "Usually replaced", "Remove"],
        ["Solid wood trim and framing", "Dry and clean", "Clean, dry and check for rot"],
        ["Pressed-wood cabinets", "Check for swelling", "Usually replaced"],
        ["Tile, concrete and block", "Clean and dry", "Clean, disinfect if sewage, dry fully"],
        ["AC unit and ducts", "Leave off and inspect", 'See <a href="/services/ac-mold-removal/">AC mold removal</a>']]},
    "art": art.WET,
    "cta1": ("Walls or floors still damp?", "Call to reach a local provider and say when the water started and where it went."),
    "included_h": "What the cleanup usually includes",
    "included": ["Finding the source and making sure it has stopped", "Moisture mapping of walls, floors, ceilings and cabinets", "Pulling baseboards and opening wet wall cavities", "Dehumidifiers and air movers, used once moldy areas are sealed", "Containment and HEPA filtration where growth has started", "Bagging and removal of ruined material", "Daily readings, photos and a list of what was removed"],
    "process_h": "What to do, in order",
    "process": [
        ("Stop the source", "Close the main valve, tarp the roof or wait for floodwater to drop."),
        ("Take photos before you touch anything", "Show the water line, each room and serial numbers on damaged appliances."),
        ("Tell your insurer", "Report it the same day if you can. Ask what they need to see before material is thrown away."),
        ("Remove water and wet items", "Lift rugs, open cabinets and move furniture off damp floors."),
        ("Dry hard and fast", "Run dehumidifiers and the AC, if the system stayed dry. Keep fans off any visible mold."),
        ("Check what you can't see", "Baseboards, insulation and the back of cabinets hold water after the surface feels dry."),
        ("Remove growth safely", "Once mold appears, the area is sealed before cutting starts.")],
    "sections": [
        ("The 24 to 48 hour window",
         f"""<p>The EPA's advice is to {ext(U["epabrief"], "dry wet materials within 24 to 48 hours")} to prevent mold in most cases. Florida's health department is stricter and says {ext(U["doh"], "24 hours for wet building materials and carpet")}. Heat and humidity here give mold a head start.</p>
<p>Missing the window does not mean the house is ruined. It means a quick wipe is no longer enough. Someone needs to look behind the surface. For stained walls and ceilings, see <a href="/services/drywall-ceiling-mold-removal/">drywall and ceiling mold removal</a>. For a shop or office, use the <a href="/services/commercial-mold-remediation/">commercial mold</a> plan.</p>"""),
        ("Clean leak, gray water or flood: why the source matters",
         f"""<p>Water from a supply pipe starts out clean. Washing machine and shower water carries soap and dirt. Street flooding and sewage carry germs and chemicals. The dirtier the water, the more has to be thrown out.</p>
<p>The EPA says to {ext(U["epahome"], "call a professional who has handled contaminated water")} when sewage or dirty water caused the damage. Time counts too, since clean water that sits in a wall for a week is no longer clean.</p>"""),
        ("What the 2023 flood taught Fort Lauderdale",
         f"""<p>On April 12, 2023, about a third of the city's average yearly rain {ext(U["flood23"], "came down in an eight-hour window")}.</p>
<p>If you bought or rented a ground-floor home since then, look for clues: new baseboards on one floor only, fresh paint up to a straight line, or a musty closet in the rainy season. Those spots may hide older growth. The dark patches are covered in <a href="/services/black-mold-removal/">black mold removal</a>.</p>"""),
        ("Drying equipment can spread mold",
         f"""<p>Air movers are great for wet, clean floors. Pointed at a moldy wall, they push spores into every room. If you can see growth, stop the fans and close the door. On larger jobs the EPA calls for {ext(U["epach3"], "a sealed area under negative pressure with a HEPA-filtered fan")}.</p>
<p>Ask the provider to show you the plan: which parts are dried first, which are sealed first, and who decides when it is dry.</p>""")],
    "cta2": ("Water came from outside or a drain?", "Keep out of it and call to be connected with a local provider."),
    "cost_h": "What drives the cost after water damage",
    "cost": [("Days wet", "every extra day adds material to the removal list."), ("Water type", "sewage or floodwater means more disposal and cleaning."), ("Rooms and floors", "water that ran downstairs or into the next unit widens the job."), ("Drying time", "equipment is often billed per day, so ask for the daily rate."), ("Repairs", "drywall, floors and cabinets are usually priced apart from the mold work.")],
    "cost_note": "Keep damaged samples, receipts and daily moisture logs. They support your claim and help you compare one contractor's scope with another's.",
    "diy_h": "What you can do before help arrives",
    "diy_ok": ["Mop, blot and wet-vac clean water once the power is safe", "Lift furniture onto blocks or foil", "Open closets, drawers and cabinet doors", "Empty and clean the dehumidifier bucket often"],
    "diy_pro": ["Water sat for more than two days", "It came from a sewer, canal or street", "You see growth or smell must behind a wall", "Ceilings sag or floors buckle", "The leak crossed into another unit"],
    "legal_h": "Insurance rules and deadlines in Florida",
    "legal": f"""<p><strong>Deadlines.</strong> You have {ext(U["claims"], "one year from the date of loss to report a new or reopened claim, and 18 months for a supplemental claim")}. For a hurricane, the clock starts at landfall. Waiting hurts even within that window, because insurers expect you to limit the damage.</p>
<p><strong>Mold limits.</strong> Policies often cap mold. A Citizens comparison form shows {ext(U["citizens"], "$10,000 for fungi, wet or dry rot, or bacteria")}. Repeated leaks and poor upkeep are common exclusions.</p>
<p><strong>Flood policies.</strong> The national flood program says its policies {ext(U["nfip"], "will not cover damage from mold")}, although there may be exceptions if you could not reach the property. Start drying as soon as it is safe, and keep proof.</p>
<p>Do not sign away claim rights in a rush. Read any work authorization in full, and ask your insurer, agent or a lawyer if a form is unclear.</p>""",
    "local": 'Ground-floor homes near the New River, Tarpon River and the city\'s canals sit low, and drains can back up during heavy rain at high tide. After a storm, check garages, AC closets and the backs of ground-floor cabinets first. Tide and canal problems are covered for <a href="/locations/hollywood/">Hollywood</a> and <a href="/locations/pompano-beach/">Pompano Beach</a>.',
    "cta3": ("Past the 48 hour mark?", "Call to be connected with a provider who can check behind walls and under floors."),
    "faqs": [
        ("How fast does mold grow after a leak?", "It can start within a day or two on wet drywall or carpet. You may not see it for a week or more, so act on moisture and not on stains."),
        ("Is it too late if my wall was wet last week?", "No, but it needs checking. Have the moisture measured and the cavity opened if the reading is high. Painting over it will trap the problem."),
        ("Will a dehumidifier get rid of mold?", "It dries the air and slows growth. It does not remove mold that is already there."),
        ("Should I throw things out before the adjuster comes?", "Photograph everything first and keep samples if you can. Move soaked, smelly items outside if they are a health risk, and tell your insurer what you did and why."),
        ("Do I need a water damage company or a mold remediator?", "If it is still wet with no growth, drying comes first. If you see or smell mold, ask for a provider with a Florida mold remediator license. Some firms do both."),
        ("My upstairs neighbor's leak caused the mold. Who pays?", "It depends on the cause, your condo documents and each policy. Report it to your own insurer and the association in writing right away, then let them sort out who is responsible."),
    ],
    "sources": [S_BRIEF, S_HOME, S_CH3, S_DOH, S_CLAIM, S_CIT, S_NFIP, S_FLOOD],
    "service_type": "Mold remediation after water damage",
    "about_thing": W_REM,
    "mentions": [W_WATER, ("Flood", "https://en.wikipedia.org/wiki/Flood"), FTL],
}

PAGES = [BLACK, AC, BATH, WATER]
