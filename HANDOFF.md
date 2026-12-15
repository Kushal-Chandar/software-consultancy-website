# Handoff: Rising Edge Labs site (Dec 15, 2026)

Read `CLAUDE.md` first. This file covers what changed since the original handoff, what was checked, and what is still open.

## Branches and commits

| Branch | Commit | What |
|---|---|---|
| `main` | `b0ef638` | First commit: whole site, tests, `noindex` while content is placeholder |
| `main` | `4a23694` | CLAUDE.md note about the GitHub remote and Pages |
| `main` | `e8f65d5` | Phone readability pass (field strength behind text, `tests/phone-sweep.py`) |
| `handover-palettes` | `5056002` | Five earlier palettes added (Ember, Aurora, Graphite, Ultraviolet, Glacier) |
| `handover-palettes` | this file | HANDOFF.md |

`main` is what GitHub Pages serves. The palette branch is not merged and not live.

## What changed since the original handoff

- **3D safety on every device** (`src/gl.html`): pixel ratio capped to GPU texture and renderbuffer limits, `kill()` falls back to the plain backdrop on repeated GL errors, shapes build one per task so text paints first.
- **Readability over the 3D**: bloom 0.4, grain cut, per-section `data-fade` values, soft reading pads, `--soft` colour for small text (`src/style.css`, `src/body.html`).
- **Phones**: sections without `data-chapter` get field strength x0.1 in dark and x0.4 in light (a further x0.8 in light). Manifesto fade 0.2, contact fade 0.3. Constellation lines are off on phones.
- **Text**: humanizer edits in `src/body.html`. The Work section is hidden until there are real projects.
- **Accessibility**: colour panel is a dialog with radio groups and keyboard support, bigger touch targets, focus rings.
- **Head and SEO**: favicon, Open Graph tags, `og.png`, JSON-LD, `robots.txt`. The page is `noindex` and `robots.txt` disallows all until launch. Remove both at launch.
- **Security**: SRI hash on the Lenis script, referrer meta tag.
- **Form**: `FORM_ENDPOINT` in `src/ui.html`, empty means preview only.
- **Palettes**: five added (below).

## Where things are

- Palettes: `src/palettes.py`. Each entry has a label, blurb, two swatch colours, then dark and light values in the key order `K`. Display order is `ORDER`; the new five come after Monochrome. Allowed keys are also listed in the regex in `src/boot.html`. Palette sources: `archive/concept-a-v4.html` (Ember) and `archive/concept-a-v6.html` (the other four).
- Build: `uv run python src/build.py` rebuilds `index.html`.
- Tests (all in `tests/`):
  - `npm test` in `tests/`: shader parse check and jsdom smoke test. Reports `glReady true` and `errors []`.
  - `device-stress.py`: 7 device cases (small GPU limits, 4K at 3x, 320px, no WebGL, GPU errors). Needs the local server and a Chromium path in `EXE`.
  - `phone-sweep.py`: phone screenshots of every section, dark and light. It waits for the field strength (`window.__dbg[0]`) to settle.
- Local server: `uv run python -m http.server 8080` in the repo root.
- Run Python with `uv`, never `python` or `pip`.

## What was checked and how

All in headless Chromium with software 3D (about 1 frame per second), so timings are pessimistic and screenshots must wait for fades to settle.

- **Live site** (`https://kushal-chandar.github.io/software-consultancy-website/`, built from `main`): loaded at 1440x900 and at a 390x844 touch phone. 3D ran (`gl-on`, ready), no console errors, no failed requests, Work section hidden. Looked at three screenshots per size.
- **Phone**: emulated iPhone viewport with touch, scrolled every section in dark and light, no sideways overflow. Fixed the findings listed above and re-shot. The last change (contact fade 0.3) was verified by numbers and tests, not re-shot.
- **Contrast and touch targets**: axe sweep over layouts x palettes x themes with 3D off. 64 combinations on the original eight: 0 violations. 40 combinations on the five new palettes: 0 violations.
- **Palettes by eye**: hero only, dark and light, desktop width.
- **Lighthouse** (earlier today): accessibility 100, SEO 100, best practices 96 to 100, performance 50 to 60 (noisy on a shared machine).
- **Keyboard**: colour panel opens, arrows move, Escape returns focus.
- Device stress: all 7 cases correct. jsdom test: no errors.

## Still broken or untested

- New palettes: only the hero was looked at. Not checked on phone, in the service chapters, the form or the palette menu (13 entries now, may not fit a small screen). Ember, Graphite and Ultraviolet glow brightly in dark; readability over the 3D is not measured for any of them.
- The "text over live 3D" contrast measurement has not been re-run since the latest fade and bloom changes. Last result: 2 of 352 dark samples below 4.5:1, worst 4.0:1.
- Light mode: Kushal said it looked "a little weird" earlier. The fixes since then are not confirmed by Kushal. Ask which part.
- No real iPhone, Android phone, Safari or Firefox test. Kushal's own Firefox showed WebGL buffer-size errors earlier; the cap and fallback were added but the fix is not confirmed there.
- Inside the claude.ai preview frame: not opened from the CLI.
- Centred and Stage layouts: hero shape moved up, only partly re-checked by eye.
- `src/__pycache__/palettes.cpython-312.pyc` is tracked by mistake. Remove it and add `__pycache__/` to `.gitignore`.
- No-3D fallback backdrop (`body.no-gl`) is still a plain gradient and needs a redesign once the look is final.
- GitHub: the default branch on the remote may still say `master` (empty). Pages must deploy from `main`; the owner sets both in repo Settings.

## Open decisions (Kushal's)

- Which palettes to keep. 13 is probably too many for a public review; pick a shortlist. Midnight stays the default until told otherwise.
- Default layout. Split was chosen on Kushal's behalf.
- Whether and how to collect reviewer picks (a small feedback note or form on the page).
- Real content, never invented: contact email, WhatsApp, calendar link, prices, bio and photo, social links, FAQ answers, real sample projects.
- Form endpoint (Formspree, Web3Forms or own backend).
- Domain and hosting. `risingedgelabs.com` was about $11.81 a year on Porkbun on Dec 15. Not bought, nothing deployed beyond the GitHub Pages review copy. Do not buy or deploy without Kushal's say-so.
- At launch: remove `noindex` and the `Disallow`, add canonical, sitemap, `og:url`, absolute `og:image`, real JSON-LD details.

## Do not publish

`docs/company-setup.md` (personal research) is git-ignored and must stay out of this public repo.

## Dec 15, evening: picked up in Claude Duet (branch `palettes-and-fixes`)

Two commits on top of `handover-palettes`, not pushed yet (this session can't push to the repo):

1. **Palettes and fixes**: added Workshop (the very first design, grey and safety orange) and Kiln (round 3, warm paper and orange). That makes 15: the current 8, then 7 under "From earlier rounds" in an 8-column grid that fits a 320px phone, with a one-line description of the chosen palette. Header icons now sit at the right on screens up to 980px (they sat next to the name). The phone hero fade is full-width and soft, with no hard-edged box. The no-3D backdrop is now the rising-edge traces in dots, tinted by the palette. `__pycache__` untracked.
2. **3D strength**: the readability pass had dropped the field to about 0.05 in most text sections on desktop, with bloom 0.4 and a 0.85 scale, so the particles mostly vanished after the chapters. Restored the v10 desktop values and bloom. Phones keep the calm text sections: outside chapters the field is capped at 0.2 before the phone factor.

Checked: jsdom test (15 palettes switch, 4 layouts, no errors), shaders parse. The live site was viewed in a browser with no WebGL, so only the no-3D look was seen by eye; the 3D itself was not seen.
3. **Phone zoom** (Kushal: the mobile site zooms in and out): the canvas is now 100lvh and sized to its own box, so the address bar no longer resizes the 3D while scrolling; reading pads no longer stick out sideways on phones (they made the page wider than the screen); double-tap zoom off, pinch zoom kept.

### Dec 15, late evening
- Ember now has dark purple worked in (violet-black background, lavender particles, purple AI colour) and a faint purple haze over the 3D. Light Ember uses a lilac paper and indigo ink.
- Section labels no longer carry numbers. They jumped from 03 to 05 because Work is hidden.
- Phones and tablets get one "Book a consultation" button at the bottom once the hero scrolls away. It hides at the form and the footer.
- The form can now open the visitor's mail app addressed to you: set `CONTACT_EMAIL` in src/ui.html. `FORM_ENDPOINT` still wins if set.
- The page still has `noindex, nofollow` in src/head.html. Search engines won't list it until that line goes. Remove it once the contact details and prices are real.

### Dec 15, night: Ember only, light mode, plainer copy
- Ember is now the only colour theme (Kushal's pick). The colour swatches are gone from the menu; the button opens the layout picker only. Old palettes are in git history.
- Light mode: lilac paper background, particles in a deep violet ink, drawn smaller (84%) with a softer edge so they read as ink rather than dust. Nothing seen on a real GPU yet; check it on a screen.
- Copy rewritten against the humanizer skill (github.com/blader/humanizer): no forced lists of three, no one-line aphorism closers, no bold mini-slogans, plain headings that say what the section is.

### Dec 15, night: talk less, show more
- Copy cut hard: one-line hero, one line per service with tag chips instead of bullet lists, shorter steps, plans, about and FAQ (6 questions down to 4).
- The made-up sample projects are gone. Add real ones to `PROJECTS` in src/ui.html (title, one-line result, tags, kind, and a photo or short silent loop in a `work/` folder). The Work section and its menu link appear by themselves once the list has one.

### Dec 15, night: new opening shape, intro and logo
- Opening particle shape (scene 0, `shapeEdge`): replaced the logic-analyzer chart with a sheet of 30 signal lines that all step up together, with a little ringing after the edge. Scene 0 is tilted to look down onto the sheet (`ROT[0]` x 0.14 -> 0.5).
- Intro: the field now draws in from left to right over 2.6 s, like a trace on a scope, instead of flying in from all sides.
- Logo: an ember tile with the rising-edge step cut into it (header and favicon). `og.html`/`og.png` still use the old line mark and Midnight gold; regenerate the social image with a browser when convenient.

### Dec 15, late night: the opening is the logo, copy speaks to client problems
- Scene 0 is now the logo in 3D: the rounded tile outline with the mark's step pulled forward into a ribbon of signal lines (same proportions as the header mark). `ROT[0]` is [0.22,-0.38,0] so the logo still reads.
- Copy rewritten around client problems in plain words (no RTOS/DFM/OTA-style terms), with more detail back: hero, manifesto, each service, how it works, plans, about, FAQ (6 questions) and contact.

### Dec 15, night: light mode clearer, launch-ready
- Light mode 3D: dots are full size again (x1.05), more solid (alpha floor 0.72, core 0.95), slightly darker, and blur fades less. Lines a bit stronger (0.28).
- **All real details live in `src/site.json`**: email, form endpoint, WhatsApp, calendar, LinkedIn, GitHub, photo, the four prices, the site URL, and `launch`. Anything empty is left off the page (no "Placeholder" or "TBD" anywhere). Prices show "Price on request" until set. No photo shows the logo tile.
- `launch: false` keeps `noindex` and a robots.txt that blocks search engines. `launch: true` removes noindex, allows indexing and writes sitemap.xml. Then rebuild.
- Head now has a canonical link, og:url and an absolute og:image (from `url`), and the right theme colour.
- New og.png in the Ember look with the tile logo, drawn by `src/og.py` (src/og.html removed).
- `404.html` (built from src/404.html) and `_config.yml`, which keeps notes, sources, tests and the old concepts off GitHub Pages.
- `tests/prod-check.mjs`: axe accessibility rules in both themes, ids, links, headings, leftover placeholder words, em dashes, alt text, head tags, structured data, page size, palette contrast. `npm test` in tests/ runs all three checks.

To go live: fill src/site.json (at least email), set launch to true, `python3 src/build.py`, `cd tests && npm test`, commit, push to main.

### Dec 15, night: review of phones, accessibility, SEO, AI search and UX
- Phones: hero headline sized to fit one line per phrase on small phones (12vw under 560px); tighter header under 400px; 44px tap targets on touch screens.
- Accessibility: theme button is a proper toggle (aria-pressed), header icons hidden from screen readers, form marks the missing field, says what is wrong and moves focus to it; spam trap field for the form service.
- SEO: keyword title (66 chars) and description (144), Twitter tags, apple-touch-icon and logo.png, one JSON-LD graph (Organization + ProfessionalService with every service and plan, WebSite, FAQPage) built from the page's own words so it can't drift; sitemap lastmod.
- AI assistants: `llms.txt` built from the page (summary, services, steps, plans, FAQ, contact); on launch robots.txt welcomes GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended and others.
- UX: `layout` in site.json; the layout switcher disappears and the layout is fixed once `launch` is true. "People usually come to us asking" became "Good questions to bring to a first call" so it makes no claim about past clients.
