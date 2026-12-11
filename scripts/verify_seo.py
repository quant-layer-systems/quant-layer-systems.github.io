#!/usr/bin/env python3
"""Deterministic SEO and legal-head checker for the site.

No network. Exit 0 only when every rule holds for every page at the
repository root and under legal/. Prints PASS/FAIL per rule with file:line.
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREFIX = "https://quantlayersystems.com"
PROMISE = "no delivery begins before a dry run has actually run"

failures: list[str] = []
passes: list[str] = []


def record(ok: bool, rule: str, evidence: str) -> None:
    line = f"{'PASS' if ok else 'FAIL'} {rule} {evidence}"
    (passes if ok else failures).append(line)
    print(line)


# Thin stubs that meta-refresh into /legal/. They must stay crawlable but never indexed,
# must point their canonical at the combined page, and must stay out of the sitemap.
REDIRECTS = {"legal/privacy.html", "legal/terms.html", "legal/disclaimer.html"}


def pages() -> list[Path]:
    found = sorted(p for p in ROOT.glob("*.html") if p.name != "404.html")
    found += sorted((ROOT / "legal").glob("*.html"))
    return found


def route_for(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel.removesuffix("index.html")
    return "/" + rel.removesuffix(".html")


class Heads(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title = ""
        self.descriptions: list[str] = []
        self.h1 = 0
        self.html_lang = ""
        self._in_html = False
        self.in_head = False
        self.got_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self._in_html = True
            self.html_lang = data.get("lang", "")
        elif tag == "head":
            self.in_head = True
        elif tag == "title" and self.in_head and not self.got_title:
            self.in_title = True
            self.got_title = True
        elif tag == "meta" and data.get("name") == "description":
            self.descriptions.append(data.get("content", ""))
        elif tag == "h1":
            self.h1 += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        elif tag == "head":
            self.in_head = False
        elif tag == "html":
            self._in_html = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title += data


def check_page(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    rel = path.relative_to(ROOT).as_posix()
    parser = Heads()
    parser.feed(text)

    title = " ".join(parser.title.split())
    record(
        bool(title) and title.endswith("— Quant Layer Systems") and len(title) <= 60,
        "title",
        f"{rel} len={len(title)}",
    )

    description = parser.descriptions[0] if parser.descriptions else ""
    record(70 <= len(description) <= 160, "description", f"{rel} len={len(description)}")

    match = re.search(r'<link rel="canonical" href="([^"]+)">', text)
    want = PREFIX + ("/legal/" if rel in REDIRECTS else route_for(path))
    record(bool(match) and match.group(1) == want, "canonical", rel)

    if rel in REDIRECTS:
        robots = re.search(r'<meta name="robots" content="([^"]*)">', text)
        record(bool(robots) and "noindex" in robots.group(1), "redirect-noindex", rel)
        record('http-equiv="refresh"' in text, "redirect-refresh", rel)

    record(parser.h1 == 1, "one-h1", f"{rel} count={parser.h1}")
    record(parser.html_lang == "en", "lang", f"{rel} lang={parser.html_lang or '-'}")

    record("rel=\"stylesheet\" href=\"/assets/css/tokens.css\"" in text, "tokens-css", rel)
    record("rel=\"stylesheet\" href=\"/assets/css/base.css\"" in text, "base-css", rel)
    record('class="skip" href="#main"' in text, "skip-link", rel)
    record('aria-label="Primary pages"' in text, "nav", rel)
    record("footer-entity" in text, "footer-entity", rel)
    record("neo@quantlayersystems.com" in text, "contact", rel)
    record('href="/legal/privacy"' in text, "legal-links", rel)

    if path.name != "404.html":
        social = ['property="og:site_name"', 'property="og:image:alt"', 'name="twitter:title"',
                  'name="twitter:description"', 'name="twitter:image"', 'name="robots"',
                  'name="theme-color"', 'rel="manifest"']
        absent = [s for s in social if s not in text]
        record(not absent, "social-meta", f"{rel} missing={absent}")
        graph = re.search(r'<script type="application/ld\+json" data-seo="graph">(.*?)</script>', text, re.S)
        types = {n.get("@type") for n in json.loads(graph.group(1)).get("@graph", [])} if graph else set()
        need = {"Organization"} | ({"WebSite"} if path == ROOT / "index.html" else {"BreadcrumbList"})
        record(need <= types, "seo-graph", f"{rel} types={sorted(t for t in types if t)}")
    else:
        record('content="noindex' in text, "404-noindex", rel)

    # Content-list rules read only the page's own JSON-LD, not the site-wide graph.
    content = re.sub(r'<script type="application/ld\+json" data-seo="graph">.*?</script>', "", text, flags=re.S)

    for block in re.findall(
        r'<script type="application/ld\+json"[^>]*>(.*?)</script>', text, re.S
    ):
        try:
            data = json.loads(block)
        except json.JSONDecodeError as exc:
            record(False, "json-ld", f"{rel} {exc}")
            continue
        record(True, "json-ld", rel)
        if isinstance(data, dict) and "mainEntity" in data:
            entity = data.get("mainEntity", {})
            items = entity.get("itemListElement", [])
            record(
                entity.get("numberOfItems") == len(items),
                "json-ld-count",
                f"{rel} declared={entity.get('numberOfItems')} actual={len(items)}",
            )

    if path.name == "method.html":
        positions = [int(n) for n in re.findall(r'"position":\s*(\d+)', content)]
        contiguous = positions == list(range(1, 12))
        record(contiguous, "method-positions", f"{rel} {positions[:3]}…")
        record(PROMISE in text.lower(), "method-promise", rel)

    if path.name == "capabilities.html":
        positions = [int(n) for n in re.findall(r'"position":\s*(\d+)', content)]
        record(positions == list(range(1, 15)), "capability-positions", f"{rel} count={len(positions)}")
        names = re.findall(r'<h3[^>]*>.*?</svg>\s*([^<]+)</h3>', text, re.S)
        declared = re.findall(r'"name":\s*"([^"]+)"', content)
        record([n.strip() for n in names] == declared[-14:] if len(declared) >= 14 else False,
               "capability-names", rel)
        ids = re.findall(r'id="(group-[^"]+)"', text)
        order = ["group-lang-systems", "group-lang-services", "group-lang-scripting",
                 "group-platform-desktop", "group-platform-mobile", "group-platform-embedded",
                 "group-data-movement", "group-data-storage", "group-ai-ml", "group-blockchain", "group-infra-cloud",
                 "group-infra-delivery", "group-verify-test", "group-assure-security"]
        record(ids == order, "capability-group-order", f"{rel} count={len(ids)}")
        banned = ["all project types", "every kind of project", "no project too large",
                  "any scale", "full spectrum"]
        found = [b for b in banned if b in text.lower()]
        record(not found, "capability-breadth", f"found={found}")


def check_sitemap() -> None:
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    locs = set(re.findall(r"<loc>([^<]+)</loc>", sitemap))
    indexable = [p for p in pages() if p.relative_to(ROOT).as_posix() not in REDIRECTS]
    expected = {PREFIX + route_for(p) for p in indexable}
    record(expected <= locs, "sitemap-covers-pages", f"missing={sorted(expected - locs)}")
    record(locs <= expected, "sitemap-no-stale", f"extra={sorted(locs - expected)}")
    record("<loc>https://quantlayersystems.com/method</loc>" in sitemap, "sitemap-method", "present")
    record("<loc>https://quantlayersystems.com/legal/</loc>" in sitemap, "sitemap-legal", "present")

    # A redirect target must never be advertised for crawling.
    stale = [u for u in locs if u.rstrip("/").endswith(("/legal/privacy", "/legal/terms", "/legal/disclaimer"))]
    record(not stale, "sitemap-no-redirects", f"found={sorted(stale)}")

    # Titles and descriptions have to be unique or they compete with each other.
    titles, descs = {}, {}
    for p in indexable:
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(ROOT).as_posix()
        ti = re.search(r"<title>(.*?)</title>", text, re.S)
        de = re.search(r'<meta name="description" content="([^"]*)">', text)
        titles.setdefault(" ".join(ti.group(1).split()) if ti else "", []).append(rel)
        descs.setdefault(de.group(1) if de else "", []).append(rel)
    dup_t = {k: v for k, v in titles.items() if len(v) > 1}
    dup_d = {k: v for k, v in descs.items() if len(v) > 1}
    record(not dup_t, "title-unique", f"duplicates={sorted(dup_t.values())}")
    record(not dup_d, "description-unique", f"duplicates={sorted(dup_d.values())}")


def main() -> int:
    for page in pages():
        check_page(page)
    check_sitemap()
    record((ROOT / "robots.txt").read_text(encoding="utf-8").find("Allow: /") >= 0, "robots", "allow-all")
    print(f"\n{len(passes)} pass, {len(failures)} fail")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
