"""Self-audit for the built site (criteria Part 12). Run: python3 _src/audit.py"""
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")

BANNED = ["24/7", "24 hours a day", "24-hour", "around the clock", "day or night", "any time", "anytime",
          "any hour", "open now", "live person", "live agent", "real person", "talk to a person", "we answer",
          "answered", "pick up", "picks up", "our team", "our crew", "our technician", "dispatch",
          "arrival window", "certified", "iicrc-certified", "licensed technicians", "insured and bonded",
          "5-star", "award-winning", "minutes away", "60 minutes", "free estimate", "years in business",
          "10+ years", "based in", "home base", "placeholder", "lorem", "coming soon", "example.com",
          "wesley", "pasco", "cooling pros", "scottsdale", "arizona", "maricopa", "guarantee results", "toxic mold", "<h3>ac repair</h3>", "ac repair in", "common repairs and what they involve"]
WE_PAT = re.compile(r"(?<![.\w])(we|our|us)\b", re.I)


class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text, self.main, self.links, self.heads, self.ld, self._ld = [], [], [], [], [], False
        self._in_main = 0
        self._skip = 0
        self.title = ""
        self._t = False
        self.imgs_noalt = 0
        self.h1 = 0
        self.meta = {}

    def handle_starttag(self, t, a):
        a = dict(a)
        if t == "main":
            self._in_main += 1
        if t in ("script", "style"):
            self._skip += 1
            if a.get("type") == "application/ld+json":
                self._ld = True
        if t == "a" and a.get("href"):
            self.links.append(a["href"])
        if re.fullmatch(r"h[1-6]", t):
            self.heads.append(int(t[1]))
            if t == "h1":
                self.h1 += 1
        if t == "title" and not getattr(self, "_done_title", False):
            self._t = True
        if t == "img" and not a.get("alt"):
            self.imgs_noalt += 1
        if t == "meta" and a.get("name"):
            self.meta[a["name"]] = a.get("content", "")

    def handle_endtag(self, t):
        if t == "main":
            self._in_main -= 1
        if t in ("script", "style"):
            self._skip -= 1
            self._ld = False
        if t == "title":
            self._t = False
            self._done_title = True
        if t in ("p", "li", "h1", "h2", "h3", "h4", "td", "th", "summary", "a", "div", "span", "ul", "ol"):
            self.main.append(" . ") if self._in_main else None

    def handle_data(self, d):
        if self._ld:
            self.ld.append(d)
            return
        if self._t:
            self.title += d
        if self._skip:
            return
        self.text.append(d)
        if self._in_main:
            self.main.append(d)


def syllables(w):
    w = w.lower()
    v = re.findall(r"[aeiouy]+", w)
    n = len(v) - (1 if w.endswith("e") and len(v) > 1 else 0)
    return max(1, n)


def fk(text):
    sents = max(1, len([x for x in re.split(r"[.!?:](?:\s|$)", text) if re.search(r"[A-Za-z]", x)]))
    words = re.findall(r"[A-Za-z']+", text)
    if not words:
        return 0
    syl = sum(syllables(w) for w in words)
    return 0.39 * len(words) / sents + 11.8 * syl / len(words) - 15.59


def main():
    files = []
    for dp, _, fs in os.walk(ROOT):
        for f in fs:
            if f.endswith(".html"):
                files.append(os.path.join(dp, f))
    existing = set()
    for f in files:
        rel = "/" + os.path.relpath(f, ROOT).replace("index.html", "")
        existing.add(rel)
    issues, pending = [], set()
    titles, metas = {}, {}
    for f in sorted(files):
        rel = "/" + os.path.relpath(f, ROOT).replace("index.html", "")
        p = P()
        p.feed(open(f, encoding="utf-8").read())
        full = " ".join(p.text)
        main = re.sub(r"\s+", " ", " ".join(p.main))
        words = len(re.findall(r"\b[\w'’-]+\b", main.replace(" . ", " ")))
        low = full.lower()
        for b in BANNED:
            if b in low:
                issues.append(f"{rel}: banned wording '{b}'")
        for m in WE_PAT.finditer(re.sub(r"\bUS (?=\d)", "Highway ", full)):
            ctx = full[max(0, m.start() - 30): m.end() + 30].replace("\n", " ")
            issues.append(f"{rel}: first-person '{m.group(0)}' … {ctx}")
        lic = [m.start() for m in re.finditer(r"licens", low)]
        for i in lic:
            ctx = low[max(0, i - 60): i + 60]
            if not re.search(r"contractor|law|dbpr|regulat|remediat|assessor|468|mold license|license rules|only individuals|separate licensed role|state license search|two licenses can apply|permits, licenses|class a|class b|license number|its own|their own|licensing|licenses, insurance|warranty", ctx):
                issues.append(f"{rel}: 'licens' context check … {ctx.strip()}")
        if p.h1 != 1:
            issues.append(f"{rel}: {p.h1} H1 tags")
        prev = 0
        for h in p.heads:
            if prev and h > prev + 1:
                issues.append(f"{rel}: skipped heading level h{prev}->h{h}")
            prev = h
        if p.imgs_noalt:
            issues.append(f"{rel}: {p.imgs_noalt} images without alt")
        for blob in p.ld:
            try:
                json.loads(blob)
            except Exception as e:  # noqa: BLE001
                issues.append(f"{rel}: invalid JSON-LD {e}")
        for l in p.links:
            if l.startswith("/") and not l.startswith("//"):
                path = l.split("#")[0]
                if path and path not in existing and not os.path.exists(os.path.join(ROOT, path.lstrip("/"))):
                    pending.add(path)
        t, d = p.title.strip(), p.meta.get("description", "")
        titles.setdefault(t, []).append(rel)
        metas.setdefault(d, []).append(rel)
        print(f"{rel:28} words={words:5}  FK={fk(main):4.1f}  title={len(t):2}  meta={len(d):3}")
    for k, v in list(titles.items()) + list(metas.items()):
        if len(v) > 1:
            issues.append(f"duplicate title/meta on {v}")
    # in-text inbound links (inside <p>, <li>, <td> of <main>; cards, nav and footer excluded) and repeated sentences
    inbound, sents = {}, {}
    for f in files:
        rel = "/" + os.path.relpath(f, ROOT).replace("index.html", "")
        m = re.search(r"<main.*?</main>", open(f, encoding="utf-8").read(), re.S).group(0)
        m = re.sub(r'<a class="(?:card|btn)[^>]*>.*?</a>', "", m, flags=re.S)
        m = re.sub(r'<ul class="(?:pills|areas)">.*?</ul>', "", m, flags=re.S)
        for l in set(re.findall(r'href="(/(?:services|locations)/[^"#]+/)"', m)):
            if l != rel:
                inbound.setdefault(l, set()).add(rel)
        for blk in re.findall(r"<(?:p|li|td)[^>]*>(.*?)</(?:p|li|td)>", m, re.S):
            for s in re.split(r"(?<=[.!?])\s+", re.sub(r"<[^>]+>", "", blk)):
                if len(s.split()) >= 14:
                    sents.setdefault(s.strip(), set()).add(rel)
        if re.match(r"/(services|locations)/.+", rel) and len(re.findall(r'<p[^>]*>(?:(?!</p>).)*href="https', m, re.S)) < 2:
            issues.append(f"{rel}: fewer than 2 paragraphs with source links")
    print("\nIn-text inbound links per service and location page:")
    for r in sorted(existing):
        if re.match(r"/(services|locations)/.+", r):
            n = len(inbound.get(r, ()))
            print(f"  {r} {n}")
            if n < 3:
                issues.append(f"{r}: only {n} in-text inbound links")
    for s, pg in sents.items():
        if len(pg) > 1:
            issues.append(f"repeated sentence on {sorted(pg)}: {s[:90]}")
    # location pages: share of 5-word shingles not found on any other location page (target 60%+)
    sh = {}
    for f in files:
        rel = "/" + os.path.relpath(f, ROOT).replace("index.html", "")
        if re.match(r"/locations/.+", rel):
            m = re.search(r"<main.*?</main>", open(f, encoding="utf-8").read(), re.S).group(0)
            w = re.findall(r"[a-z0-9']+", re.sub(r"<[^>]+>", " ", m).lower())
            sh[rel] = {tuple(w[i:i + 5]) for i in range(len(w) - 4)}
            if not re.search(r"\b3[34]\d{3}\b", m) or "Broward County" not in m:
                issues.append(f"{rel}: ZIP or county missing")
    print("\nLocation page uniqueness:")
    for r, s in sorted(sh.items()):
        others = set().union(*(v for k, v in sh.items() if k != r))
        u = 100 * len(s - others) / len(s)
        print(f"  {r} {u:.0f}%")
        if u < 60:
            issues.append(f"{r}: only {u:.0f}% unique")
    print("\nLinks to pages not built yet (expected until later builds):")
    for x in sorted(pending):
        print("  ", x)
    print(f"\nISSUES ({len(issues)}):")
    for i in issues:
        print("  -", i)
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
