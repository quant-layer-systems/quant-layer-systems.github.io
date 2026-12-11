# Plan — present OpenCentral on quantlayersystems.com

Owner: operator. Executed by a session in this repository. No step publishes, pushes or creates a
remote repository without the operator's explicit approval.

## 0. Goal
Present OpenCentral — a governed multi-agent software build system — as Quant Layer Systems' flagship AI
engineering work, on the home page and the AI/ML page, linked to the public blueprint repository
`quant-layer-systems/opencentral-blueprint`. Show *what* it is and *why* it is built this way; never *how* it
is implemented.

## 1. Confidentiality rule (applies to every step)
Allowed: architecture, principles, the guard model, the agent hierarchy, the decision rationale, diagrams.
Forbidden: prompts, agent configurations, skill files, verifier code, policy code, catalogue data, internal
document names or line references, model routing tables beyond "cross-vendor", any file copied from the
private repository. When in doubt, leave it out and ask the operator.

## 2. Preconditions
1. The blueprint README exists in `../opencentral-blueprint/README.md` and is approved by the operator.
2. The operator has created `github.com/quant-layer-systems/opencentral-blueprint` (public) and pushed the
   README. The session does not create it.
3. Read the site first: `index.html`, `ai-ml.html`, `capabilities.html`, `method.html`, `sitemap.xml`,
   `TECHNICAL_SPEC.md`, `README.md`, `tests/`, `scripts/`, `Makefile`, `.github/`. Note the existing card,
   section, heading and link conventions and reuse them exactly.

## 3. Changes
### 3.1 Home page (`index.html`)
- One feature card in the existing card grid, same markup as its siblings:
  - Title: **OpenCentral — governed AI build system**
  - Text (≤ 35 words): "A multi-agent engineering system that proves before it builds: cross-vendor AI
    review, tamper-evident gates, hard cost limits, and honest refusals when the evidence is not there."
  - Link: `ai-ml.html#opencentral`.

### 3.2 AI/ML page (`ai-ml.html`)
- New section `id="opencentral"`, placed first among the project/work sections.
- Content blocks (reuse existing section styles):
  1. **Lead (2–3 sentences):** what OpenCentral is and the problem it solves (AI agents that confidently
     build what they cannot support).
  2. **Four differentiators** (icon + heading + one sentence each):
     - *Proof before trust* — every check must be seen failing on a deliberately broken input first.
     - *AI that checks AI* — every output reviewed by a model from a different vendor.
     - *Tamper-evident governance* — hash-chained gate records anchored in version control.
     - *Honest refusal* — a named reason and the request that would close the gap, never a guess.
  3. **Agent hierarchy diagram** (SVG, in `assets/`): operator → entry → coordinator → phase lead →
     workers / reviewers. Static SVG, no external scripts.
  4. **Guard table** (4–6 rows): risk → guard. Same rows as the blueprint README "Guards" section.
  5. **CTA:** "Read the architecture blueprint →" linking to the GitHub repository (opens in the same tab;
     `rel="noopener"` if a new tab is used).

### 3.3 Optional, only if the existing structure supports it
- `capabilities.html`: one bullet under AI/ML capabilities linking to `ai-ml.html#opencentral`.
- `method.html`: one sentence connecting the site's method to OpenCentral's "gates decided in advance".

### 3.4 Housekeeping
- `sitemap.xml`: unchanged unless a new page is added (none planned).
- Page `<title>`/meta description of `ai-ml.html`: add "multi-agent" and "AI governance" if it fits the
  existing length.
- No new third-party scripts, fonts or trackers.

## 4. Copy rules
- Present tense, factual, no superlatives without a mechanism behind them.
- No claims of clients, deployments, certifications or metrics that do not exist.
- Wording consistent with the blueprint README (same names for the same concepts).
- English, same tone as the existing pages.

## 5. Checks before handing back
1. Run the repository's own checks (`Makefile` targets, `tests/`, `.github` workflows locally where possible).
2. HTML validates; all internal anchors and the GitHub link resolve; no broken image.
3. Page renders on mobile width (360 px) and desktop.
4. Grep the diff for forbidden terms: prompt text, internal doc names, file paths of the private repo.
5. Present the diff to the operator. **No commit or push without approval.**

## 6. Done when
- Home card and AI/ML section live in the working tree, checks green, operator approved the diff.
- The operator commits and pushes.
