"""Site invariants: routes, stage structure, budgets, host files."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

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
"engagement.html",
    "projects.html",
        "legal/privacy.html",
    "legal/terms.html",
    "legal/disclaimer.html",
]


class TestRoutes(unittest.TestCase):
    def test_pages_exist(self):
        for page in PAGES:
            self.assertTrue((ROOT / page).is_file(), page)

    def test_host_files(self):
        self.assertEqual((ROOT / "CNAME").read_text().strip(), "quantlayersystems.com")
        self.assertTrue((ROOT / ".nojekyll").is_file())
        self.assertFalse((ROOT / "content").exists())

    def test_no_content_links(self):
        for page in PAGES:
            self.assertNotIn('href="/content/', (ROOT / page).read_text(), page)


class TestMethod(unittest.TestCase):
    def setUp(self):
        self.method = (ROOT / "method.html").read_text()

    def test_eleven_stage_ids(self):
        ids = re.findall(r'<li id="(stage-[^"]+)"[^>]*>', self.method)
        self.assertEqual(len(ids), 11)
        self.assertEqual(ids[0], "stage-1-mandate-brief")
        self.assertEqual(ids[10], "stage-11-outcome-review")

    def test_promise_and_refusals(self):
        self.assertIn("No delivery begins before a dry run has actually run.", self.method)
        self.assertIn("What we will refuse", self.method)

    def test_no_exclamation(self):
        body = re.sub(r"<!DOCTYPE|<!--.*?-->", "", self.method, flags=re.S)
        self.assertNotIn("!", body)

    def test_reduced_motion(self):
        self.assertIn("prefers-reduced-motion: reduce", (ROOT / "assets/css/method.css").read_text())


class TestCapabilities(unittest.TestCase):
    def setUp(self):
        self.caps = (ROOT / "capabilities.html").read_text()

    def test_group_order(self):
        ids = re.findall(r'id="(group-[^"]+)"', self.caps)
        self.assertEqual(len(ids), 14)
        self.assertEqual(ids[0], "group-lang-systems")
        self.assertEqual(ids[13], "group-assure-security")

    def test_offer_and_types(self):
        self.assertIn("Qualification comes before commitment", self.caps)
        self.assertIn("local binary or cli", self.caps.lower())
        self.assertIn("SCADA or industrial", self.caps)

    def test_icons_decorative(self):
        self.assertEqual(self.caps.count('aria-hidden="true" focusable="false"'), 14)

    def test_no_script(self):
        # aristocrat.js is progressive; the page is complete without it.
        self.assertIn("offer-cards", self.caps)
        self.assertIn("type-chips", self.caps)


class TestPrimaryNav(unittest.TestCase):
    """The primary nav must stay on one line at the desktop bar width.

    Adding or lengthening an item without widening the bar would make long
    labels fold to a second line (the two-column bug). This estimates the
    single-line width from the real CSS constants and fails before that ships.
    """

    # Constants mirrored from assets/css/tokens.css and base.css.
    ROOT_PX = 16                     # no html{font-size} override → browser default
    FONT_XS_REM = 0.694              # --font-size-xs, the nav font size
    LETTER_SPACING_EM = 0.04         # nav letter-spacing
    AVG_GLYPH_EM = 0.62              # conservative average advance for the UI font
    GAP_PX = 16                      # gap: 0 var(--space-3)  → 0.25rem*4
    PAD_PX = 24                      # padding: 0 var(--space-4) → 0.25rem*6, each side
    BAR_MAX_REM = 88                 # width: min(88rem, 96vw) on desktop

    def _labels(self, html):
        import html as _html
        nav = re.search(r'<nav aria-label="Primary pages">.*?</nav>', html, re.S)
        self.assertIsNotNone(nav, "primary nav missing")
        bar = re.sub(r"(</summary>).*?</details>", r"\1", nav.group(0), flags=re.S)
        raw = re.findall(r"<li><a [^>]*>(.*?)</a></li>|<summary>(.*?)</summary>", bar, re.S)
        return [_html.unescape(re.sub(r"<[^>]+>", "", a or s)).strip() + ("" if a else " ▾") for a, s in raw]

    def test_nav_groups_reach_every_page(self):
        for page in PAGES:
            nav = re.search(r'<nav aria-label="Primary pages">.*?</nav>', (ROOT / page).read_text(), re.S)
            self.assertEqual(len(re.findall(r"<li><a ", nav.group(0))), 15, f"{page}: expected 15 nav links")
            self.assertEqual(nav.group(0).count('<li class="nav-group"><details>'), 3, page)

    def _single_line_px(self, labels):
        font_px = self.FONT_XS_REM * self.ROOT_PX
        per_char = font_px * self.AVG_GLYPH_EM + font_px * self.LETTER_SPACING_EM
        text = sum(len(l) for l in labels) * per_char
        gaps = max(0, len(labels) - 1) * self.GAP_PX
        return text + gaps

    def test_nav_fits_one_line(self):
        inner = self.BAR_MAX_REM * self.ROOT_PX - 2 * self.PAD_PX
        for page in PAGES:
            labels = self._labels((ROOT / page).read_text())
            self.assertEqual(len(labels), 7, f"{page}: expected 7 top-level nav items")
            width = self._single_line_px(labels)
            self.assertLessEqual(
                round(width), inner,
                f"{page}: nav needs ~{round(width)}px but the bar is {inner}px. "
                f"Widen --bar in base.css or shorten a label before adding items.",
            )

    def test_nav_links_dont_wrap(self):
        css = (ROOT / "assets/css/base.css").read_text()
        self.assertRegex(
            css,
            r'nav\[aria-label="Primary pages"\] a \{[^}]*white-space:\s*nowrap',
            "nav links must set white-space:nowrap so labels never fold",
        )
        rule = re.search(
            r'@media \(min-width: 48\.01rem\) \{\s*nav\[aria-label="Primary pages"\] \{([^}]*)\}',
            css,
        )
        self.assertIsNotNone(rule, "desktop bar-widening rule missing")
        body = rule.group(1)
        self.assertIn("width: min(88rem, 96vw)", body)
        # The nav has a hover lift (transform: translateY) — centring the wide bar
        # with transform/left would be replaced on hover and make the bar jump.
        self.assertNotRegex(body, r"\btransform\s*:", "centre the bar with margins, not transform")
        self.assertNotRegex(body, r"(^|[;\s])left\s*:", "centre the bar with margins, not left")
        self.assertIn("margin-inline", body)
        # Narrower desktops wrap whole items onto a centred row — never clip or split a label.
        self.assertRegex(
            css,
            r'@media \(min-width: 48\.01rem\) \{[^@]*nav\[aria-label="Primary pages"\] ul \{[^}]*flex-wrap:\s*wrap',
            "desktop nav list must wrap whole items instead of clipping",
        )
        # The visible frame must hug the items, not span the whole centring bar.
        self.assertIn("border: 0", body, "the wide desktop nav must not draw the frame")
        self.assertRegex(
            css,
            r'@media \(min-width: 48\.01rem\) \{[^@]*nav\[aria-label="Primary pages"\] ul \{[^}]*width:\s*fit-content[^}]*border:\s*1px',
            "desktop frame must sit on the fit-content list",
        )


class TestBudgets(unittest.TestCase):
    def test_budgets(self):
        self.assertLess((ROOT / "assets/css/method.css").stat().st_size, 12288)
        self.assertLess((ROOT / "assets/js/method.js").stat().st_size, 4096)

    def test_svg_budgets(self):
        for svg in (ROOT / "media/derived/method").glob("*.svg"):
            self.assertLess(svg.stat().st_size, 6144, svg.name)

    def test_icon_budgets(self):
        for svg in (ROOT / "media/derived/capabilities").glob("*.svg"):
            self.assertLessEqual(svg.stat().st_size, 320, svg.name)


if __name__ == "__main__":
    unittest.main()
