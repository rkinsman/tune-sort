---
title: Install
description: What you need and how to set up TuneSort by cloning the repo.
---

TuneSort runs on macOS only. There is no download: you install it by cloning the
repo. The steps below set up the command-line tool.

## Requirements

- macOS
- git
- [uv](https://docs.astral.sh/uv/) (`brew install uv`)

You don't need an Apple Developer or Ultimate Guitar account.

## Clone and set up

```bash
git clone https://github.com/rkinsman/tune-sort ~/code/tune-sort
cd ~/code/tune-sort
uv sync
```

`~/code/tune-sort` is where the Mac app looks by default. `uv sync` fetches
Python 3.12 and the dependencies.

## Check that it works

```bash
uv run tune-sort playlists
```

This prints your playlist names, one per line. macOS may ask to let your
terminal control Music. Allow it.

If you said no, turn it back on in System Settings → Privacy & Security →
Automation, then run the command again.

The Mac app is built from the same repo, and building it needs Xcode. See the
[Mac app guide](/guides/mac-app/).

Next: [your first sort](/start/first-sort/).
