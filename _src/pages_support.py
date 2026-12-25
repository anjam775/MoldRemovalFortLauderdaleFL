"""Services hub, about, contact, trust and legal pages, thank-you and 404."""
from common import *  # noqa: F401,F403

SITE_HOST = "moldremovalfortlauderdalefl.us"


def simple(url, title, desc, h1, inner, trail, page_type="WebPage", extra_nodes=None, robots="index,follow"):
    nodes = [org_node(), website_node(), webpage_node(url, title, desc, page_type=page_type)]
    nodes += extra_nodes or []
    return dict(url=url, title=title, description=desc, trail=trail, robots=robots,
                h_body=f'<div class="wrap content narrow"><h1>{esc(h1)}</h1>{inner}</div>',
                schema_nodes=nodes)


# ---------------- Services hub ----------------
def services_hub():
    url = "/services/"
    title = "Mold Removal Services in Fort Lauderdale, FL"
    desc = ("Mold removal services in Fort Lauderdale, FL: walls, AC, bathrooms, attics, closets, condos and "
            "businesses. Find the right page.")
    cards = '<a class="card" href="/"><h3>Mold Removal</h3><p>How remediation works, Florida rules, cost factors and insurance.</p><span class="more">Mold removal in Fort Lauderdale</span></a>' + "".join(
        f'<a class="card" href="/services/{s}/"><h3>{esc(n)}</h3><p>{esc(d)}</p><span class="more">{esc(n)} in Fort Lauderdale</span></a>'
        for s, n, d in SERVICES)
    inner = f"""<p class="lead">Each page below covers one kind of mold problem in Fort Lauderdale and nearby Broward County cities. Calls and requests are connected with independent local providers.</p>
<h2>Mold remediation services in Fort Lauderdale, FL</h2>
<div class="cards">{cards}</div>
<h2>Which page do you need?</h2>
<ul class="checks">
<li><strong>A dark patch on drywall, a closet wall or a ceiling:</strong> read <a href="/services/black-mold-removal/">black mold removal</a>.</li>
<li><strong>Specks around a vent, or a smell when the AC starts:</strong> switch it off and see <a href="/services/ac-mold-removal/">AC and air duct mold removal</a>.</li>
<li><strong>Spots in the shower, on grout or under the sink:</strong> use the checks on <a href="/services/bathroom-mold-removal/">bathroom mold removal</a>.</li>
<li><strong>Something leaked, flooded or got rained on:</strong> start with <a href="/services/mold-after-water-damage/">mold removal after water damage</a>.</li>
<li><strong>Soft drywall, a brown ring or a stained ceiling:</strong> go to <a href="/services/drywall-ceiling-mold-removal/">drywall and ceiling mold removal</a>.</li>
<li><strong>Dark roof boards, damp insulation or a sweating duct:</strong> see <a href="/services/attic-mold-removal/">attic mold removal</a>.</li>
<li><strong>Fuzz on shoes, clothes or a sofa:</strong> try <a href="/services/closet-furniture-mold-removal/">closet and furniture mold removal</a>.</li>
<li><strong>A leak from another unit, or a question for the board:</strong> read <a href="/services/condo-mold-removal/">condo mold removal</a>.</li>
<li><strong>An office, shop, restaurant or rental building:</strong> use <a href="/services/commercial-mold-remediation/">commercial mold remediation</a>.</li>
<li><strong>A musty smell with no clear source, or several rooms at once:</strong> begin at <a href="/">Fort Lauderdale mold removal</a>.</li>
</ul>
<h2>Questions to ask any mold remediator</h2>
<ul>
<li>What is the name and license number of the person in charge? Check it on the {ext(U["dbpr"], "state license search")}.</li>
<li>What caused the moisture, and who will fix it?</li>
<li>How will the work area be sealed and filtered?</li>
<li>Which materials come out, and which can be cleaned?</li>
<li>How will you show that it is dry before the wall is closed?</li>
<li>Is rebuilding part of this price or a separate contract?</li>
</ul>
<h2>What these pages do not cover</h2>
<p>Mold testing and assessment are not offered here. Florida {ext(U["s8419"], "keeps assessment and remediation apart on the same building for 12 months")}, so an independent licensed assessor is the right contact for a test or a clearance report.</p>
{cta_box("Not sure which page fits?", "Call and describe what you see, smell or got wet. Your call is connected with a local provider.")}"""
    items = [{"@type": "ListItem", "position": 1, "url": DOMAIN + "/", "name": "Mold Removal"}] + [
        {"@type": "ListItem", "position": i + 2, "url": f"{DOMAIN}/services/{s}/", "name": n}
        for i, (s, n, _) in enumerate(SERVICES)]
    return simple(url, title, desc, "Mold Removal Services in Fort Lauderdale, FL", inner,
                  [("Services", url)], page_type="CollectionPage",
                  extra_nodes=[{"@type": "ItemList", "@id": DOMAIN + url + "#list", "itemListElement": items}])


# ---------------- About ----------------
def about():
    url = "/about/"
    title = "About Lauderdale Mold Pros | Mold Removal Referrals"
    desc = ("About Lauderdale Mold Pros, a referral service that connects people in Fort Lauderdale, FL with "
            "independent local mold remediation providers.")
    inner = f"""<p class="lead">{BRAND} helps people in Fort Lauderdale and nearby Broward County cities reach local mold help with one call or one short request.</p>
<h2>What {BRAND} is</h2>
<p>{BRAND} is a referral service run by {OWNER}. It does not remove mold, test for mold or hold a mold license. When you call or send a request, it may be connected to an independent, participating local provider who serves your area. That provider is responsible for its own license, insurance, pricing and work.</p>
<h2>Why this site exists</h2>
<p>Mold searches in Fort Lauderdale mostly lead to directories and sales pages. Few explain Florida's license rules, the split between testing and removal, or how long you have to file a claim. This site puts those answers in one place, so you can ask better questions before you sign anything.</p>
<h2>How the content is written</h2>
<p>Pages are researched from primary sources such as the {ext(U["dbprfaq"], "Florida Department of Business and Professional Regulation")}, the {ext(U["doh"], "Florida Department of Health")}, Florida Statutes, the EPA and the CDC. Each service page lists its sources. Prices are never invented, and the site does not publish reviews or ratings it cannot verify. Read the <a href="/editorial-policy/">editorial policy</a>.</p>
<h2>Areas covered</h2>
<p>Fort Lauderdale ZIP codes {ZIPS}, plus {", ".join(NEARBY[:-1])} and {NEARBY[-1]}. For what a provider can help with, see <a href="/services/">all mold services</a>.</p>
<h2>How to reach {BRAND}</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>. Read the <a href="/disclaimer/">disclaimer</a> to see how referrals work.</p>"""
    node = {"@type": "AboutPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"About {BRAND}", inner, [("About", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


# ---------------- Contact ----------------
def contact():
    url = "/contact/"
    title = "Contact Lauderdale Mold Pros | Mold Help"
    desc = (f"Contact Lauderdale Mold Pros. Call {PHONE_DISPLAY} or send a request to reach "
            "an independent local mold provider in Fort Lauderdale, FL.")
    options = '<option value="Mold Removal">Mold Removal</option>' + "".join(f'<option value="{esc(n)}">{esc(n)}</option>' for _, n, _ in SERVICES)
    inner = f"""<p class="lead">Call for the quickest connection, or send a short request and a local provider can follow up.</p>
<p class="bigtel"><a href="tel:{PHONE_TEL}">{ICON_PHONE} {PHONE_DISPLAY}</a></p>

<h2>Send a request</h2>
<form class="lead-form" id="lead-form" action="/api/lead" method="post" novalidate>
<div class="frow"><label for="f-name">Name</label><input id="f-name" name="name" type="text" autocomplete="name" required maxlength="80"></div>
<div class="frow"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required inputmode="tel" maxlength="20"></div>
<div class="frow"><label for="f-zip">ZIP code</label><input id="f-zip" name="zip" type="text" inputmode="numeric" pattern="[0-9]{{5}}" required maxlength="5"></div>
<div class="frow"><label for="f-service">What do you need?</label><select id="f-service" name="service" required>
<option value="">Choose one</option>{options}<option value="Not sure">Not sure</option></select></div>
<div class="frow"><label for="f-msg">What is happening? <span class="opt">(optional)</span></label><textarea id="f-msg" name="message" rows="4" maxlength="1500"></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-company">Company</label><input id="f-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
<div class="frow check"><input id="f-consent" name="consent" type="checkbox" value="yes" required>
<label for="f-consent">I agree that {BRAND} and a participating local provider may call or text me at the number above about this request. Consent is not a condition of any purchase. Message and data rates may apply.</label></div>
<button class="btn" type="submit">Send request</button>
<p class="fstatus" id="f-status" role="status" aria-live="polite"></p>
</form>
<p class="small">Requests are shared with an independent local provider, as described in the <a href="/privacy-policy/">privacy policy</a>.</p>

<h2>What to have ready</h2>
<ul class="checks">
<li>Your address or building name, and your ZIP code</li>
<li>Where the mold is and about how large the area is</li>
<li>What got wet, when, and whether the water has stopped</li>
<li>Whether it is a house, condo or rental, and who manages it</li>
<li>Photos of the area, taken before any cleanup</li>
<li>Your insurance claim number, if you have one</li>
</ul>
<h2>If the building is not safe</h2>
<p>Leave if a ceiling is sagging, water is near the electrical panel or someone has trouble breathing. Call 911 from outside. For the first steps after a leak or flood, see <a href="/services/mold-after-water-damage/">mold after water damage</a>.</p>
<h2>About referrals</h2>
<p>{BRAND} is a referral service. Calls and requests may be connected to independent, participating local providers, and calls may be recorded for quality and training. See the <a href="/disclaimer/">disclaimer</a> and <a href="/privacy-policy/">privacy policy</a>.</p>"""
    node = {"@type": "ContactPage", "@id": DOMAIN + url + "#webpage", "url": DOMAIN + url, "name": title,
            "description": desc, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID}, "inLanguage": "en-US"}
    d = simple(url, title, desc, f"Contact {BRAND}", inner, [("Contact", url)])
    d["schema_nodes"] = [org_node(), website_node(), node]
    return d


def thank_you():
    url = "/thank-you/"
    title = "Request Received | Lauderdale Mold Pros"
    desc = "Your mold request was received and is being shared with an independent local provider."
    inner = f"""<p class="lead">Thank you. Your request was received.</p>
<p>It is being shared with an independent local mold remediation provider serving your area, who may call or text you at the number you gave. For a quicker connection, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
<ul><li><a href="/">Mold removal in Fort Lauderdale (home)</a></li><li><a href="/services/">All mold services</a></li><li><a href="/services/mold-after-water-damage/">What to do while things are still wet</a></li></ul>"""
    return simple(url, title, desc, "Request received", inner, None, robots="noindex,follow")


# ---------------- Disclaimer ----------------
def disclaimer():
    url = "/disclaimer/"
    title = "Disclaimer | Lauderdale Mold Pros"
    desc = ("How Lauderdale Mold Pros works as a referral service, how calls and requests are handled and "
            "recorded, and what the site covers.")
    inner = f"""<p class="doc">Document: Referral and website disclaimer for {BRAND}, {SITE_HOST}, operated by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Referral service</h2>
<p>{BRAND} is a referral service and does not perform mold assessment, mold remediation, water damage or construction work. {BRAND} is not a mold assessor, mold remediator or contractor, and it does not employ any.</p>
<h2>How calls and requests are connected</h2>
<p>Calls placed through this website, and requests sent through its contact form, may be connected to independent, participating local service providers. {BRAND} does not guarantee that a provider will be available for every request, location or time, and does not guarantee any outcome.</p>
<h2>Call recording</h2>
<p>Calls may be recorded for quality and training. Florida law ({ext('https://m.flsenate.gov/statutes/934.03', 'Florida Statutes § 934.03')}) requires the consent of everyone on a call before it is recorded. Callers are told when a call may be recorded, and staying on the line after that notice is treated as consent. If you do not want to be recorded, end the call and use the contact form instead.</p>
<h2>Providers are independent</h2>
<p>Each provider is solely responsible for its own licenses, insurance, permits, pricing, estimates, warranties, scheduling and work. {BRAND} does not supervise or control providers' work. Before hiring anyone, check the mold remediator's license on the {ext(U['dbpr'], 'Florida DBPR license search')} and get a written estimate.</p>
<h2>Compensation</h2>
<p>{BRAND} may be compensated when calls or requests are connected to providers. This does not add a separate charge to the caller from {BRAND}.</p>
<h2>Information on this website</h2>
<p>Content on this website is general information about mold, moisture and related Florida rules. It is not medical, legal, insurance or financial advice. Every building is different, and laws, codes and policies change, so check current requirements with the state, the City of Fort Lauderdale, your insurer or a qualified professional.</p>
<h2>Safety</h2>
<p>Wet buildings can hold electrical hazards, contaminated water, weak ceilings and heavy mold growth. If a ceiling sags, wiring is wet or someone has trouble breathing, leave and call 911. Do not attempt cleanup you are not equipped to do safely.</p>
<h2>No endorsements</h2>
<p>Mention of an agency, standard, brand, product or method does not imply endorsement. Links to third-party websites are provided for convenience, and {BRAND} is not responsible for their content.</p>
<h2>Questions</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Disclaimer", inner, [("Disclaimer", url)])


# ---------------- Editorial policy ----------------
def editorial():
    url = "/editorial-policy/"
    title = "Editorial Policy | Lauderdale Mold Pros"
    desc = ("How Lauderdale Mold Pros researches, writes, fact-checks and updates its mold guides "
            "for Fort Lauderdale, FL, and how to report an error.")
    inner = f"""<p class="doc">Document: Editorial policy for {BRAND} content, published by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Who writes the content</h2>
<p>Content on this site is written and edited for {BRAND}, under the direction of {OWNER}, to help people in Fort Lauderdale understand mold, moisture and the choices they face. It is written in plain language for homeowners, condo owners, renters and landlords.</p>
<h2>How content is researched</h2>
<ul>
<li>Primary sources first: Florida Statutes, the Florida DBPR, the Florida Department of Health, the EPA, the CDC, the City of Fort Lauderdale, Broward County and the National Flood Insurance Program.</li>
<li>Local facts such as ZIP codes, population, flood events and permit rules are checked against public records and government data before they are published.</li>
<li>Keyword and search data come from Semrush and are used only to decide which questions to answer.</li>
</ul>
<h2>Fact-checking</h2>
<p>Statistics, legal references and technical claims are checked against their sources, and service pages list those sources. When a claim cannot be verified, it is removed.</p>
<h2>What this site does not do</h2>
<ul>
<li>No invented prices, response times, ratings, reviews, testimonials, awards or credentials.</li>
<li>No claims that {BRAND} performs work, holds a mold license or employs remediators. It is a referral service.</li>
<li>No medical, legal or insurance advice beyond pointing readers to the right agency or professional.</li>
<li>No offer of mold testing. Florida licenses assessors separately from remediators.</li>
</ul>
<h2>Review cycle</h2>
<p>Pages are reviewed at least once a year and whenever a cited law, code or source changes. Each service page shows a "Last reviewed" date.</p>
<h2>Referral disclosure</h2>
<p>{BRAND} may be compensated when calls or requests are connected to independent local providers. This does not change which facts are reported. See the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Reporting an error</h2>
<p>If you find a mistake or an outdated fact, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> and say you are reporting a website correction. Confirmed errors are fixed and the page's review date is updated.</p>"""
    return simple(url, title, desc, "Editorial Policy", inner, [("Editorial policy", url)])


# ---------------- Privacy ----------------
def privacy():
    url = "/privacy-policy/"
    title = "Privacy Policy | Lauderdale Mold Pros"
    desc = ("How Lauderdale Mold Pros collects, uses, shares and protects information from website visitors, "
            "callers and contact form requests in Florida.")
    inner = f"""<p class="doc">Document: Privacy policy for {SITE_HOST}, operated by {OWNER} as {BRAND}. Effective {LAST_REVIEWED}.</p>
<h2>Information collected</h2>
<ul>
<li><strong>Calls:</strong> the phone number you call from, the time and length of the call, and what you say about your home and the problem. Calls may be recorded for quality and training.</li>
<li><strong>Contact form:</strong> your name, phone number, ZIP code, the service you choose, anything you write in the message box, and the time of the request.</li>
<li><strong>Website use:</strong> basic technical data such as browser type, pages viewed and approximate region, collected in aggregate to understand how the site is used. The site does not use advertising cookies.</li>
</ul>
<p>The site does not ask you to create an account and does not ask for payment information.</p>
<h2>How information is used</h2>
<ul>
<li>To connect your call or request with an independent local service provider who can help.</li>
<li>To contact you about your request by phone or text, if you agreed to that on the form.</li>
<li>To check call quality, for training and to resolve complaints.</li>
<li>To keep the website working, secure and useful, including blocking spam submissions.</li>
</ul>
<h2>Sharing</h2>
<p>Call and request details are shared with the independent provider or referral partner your request is connected to. They are also shared with the vendors that process calls and deliver form requests by email for {BRAND}. Information may also be disclosed if the law requires it. {BRAND} does not sell personal information for money, though referrals may be compensated as described in the <a href="/disclaimer/">disclaimer</a>.</p>
<h2>Calls, texts and consent</h2>
<p>Florida law ({ext('https://m.flsenate.gov/statutes/934.03', '§ 934.03')}) requires every party's consent to record a call, so callers are told when a call may be recorded and can end the call if they do not agree. If you agree on the contact form to be called or texted about your request, you can stop texts by replying STOP and ask not to be called by saying so on any call. The Florida Telephone Solicitation Act (§ 501.059) and federal calling rules also apply.</p>
<h2>Your choices</h2>
<p>The Florida Digital Bill of Rights (§ 501.701 and following) mainly covers very large companies, and {BRAND} is not one of them. Even so, you may ask {BRAND} what personal information it holds about you, ask for it to be corrected or deleted, and ask that it not be shared for further referrals. Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> to make a request. You will not be treated differently for making one.</p>
<h2>Security and breach notice</h2>
<p>Reasonable safeguards are used to protect information. If a security breach involving personal information occurs, affected Florida residents will be notified as required by the Florida Information Protection Act ({ext('https://m.flsenate.gov/Statutes/501.171', '§ 501.171')}), no later than 30 days after a breach is determined, unless the law allows a delay. The Florida Department of Legal Affairs is also notified when 500 or more people in Florida are affected, and consumer reporting agencies when more than 1,000 people must be notified.</p>
<h2>Retention</h2>
<p>Call records, recordings and form requests are kept only as long as needed for the purposes above or as the law requires, then deleted.</p>
<h2>Children</h2>
<p>This site is meant for adults and does not knowingly collect information from children under 16.</p>
<h2>Changes</h2>
<p>This policy may be updated. The effective date above shows the latest version.</p>
<h2>Contact</h2>
<p>Questions about privacy: call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Privacy Policy", inner, [("Privacy policy", url)])


# ---------------- Terms ----------------
def terms():
    url = "/terms/"
    title = "Terms of Use | Lauderdale Mold Pros"
    desc = ("Terms of use for the Lauderdale Mold Pros website and referral service, including limits of "
            "liability and governing Florida law.")
    inner = f"""<p class="doc">Document: Terms of use for {SITE_HOST} and the {BRAND} referral service, operated by {OWNER}. Effective {LAST_REVIEWED}.</p>
<h2>Acceptance</h2>
<p>By using this website, sending a request or calling the number on it, you agree to these terms. If you do not agree, please do not use the site or the service.</p>
<h2>The service</h2>
<p>{BRAND} is a free-to-use referral service that may connect callers and form users with independent, participating local service providers. {BRAND} is not a party to any agreement between you and a provider and does not perform, supervise or guarantee any work.</p>
<h2>Your choices</h2>
<p>You are free to accept or decline any provider, estimate or recommendation. Check the provider's Florida mold remediator license on the {ext(U['dbpr'], 'DBPR website')}, its insurance and written estimate before agreeing to work.</p>
<h2>Information you send</h2>
<p>You agree to give accurate information in calls and requests, and to use only a phone number you are allowed to use. Do not send requests for someone else without their permission.</p>
<h2>Website content</h2>
<p>Content is general information and may not fit your situation. It is not medical, legal, insurance or safety advice. Content may change without notice.</p>
<h2>Acceptable use</h2>
<p>Do not misuse the site: no attempts to disrupt it, scrape it at scale, send automated or false requests, or use it for unlawful purposes. Do not place calls that are fraudulent or harassing.</p>
<h2>Intellectual property</h2>
<p>Site text, graphics and design belong to {BRAND} unless noted. You may share links and short quotes with attribution.</p>
<h2>Disclaimer of warranties</h2>
<p>The site and the referral service are provided "as is" without warranties of any kind, to the extent the law allows.</p>
<h2>Limitation of liability</h2>
<p>To the fullest extent allowed by Florida law, {BRAND} and {OWNER} are not liable for the acts, omissions, pricing or work of any provider, or for indirect or consequential damages arising from use of the site or the service.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Florida. Disputes will be handled in the courts of Broward County, Florida, unless the law requires otherwise.</p>
<h2>Changes</h2>
<p>These terms may be updated. The effective date shows the latest version.</p>
<h2>Contact</h2>
<p>Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a>.</p>"""
    return simple(url, title, desc, "Terms of Use", inner, [("Terms", url)])


# ---------------- Accessibility ----------------
def accessibility():
    url = "/accessibility/"
    title = "Accessibility Statement | Lauderdale Mold Pros"
    desc = ("Lauderdale Mold Pros aims to meet WCAG 2.1 AA. Read what has been done to make the site "
            "accessible and how to report a barrier.")
    inner = f"""<p class="doc">Document: Accessibility statement for {SITE_HOST}, maintained by {OWNER}. Last updated {LAST_REVIEWED}.</p>
<h2>Commitment</h2>
<p>{BRAND} wants everyone, including people who use screen readers, keyboards, magnification or voice control, to be able to use this website. The target is the Web Content Accessibility Guidelines (WCAG) 2.1, Level AA.</p>
<h2>What has been done</h2>
<ul>
<li>Text and buttons meet a color contrast ratio of at least 4.5:1.</li>
<li>Pages use headings in order, landmarks and a skip-to-content link.</li>
<li>Every illustration has a text alternative or is marked as decorative.</li>
<li>All features, including the contact form, work with a keyboard and show a visible focus outline.</li>
<li>Every form field has a visible label, and form messages are announced to screen readers.</li>
<li>Pages reflow on small screens without horizontal scrolling.</li>
<li>Phone numbers are tap-to-call links.</li>
</ul>
<h2>Known limits</h2>
<p>Linked third-party websites, such as government sources, are outside {BRAND}'s control and may not meet the same standard.</p>
<h2>Report a barrier</h2>
<p>If something on the site is hard to use, call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or use the <a href="/contact/">contact form</a> and describe the page and the problem. Reported barriers are reviewed and fixed where possible, and the information you need can be given by phone in the meantime.</p>"""
    return simple(url, title, desc, "Accessibility Statement", inner, [("Accessibility", url)])


def not_found():
    url = "/404.html"
    title = "Page Not Found | Lauderdale Mold Pros"
    desc = "The page you were looking for could not be found. Find mold removal services in Fort Lauderdale, FL."
    inner = f"""<p class="lead">That page could not be found. It may have moved.</p>
<ul><li><a href="/">Mold removal in Fort Lauderdale, FL (home)</a></li><li><a href="/services/">All mold services</a></li>
<li><a href="/services/mold-after-water-damage/">Mold after water damage</a></li><li><a href="/contact/">Contact</a></li></ul>
<p>Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>"""
    return simple(url, title, desc, "Page not found", inner, None, robots="noindex,follow")


ALL = [services_hub, about, contact, thank_you, disclaimer, editorial, privacy, terms, accessibility, not_found]
