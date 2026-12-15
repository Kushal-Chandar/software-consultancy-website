# Rising Edge Labs website: handoff for Claude Code

This folder is the website for **Rising Edge Labs**, Kushal's engineering consultancy based in India. It was built over several rounds in Claude Duet on Dec 14 and 15, 2026. This file is everything a new session needs to pick it up. Read it before you change anything.

## What the site is for

Kushal's goal, in their own words: a 3D site so good and professional that "people will want to come for my consultation". Everything on the page leads to one action: **book a consultation**.

The company, as Kushal describes it:
- "pre ai principles with post ai speed". That line is the tagline and the main idea of the site.
- It's a consultancy, **AI-assisted, not AI-first**. Kushal was firm about this. Don't market it as an AI company.
- Services: software, firmware, hardware design, AI setups (one-time and ongoing), and AI content videos.
- Kushal describes themselves as an AI workflow expert, model expert and "token maxxer". The AI setups section uses that angle: picking models per task, keeping token spend sensible.

The name "Rising Edge" comes from digital circuits. A signal has to settle before the clock's rising edge, and then everything switches at once. The site uses that as the metaphor: settle the thinking first (pre-AI principles), then move fast (post-AI speed). Kushal likes the name because people who aren't technical still get it. The name must end in "Labs".

## Current state (v10)

- `index.html` is the finished page. It's a single self-contained HTML file and needs no build step to run.
- It hasn't been viewed in a real browser yet. It was built in a cloud sandbox with no browser. The shaders parse, and a jsdom run (see `tests/`) shows no errors, but nobody has looked at it with their own eyes. **Your first job is to open it in Chrome, at desktop and phone sizes, and check it properly.**
- A private preview of this version exists on claude.ai, but you won't be able to open it from Claude Code.

### Run it

```bash
cd rising-edge-labs-site
python3 -m http.server 8080
# then open http://localhost:8080
```

Use a local server rather than double-clicking the file. The 3D engine is an ES module that loads three.js from a CDN.

## How the page is built

### Files

```
index.html          the site (built output, safe to edit directly too)
src/                the parts index.html is built from
  head.html         <head> start: meta tags, title, search description
  boot.html         tiny script that sets theme, palette and layout before paint
  preload.html      import map for three.js, module preloads, fonts
  palettes.py       the 8 colour palettes (dark and light values for each)
  style.css         all the page CSS
  body.html         all the markup (swatches are injected at %%SWATCHES%%)
  ui.html           page UI script (menus, pickers, reveals, form)
  gl.html           the 3D engine (one ES module)
  build.py          python3 src/build.py rebuilds index.html from the parts
tests/              shader parse check and a jsdom smoke test
archive/            earlier versions (v3 to v9, concepts B and C), for reference
docs/               name and domain research, the design history, and company-setup.md (India tax and entity research, Dec 12, nothing filed)
```

`python3 src/build.py` rebuilds `index.html` byte for byte from `src/`. You can also drop the build and edit `index.html` directly. Just pick one, so the two don't drift apart.

### Libraries (all loaded from CDNs, nothing to install)

- three.js 0.170.0, as ES modules via an import map from jsdelivr, with EffectComposer, RenderPass, UnrealBloomPass, OutputPass and ShaderPass.
- Lenis 1.1.13 for smooth scrolling. Desktop only, loaded async.
- Fonts: Geist and Geist Mono from Google Fonts.

### The 3D engine (`src/gl.html`)

There's one fixed full-screen WebGL canvas (`#gl`) behind the page. It holds a single particle field: 40,000 particles on desktop and 16,000 on small screens. As you scroll, the field morphs between 8 shapes.

| Scene | Shape | Used by |
|---|---|---|
| 0 | Logic-analyzer traces that rise together (the "rising edge") | hero, and the calm sections |
| 1 | Code panels | Software |
| 2 | Microchip | Firmware |
| 3 | Circuit board | Hardware design |
| 4 | Infinity loop | AI setups |
| 5 | Video screen | AI videos |
| 6 | Portal | Contact |
| 7 | The company name in particles, with a rising-edge underline | Footer |

Scene 7 draws the name from `[data-brand]` onto a 2D canvas and samples it. If no canvas is available, it falls back to scene 0.

The engine has no hard-coded list of sections. Any element with `data-scene` becomes an anchor, and the field blends between the two anchors nearest the middle of the screen. The attributes it reads:
- `data-scene`: which shape (0 to 7)
- `data-side`: where it sits on desktop: 1 = right, -1 = left, 0 = centre
- `data-fade`: how strong the field is there (lower behind dense sections)
- `data-y`: vertical offset as a fraction of half the screen height (positive moves it up)
- `data-chapter`: marks a service chapter, for the rail on the right edge

Other things worth knowing:
- Colours come from CSS variables (`--cool`, `--c-sw`, `--c-fw`, `--c-hw`, `--c-ai`, `--c-vid`, `--acc`, `--pbase`, `--bg`). The engine re-reads them on the `themechange` event, so the 3D always matches the palette.
- It also has constellation lines (about 10,700 segments, built in idle time), a starfield, cursor ripples, click shock waves and scroll-speed jitter (`window.__scrollVel`).
- Hovering a row in the services list sets `window.__svcHover`, and the field morphs to that service's shape.
- Quality adapts. The pixel ratio drops and the lines switch off when frames run slow. With no WebGL, `body.no-gl` shows a soft gradient backdrop instead.
- Reduced motion is respected throughout.
- There's leftover code for a "depth" look (a camera dolly and fog). It's switched off because `data-look` is always `signal`. Kushal didn't like how the camera drift and fog looked in v9, so leave it off unless asked.

### Layouts and colours

A single popover in the header (the colour dot) holds both pickers.
- **4 layouts**, set on `html[data-layout]` and saved in localStorage as `rel-layout`:
  - **Split** (default): words on one side, shape on the other, alternating.
  - **Centred**: shape above, words centred below.
  - **Stage**: the particles fill the screen, and the words sit in a small card bottom-left.
  - **Editorial**: light, oversized type and outlined chapter numbers, with the shape always on the right.

  On desktop, `applyLayout()` in `ui.html` rewrites each anchor's `data-side`, `data-fade` and `data-y`, then fires `resize` so the engine re-measures. Phones use one stacked layout for all four: the shape at the top, the words on a card underneath.
- **8 palettes**, set on `html[data-pal]` and saved as `rel-pal`: Midnight (default, navy and champagne gold), Cobalt, Carbon, Evergreen, Slate, Indigo, Bordeaux, Monochrome. Each one has dark and light values, defined in `src/palettes.py`.
- **Light and dark** are set on `html[data-theme]` and saved as `ks-theme`. The default follows the system setting.
- Kushal hasn't picked a default layout yet. Split was suggested.

### Page sections, in order

Hero, statement (lights up word by word as you scroll), services list, five service chapters, the name explained (before and after the edge), how it works (four consultation steps plus common questions), sample work, pricing (four plans, Consultation first), about, FAQ accordion, booking form, and the footer, where the particles spell the name.

## Placeholders still to fill in

Ask Kushal for the real versions. **Don't invent any of them.**
- Contact email (`hello@yourdomain.com`), WhatsApp number, booking calendar link
- The booking form isn't connected. It shows a "nothing was sent" message and a copy button. It needs a real endpoint, such as Formspree, Web3Forms, an email service or Kushal's own backend.
- Prices for all four plans ("Price TBD")
- The six sample projects in `ui.html` (array `P`). Every one is invented, for layout only.
- Photo and bio in About (the bio is marked as a draft)
- LinkedIn and GitHub links
- FAQ answers, marked as drafts
- Logo: the current mark is a simple rising-edge line icon
- Open Graph image and social preview tags

## Rules for this project

- **Never invent testimonials, client names, credentials, stats or results.** A testimonials section was removed on purpose until there are real quotes Kushal has permission to use.
- Don't name Kushal's employer or anything Kushal works on there.
- Keep the copy plain and human. Short sentences, everyday words, contractions. No em dashes. Avoid hype words like "seamless", "leverage", "elevate" and "cutting-edge". Kushal asked for text that reads like a person wrote it.
- "AI-assisted, reviewed by people" is the stance. AI never "decides what ships".
- Don't buy the domain, deploy publicly or connect any service without Kushal's say-so.
- What Kushal likes and dislikes about the look, so far:
  - Liked: the particle concept, sharp particle shapes, professional colours, the name Rising Edge Labs, a clean and minimal look that's still clearly 3D.
  - Wants: instant load with no loading screen, and the consultancy front and centre.
  - Disliked: early colour sets (bright mint and violet "aurora" looks), a loader, blurred particles behind text on phones, and the v9 camera drift and fog ("the 3D thing in the background looks very bad now").
  - Pickers have to stay on screen on a phone.

## Suggested next steps

1. Open the site in Chrome. Check the console, all 4 layouts, all 8 palettes in light and dark, and phone widths (375 and 414). Fix anything that looks off. Compare the 3D against `archive/concept-a-v8.html`, which is the look Kushal liked.
2. Ask Kushal for the default layout, then set it in `src/boot.html` (the fallback is `'split'`).
3. Fill in the real content as Kushal provides it.
4. Wire up the form.
5. Domain: **risingedgelabs.com** was free on Porkbun at $11.81 a year on Dec 15, 2026. Nothing was bought. See `docs/names-and-domains.md`.
6. Hosting: any static host works, such as Cloudflare Pages, Netlify, Vercel or GitHub Pages. Deploy only once Kushal says so.
7. Lighthouse (Dec 15, headless with software 3D, so speed numbers are pessimistic): mobile 50 / desktop ~80 performance, 100 on accessibility, best practices and SEO. Done: favicon, `og.png` (made from `src/og.html`), Open Graph tags and JSON-LD in `src/head.html`. At deploy: make `og:image` an absolute URL, add `og:url`, and add the real sameAs/contact details to the JSON-LD. Skills installed in `~/.claude/skills/`: web-quality-audit, performance, core-web-vitals, accessibility, seo, best-practices, 3d-web-experience (its "always show a loader" rule is overridden: Kushal wants no loader). The 3D starts after first paint and builds one shape per task; `performance.mark` entries `gl-start`, `gl-shapes`, `gl-ready` time it.
8. Fallback backdrop (`body.no-gl`, shown when 3D is off or fails): it must look good too, not just work. Once layout, palette and design are final, redesign it to match, and test it on all palettes in light and dark. Kushal's call, decided Dec 15.
9. Optional: move to a Vite project if the site grows beyond one page. Keep the instant first paint (text first, 3D fades in).

## Tests

```bash
cd tests
npm install
npm test
```

- `glsl-check.mjs` parses every shader in the page.
- `dom-run.mjs` loads the page in jsdom, with a stubbed WebGL renderer and real three.js maths. It then:
  - runs the UI and 3D scripts
  - switches all 8 palettes, the theme and all 4 layouts
  - scrolls through the page and submits the form
  - prints any errors

- `device-stress.py` (run with `uv run --with playwright python tests/device-stress.py` while the local server is up) opens the page in real Chromium with a small GPU limit, 4K at 3x scaling, a 320px phone, no WebGL and a GPU that errors every frame. Each case must end as `gl-on` or fall back cleanly to `no-gl`, with no console errors. Edit the `EXE` path at the top to your Chromium.

Rule: the site must work on every device. The 3D has to cap its buffers to the GPU limits and fall back to the plain backdrop if the GPU misbehaves (`resize()` and `kill()` in `src/gl.html`). Rerun the stress test after any change to the engine.

It can't show what anything looks like. Only a real browser can.

## Readability over the 3D (Dec 15 audit)

- The 3D glow stays. Text must still read. Measured with a script that hides the text, screenshots what is behind it and computes contrast (worst 10 percent of pixels). First pass: dark theme had samples near 1:1 behind section headings. After fixes: worst about 2.8:1, most samples pass, and axe finds 0 contrast or target-size violations across all 64 layout, palette and theme combinations (3D off).
- Fixes: dense sections (`#how`, `#work`, `#plans`, `#about`, `#faq`) set `data-fade` to 0.05-0.06 so the 3D almost disappears behind them; `#principle` 0.1; contact 0.55. A soft reading pad (`:before` radial gradient) plus a text shadow sits behind the hero, chapter copy, contact intro, `#principle` and `#services` headings (`src/style.css`, search "soft reading pad").
- Small labels and muted copy now use `--soft` (78% ink) instead of `--mute`. Final dark-theme check: 352 samples, 2 below 4.5:1, worst 4.0:1.
- Measurement gotcha: wait until `scrollY` stops changing before measuring or screenshotting, or you catch the page mid-scroll (Lenis is slow under software rendering).
- Keyboard: colour panel is now `role=dialog` with radio groups, opens focused, arrow keys move, Escape returns focus. Inputs show a focus ring. `scroll-padding-top` keeps focused items clear of the sticky header.
- Centred and Stage layouts: hero shape moved up (`applyLayout()` in `src/ui.html`, hero y 0.58 and 0.42) because the waveform ran through the headline. Not yet re-checked by eye.
- Lighthouse timings on this shared machine swing a lot between runs (desktop total blocking time 340 ms to 1.9 s with no code change). Compare on idle hardware before drawing conclusions.

## Decisions made on Kushal's behalf (Dec 15), all easy to undo

- Default layout stays Split and default palette Midnight (best of the four layouts in the screenshots). Kushal can still change both from the colour dot. Set in `src/boot.html`.
- The Work section (six invented sample projects) is hidden (`hidden` on `#work` and its nav link in `src/body.html`) until there are real projects. The data array `P` in `src/ui.html` is still there. To show it again: remove `hidden` from both, then give `#work` back its `data-scene="0" data-side="1" data-fade="0.05"`.
- The booking form has a `FORM_ENDPOINT` constant in `src/ui.html`. Empty means preview only. Paste a Formspree or Web3Forms URL there to turn it on. Nothing is connected.
- Centred and Stage layouts always show the frosted header bar, because the shape runs under the nav in those layouts.
- `robots.txt` added (allow all). Add the sitemap and `<link rel="canonical">` once the domain is known.
- img2threejs skipped: it needs a paid generator and Blender and doesn't fit a particle-based site. Revisit only if a real 3D hero object is wanted.
- Recommended hosting: Cloudflare Pages with risingedgelabs.com (about $11.81 a year on Porkbun, Dec 15). Not bought, not deployed.

Test note: `tests/dom-run.mjs` now runs the 3D script as an async function and fails (exit code 1) if it throws. Before this fix the jsdom test silently skipped the 3D after the top-level `await` was added. It now reports `glReady true`, renders and 10,666 line segments.

## Review link (Dec 15)

Design preview published as a private claude.ai page: https://claude.ai/artifact/WzsAEyvSzVWvbEVMMv4cM4 (slug f2ed53eb-a257-4ea3-9475-34db4ca463bf, files `index.html` and `og.png`). Only Kushal can open it until they share it from the page's share menu. Republish with `publish_files` after changes. Not a real domain deploy: no host account, no domain. The page runs in a sandboxed frame: the form cannot send, mailto links may fail, localStorage may be missing (layout and colour picks may not persist there). It has not been opened inside that frame from the CLI, so check 3D loads there.
- Glow and readability pass 2: bloom 0.6 to 0.4, dark field fade x0.85, grain in light mode cut to 0.012, `#services` fade 0.12 (the waveform sat behind the service descriptions), reading pads softer (58%), `.sd` uses `--soft`.


## GitHub (Dec 15)

Public repo: https://github.com/Kushal-Chandar/software-consultancy-website (branch `main`). Remote `origin` uses SSH (`git@github.com:Kushal-Chandar/software-consultancy-website.git`). `gh` is not logged in. SSH works with the key `~/.ssh/id_ed25519_github`; this machine had no github.com entry in known_hosts, so pushes used a temporary known_hosts file built from `https://api.github.com/meta`. `docs/company-setup.md` is git-ignored on purpose (personal tax research, never push it). GitHub Pages must be switched on by the owner: Settings, Pages, deploy from branch `main`, folder `/ (root)`. The page is `noindex` and `robots.txt` disallows everything until launch.

## Phone pass (Dec 15)

- Kushal said mobile looked bad. First real phone pass (390x844 emulated touch, every section, dark and light) found: the particle field bright behind the "We still write the spec" statement, the services list and the contact details; and muddy brown clumps in light mode.
- Fix in `src/gl.html` (narrow branch of the loop): on phones, sections without `data-chapter` get field strength x0.1 in dark and x0.4 in light, light mode a further x0.8; manifesto fade 0.2; contact fade 0.3; constellation lines are off on phones. Chapter cards (shape on top, words in a card) were already fine.
- `tests/phone-sweep.py` takes the phone screenshots (`uv run --with playwright python tests/phone-sweep.py <tag>`, files in `/tmp/rel-phone-*`). It waits until `window.__dbg[0]` (the field strength) stops changing. Without that wait you screenshot a half-faded field and chase problems that are not there, because software rendering runs at about 1 fps.
- Not tested: real iOS Safari or Android Chrome on a physical phone.

## Real details and launch
All contact details, prices, photo, links, the site URL and the launch switch are in `src/site.json`. Empty values are left off the page. Set `launch` to true only when Kushal says the site is ready to be found by search engines. Run `cd tests && npm test` before every push.

## Performance pass (Dec 16)

- three.js now loads by dynamic `import()` after the first contentful paint (`src/gl.html` top). `dom-run.mjs` still works because it passes `THREE` and the pass classes in as function parameters, and the import is skipped when `THREE` is already set. The modulepreload links use `fetchpriority="low"` so they don't compete with the page.
- Device tier: `weak` (4 or fewer cores, 2 GB or less memory, or Save-Data) uses 26,000 particles on desktop and 11,000 on phones (40,000 and 16,000 otherwise), and a 40 fps frame cap on weak phones.
- Adaptive quality now has two steps. Slow (over 26 ms average frames): pixel ratio 1 and 75% of particles (`uKeep` uniform in the vertex shader). Very slow (over 34 ms): lines off, 50% of particles, bloom off, 40 fps cap.
- `tests/perf-probe.py` prints long tasks and frame times (phone at 4x CPU slowdown, and desktop). Before to after on the phone case: worst long task 1.6 s to about 0.5 s, total blocked time 3.2 s to about 1.6 s, median frame 33 ms to 17 ms. Numbers come from software 3D in headless Chromium, so use them to compare, not as real-device figures.
- Lighthouse here (software 3D, shared machine): mobile performance about 49, desktop about 61, accessibility 100, best practices 100. SEO shows 66 only because of the intentional `noindex` and `Disallow`. In headless software 3D the first paint comes about 2.5 s in even with all network done in 0.3 s; that looks like a test-environment cost, not the page.
- Footer name (scene 7) now has a `uWord` weight: solid accent colour, no blur, exempt from the phone dimming.

## Phone edges and launch checks (Dec 16)

- Phone: header bar is now a gradient pseudo-element (solid behind the logo, fading over about 30 px, no border line); the sticky "Book a consultation" pill has a soft shadow halo so content fades under it. Do not put a negative z-index child inside `.mcta`: it paints above the button's own background.
- Launch (`src/site.json` `launch: true`): build now also writes `index, follow, max-image-preview:large, max-snippet:-1`, replaces the "Preview website for" wording in the `claude:search` meta, writes the AI-friendly `robots.txt`, `sitemap.xml`, and canonical and og:url from `url`. Checked in a throwaway copy with fake values: all 31 checks in `npm test` passed.
- Cross-browser: Firefox (Playwright, software 3D) runs the page at desktop and phone sizes with no console errors. WebKit could not run here (needs `sudo playwright install-deps`), so iOS Safari is untested.

## Split is final (Dec 16)

- Visitors get the Split layout only: `picker` is always false in `src/build.py`, so the layout button is hidden and stored `rel-layout` values are ignored. The other three layouts still exist in code (`applyLayout()`), reachable by setting `"layout"` in `src/site.json`.
- Desktop readability: calm sections have `data-fade` 0.1 to 0.14 again (the evening values of 0.25 to 0.35 let the waveform cut through headings). All `.sec-h` headings, the About text and the manifesto have a soft radial pad; steps and FAQ sit on a feathered plate (`.steps:before`, `.faq:before`). The manifesto now puts the shape on the right (`data-side="1"`, fade 0.12).
