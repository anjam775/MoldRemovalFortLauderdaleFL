from common import *  # noqa: F401,F403
import art

URL = "/"
TITLE = "Mold Removal Fort Lauderdale, FL | Lauderdale Mold Pros"
DESC = ("Mold removal and remediation in Fort Lauderdale, FL for walls, bathrooms, AC systems and water damage. "
        f"Call {PHONE_DISPLAY} to reach a local provider.")

FAQS = [
    ("What is the difference between mold removal and mold remediation?",
     "People use both words for the same job. Remediation is the wider term. It means fixing the water problem, containing "
     "the area, taking out moldy material, cleaning what is left and drying it. Wiping a wall is not remediation, because "
     "the cause is still there."),
    ("Do I need a mold test before removal?",
     "Usually not, if you can see the mold. The EPA says sampling is unnecessary in most cases of visible growth, and the "
     "Florida Department of Health does not recommend testing to find out what kind it is. An assessment helps when mold is "
     "hidden, when a claim or sale is involved, or to check the finished work."),
    ("Does a mold remediator need a license in Florida?",
     "Yes. Florida licenses the individual who does the work when the mold covers more than 10 square feet. Ask for the "
     "license number and look it up on the DBPR site before you sign."),
    ("Can the same company test for mold and remove it?",
     "Not on the same building within 12 months, with a narrow exception for certain state-licensed contractors. The rule "
     "keeps the person who finds the problem from profiting on the cleanup."),
    ("Can I clean mold myself?",
     "A patch under about 10 square feet on a hard surface is usually a homeowner job. Call for help if the area is larger, the "
     "water was dirty, mold is in the AC, or anyone at home has asthma, lung disease or a weak immune system."),
    ("Does homeowners insurance cover mold in Florida?",
     "Sometimes, and often with a low cap. It normally depends on whether a covered event, such as a burst pipe, caused the "
     "mold. Read the fungi or mold section of your policy and report the loss quickly."),
    ("How long does mold removal take?",
     "It depends on the size, how wet the materials are and how much must be rebuilt. Drying often takes longer than the "
     "removal itself. Ask for a written schedule that lists containment, removal, drying and repair as separate steps."),
    ("Which areas around Fort Lauderdale are covered?",
     f"Requests are connected with providers for Fort Lauderdale ZIP codes {ZIPS}. Nearby cities include Wilton Manors, Oakland Park, "
     "Pompano Beach, Hollywood, Dania Beach, Plantation and Davie."),
]

SOURCES = [
    ("Florida Statutes § 468.8411: mold definitions", U["s8411"]),
    ("Florida Statutes § 468.8419: prohibitions for assessors and remediators", U["s8419"]),
    ("Florida Statutes § 468.8421: insurance for mold professionals", U["s8421"]),
    ("Florida Statutes § 468.8422: written contracts", U["s8422"]),
    ("Florida Statutes § 627.70132: notice of property insurance claims", U["claims"]),
    ("Florida DBPR: mold-related services FAQs", U["dbprfaq"]),
    ("Florida Department of Health: indoor mold and your health", U["doh"]),
    ("U.S. EPA: mold cleanup in your home", U["epahome"]),
    ("U.S. EPA: mold remediation guide, chapter 3", U["epach3"]),
    ("U.S. EPA: a brief guide to mold, moisture and your home", U["epabrief"]),
    ("CDC: about mold and health", U["cdc"]),
    ("Broward County: April 12, 2023 flooding", U["flood23"]),
    ("City of Fort Lauderdale: House Bill 803 permit guide", U["hb803"]),
    ("Citizens Property Insurance: HO-3 coverage comparison form (PDF)", U["citizens"]),
]


def body():
    svc_cards = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in Fort Lauderdale</span></a>'
        for s, n, d in SERVICES)
    areas = (f"<li>Fort Lauderdale ({ZIPS})</li>"
             + "".join(f'<li><a href="/locations/{s}/">Mold removal in {esc(n)}</a></li>' for s, n, _ in LOCATIONS)
             + "".join(f"<li>{esc(n)}</li>" for n in OTHER_AREAS))
    sources = "".join(f'<li><a href="{u}" rel="noopener">{esc(t)}</a></li>' for t, u in SOURCES)
    return f"""
<section class="hero"><div class="wrap grid">
<div>
<h1>Mold Removal in Fort Lauderdale, FL</h1>
<p class="lead">Musty smell, dark spots or a wall that got wet? One call connects you with an independent local mold remediation provider serving Fort Lauderdale and Broward County.</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips"><li>Fort Lauderdale &amp; Broward County</li><li>Homes, condos &amp; rentals</li><li>Walls, bathrooms, AC &amp; water damage</li><li>Independent local providers</li></ul>
</div>
<div>{art.HERO}</div>
</div></section>

<div class="wrap content">
<p class="answer"><strong>Mold removal in Fort Lauderdale</strong> means finding the water, sealing off the area, taking out moldy material and drying what stays. Florida requires a licensed remediator once mold covers more than 10 square feet. {BRAND} is a referral service that connects your call or request with an independent local provider.</p>

<h2>What are you seeing or smelling?</h2>
<p>Match your clue to a likely source. Mold is always a water problem first.</p>
<div class="tablewrap"><table>
<thead><tr><th scope="col">What you notice</th><th scope="col">Likely source</th><th scope="col">Good first step</th></tr></thead>
<tbody>
<tr><td>Musty smell, but nothing to see</td><td>Damp drywall, cabinet base, carpet pad or AC</td><td>Check under sinks and around the AC closet</td></tr>
<tr><td><a href="/services/black-mold-removal/">Dark green or black patches</a></td><td>Material that stayed wet for days or longer</td><td>Leave it alone and measure the area</td></tr>
<tr><td><a href="/services/ac-mold-removal/">Black specks around an AC vent</a></td><td>Condensation, a dirty coil or damp duct liner</td><td>Turn the system off</td></tr>
<tr><td><a href="/services/bathroom-mold-removal/">Spots on a shower ceiling</a></td><td>Steam with weak airflow</td><td>Run the fan and clean hard surfaces</td></tr>
<tr><td><a href="/services/drywall-ceiling-mold-removal/">Soft wall or bubbling paint</a></td><td>Pipe, window or roof leak behind it</td><td>Shut off the water if a pipe is leaking</td></tr>
<tr><td><a href="/services/mold-after-water-damage/">Stains after a storm or leak</a></td><td>Wet insulation, drywall or flooring</td><td>Take photos and start drying</td></tr>
<tr><td><a href="/services/closet-furniture-mold-removal/">Fuzzy growth on shoes or furniture</a></td><td>High humidity in a closed home</td><td>Lower the humidity below 60%</td></tr>
</tbody></table></div>
{cta_box("Found mold and not sure how far it goes?", "Call to reach a local provider and describe what you see, where it is and what got wet.")}

<h2>How mold remediation in Fort Lauderdale works</h2>
<p>Good remediation follows the same order every time. If a quote skips the first or last step, ask why.</p>
<ol class="steps">
<li><strong>Stop the water.</strong> A leak, roof gap or humidity problem gets fixed first. Otherwise the mold returns.</li>
<li><strong>Set the scope.</strong> The provider maps what is wet and moldy, then lists it in writing. On larger jobs, a separate licensed assessor may write this plan.</li>
<li><strong>Contain the area.</strong> The EPA describes {ext(U["epach3"], "one layer of plastic sheeting for about 10 to 100 square feet, and two layers with an airlock above that")}.</li>
<li><strong>Filter the air.</strong> A HEPA fan pulls air out of the sealed space so spores do not drift into clean rooms.</li>
<li><strong>Remove what cannot be cleaned.</strong> Moldy drywall, insulation, carpet and ceiling tile are usually bagged and taken out.</li>
<li><strong>Clean what stays.</strong> Studs, concrete, tile and metal are scrubbed, HEPA vacuumed and wiped down.</li>
<li><strong>Dry, then check.</strong> No visible mold, no damp readings and no musty smell should remain before walls are closed.</li>
</ol>
{art.CONTAIN}

<h2>Florida mold law: what to check before you hire</h2>
<p>Many mold websites skip this part. Florida is stricter than most states, and the rules protect you.</p>
<ul>
<li><strong>The person holds the license, not the company.</strong> The state says {ext(U["dbprfaq"], "only individuals are licensed for mold work")}. Ask who will be in charge at your home.</li>
<li><strong>The 10 square foot line.</strong> State law defines {ext(U["s8411"], "assessment and remediation as work on mold greater than 10 square feet")}. That is a patch of roughly 3 feet by 3 feet.</li>
<li><strong>Testing and removal are kept apart.</strong> A remediator {ext(U["s8419"], "may not assess a building it remediated in the past 12 months")}, and an assessor may not remediate one it assessed. Some state-licensed contractors are exempt.</li>
<li><strong>Insurance.</strong> Remediators must carry {ext(U["s8421"], "at least $1 million in liability cover that includes mold claims")}. Ask for the certificate.</li>
<li><strong>A signed contract.</strong> Mold work must be covered by {ext(U["s8422"], "a written agreement that both sides sign")}.</li>
</ul>
<p>You can verify any license on the {ext(U["dbpr"], "Florida DBPR license search")}. It takes about a minute. This page does not offer mold testing, because that is a separate licensed role.</p>

<h2>Should you test before removing mold?</h2>
<p>If you can see it, you can usually skip the test. No federal limit exists for mold in the air, so the EPA notes that {ext(U["epatest"], "a sample cannot show whether a home passes a standard")}. The {ext(U["doh"], "Florida Department of Health does not recommend testing")} to learn whether you have a problem or which type it is.</p>
<p>An independent assessor can still be worth it when:</p>
<ul class="checks">
<li>You smell mold but cannot find it</li>
<li>A sale, lease or insurance claim depends on a written report</li>
<li>The job is large and you want an outside plan and a final check</li>
<li>A landlord, condo board and owner disagree about the cause</li>
</ul>

<h2>Why Fort Lauderdale homes get mold</h2>
<p>Fort Lauderdale had {ext(U["census"], "182,760 residents in the 2020 Census")} and calls itself the Venice of America for its {ext(U["city"], "165 miles of inland waterways")}. Warm water, wet air and heavy rain shape the mold problems here.</p>
<ul>
<li><strong>Humidity that rarely lets up.</strong> When the AC is off or too large for the space, indoor air stays damp. The state advises keeping {ext(U["doh"], "indoor humidity below 60%")}.</li>
<li><strong>Sudden floods.</strong> On April 12, 2023, {ext(U["flood23"], "25.91 inches of rain were reported at the airport")}, a state record. Homes that were not fully dried can still hide growth behind baseboards.</li>
<li><strong>Homes left closed.</strong> Seasonal owners who raise the thermostat or shut the AC off may return to mold on walls, <a href="/services/closet-furniture-mold-removal/">clothes and furniture</a>.</li>
<li><strong>Stacked living.</strong> In condos, water from one unit often shows up in another. The source may be a floor or two above the stain.</li>
<li><strong>Flat and tile roofs.</strong> Small roof leaks can soak a ceiling for weeks before a stain appears. Homes with an attic should check for <a href="/services/attic-mold-removal/">attic mold</a> after big storms.</li>
</ul>
{cta_box("Mold came back after you cleaned it?", "That usually means water is still getting in. Call to be connected with a local remediation provider.")}

<h2>Mold services in Fort Lauderdale</h2>
<p>Each page covers one problem in depth: what causes it, how it is handled and what to ask.</p>
<div class="cards">{svc_cards}</div>
<p>Not sure which one fits? The <a href="/services/">mold services guide</a> helps you choose.</p>

<h2>Condos, rentals and who pays</h2>
<h3>Condo owners</h3>
<p>Florida law splits the building between the association and you. The association insures {ext(U["condo"], "the property as originally installed, while owners cover floor, wall and ceiling coverings, cabinets, appliances and personal items")}. Unfinished drywall often falls on the association side, and paint or tile on yours. Report a leak to the manager in writing the same day, since the source may be in a shared pipe. The <a href="/services/condo-mold-removal/">condo mold removal</a> page covers access, repairs and board rules.</p>
<h3>Renters and landlords</h3>
<p>Florida's rental law does not mention mold by name. It does require landlords to {ext(U["landlord"], "follow housing codes or keep roofs, windows and plumbing in good repair")}. Send dated photos and a written notice. A tenant who causes the damp is treated differently.</p>
<h3>Businesses</h3>
<p>Shops, offices and rental buildings need staff notices, phased work and good records. Start with <a href="/services/commercial-mold-remediation/">commercial mold remediation</a>.</p>
<h3>Insurance</h3>
<p>Mold cover is often capped. The comparison form from Citizens, the state-backed insurer, lists {ext(U["citizens"], "a $10,000 limit for fungi, rot and bacteria")} on its standard homeowners policy. Your limit may differ. Tell your insurer soon: Florida gives you {ext(U["claims"], "one year from the date of loss for a new claim and 18 months for a supplemental one")}.</p>

<h2>What affects the cost of mold removal</h2>
<p>No honest site can price your job without seeing it. These factors move the number most:</p>
<ul>
<li><strong>Size:</strong> crossing from a small patch to a whole wall changes the containment and labor needed.</li>
<li><strong>Location:</strong> an open wall is simple. An attic, a tight AC closet or a high-rise unit takes longer.</li>
<li><strong>Material:</strong> tile and metal can be cleaned. Drywall, carpet pad and fiberglass liner are usually replaced.</li>
<li><strong>Moisture:</strong> more drying days mean more equipment and more visits.</li>
<li><strong>Rebuild:</strong> new drywall, paint and cabinets may be a separate contract.</li>
<li><strong>Outside checks:</strong> an independent assessor bills on its own.</li>
</ul>
<p>Get at least two written scopes that list the rooms, square footage, containment, disposal and drying plan. A price with no scope tells you little.</p>

<h2>Do you need a permit for the repairs?</h2>
<p>Often, yes. Since July 1, 2026, some small cosmetic jobs on single-family homes may skip a building permit when the work is valued under $7,500. Minor drywall repair can qualify, but {ext(U["hb803"], "not on property that is partly or fully in a flood hazard area")}. That rules out many homes near the canals and the beach. Condos and commercial buildings are left out too.</p>
<p>The break is not automatic. You need the city's written approval before work starts. Plumbing, electrical and AC work follow their own rules.</p>

<h2>Mold and your health</h2>
<p>Mold affects people differently. The CDC lists {ext(U["cdc"], "a stuffy nose, sore throat, coughing, burning eyes and skin rash")}, and says some people feel nothing at all. People with asthma, allergies, lung disease or weak immune systems face more risk. Talk to a doctor about symptoms. A mold company cannot diagnose you.</p>
<h3>Small patch? Clean it safely</h3>
<p>The EPA says a moldy area {ext(U["epahome"], "under about 10 square feet can often be handled by the homeowner")}. Wear gloves, goggles and an N95 mask. Scrub hard surfaces with detergent and water, then dry them fully. Never mix bleach with ammonia, and do not paint over mold, because the paint is likely to peel.</p>

<h2>Areas served around Fort Lauderdale</h2>
<p>Mold has different causes a few miles apart. <a href="/locations/pompano-beach/">Pompano Beach</a> takes canal water from upstream storms, while <a href="/locations/hollywood/">Hollywood</a> deals with king tides. <a href="/locations/wilton-manors/">Wilton Manors</a> has leaks at old additions, and much of <a href="/locations/oakland-park/">Oakland Park</a> is mapped as flood-prone. In <a href="/locations/lauderdale-by-the-sea/">Lauderdale-by-the-Sea</a>, the usual culprit is a closed-up condo. See <a href="/locations/">all areas served</a>.</p>
<ul class="areas">{areas}</ul>

{faq_html(FAQS, "Mold removal questions")}

<section class="sources"><h2>Sources</h2><ul>{sources}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. This page is general information, not medical, legal or insurance advice. Read the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>
"""


def schema():
    about = [{"@id": BIZ_ID}, thing("Mold remediation", "https://en.wikipedia.org/wiki/Mold_growth,_assessment,_and_remediation")]
    mentions = [thing("Fort Lauderdale, Florida", "https://en.wikipedia.org/wiki/Fort_Lauderdale,_Florida"),
                thing("Broward County, Florida", "https://en.wikipedia.org/wiki/Broward_County,_Florida"),
                thing("HEPA", "https://en.wikipedia.org/wiki/HEPA"),
                thing("Water damage", "https://en.wikipedia.org/wiki/Water_damage")]
    svc = {"@type": "Service", "@id": DOMAIN + "/#service", "name": "Mold Removal in Fort Lauderdale, FL",
           "serviceType": "Mold remediation", "provider": {"@id": BIZ_ID}, "areaServed": area_nodes(), "url": DOMAIN + "/"}
    return [org_node(), website_node(), business_node(), svc,
            webpage_node(URL, TITLE, DESC, about=about, mentions=mentions, citation=[u for _, u in SOURCES]),
            faq_node(URL, FAQS)]
