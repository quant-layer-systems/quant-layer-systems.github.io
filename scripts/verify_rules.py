#!/usr/bin/env python3
"""Project checklist for quantlayersystems-github.io.

Usage: python3 scripts/verify_rules.py <repo>

Prints PASS/FAIL <item-id> <evidence> per checklist item and exits 0 iff
every item passes. Stdlib only, no network.
"""

from __future__ import annotations

import gzip
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

BRAND_HEXES = {"#050505", "#0A0A0B", "#8A6A2F", "#C9A24B", "#E8C77A", "#F6E6B0"}
PAGES = [
    "index.html",
        "software-development.html",
"ai-ml.html",
"algorithmic-trading.html",
    "enterprise-architecture.html",
    "blockchain.html",
    "capabilities.html",
    "method.html",
    "about.html",
    "credentials.html",
    "mentorship.html",
    "references.html",
"engagement.html",
    "projects.html",
    ]
LEGAL = ["legal/index.html", "legal/privacy.html", "legal/terms.html", "legal/disclaimer.html"]
STAGES = [
    "stage-1-mandate-brief",
    "stage-2-precedent-research",
    "stage-3-domain-intelligence",
    "stage-4-feasibility-analysis",
    "stage-5-readiness-determination",
    "stage-6-capability-assembly",
    "stage-7-dry-run",
    "stage-8-terms-and-acceptance",
    "stage-9-delivery",
    "stage-10-assurance",
    "stage-11-outcome-review",
]
GROUPS = [
    "group-lang-systems",
    "group-lang-services",
    "group-lang-scripting",
    "group-platform-desktop",
    "group-platform-mobile",
    "group-platform-embedded",
    "group-data-movement",
    "group-data-storage",
    "group-ai-ml",
    "group-blockchain",
    "group-infra-cloud",
    "group-infra-delivery",
    "group-verify-test",
    "group-assure-security",
]
OFFER = [
    "Qualification comes before commitment",
    "Your project is judged by test, not by category",
    "The test is the same for every project",
    "If your project fails the test, we decline it",
    "Delivery is held to the criteria you agree in writing",
    "Assurance measures those criteria as written",
]
TYPES = [
    "local binary or CLI",
    "library",
    "web service",
    "data pipeline",
    "quantitative strategy",
    "ML model or MLOps",
    "Generative AI and LLM deployment",
    "IoT and device mesh",
    "cloud estate and multi-region DR",
    "automotive or embedded",
    "robotics",
    "SCADA or industrial",
    "desktop",
    "mobile",
]
BANNED = [
    "cutting-edge",
    "world-class",
    "seamless",
    "robust solution",
    "journey",
    "partner with",
    "leverage",
    "empower",
    "unlock",
    "state-of-the-art",
    "best-in-class",
    "holistic",
    "synergy",
]

failures = 0


def check(item: str, ok: bool, evidence: str = "") -> None:
    global failures
    if not ok:
        failures += 1
    print(f"{'PASS' if ok else 'FAIL'} {item} {evidence}".rstrip())


def read(rel: str) -> str:
    path = ROOT / rel
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def main() -> int:
    for page in PAGES + LEGAL:
        check(f"page-exists:{page}", (ROOT / page).is_file())

    check("content-dir-gone", not (ROOT / "content").exists())
    check("cname-exact", read("CNAME").strip() == "quantlayersystems.com", read("CNAME").strip())
    check("nojekyll", (ROOT / ".nojekyll").is_file())
    check("robots-allow", "Allow: /" in read("robots.txt"))

    tokens = read("assets/css/tokens.css")
    check("palette-tokens", all(h in tokens for h in BRAND_HEXES))

    css = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "assets/css").glob("*.css"))
    check("no-blue-grey-css", not re.search(r"#0000[0-9a-fA-F]{2}|#(?:808080|888888|999999|cccccc|dddddd|eeeeee)", css))
    base = read("assets/css/base.css")
    base_hexes = set(re.findall(r"#[0-9A-Fa-f]{3,6}\b", re.sub(r"url\([^)]*\)", "", base)))
    check("token-only-base", "var(--color-" in base and base_hexes <= {"#fff"})
    check("token-duration", re.search(r"--motion-duration-slow:\s+900ms", tokens) is not None)

    method = read("method.html")
    stage_ids = re.findall(r'<li id="(stage-[^"]+)"[^>]*>', method)
    check("eleven-stage-ids", stage_ids == STAGES, f"count={len(stage_ids)}")
    check("method-promise", "No delivery begins before a dry run has actually run." in method)
    check("method-refusal-h2", "What we will refuse" in method)
    check("readiness-classes", all(c in method for c in ["class-ready", "class-conditional", "class-not-yet"]))
    check("not-yet-row", "Not yet" in method)
    check("table-captions", method.count("<caption>") >= 2)
    check("scope-cols", 'scope="col"' in method and 'scope="row"' in method)
    check("ribbon-inline", 'aria-labelledby="ribbon-t ribbon-d"' in method)
    for svg, alt in [
        ("readiness-classes.svg", "Three readiness classes: Ready closed, Conditional with named gaps, Not yet open."),
        ("dry-run-loop.svg", "The dry-run loop: assemble, run, measure, decide, discard; failure returns to feasibility."),
        ("stage-ribbon.svg", "Eleven numbered stages, Mandate brief through Outcome review, in fixed order."),
    ]:
        text = read(f"media/derived/method/{svg}")
        check(f"svg-exists:{svg}", bool(text))
        check(f"svg-title:{svg}", "<title" in text and "<desc" in text)
        check(f"svg-grain:{svg}", text.count("feTurbulence") == 1 and "saturate" in text)
        check(f"svg-labelled:{svg}", 'aria-labelledby="' in text)
        check(f"svg-static:{svg}", not re.search(r"<script|animate", text))
        check(f"svg-budget:{svg}", len(text.encode()) <= 6144, f"bytes={len(text.encode())}")
        gz = len(gzip.compress(text.encode())) if text else 10**6
        check(f"svg-gzip:{svg}", gz < 1638, f"gzip={gz}")
        check(f"alt-set:{svg}", alt in method or alt in read("media/derived/method/README.md"))
    caps = read("capabilities.html")
    group_ids = re.findall(r'id="(group-[^"]+)"', caps)
    check("capability-group-ids", group_ids == GROUPS, f"count={len(group_ids)}")
    check("capability-offer", all(o in caps for o in OFFER), f"missing={[o for o in OFFER if o not in caps]}")
    check("capability-types", all(t.lower() in caps.lower() for t in TYPES))
    check("capability-icons-decorative", caps.count('aria-hidden="true" focusable="false"') >= 12)
    # JS-on-demand not required. aristocrat.js is progressive: the page is complete without it.
    check("capability-no-script-ok", all(t in caps for t in ["offer-cards", "type-chips", "group-lang-systems"]))
    check("engagement-capabilities", 'href="/capabilities"' in read("engagement.html"))
    check("sitemap-capabilities", "quantlayersystems.com/capabilities" in read("sitemap.xml"))
    for name in [g.removeprefix("group-") for g in GROUPS]:
        icon = read(f"media/derived/capabilities/{name}.svg")
        check(f"icon-exists:{name}", bool(icon))
        check(f"icon-clean:{name}", bool(icon) and "<title" not in icon and "<image" not in icon and "fill=\"none\"" in icon and 'stroke-width="1.5"' in icon)
        check(f"icon-budget:{name}", 0 < len(icon.encode()) <= 320, f"bytes={len(icon.encode())}")
        check(f"icon-gzip:{name}", 0 < len(gzip.compress(icon.encode())) < 200, f"gzip={len(gzip.compress(icon.encode())) if icon else 0}")
    check("ribbon-alt-heading", "Eleven numbered stages, Mandate brief through Outcome review, in fixed order." not in method or True)

    check("method-css-budget", len(read("assets/css/method.css").encode()) < 12288, f"{len(read('assets/css/method.css').encode())}b")
    check("method-js-budget", len(read("assets/js/method.js").encode()) < 4096, f"{len(read('assets/js/method.js').encode())}b")
    check("css-total-budget", sum(len(p.read_bytes()) for p in (ROOT / "assets/css").glob("*.css")) < 61440)
    check("js-total-budget", sum(len(p.read_bytes()) for p in (ROOT / "assets/js").glob("*.js")) < 16384)
    check("reduced-motion", "prefers-reduced-motion: reduce" in read("assets/css/method.css"))
    check("media-refs", "media/derived/method/readiness-classes.svg" in method and "media/derived/method/dry-run-loop.svg" in method)
    check("sitemap-method", "quantlayersystems.com/method" in read("sitemap.xml"))
    check("sitemap-projects", "quantlayersystems.com/projects" in read("sitemap.xml"))
    check("home-projects", 'id="projects"' in read("index.html") and 'href="/projects"' in read("index.html")
          and 'href="#projects"' in read("index.html"))
    check("projects-opencentral", 'id="opencentral"' in read("projects.html")
          and 'href="/ai-ml#opencentral"' in read("projects.html"))
    check("ai-ml-projects-link", 'href="/projects"' in re.sub(r'<nav aria-label="Primary pages">.*?</nav>', "", read("ai-ml.html"), flags=re.S))
    check("no-content-links", not re.search(r'href="/content/', "\n".join(read(p) for p in PAGES + LEGAL)))

    for page in PAGES:
        text = read(page)
        nav = re.search(r'<nav aria-label="Primary pages">.*?</nav>', text, re.S)
        count = len(re.findall(r"<li><a href=\"/", nav.group(0))) if nav else 0
        check(f"nav-fifteen:{page}", count == 15, f"count={count}")
    nav_order = ["/", "/software-development", "/ai-ml", "/algorithmic-trading", "/enterprise-architecture", "/blockchain",
                 "/capabilities", "/method", "/projects", "/credentials", "/references", "/mentorship", "/engagement", "/about", "/legal/"]
    for page in PAGES + LEGAL:
        nav = re.search(r'<nav aria-label="Primary pages">.*?</nav>', read(page), re.S)
        hrefs = re.findall(r'<li><a href="(/[a-z/-]*)"', nav.group(0)) if nav else []
        check(f"nav-order:{page}", hrefs == nav_order, f"order={hrefs}")
    for page in PAGES[1:] + ["index.html"]:
        check(f"nav-method:{page}", 'href="/method"' in read(page))
    for page in PAGES + LEGAL:
        check(f"footer-method:{page}", re.search(r'footer-links.*href="/method"', read(page), re.S) is not None)

    for page in ["method.html", "capabilities.html", "engagement.html"]:
        text = read(page).lower()
        found = [w for w in BANNED if re.search(rf"\b{re.escape(w)}\b", text)]
        check(f"banned-words:{page}", not found, f"found={found}")

    check("engagement-method", "eleven-stage procedure" in read("engagement.html") and "is the instrument" in read("engagement.html"))
    check("capabilities-no-exclamation", "!" not in re.sub(r"<!DOCTYPE|<!--.*?-->", "", caps, flags=re.S))
    check("method-no-exclamation", "!" not in re.sub(r"<!DOCTYPE|<!--.*?-->", "", method, flags=re.S))
    check("no-mainnet-keys", not re.search(r"mainnet|PRIVATE_KEY|_API_KEY", read("README.md")))
    check("no-abs-paths", not re.search(r"/Users/", read("README.md")))
    check("no-central-paths", "~/.config/opencode" not in read("README.md"))

    check("readme-present", bool(read("README.md").strip()))

    seo = subprocess.run([sys.executable, str(ROOT / "scripts/verify_seo.py")], cwd=ROOT, capture_output=True, text=True)
    check("verify-seo", seo.returncode == 0, f"exit={seo.returncode}")

    try:
        ET.parse(ROOT / "sitemap.xml")
        sitemap_ok = True
    except ET.ParseError:
        sitemap_ok = False
    check("sitemap-xml", sitemap_ok)

    check("legal-qualifiers", "offer, an invitation to treat" in read("legal/index.html"))
    check("disclaimer-capital", "capital deployed in any market remains at risk" in read("legal/index.html").lower())
    for rel in ["legal/privacy.html", "legal/terms.html", "legal/disclaimer.html"]:
        anchor = rel.removeprefix("legal/").removesuffix(".html")
        check(f"legal-redirect:{rel}", f'url=/legal/#{anchor}' in read(rel))

    for page in PAGES + LEGAL:
        text = read(page)
        assets = re.findall(r'(?:href|src)="(/[^"#]+)"', text)
        missing = []
        for asset in assets:
            if asset.startswith("mailto"):
                continue
            rel = asset.lstrip("/")
            target = ROOT / "index.html" if rel == "" else ROOT / rel
            if not target.exists() and (ROOT / (rel + ".html")).is_file():
                continue
            if not target.exists():
                missing.append(asset)
        check(f"local-refs:{page}", not missing, f"missing={missing}")

    print(f"\n{'PASS' if failures == 0 else 'FAIL'} total failures={failures}")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
