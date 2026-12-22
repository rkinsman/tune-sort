# TuneSort website: design

Date: 2026-12-22. Status: approved 2026-12-22.

## Intent

A public website for people who have never heard of TuneSort: what it does, whether it
suits them, and how to get to a first sort. It lives at `https://tune-sort.kinsman.app`. It is also a
way to learn Astro 7 on a real project (assumed, not stated by the owner).

## Goals

- A stranger understands TuneSort from the home page and can see it is macOS only.
- They can get from Install to a `--dry-run` without opening the README.
- Every command and flag is documented in one place.

## Non-goals

- A downloadable or notarized app. Installing still means cloning the repo; the app still
  needs Xcode to build. The site says so plainly.
- Blog, versioned docs, translations, analytics, custom interactive components.

## Anti-goals

- The README and site documenting the same thing twice and drifting apart.
- Suggesting an easier install than really exists.

## Approaches

1. **Starlight in `site/`, same repo (chosen).** Docs change alongside code. Adds Node
   tooling to a Python and Swift repo, contained in one folder.
2. **Starlight in a separate repo.** Keeps Node out, but docs drift from the code.
3. **Hand-built Astro site.** Full design freedom, but search, navigation and dark mode
   would all have to be built.

## Pages

| Path | Content |
|---|---|
| `/` | Pitch, screenshot, Get started and GitHub buttons, four feature cards |
| `/start/install/` | macOS, uv, clone, `uv sync` |
| `/start/first-sort/` | `playlists`, `sort --dry-run`, `sort`, `review` |
| `/guides/mac-app/` | Build with Xcode, Music permission, repo path, settings |
| `/guides/review/` | Why songs are queued, how to answer, `--recheck` |
| `/guides/sources/` | `config.toml`, `--order`, `--source` |
| `/reference/commands/` | Every command and flag, checked against `cli.py` |
| `/reference/tunings/` | Accepted names and notes, enharmonics, 6-string on bass |
| `/reference/lookup/` | Source order, disagreements, cache, failed lookups |
| `/contributing/` | Tests, Swift build, link to the helper protocol spec |

Home page leads with the CLI, since that is the shorter route to a result.

## Look

Starlight's defaults, with the app icon as logo and favicon, and an accent derived from the
icon's `#FF1047`. Shades are adjusted per theme so text and links meet WCAG AA contrast.

## Hosting

- `https://tune-sort.kinsman.app`, following `master-key.kinsman.app`. `site` is set to that
  address, with no `base`.
- Cloudflare Workers static assets, configured in `site/wrangler.jsonc`: Worker name
  `tune-sort`, the custom domain, `assets.directory` `./dist` and `not_found_handling`
  `404-page`. This uses Wrangler directly, not `cf` like the owner's other sites: `cf build` 1.3.0
  recognizes Astro and fails without a Cloudflare build output (tested 2026-12-22).
- Deploys are manual, like the owner's other sites: `npm run deploy` in `site/` runs
  `astro build && wrangler deploy`. Merging doesn't deploy.
- `.github/workflows/site.yml` builds the site on pull requests and pushes that touch `site/`.
  The existing Python CI is unchanged.
- GitHub Pages was the earlier choice. It would add manual DNS and certificate steps and a
  second host for no gain, as the domain and sibling sites are already on Cloudflare.
- The hub-link Worker adds a floating "kinsman.app" link at the bottom left of every
  subdomain page. The site needs no code for it, but Starlight's sidebar is in that corner, so
  the sidebar gets bottom padding to keep its last item clear.

After launch: in the hub page's repo, point the tune-sort card in `public/index.html` at the new
site and deploy the hub. The card links to GitHub today.

## README

Cut to the pitch, screenshot, a quick start and a link to the site. This lands only after
the site is live, so the docs are never missing.

## Checks

The build passes, internal links resolve, and every page is viewed in a browser in light and
dark, at desktop and phone widths. Documented flags match `cli.py`.

## License

MIT, chosen by Claude from the owner's request for a free open source license. It covers the
project's own code, not the recorded third-party pages in `tests/fixtures/`.
