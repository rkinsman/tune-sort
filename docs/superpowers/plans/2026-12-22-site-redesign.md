# Site Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give the TuneSort site a Mac-product look (top nav, squircle icon tiles, red brand) while keeping the Starlight docs and sidebar.

**Architecture:** Override Starlight's `Header`, `Hero` and `Footer` components through the `components` option in `site/astro.config.mjs`. The landing page stays `site/src/content/docs/index.mdx` with `template: splash`, and its body is built from small Astro components in `site/src/components/landing/`. Theme tokens live in `site/src/styles/theme.css`.

**Tech Stack:** Astro 7, Starlight 0.43, plain CSS, inline SVG. No new dependencies.

**Spec:** `docs/superpowers/specs/2026-12-22-site-redesign-design.md`

## Global Constraints

- Brand red: icon gradient `#FF355D` → `#FF1047` → `#FF0030`. Keep the existing accent variables, but source them from these.
- Font: `-apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", sans-serif`; headings use `"SF Pro Display"` first.
- Copy must be factual and drawn from the existing docs. No download button, pricing or testimonials. The app is built from source with Xcode.
- Keep `.sidebar-content { padding-bottom: 4rem; }`. It leaves room for the kinsman.app Worker link.
- No new npm dependencies. Don't touch `package.json` or the lockfile.
- Don't deploy.
- Testing: these are presentation changes, so there are no unit tests (per the user's testing rules). Verification is `npm run check`, `npm run build` (includes `starlight-links-validator`), and looking in a browser.

## Review Focus

1. **Narrow viewport (≤ 50rem) on docs pages:** the hamburger still opens the sidebar, and the nav links don't overflow the bar. Collapse the links into the mobile menu via a `MobileMenuFooter` override (Task 1).
2. **Narrow viewport on the landing page:** there is no sidebar, so no hamburger. The bar must still offer a way to the docs ("Get started" stays visible) (Task 1).
3. **Light mode:** the glow, icon tiles, window frames and terminal stay legible. The terminal stays dark in both themes (Tasks 2–3).
4. **Search (Pagefind) and the theme toggle** still work from the new header (Task 1).
5. **`/#features` anchor:** the links validator must accept it, so the features section needs `id="features"` (Task 2).

---

### Task 1: Theme tokens and top nav

**Files:**
- Modify: `site/src/styles/theme.css`
- Create: `site/src/components/Header.astro`
- Create: `site/src/components/MobileMenuFooter.astro`
- Modify: `site/astro.config.mjs` (add `components: { Header, MobileMenuFooter }`)

**Interfaces:**
- Produces: CSS custom properties `--ts-red-1: #FF355D`, `--ts-red-2: #FF1047`, `--ts-red-3: #FF0030`, `--ts-gradient` (linear, 180deg, the three stops), `--ts-radius: 14px`, `--ts-radius-lg: 22px`. Later tasks use these.
- Produces: the nav link list, defined once in `site/src/components/nav.ts` as `export const navLinks: { label: string; href: string; external?: boolean }[]`:
  - Features → `/#features`
  - Mac app → `/guides/mac-app/`
  - Docs → `/start/install/`
  - GitHub → `https://github.com/rkinsman/tune-sort` (external)

- [ ] **Step 1:** In `theme.css`, add the tokens above. Set the fonts. Map the accents from the red stops for dark and light, keeping light-mode contrast against white at ≥ 4.5:1 for `--sl-color-accent` (keep `#c70035` there). Make the header translucent with a blur (`backdrop-filter: saturate(180%) blur(20px)`) and a hairline bottom border. Round code blocks, cards and asides to `--ts-radius`.
- [ ] **Step 2:** Write `Header.astro`. Layout: `SiteTitle`, then `navLinks` centred (hidden below 50rem), then `Search`, `ThemeSelect`, and a pill "Get started" button (`/start/install/`, `--ts-gradient` background, white text) on the right. The button stays visible at every width. Import the built-ins from `@astrojs/starlight/components/<Name>.astro`. Keep the Pagefind check from the stock header.
- [ ] **Step 3:** Write `MobileMenuFooter.astro`. Render `navLinks` as a list above the stock `ThemeSelect` and `SocialIcons`.
- [ ] **Step 4:** Run `npm run check && npm run build` from `site/`. Expected: 0 errors, and the build ends with the links validator passing.
- [ ] **Step 5:** Run `npm run dev`. At 1280px and 390px, in light and dark, check: the nav shows, search opens, the theme toggles, and the docs hamburger lists the nav links.
- [ ] **Step 6:** Commit `site/src/styles/theme.css site/src/components/Header.astro site/src/components/MobileMenuFooter.astro site/src/components/nav.ts site/astro.config.mjs`.

### Task 2: Landing page

**Files:**
- Create: `site/src/components/Hero.astro` (override; renders only when `hero` frontmatter is set)
- Create: `site/src/components/landing/MacWindow.astro`: props `{ title?: string; variant?: 'light' | 'terminal' }`, slot for content. Traffic-light dots, rounded frame, soft shadow.
- Create: `site/src/components/landing/IconTile.astro`: props `{ icon: 'sources' | 'repeat' | 'preview' | 'instruments' | 'review' | 'terminal' }`. A 56px squircle (`border-radius: 28%`), `--ts-gradient` fill, white inline-SVG glyph, inner top highlight and drop shadow, in the style of the app icon.
- Create: `site/src/components/landing/FeatureGrid.astro`: props `{ items: { icon; title: string; body: string }[] }`. Root has `id="features"`.
- Create: `site/src/components/landing/FeatureRow.astro`: props `{ title: string; reverse?: boolean }`. Slot `default` holds the text and slot `visual` holds the visual.
- Create: `site/src/components/landing/CallToAction.astro`
- Modify: `site/src/content/docs/index.mdx`
- Modify: `site/astro.config.mjs` (add `Hero`)

**Interfaces:**
- Consumes: the `--ts-*` tokens from Task 1.

- [ ] **Step 1:** `Hero.astro`. A radial red glow (`--ts-red-2` at low opacity) behind a centred title and tagline. Then the `hero.actions` buttons. Then `screenshot.png` inside `MacWindow`, overlapping the glow. Read data from `Astro.locals.starlightRoute.entry.data.hero`.
- [ ] **Step 2:** The landing components above. On splash pages, widen the content panel to `72rem` via a `:root:not([data-has-sidebar])` CSS rule in `theme.css`.
- [ ] **Step 3:** Rewrite the `index.mdx` body, in this order:
  - The "For macOS. Free and open source." line.
  - `FeatureGrid` with the existing four cards: Checks two sources, Safe to run again, Preview first, Bass and guitar.
  - Two `FeatureRow`s:
    - "You decide the close calls". From the review guide: unmatched songs and disagreeing sources go to a review queue. Visual: the review table as styled HTML.
    - "Or use the command line". Visual: the existing terminal snippet in `MacWindow variant="terminal"`.
  - `CallToAction` linking `/start/install/` and `/guides/mac-app/`.

  Keep the frontmatter title, description and hero.
- [ ] **Step 4:** Run `npm run check && npm run build`. Expected: 0 errors, links valid (including `/#features`).
- [ ] **Step 5:** Check in the browser at 1280px and 390px, light and dark. Rows stack on mobile and the terminal stays dark.
- [ ] **Step 6:** Commit the new and changed files by path.

### Task 3: Footer and docs polish

**Files:**
- Create: `site/src/components/Footer.astro`
- Modify: `site/src/styles/theme.css`
- Modify: `site/astro.config.mjs` (add `Footer`)

- [ ] **Step 1:** `Footer.astro`:
  - On splash pages (`starlightRoute.entry.data.template === 'splash'`): a site footer with the icon, "TuneSort", `navLinks`, and "Free and open source. macOS only."
  - Otherwise: render the stock `@astrojs/starlight/components/Footer.astro` unchanged.
- [ ] **Step 2:** Docs polish in `theme.css`:
  - Sidebar active item as a rounded red-tinted pill.
  - Group labels in small caps, gray.
  - Asides and cards with `--ts-radius`.
  - Tables with rounded outer corners.
- [ ] **Step 3:** Run `npm run check && npm run build`. Expected: 0 errors.
- [ ] **Step 4:** Check in the browser: every sidebar page loads, pagination and edit links still show, and the bottom-left space is free.
- [ ] **Step 5:** Commit by path.
