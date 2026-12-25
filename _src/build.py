"""Build the static site into /public. Run from anywhere: python3 _src/build.py"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.path.join(os.path.dirname(HERE), "public")

from common import page, DOMAIN, LAST_REVIEWED_ISO  # noqa: E402
import pages_home  # noqa: E402
import pages_support  # noqa: E402
import pages_services  # noqa: E402
import services_data  # noqa: E402
import services_build2  # noqa: E402
import pages_locations  # noqa: E402
import locations_data  # noqa: E402
import assets  # noqa: E402


def write(rel, content, mode="w"):
    path = os.path.join(OUT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
        f.write(content)


def out_path(url):
    if url.endswith(".html"):
        return url
    return url.rstrip("/") + "/index.html" if url != "/" else "/index.html"


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    home = dict(url=pages_home.URL, title=pages_home.TITLE, description=pages_home.DESC,
                h_body=pages_home.body(), schema_nodes=pages_home.schema(), trail=None)
    services = [pages_services.render(p) for p in services_data.PAGES + services_build2.PAGES]
    locations = [pages_locations.hub(locations_data.PAGES)] + [pages_locations.render(p) for p in locations_data.PAGES]
    built = []
    for d in [home] + services + locations + [fn() for fn in pages_support.ALL]:
        write(out_path(d["url"]), page(**d))
        if d.get("robots", "index,follow").startswith("index"):
            built.append(d["url"])
    prio = {"/": "1.0", "/services/": "0.8", **{d["url"]: "0.9" for d in services},
            **{d["url"]: "0.8" for d in locations}}
    urls = "".join(
        f"<url><loc>{DOMAIN}{u}</loc><lastmod>{LAST_REVIEWED_ISO}</lastmod><priority>{prio.get(u, '0.3')}</priority></url>"
        for u in built)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    assets.write_all(write)
    print(f"Built {len(built)} indexable pages + 404 and thank-you into {OUT}")


if __name__ == "__main__":
    main()
