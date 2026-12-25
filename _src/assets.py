"""CSS, JS, icons, social image and Cloudflare config files."""
import io
import json

from common import BRAND, LOGO_SVG

SITE_CSS = """
.crumbs{font-size:.9rem;color:#4a5563;padding-top:14px}.crumbs a{color:#1d5b3f}
nav.main .dd{position:relative}
nav.main .sub{display:none;position:absolute;left:0;top:100%;background:#fff;border:1px solid #d3e1d7;border-radius:10px;
padding:8px;min-width:290px;box-shadow:0 10px 30px rgba(11,36,64,.12);flex-direction:column;align-items:stretch}
nav.main .dd:hover .sub,nav.main .dd:focus-within .sub{display:flex}
nav.main .sub a{font-weight:500}
.content{padding-bottom:20px}.content.narrow{max-width:820px}
.content>p,.content li{max-width:78ch}
.answer{font-size:1.12rem;background:#eff6f0;border-left:5px solid #1d5b3f;padding:16px 18px;border-radius:8px;margin-top:32px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;margin:18px 0}
.card{display:block;border:1px solid #d3e1d7;border-radius:12px;padding:18px;text-decoration:none;color:#18212b;background:#fff;transition:border-color .15s,box-shadow .15s}
.card:hover,.card:focus{border-color:#1d5b3f;box-shadow:0 6px 18px rgba(11,36,64,.1);color:#18212b}
.card h3{margin:0 0 6px;color:#0d3322;font-size:1.08rem}.card p{margin:0 0 10px;color:#4a5563;font-size:.97rem}
.card .more{font-weight:700;color:#9a4a08;font-size:.92rem}
.steps{padding-left:22px}.steps li{margin:0 0 10px}
.checks{list-style:none;padding:0}.checks li{position:relative;padding-left:30px;margin:0 0 8px}
.checks li:before{content:"";position:absolute;left:4px;top:.45em;width:12px;height:7px;border-left:3px solid #1d5b3f;border-bottom:3px solid #1d5b3f;transform:rotate(-45deg)}
.cta{background:#0d3322;color:#fff;border-radius:14px;padding:22px 24px;margin:32px 0}
.cta .cta-h{font-size:1.25rem;font-weight:800;margin:0 0 6px}.cta p{margin:0 0 14px;color:#e3ebf4}
.tablewrap{overflow-x:auto;margin:16px 0}
table{border-collapse:collapse;width:100%;min-width:560px;font-size:.97rem}
th,td{border:1px solid #d3e1d7;padding:10px 12px;text-align:left;vertical-align:top}
thead th{background:#1d5b3f;color:#fff}tbody tr:nth-child(even){background:#f6faf6}
.areas{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:8px}
.areas li{border:1px solid #d3e1d7;border-radius:10px;padding:10px 12px}.areas .zip{color:#4a5563;font-size:.9rem}
.faq details{border:1px solid #d3e1d7;border-radius:10px;margin:0 0 10px;background:#fff}
.faq summary{cursor:pointer;font-weight:700;padding:14px 16px;color:#0d3322}
.faq details>div{padding:0 16px 14px}
.sources ul{padding-left:20px}.reviewed{font-size:.92rem;color:#4a5563}
.doc{font-size:.95rem;color:#4a5563;background:#eff6f0;padding:10px 14px;border-radius:8px}
.bigtel a{font-size:1.8rem;font-weight:800;text-decoration:none;display:inline-flex;gap:10px;align-items:center}
.callband{background:#1d5b3f;color:#fff;padding:36px 0;margin-top:40px;text-align:center}
.callband h2{color:#fff;margin:0 0 8px}.callband p{color:#e3ebf4;margin:0 0 16px}
footer.site{background:#09251a;color:#d5deea;padding:40px 0 10px;font-size:.95rem}
footer.site a{color:#f3f6fa}footer.site a:hover{color:#f2c078}
footer.site h3{color:#fff;font-size:1rem;margin:0 0 10px}
footer.site ul{list-style:none;padding:0;margin:0}footer.site li{margin:0 0 6px}
.fgrid{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:28px}
.logo.light{color:#fff}.ftel{font-size:1.2rem;font-weight:800}
.disclosure{border-top:1px solid #1f4a36;margin-top:26px;padding-top:14px;font-size:.86rem;color:#c4d0de}
.mcall{display:none}
a:focus-visible,button:focus-visible,summary:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid #9a4a08;outline-offset:2px}
.social{list-style:none;display:flex;gap:10px;padding:0;margin:12px 0 0}.social a{display:inline-flex;width:38px;height:38px;align-items:center;justify-content:center;border:1px solid #3d6e55;border-radius:50%}
.lead-form{background:#eff6f0;border:1px solid #d3e1d7;border-radius:14px;padding:20px;margin:16px 0}
.frow{margin:0 0 14px}.frow label{display:block;font-weight:700;margin:0 0 6px}.opt{font-weight:400;color:#4a5563}
.frow input,.frow select,.frow textarea{width:100%;font:inherit;padding:10px 12px;border:1px solid #8796a8;border-radius:8px;background:#fff;color:#18212b}
.frow.check{display:flex;gap:10px;align-items:flex-start}.frow.check input{width:auto;margin-top:6px}.frow.check label{font-weight:400;font-size:.95rem}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.fstatus{font-weight:700;margin:12px 0 0}.fstatus.err{color:#743505}.fstatus.ok{color:#14532d}.small{font-size:.92rem;color:#4a5563}
.hero.svc{padding:36px 0 30px}figure{margin:22px 0}figure svg{width:100%;height:auto;max-width:720px;display:block}figcaption{font-size:.92rem;color:#4a5563;margin-top:8px}.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}.two h3{margin-top:8px}
.localnote{background:#fcf5e9;border-left:5px solid #9a4a08;padding:14px 18px;border-radius:8px;margin:26px 0}
.pills{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px}.pills li,.pills a{display:inline-block;border:1px solid #d3e1d7;border-radius:999px;padding:6px 12px;text-decoration:none;font-weight:600;font-size:.93rem}
.pills a:hover{border-color:#1d5b3f}
.pills li:has(a){border:0;padding:0;background:none}
@media (max-width:700px){.two{grid-template-columns:1fr}}
.post{max-width:820px}.posthead{padding-top:24px}.cat{font-weight:800;color:#743505;text-transform:uppercase;font-size:.85rem;letter-spacing:.04em;margin:0 0 6px}
.byline{color:#4a5563;font-size:.93rem}.feat{width:100%;height:auto;border-radius:12px;display:block;margin:10px 0 6px}
.card img{width:100%;height:auto;border-radius:8px;margin:0 0 10px;display:block}
.authorbox{background:#eff6f0;border:1px solid #d3e1d7;border-radius:12px;padding:16px 18px;margin:26px 0;font-size:.95rem}
.finalcta{font-size:1.08rem}.az{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0}.az a{border:1px solid #d3e1d7;border-radius:6px;padding:4px 10px;text-decoration:none;font-weight:700}
.gloss dt{font-weight:800;margin-top:16px;color:#0d3322}.gloss dd{margin:4px 0 0}
@media (max-width:960px){
 .fgrid{grid-template-columns:1fr 1fr}
 nav.main .sub{position:static;display:flex;box-shadow:none;border:0;padding:0 0 0 12px;min-width:0}
 .mcall{display:block;position:fixed;left:0;right:0;bottom:0;padding:8px 12px;background:#fff;border-top:1px solid #d3e1d7;z-index:60}
 .btn.block{display:flex;justify-content:center;width:100%}
}
@media (max-width:560px){.fgrid{grid-template-columns:1fr}}
"""

SITE_JS = """(function(){var b=document.querySelector('.menu-toggle'),n=document.getElementById('mainnav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}
var f=document.getElementById('lead-form');if(!f)return;var st=document.getElementById('f-status');
f.addEventListener('submit',function(e){e.preventDefault();st.className='fstatus';
if(!f.checkValidity()){st.textContent='Please fill in your name, phone, a 5-digit ZIP code and the service, and tick the consent box.';st.className='fstatus err';var bad=f.querySelector(':invalid');if(bad)bad.focus();return;}
var btn=f.querySelector('button');btn.disabled=true;st.textContent='Sending...';
fetch(f.action,{method:'POST',body:new FormData(f),headers:{'Accept':'application/json'}}).then(function(r){return r.json().catch(function(){return{ok:r.ok};});})
.then(function(d){if(d&&d.ok){window.location.href='/thank-you/';}else{throw new Error((d&&d.error)||'x');}})
.catch(function(){btn.disabled=false;st.textContent='The request could not be sent. Please call instead.';st.className='fstatus err';});});})();
"""

HEADERS = """/assets/*
  Cache-Control: public, max-age=31536000, immutable
/*.png
  Cache-Control: public, max-age=2592000
/*
  Cache-Control: public, max-age=300, must-revalidate
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: geolocation=(), camera=(), microphone=()
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  Content-Security-Policy: default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'
https://:project.pages.dev/*
  X-Robots-Tag: noindex
"""

REDIRECTS = """/index.html / 301
/home / 301
/services /services/ 301
/locations /locations/ 301
/mold-removal / 301
/mold-remediation / 301
/services/mold-removal / 301
/services/mold-removal/ / 301
/services/mold-remediation / 301
/services/mold-remediation/ / 301
/about /about/ 301
/contact /contact/ 301
"""

FAVICON = LOGO_SVG.replace(' aria-hidden="true" width="34" height="34"', ' xmlns="http://www.w3.org/2000/svg"')


def _draw_logo(size):
    from PIL import Image, ImageDraw
    s = size / 64.0
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(14 * s), fill=(29, 91, 63, 255))
    pale = (234, 246, 238, 255)
    d.ellipse([15 * s, 21 * s, 49 * s, 55 * s], fill=pale)
    d.polygon([(32 * s, 8 * s), (17.2 * s, 29.6 * s), (46.8 * s, 29.6 * s)], fill=pale)
    d.line([(24 * s, 38 * s), (30 * s, 45 * s), (41 * s, 32 * s)], fill=(154, 74, 8, 255), width=max(2, int(5 * s)), joint="curve")
    return im


def _png(im):
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


def _og():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (13, 51, 34))
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 18, W, H], fill=(154, 74, 8))
    logo = _draw_logo(150)
    im.paste(logo, (80, 80), logo)

    def font(sz, bold=True):
        for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
            try:
                return ImageFont.truetype(p, sz)
            except OSError:
                pass
        return ImageFont.load_default()
    d.text((260, 112), BRAND, font=font(52), fill=(255, 255, 255))
    d.text((80, 290), "Mold Removal in Fort Lauderdale", font=font(52), fill=(255, 255, 255))
    d.text((80, 390), "Black mold, AC mold, bathrooms & water damage", font=font(38, False), fill=(213, 222, 234))
    d.text((80, 460), "Independent local providers · Broward County, FL", font=font(34, False), fill=(246, 168, 120))
    b = io.BytesIO()
    im.save(b, "PNG")
    return b.getvalue()


def write_all(write):
    write("assets/site.css", " ".join(SITE_CSS.split()))
    write("assets/site.js", SITE_JS)
    write("_headers", HEADERS)
    write("_redirects", REDIRECTS)
    write("favicon.svg", FAVICON)
    write("favicon-32.png", _png(_draw_logo(32)), "wb")
    write("apple-touch-icon.png", _png(_draw_logo(180)), "wb")
    write("icon-192.png", _png(_draw_logo(192)), "wb")
    write("icon-512.png", _png(_draw_logo(512)), "wb")
    write("assets/og-image.png", _og(), "wb")
    write("site.webmanifest", json.dumps({
        "name": BRAND, "short_name": "Mold Pros", "start_url": "/", "display": "standalone",
        "background_color": "#ffffff", "theme_color": "#1d5b3f",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
