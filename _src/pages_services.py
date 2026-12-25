"""Service page renderer (criteria Part 4 blueprint). Page data lives in services_data.py."""
from common import *  # noqa: F401,F403

SVC = {s: (n, d) for s, n, d in SERVICES}


def table(t):
    th = "".join(f'<th scope="col">{esc(h)}</th>' for h in t["head"])
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in t["rows"])
    return f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def render(p):
    url = f"/services/{p['slug']}/"
    name = SVC[p["slug"]][0]
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)  # noqa: E731
    steps = "".join(f"<li><strong>{esc(a)}.</strong> {b}</li>" for a, b in p["process"])
    gaps = ""
    for i, (h, b) in enumerate(p["sections"]):
        gaps += f"<h2>{esc(h)}</h2>{b}"
        if i == 1:
            gaps += cta_box(*p["cta2"])
    cost = "".join(f"<li><strong>{esc(a)}:</strong> {b}</li>" for a, b in p["cost"])
    related = "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in Fort Lauderdale</span></a>'
        for s, n, d in SERVICES if s in p["related"])
    h = f"""
<section class="hero svc"><div class="wrap">
<h1>{esc(p['h1'])}</h1>
<p class="lead">{p['lead']}</p>
<p>{tel_link()} <a class="btn alt" href="/contact/">Send a request</a></p>
<ul class="chips">{li(esc(c) for c in p['chips'])}</ul>
</div></section>
<div class="wrap content">
{p.get('safety', '')}
<p class="answer"><strong>Quick answer:</strong> {p['quick']}</p>
<h2>{esc(p['table_h'])}</h2>
{table(p['table'])}
{p.get('art', '')}
{cta_box(*p['cta1'])}
<h2>{esc(p['included_h'])}</h2>
<ul class="checks">{li(p['included'])}</ul>
<h2>{esc(p['process_h'])}</h2>
<ol class="steps">{steps}</ol>
{gaps}
<h2>{esc(p['cost_h'])}</h2>
<ul>{cost}</ul>
<p>{p['cost_note']}</p>
<h2>{esc(p['diy_h'])}</h2>
<div class="two"><div><h3>Safe for most homeowners</h3><ul class="checks">{li(p['diy_ok'])}</ul></div>
<div><h3>Call a provider when</h3><ul class="checks">{li(p['diy_pro'])}</ul></div></div>
<h2>{esc(p['legal_h'])}</h2>
{p['legal']}
<p class="localnote"><strong>Local note:</strong> {p['local']}</p>
{cta_box(*p['cta3'])}
{faq_html(p['faqs'], name + ' questions')}
<section class="sources"><h2>Sources</h2><ul>{li(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in p['sources'])}</ul>
<p class="reviewed">Last reviewed {LAST_REVIEWED}. General information only. See the <a href="/editorial-policy/">editorial policy</a>.</p></section>
<h2>Related mold services</h2>
<div class="cards"><a class="card" href="/"><h3>AC Repair</h3><p>Symptoms, common repairs and what they involve.</p><span class="more">AC repair in Fort Lauderdale</span></a>{related}</div>
<h2>{esc(name)} near you</h2>
<ul class="pills">{"".join(f"<li>{esc(n)}</li>" for n in [CITY] + NEARBY)}</ul>
</div>"""
    service_node = {
        "@type": "Service", "@id": DOMAIN + url + "#service", "name": p["h1"], "serviceType": p["service_type"],
        "description": strip_tags(p["quick"]), "url": DOMAIN + url, "provider": {"@id": BIZ_ID},
        "areaServed": area_nodes(),
        "availableChannel": {"@type": "ServiceChannel", "servicePhone": {"@type": "ContactPoint", "telephone": PHONE_TEL,
                                                                          "contactType": "customer service"},
                             "serviceUrl": DOMAIN + "/contact/"},
    }
    nodes = [org_node(), website_node(), business_node(),
             webpage_node(url, p["title"], p["desc"], about=[{"@id": BIZ_ID}, thing(*p["about_thing"])],
                          mentions=[thing(*m) for m in p["mentions"]], citation=[u for _, u in p["sources"]]),
             service_node, faq_node(url, p["faqs"])]
    return dict(url=url, title=p["title"], description=p["desc"], h_body=h, schema_nodes=nodes,
                trail=[("Services", "/services/"), (name, url)])
