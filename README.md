# tune-sort

Sorts an Apple Music playlist into playlists by the tuning a song's bass or guitar is played
in, such as `Bass – Drop D`, `Guitar 7-String – B Standard` or `Guitar – Open G`.

**Documentation: [tune-sort.kinsman.app](https://tune-sort.kinsman.app)**

![TuneSort showing a playlist's songs with their tunings](docs/screenshot.png)

There's a command-line tool and a Mac app. Only macOS is supported, because both talk to the
Music app. Neither needs an Apple Developer or Ultimate Guitar account.

## Quick start

Needs [uv](https://docs.astral.sh/uv/) (`brew install uv`). It fetches Python 3.12 and the
dependencies:

```bash
git clone https://github.com/rkinsman/tune-sort ~/code/tune-sort
cd ~/code/tune-sort
uv sync
uv run tune-sort bass sort "My Playlist" --dry-run
```

A dry run shows what would happen and changes nothing in Music. Leave out `--dry-run` to
create the playlists and add the songs. For guitar parts, write `guitar` instead of `bass`.

Next:

- [Your first sort](https://tune-sort.kinsman.app/start/first-sort/)
- [Build the Mac app](https://tune-sort.kinsman.app/guides/mac-app/) (needs Xcode)
- [All commands](https://tune-sort.kinsman.app/reference/commands/)

## Development

```bash
uv run pytest
uv run ruff check
uv run mypy src tests
```

[Contributing](https://tune-sort.kinsman.app/contributing/) has the Swift, shell and website
checks. The website's source is in `site/`.

Debug builds of the Mac app read `TUNESORT_HELPER_ARGS` (space-separated) in place of the
helper's `serve` arguments, for example `serve --cache /tmp/tunings.db --config /tmp/config.toml`
to try the app on a scratch cache.

## License

MIT, see [LICENSE](LICENSE). The recorded web pages in `tests/fixtures/` belong to their
owners and aren't covered by it.
