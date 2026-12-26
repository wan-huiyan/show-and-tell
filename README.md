<h1 align="center"><img src="docs/readme/banner.svg" width="100%" alt="show-and-tell"/></h1>

<p align="center">
  <img src="docs/readme/how-it-works.svg" width="720" alt="A small film. A star in a bow tie shows findings to its boss, a capybara in glasses: recomputing partitions, no incremental layer. The boss gets dizzy. The star turns the page and tells it as a kitchen where a tired cook chops yesterday&#x27;s onions again while the oven is off. The real number, about 70 percent, stays beside the picture. The catch gets its own box: big-delivery nights may still run late. Then each claim is checked against the source, and will halve it becomes could halve it. Now the boss can follow the page."/>
  <br/><sub>A drawn story with made-up numbers, taken from <a href="#example">the example page that comes with the skill</a>.</sub>
</p>

<p align="center">
  <a href="https://github.com/wan-huiyan/show-and-tell/releases"><img src="https://img.shields.io/github/v/release/wan-huiyan/show-and-tell" alt="GitHub release"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/wan-huiyan/show-and-tell" alt="license"/></a>
  <a href="https://github.com/wan-huiyan/show-and-tell/commits"><img src="https://img.shields.io/github/last-commit/wan-huiyan/show-and-tell" alt="last commit"/></a>
  <a href="https://claude.com/claude-code"><img src="https://img.shields.io/badge/Claude_Code-skill-orange" alt="Claude Code skill"/></a>
  <a href="#the-aesthetic-is-the-point"><img src="https://img.shields.io/badge/aesthetic-arcade%2Fpixel-b06bff" alt="aesthetic: arcade, pixel"/></a>
</p>

> **Turn a technical finding into a page your boss can follow, with the bad news left in.** Before you send it, the page is checked against your source.
> In [our tests](#-two-honest-self-tests) a plain "please double-check this" caught just as many slips, so what you get is a check that is never
> skipped, not a sharper one.

<a id="example"></a>
<p align="center">
  <a href="assets/template.html"><img src="docs/readme/example-page.gif" width="720" alt="A recording of the example page being used. It opens on: Why the nightly numbers are late. It scrolls to a tired chef chopping seven of yesterday's onions again beside an unplugged oven, opens the engineer's note, switches to the light paper look, shows a bar for tonight's 4 hours 10 minutes against an estimated 2 hours, and switches to the midnight look."/></a>
  <br/><sub>The bundled example page in use: scroll, open an engineer's note, switch the look.</sub>
</p>

## 🖼️ About the demo (shown above)

The recording shows the bundled template, with its tag line and footer filled in. It's a complete, self-contained worked example: a slow overnight job explained as **a kitchen prepping tomorrow's meals**. The numbers are made up.

- The number is in the picture and under it: seven onions are yesterday's, chopped again, only two are new, and the caption says `~70%`.
- The bad news, a rare "big delivery" night the fix helps less on, gets its own honesty box, not a hedge.
- An engineer's note maps the metaphor back to the mechanism: "re-chopping onions" → "recomputing unchanged partitions."

To try it, download [`assets/template.html`](assets/template.html) and open it in any browser. `python3 scripts/check_html.py assets/template.html --template` runs the checker on it (the `--template` flag allows the template's own unfilled `__TITLE__` slot).

<details>
<summary><strong>The whole example page in one picture</strong>, limits box and receipts included</summary>
<p align="center"><img src="docs/readme/example-page.png" width="600" alt="The whole example page: the short version, the chef and the onions, what a fix could buy with an estimated 2 hours, the limits, what is next, and a table of receipts"/></p>
</details>

<img src="docs/readme/bunting.svg" width="100%" alt=""/>

## ✨ What it does

You just finished something technical — a debugging session, a research result, a measurement, a jargon-heavy analysis doc. Someone busy or non-technical (a boss, a PM, a client) needs to *understand* it. A raw markdown dump won't land. A marketing-y summary they won't trust.

**show-and-tell** produces a single self-contained HTML page that explains the work in plain English, using one everyday metaphor carried all the way through, including the bad news. It translates, it doesn't dumb down: the non-expert gets the gist and the honest bottom line, and the engineer finds the exact version in the asides.

The proven recipe:

| Ingredient | Why it matters |
|---|---|
| 🎯 **One metaphor, held all the way through** | A retrieval system → *a robot librarian who finds the right card.* "Finds it half the time / shouts on every step" → *a librarian who's right half the time but interrupts constantly.* The metaphor is the scaffold the non-expert hangs everything on — so it has to carry the limits too, not just the wins. |
| 🔢 **The real number beside every plain claim** | Not "it works pretty well" — "finds the right answer about **half** the time" *and* the `~51%` bar. Plain words carry the meaning; the number carries the credibility. Honest, not dumbed-down. |
| 🛠️ **"Engineer's note" asides** | A muted, folded layer with the precise mechanism / metric name / exact method. The lay reader's eye skips it; the technical reader drops in. One document, two audiences. |
| ⚖️ **A foregrounded honesty box** | "Here's what we're NOT sure of" gets its own box, not a footnote. Small sample, floor-not-ceiling caveats, the unmeasured bits. This is what separates a translation from a sales pitch. |
| 🕹️ **A cute arcade/pixel aesthetic** | Dark bg, neon bars, fairy-dust palette, animated fills. Opens straight from `file://`: no build step, no server. |
| 🎨 **Three reader-switchable themes** | A 🎮/📄/🌌 toggle (top-right; it remembers the choice): **arcade** (default), a print-friendly **paper** light theme, and **midnight**. First visit follows the reader's OS light/dark preference — a light-mode boss lands on paper, not a dark arcade. Print it clean. |
| 🖼️ **A picture for every finding** | Drawn any way that lands — a scene, a cartoon, a comic strip, a diagram; the template's example is a tired chef re-chopping yesterday's onions *while the oven sits unplugged*. Theme-coloured art recolours itself across all three themes and print. Rule: the picture shows the finding and carries the bad news too. |
| 🔎 **A bundled fact-verifier** | Translation drifts. A separate verifier ([`references/fact-verifier.md`](references/fact-verifier.md)) checks every plain claim, number, and the metaphor against the technical source — number-binding, magnitude/causal/metaphor drift, omissions **in both directions** (dropping a reassuring fact leaves the report scarier than its source, and that is drift too), and completion claims against real state rather than prose — and **fails loud** when it can't find the basis. Reduces drift; doesn't replace a human skim. |

It ships a **proven HTML template** ([`assets/template.html`](assets/template.html)) you copy and re-bind, plus a **render-safety checker** ([`scripts/check_html.py`](scripts/check_html.py)). The checker catches the silent "half the page is invisible" CSS-variable bug, and also checks that the three themes match, that tags are balanced, that the page fetches nothing from the network, that motion can be switched off, that every figure has a text alternative and no hardcoded colours that break a theme, and that the page stays within its word budget. It checks structure only; see [Limitations](#-limitations).

## 🚀 Quick Start

Just describe what you want, in plain words:

> **You:** "Explain these benchmark findings in plain English for my boss — make it pretty and shareable."
>
> **Claude:** *sketches a first plain version, one picture per finding → reads your source closely → picks one metaphor that carries the whole story (wins AND limits) → copies the template → re-binds each slot with your real numbers → draws each finding → adds engineer's notes → runs the fact-verifier against your source → runs the render check → opens the HTML for you.*

It also fires on phrases like *"make this readable,"* *"so my team can understand it,"* *"a one-pager / recap / writeup,"* *"translate these results for a lay audience,"* or *"turn this analysis doc into a friendly explainer"* — even if you never say the word "HTML."

## 🔎 Check a summary you already have

No page to build. Give it the source and the summary, whoever wrote it:

> **You:** "Check this summary against the source." (or "Does this recap overstate anything?" / "What did this write-up leave out?")
>
> **Claude:** *runs the fact-verifier prompt over the two texts and lists the claims that drifted, the claims with no basis, and what was left out. If either text is missing or cut off it says it could not check.*

In [our tests](benchmarks/) a plain "please double-check this summary against its source" caught just as many slips: 32 of 32 on invented texts, and 39 of 39 on [ten real public documents](benchmarks/public-documents/).

## 📦 Installation

**Plugin install (Claude Code marketplace):**

```bash
/plugin marketplace add wan-huiyan/show-and-tell
/plugin install show-and-tell@wan-huiyan-show-and-tell
```

**Or git clone:**

```bash
git clone https://github.com/wan-huiyan/show-and-tell.git ~/.claude/skills/show-and-tell
```

Claude Code reads `~/.claude/skills/show-and-tell/SKILL.md` on the next session and the skill is live.

**Cursor (2.4+):**

```bash
git clone https://github.com/wan-huiyan/show-and-tell.git ~/.cursor/skills/show-and-tell
```

<img src="docs/readme/bunting.svg" width="100%" alt=""/>

## 🆚 Without vs With

| | **Plain markdown dump** | **With show-and-tell** |
|---|---|---|
| What the boss sees | A wall of bullet points, jargon, p-values | One metaphor they already understand, big honest takeaway up top |
| Trust | "Is this spin? Is it real?" | Real number next to every plain claim; limits in their own box |
| The technical reader | Either bored (too simple) or fine (it's their write-up) | Drops into "engineer's note" asides — nothing dumbed-down-to-wrong |
| The bad news | Buried, or quietly omitted | Carried by the same metaphor, called out plainly |
| Shareable? | "Let me clean this up first…" | Forward the `.html` — opens anywhere, no build |
| Pretty? | 😐 | 🎪 arcade theme, animated bars, fairy dust |

The "Without" column isn't a strawman — a markdown summary is a perfectly reasonable default. show-and-tell is for the moment that summary needs to *land* with someone who didn't do the work.

## ⚙️ How it works

| Step | What happens |
|---|---|
| 1. **eli5 pass** | In the style of the [eli5](https://github.com/anthropics/claude-plugins-community/tree/main/eli5) skill: explain each finding picture-first, no jargon, to someone who knows nothing. Its output is the plan for the report — the metaphor, one sentence per finding, and the picture that shows each sentence. |
| 2. **Read the source** | Extract the real numbers, the bottom line, the limits, what was produced. The report is only as honest as your grasp of the facts. |
| 3. **Choose the metaphor** | Start from what the framing pass surfaced; keep it if it survives the real numbers and the bad news. Everyday and concrete (kitchen, librarian, mail room) — if it can only express the wins, it's the wrong metaphor. |
| 4. **Copy the template** | [`assets/template.html`](assets/template.html). Keep the `<style>` block as-is (proven arcade theme); re-bind the content slots. |
| 5. **Write plain** | Short sentences, second person. Name a thing once in metaphor, then reuse it. Jargon → cut it or move it to an engineer's note. |
| 6. **Pair every claim with evidence** | A labelled bar or a stat tile. Never invent a number to fill a tile. |
| 7. **Draw each finding** | One picture per finding, drawn any way that lands — a scene, a cartoon, a comic strip, a diagram — as long as it shows the finding itself and the catch, and opens offline. Animated only when the finding is a change; the still frame carries the point for print and reduced motion. |
| 8. **Check it against the source** | A separate reader gets your source and the page, and runs the [fact-verifier](references/fact-verifier.md) over every claim, number, caption and the metaphor. Claude is told to fix whatever drifted or has no basis before it hands you the page. |
| 9. **Verify the render** | `python3 scripts/check_html.py your-report.html`: the checker described under [What it does](#-what-it-does). Structure only: for anything interactive, or the page's width on a phone, load it in a browser. |
| 10. **Open it** | `open` (macOS) / `xdg-open` (Linux) / `start` (Windows) `your-report.html` so the user sees it immediately. |

<a id="the-aesthetic-is-the-point"></a>

## 🕹️ The aesthetic is the point

![show-and-tell pixel picture: a little presenter at an easel under a spotlight](docs/banner.png)

The warm, playful arcade styling (dark + neon/coin/violet, animated fills, a little fairy dust) isn't decoration for its own sake — it's what makes a person *want* to read a technical report. But the substance stays straight. You're not spinning; you're translating. The fun packaging only works wrapped around genuinely honest content.

<img src="docs/readme/bunting.svg" width="100%" alt=""/>

## 🔬 Two honest self-tests

Three tests so far: one pilot, then two larger ones. In none of them did the skill beat asking without it.

We ran the skill against its own ethos: one real, number-heavy finding, explained two ways — careful ad-hoc prompting vs. this skill + its fact-verifier — scored blind against the source.

Finding (a pilot, not a proof): careful prompting is already good. The skill's *first draft* shipped two subtle number drifts a plain prompt didn't (a stat bound to the wrong sub-group; an invented "per-session" scope). The bundled fact-verifier caught both — which is the point: writing the metaphor is itself where a number drifts, and the verifier is what catches it. On this input the skill as a whole *matched* careful prompting; it did not beat it.

A larger test used ten invented source and summary pairs with 32 planted slips ([`benchmarks/`](benchmarks/)). **It was a tie:** a plain "please double-check this summary against its source" caught all 32, and so did the fact-verifier, which also flagged more sentences that were fine (5 or 6 of 20, against 3). A second test on [ten real public documents](benchmarks/public-documents/) with 39 planted slips was a tie too: both caught all 39 and flagged no true sentence. What the skill adds is that the check always runs and always looks for what was left out, not that it finds more.

## 🚧 Limitations

Honesty box for the skill itself (of course it has one):

- **It's for a lay or busy audience — not your rigorous internal write-up.** If you need the full, precise, every-caveat analysis doc, write that instead. This is the *translation*, not the source of truth.
- **It's only as honest as your grasp of the facts.** The skill can't invent rigor you don't have. Garbage understanding in → confidently-wrong explainer out. Read the source material properly first.
- **A forced metaphor can mislead.** If the everyday image only fits the good parts and you stretch it over the bad parts, you'll distort the meaning. The fix is to pick a *different* metaphor, not to abandon the metaphor mid-report. Two candidates in your head; keep the one that carries the whole story.
- **Static HTML, by design.** No live data and no dashboard. The only moving parts are the theme switch, the engineer's notes that fold open and the pictures that draw themselves once. That's a feature (it opens anywhere from `file://`), but it's not a tool for live monitoring. When a page asks its reader to decide something, the skill adds tick boxes with [promptback](https://github.com/wan-huiyan/promptback).
- **`check_html.py` is a render-safety net, not a fact-checker, and it validates the page's structure, not the page working.** It catches invisible text and broken tags; it cannot tell you whether your numbers are right or your metaphor is honest. That part's on you. It does not parse attribute values and it does not execute the page. Measured: on a page whose one interactive widget was dead because of an unescaped apostrophe inside an attribute, it returned the same CLEAN verdict as on the working page. A pass is "the structure is sound", nothing more, and its own output says so.

## 🧩 Dependencies

- **Required:** nothing. The output is a single self-contained HTML file (inline CSS, no external fonts, no build, no server — just a small inline script for the theme switch, the drawn-in pictures and printing) — it opens in any browser straight from disk.
- **Optional:** `python3` for the render-safety check (`scripts/check_html.py`). Without it you lose the automated invisible-text guard but the skill still works. A browser is optional too, and it is the only thing that can tell you the page runs and fits.

<details>
<summary>✅ Quality checklist: 10 things a good show-and-tell guarantees</summary>

- One metaphor, named once and reused, that carries the wins **and** the limits.
- Every plain claim paired with its real number (bar or tile) — no number-free spin, no spreadsheet-without-words.
- A ≤40-word honest TL;DR a reader could stop after, and a word budget (≤60 per section, ≤350 per page) the checker enforces.
- Limits foregrounded in their own box, not a footnote.
- Engineer's notes where the plain version loses something a technical reader wants.
- If it corrects an earlier claim (even your own), it says so plainly.
- No invented numbers to fill a tile.
- A picture per finding: drawn any way that lands, self-contained (inline SVG, CSS, emoji or `data:` images), theme colours or `data-palette="own"`, the bad news drawn in, and an `aria-label` that states the finding.
- Passes `check_html.py`: balanced tags, every CSS var defined, theme parity across 🎮/📄/🌌, self-contained (no render-time network), figures labelled, no hardcoded colours, reduced-motion rule present, word budget, no leftover `__PLACEHOLDER__`. (Structure only — it does not parse attribute values or run the page.)
- The fact-verifier ran and its **omission list has entries pointing both ways**, or you know why it doesn't; every "done"/"merged"/"cleared out" was checked against real state, not against a document describing the work.

</details>

<img src="docs/readme/bunting.svg" width="100%" alt=""/>

## 🔗 Related

- **[publish-skill](https://github.com/wan-huiyan/publish-skill)** — the skill used to package and ship this repo.
- **[pixel-art](https://github.com/wan-huiyan/pixel-art)** — drew the pixel presenter above; one option among many for a report's pictures (swap its literal colours for theme vars).
- **[eli5](https://github.com/anthropics/claude-plugins-community/tree/main/eli5)** — step 1 of the build works in its style. eli5 on its own is also the right tool when there is no source document to be faithful to and you just want a topic explained simply.

## 📜 Version History

<details>
<summary><strong>All 9 releases</strong>, from v2.6.0 (24 December 2026) back to v1.0.0 (4 June 2026)</summary>

- **v2.6.0** (2026-12-24) — **check a summary the skill did not write.** New mode in `SKILL.md`, three trigger phrases in the description, and the fact-verifier prompt no longer assumes the text is a show-and-tell report. It now also stops when the text to check is missing or cut off. With the new wording it tied with a plain request again, on [ten real public documents](benchmarks/public-documents/).

- **v2.5.1** (2026-12-23) — **the skill description was over the 1,024-character limit** (1,516). It is now shorter and keeps the same trigger phrases; nothing else in the skill changed. The README lists the plugin install first. New: a `benchmarks/` folder with ten invented source and summary pairs, planted slips and an answer key, **not run yet**, and two CI checks (description length, answer key matches the cases).

- **v2.5.0** (2026-11-04) — **pictures first, far fewer words, motion where the point is a change.** Reports were still too wordy and their one optional figure drew the metaphor's setting (a chef in a kitchen) instead of the finding.
  - **A word budget, enforced.** `check_html.py` now fails a page with more than 60 visible words in the hero or any section, or more than 350 on the page. Collapsed engineer's notes, tables, SVG and the footer don't count; the honesty box does and is never collapsed. The old template fails it (568 words); the new one passes.
  - **Every finding gets a picture, drawn however shows it best** — scenes, characters, cartoons, comic strips, cutaways, CSS art, a chart only when it's truly clearest. The old rules that pushed every figure into theme-coloured pixel `<rect>`s are gone, and the template's first figure is now a scene: a tired chef re-chopping yesterday's onions while the oven sits unplugged. What stays fixed: the picture shows the finding and the catch (cover test: hide the caption — can you still say the finding?), its aria-label is the one-sentence finding, and it opens offline. A figure that needs its own colours adds `data-palette="own"` and brings its own background; `check_html.py` allows hardcoded colours inside it and still fails them anywhere else.
  - **The eli5 pass is kept, not thrown away** — its one sentence and picture per finding become the plan for the report.
  - **Animation, following the `animate` skill**: only when the finding is itself a change; plays once on scroll; the base style is the final frame, so no JS, reduced motion and print all show the still — verified in a browser for each. `check_html.py` fails `@keyframes` with no reduced-motion rule.
  - Fact-verifier check 7 now covers an animated figure's end state and what the motion implies.

- **v2.4.0** (2026-09-09) — **an eli5 framing pass is now step 1 of the build.** Before reading the source, do a throwaway picture-first explanation in the style of the [eli5](https://github.com/anthropics/claude-plugins-community/tree/main/eli5) skill: no jargon, aimed at someone who knows nothing. Nothing from it ships. Its job is to surface the metaphor the whole report will hang on, the one sentence an outsider needs, and the one scene you would draw — *before* the real numbers and caveats pull the language back toward jargon. It also reveals early when a topic has no single clean picture, which means it wants splitting into more than one report or figure. Step 3 (choose the metaphor) now starts from what the pass surfaced rather than from a blank page. The build list and the README's "How it works" table are renumbered accordingly; no behaviour changed in the template, the fact-verifier, or `check_html.py`.

- **v2.3.0** (2026-08-07) — **the fact-verifier was blind to what a report leaves out.** Six changes:
  - **Omissions count in both directions** (check 5). Dropping a caveat was the only kind it named. Dropping a *reassuring* fact leaves the report scarier than its own source, and two passes over one real report missed the same two instances.
  - **Omissions get their own output rows, with a verdict.** An omission has no claim to quote, so it fell straight through a table of quoted claims.
  - **New check 9 — "done" is checked against real state, never prose.** A source describing a clean-up reads as support for "was cleared out" while the pull request doing it is still open. The dispatch prompt gained a third input saying where that state is.
  - **`check_html.py` states its limits in its own pass line.** It checks structure, so it cannot see a broken attribute value, a page that fails to run, or one that runs off the side of a phone.
  - **Template layout fix** for the last of those: a long file path in a receipts cell had nowhere to break, and two real reports came out **527px and 691px wide inside a 390px viewport**.
  - **New `tests/check_versions.py` in CI** — the four version fields must agree, and against a base ref, shipped content must actually have been bumped.

  **It also restores 40 lines that were never published.** A local plugin cache labelled 2.2.0 held the whole *"if the report asks the reader anything, make it tickable"* preference — a 31-line section plus a pointer to it and a seven-line edit to step 8. No branch or release in this repository carried any of it, so the next plugin update would have replaced that folder. The 31-line section is restored byte for byte; the step-8 edit was reworded. *(This entry, the v2.3.0 release notes and the merge commit first said **41** lines. That was `grep -c '^+'` over a unified diff, which counts the `+++` header line as an addition. Measured: 40 added, 2 removed, 208 → 246 lines.)*

- **v2.2.0** (2026-07-08) — the fact-verifier now names two drift modes it was missing: **sub-group / category mis-binding** (a real number bound to the wrong subset) and **invented scope qualifiers** (a `per-session` / `per-run` / "every" the source never stated); its framing is sharpened to *fidelity-to-your-source* (not world-truth); SKILL.md now flags that **the metaphor/prose layer is itself a drift surface** (keep the metaphor light on number-dense findings; let engineer's-notes carry sub-group boundaries); README lede repositioned to lead with the honesty/anti-drift discipline; added an **honest self-test** section. All grounded in an n=1 A/B pilot.
- **v2.1.0** (2026-07-03) — a **metaphor-illustration slot** (`figure.figure`: inline-SVG pixel scenes, theme-var colours, "the picture carries the bad news too" — with a [pixel-art](https://github.com/wan-huiyan/pixel-art) integration path); themes now **auto-detect the reader's OS light/dark preference** on first visit; `check_html.py` grew four checks (theme parity, self-contained guard, figure text-alternatives, hardcoded-colour detection); the fact-verifier now checks **figure captions** for drift; accessible bar charts (`aria-label`s); cross-platform open instructions; a `sync-plugin.sh` + CI guard so the plugin copy can't drift from the root skill.
- **v2.0.0** (2026-06-04) — a **theme switcher** (🎮 arcade / 📄 paper-light / 🌌 midnight, print-friendly) baked into every report; a bundled **fact-verifier** (`references/fact-verifier.md`) that checks the plain-English claims against the technical source for *drift* before you ship; banner + README polish.
- **v1.0.0** (2026-06-04) — first public release. Plain-English explainer skill + proven `template.html` (kitchen worked example) + `check_html.py` render-safety checker + pixel banner.

</details>

## License

MIT — see [LICENSE](LICENSE). Use it, fork it, ship pretty honest reports. 🎪

*Meow meow \~^.^\~*
