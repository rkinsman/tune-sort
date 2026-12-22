---
title: Contributing
description: The checks to run for the Python, Swift, shell and site code.
---

The code is on [GitHub](https://github.com/rkinsman/tune-sort). The core is
Python. It has two front ends: the `tune-sort` command and a SwiftUI Mac app.

## Python

CI runs these three:

```bash
uv run pytest
uv run ruff check
uv run mypy src tests
```

## Swift

Needs Xcode. These run on your Mac only, not in CI.

```bash
cd mac
swift build
swift test
```

## Shell

These need a Mac with Xcode, because the tests include a real release build of
the app, which takes about a minute. The command runs shellcheck on the scripts,
then the bats tests. You need `shellcheck` installed.

```bash
git submodule update --init
tests/shell/run
```

## This site

Needs Node 22.23.4 or newer.

```bash
cd site
npm ci
npm run check
npm run build
```

## Helper protocol

The Mac app drives [`tune-sort serve`](/reference/commands/#serve). The protocol
is described in the
[design spec](https://github.com/rkinsman/tune-sort/blob/main/docs/superpowers/specs/2026-10-29-mac-app-design.md).

## License

TuneSort is under the
[MIT license](https://github.com/rkinsman/tune-sort/blob/main/LICENSE). The
recorded web pages in `tests/fixtures/` belong to their owners and aren't covered
by it.
