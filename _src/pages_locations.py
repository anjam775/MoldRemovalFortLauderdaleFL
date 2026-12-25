"""Location pages and the locations hub (criteria Part 5 blueprint). Data in locations_data.py."""
from common import *  # noqa: F401,F403

LOC = {s: (n, z) for s, n, z in LOCATIONS}


def render(p):
    url = f"/locations/{p['slug']}/"
    name, _ = LOC[p["slug"]]
    p = {**p, "desc": f"{p['desc']} Call {PHONE_DISPLAY}."}
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)  # noqa: E731
    th = "".join(f'<th scope="col">{h}</th>' for h in ("Problem", "Where it shows up", "What helps"))
    tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in p["problems"])
    why = "".join(f"<h3>{esc(h)}</h3><p>{b}</p>" for h, b in p["why"])
    svc = "".join(f'<li><a href="/services/{s}/">{esc(n)}</a></li>' for s, n, _ in SERVICES)
    near = "".join(f'<li><a href="/locations/{s}/">Mold removal in {esc(LOC[s][0])}</a></li>' for s in p["nearby"])
    h = f"""
<section class="hero svc"><div class="wrap">
<h1>{esc(p['h1'])}</h1>
<p class="lead">{p['lead']}</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips">{li(esc(c) for c in p['chips'])}</ul>
</div></section>
<div class="wrap content">
<p class="answer"><strong>Quick answer:</strong> {p['quick']}</p>
<h2>{esc(p['why_h'])}</h2>
{p['why_intro']}
{why}
<h2>Common mold problems in {esc(p['short'])}</h2>
<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>
<h2>{esc(p['tips_h'])}</h2>
<ul class="checks">{li(p['tips'])}</ul>
<h2>{esc(p['topic_h'])}</h2>
{p['topic']}
{cta_box(*p['cta'])}
{faq_html(p['faqs'], 'Mold questions in ' + p['short'])}
<h2>Mold services in {esc(p['short'])}</h2>
<p>For the basics, see <a href="/">Fort Lauderdale mold removal</a>.</p>
<ul class="pills">{svc}</ul>
<h2>Nearby areas covered</h2>
<p>{p['near_text']}</p>
<ul class="pills">{near}<li><a href="/locations/">All areas served</a></li></ul>
<section class="sources"><h2>Sources</h2><ul>{li(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in p['sources'])}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. Check local rules. See the <a href="/editorial-policy/">editorial policy</a>.</p></section>
</div>"""
    node = {"@type": "Service", "@id": DOMAIN + url + "#service", "name": p["h1"],
            "serviceType": "Mold remediation", "description": strip_tags(p["quick"]), "url": DOMAIN + url,
            "provider": {"@id": BIZ_ID}, "areaServed": p["place"],
            "availableChannel": {"@type": "ServiceChannel", "servicePhone": {
                "@type": "ContactPoint", "telephone": PHONE_TEL, "contactType": "customer service"},
                "serviceUrl": DOMAIN + "/contact/"}}
    about = [{"@id": BIZ_ID}, thing("Mold remediation", "https://en.wikipedia.org/wiki/Mold_growth,_assessment,_and_remediation")]
    nodes = [org_node(), website_node(), business_node(),
             webpage_node(url, p["title"], p["desc"], about=about, mentions=[thing(*m) for m in p["mentions"]],
                          citation=[u for _, u in p["sources"]]), node, faq_node(url, p["faqs"])]
    return dict(url=url, title=p["title"], description=p["desc"], h_body=h, schema_nodes=nodes,
                trail=[("Locations", "/locations/"), (name, url)])


def hub(pages):
    url = "/locations/"
    title = "Mold Removal Areas Near Fort Lauderdale | Mold Pros"
    desc = ("Mold removal areas near Fort Lauderdale, FL: Pompano Beach, Hollywood, Wilton Manors, Oakland Park and "
            "Lauderdale-by-the-Sea.")
    cardtext = {p["slug"]: p["card"] for p in pages}
    cards = "".join(
        f'<a class="card" href="/locations/{s}/"><h3>{esc(n)}</h3><p>{esc(cardtext[s])}</p><span class="more">Mold removal in {esc(n)}</span></a>'
        for s, n, z in LOCATIONS)
    rows = [
        ('<a href="/">Fort Lauderdale</a>', "City of Fort Lauderdale", "Canals, condo towers and sudden floods"),
        ('<a href="/locations/pompano-beach/">Pompano Beach</a>', "City of Pompano Beach", "Canal water from upstream storms"),
        ('<a href="/locations/hollywood/">Hollywood</a>', "City of Hollywood", "King tides near the coast, old pipes inland"),
        ('<a href="/locations/wilton-manors/">Wilton Manors</a>', "City of Wilton Manors", "Additions and enclosed porches"),
        ('<a href="/locations/oakland-park/">Oakland Park</a>', "City of Oakland Park", "Flood-zone streets and 1950s drains"),
        ('<a href="/locations/lauderdale-by-the-sea/">Lauderdale-by-the-Sea</a>', "Town of Lauderdale-by-the-Sea", "Closed-up condos and sliding doors")]
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    zips = "".join(f"<li><strong>{esc(n)}:</strong> {esc(z)}</li>" for n, z in [(CITY, ZIPS)] + [(n, z) for _, n, z in LOCATIONS])
    inner = f"""<p class="lead">Calls and requests are connected with independent local mold remediation providers in Fort Lauderdale and the cities around it. Pick your area to see what causes mold there most often.</p>
<h2>Mold removal near Fort Lauderdale: areas served</h2>
<div class="cards">{cards}</div>
<h2>How the areas differ</h2>
<p>Each city runs its own building office, so the right permit desk depends on your exact address. A Fort Lauderdale mailing address does not always mean you live inside Fort Lauderdale. The {ext("https://web.bcpa.net/", "Broward County Property Appraiser")} shows which city a home is in.</p>
<div class="tablewrap"><table><thead><tr><th scope="col">Area</th><th scope="col">Who handles permits</th><th scope="col">What stands out</th></tr></thead><tbody>{tr}</tbody></table></div>
<h2>What is the same everywhere in Broward County</h2>
<ul class="checks">
<li>Florida's mold license law applies above {ext(U["s8411"], "10 square feet of growth")}, whichever city you are in.</li>
<li>New property claims must be reported {ext(U["claims"], "within one year of the date of loss")}.</li>
<li>The state's permit break for small home repairs {ext("https://flsenate.gov/Committees/BillSummaries/2026/html/803", "does not reach flood hazard areas")}.</li>
<li>Indoor humidity should stay {ext(U["doh"], "below 60 percent")}.</li>
</ul>
<h2>ZIP codes</h2>
<ul>{zips}</ul>
<p>Requests from {", ".join(OTHER_AREAS[:-1])} and {OTHER_AREAS[-1]} are welcome too. Compare problems and next steps on the <a href="/services/">mold services</a> page.</p>
{cta_box("Not sure if your street is covered?", "Call with your ZIP code. Your call is connected with a local provider where one is available.")}"""
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{DOMAIN}/locations/{s}/", "name": n}
             for i, (s, n, _) in enumerate(LOCATIONS)]
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type="CollectionPage"),
             {"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}]
    return dict(url=url, title=title, description=desc, trail=[("Locations", url)], schema_nodes=nodes,
                h_body=f'<div class="wrap content"><h1>Mold Removal Areas Near Fort Lauderdale, FL</h1>{inner}</div>')
