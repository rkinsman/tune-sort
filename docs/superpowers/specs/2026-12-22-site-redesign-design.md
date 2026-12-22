# Site redesign

## Intent

Make the TuneSort site look like a Mac product page, in the style of cleanshot.com
and obsidian.md, instead of a stock docs index. Keep the red of the app icon as the
brand colour.

## Goals

- A top navigation bar on every page: icon and "TuneSort" on the left; Features,
  Mac app, Docs, GitHub links; a red "Get started" button on the right.
- A custom landing page at `/`: centred headline over a soft red glow, the
  screenshot in a Mac window frame, a feature grid with squircle red-gradient icon
  tiles, alternating text-and-visual rows, a CLI section in a Mac terminal window,
  a closing call to action, and a footer.
- Docs pages keep the Starlight sidebar and content, restyled to match: system
  font (SF Pro), red accents from the icon gradient (`#FF355D` to `#FF0030`),
  rounder corners, the new top bar.
- Light and dark mode both work.

## Non-goals

- No change to docs content or the sidebar structure.
- No deploy. `npm run deploy` stays a manual step that needs the user's go-ahead.
- No new runtime dependencies or JS frameworks.

## Anti-goals

- Fake claims: no download button (the app is built from source), no pricing, no
  invented testimonials.
- Breaking docs navigation on mobile.

## Constraints

- Astro + Starlight, as now. `npm run check` and `npm run build` must pass, including
  `starlight-links-validator`.
- The bottom-left space reserved for the kinsman.app Worker link stays.
- The user's uncommitted `package.json`, lockfile and `*.config.ts` changes are left
  alone.

## Approaches

1. **Override Starlight's `Header` component and make `/` a splash page with
   custom Astro components (chosen).** One site, one theme, docs untouched. The
   landing page uses `template: splash` and Astro components inside the MDX.
2. Separate Astro page at `src/pages/index.astro` outside Starlight. Full control,
   but two headers and two themes to keep in sync.
3. CSS-only restyle. Cheapest, but can't produce the top-bar links or the landing
   layout.

## Left to the builder

Exact copy for section headings (must stay factual, drawn from the existing docs),
icon glyphs (inline SVG), spacing and type scale.
