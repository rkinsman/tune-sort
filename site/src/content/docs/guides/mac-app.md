---
title: The Mac app
description: Build TuneSort.app with Xcode, point it at the repo, then preview and sort.
---

TuneSort.app is a window onto the same commands as the command-line tool. There
is no download: you build it yourself. It needs macOS 14 or later.

## Build it

You need Xcode, for the macOS SDK. First [clone the repo and set it
up](/start/install/). Run `uv sync` before you open the app, because the app runs
the `tune-sort` that `uv sync` installs.

```bash
cd ~/code/tune-sort
uv sync
scripts/build-mac-app
open mac/TuneSort.app
```

The script makes a release build and signs it ad hoc. The app lands in
`mac/TuneSort.app`. You can drag it to `/Applications`. It still needs the repo,
so don't delete your clone.

## Repo path

The app runs `.venv/bin/tune-sort` inside the repo. It looks for the repo at
`~/code/tune-sort`.

If it can't find that file, the app shows a setup screen. That happens when the
repo is somewhere else, or when you haven't run `uv sync` in it. Run `uv sync`,
or enter the right repo path, then click **Try Again**. You can also change the
path later in Settings (⌘,), on the **Helper** tab. Then click **Restart
Helper**.

## Music permission

The first time the app reads or changes Music, macOS asks whether TuneSort may
control Music. Allow it.

If you said no, the app shows an **Open Automation Settings** button. It opens
System Settings → Privacy & Security → Automation, where you can turn it back on.

## Preview and Sort

Pick **Bass** or **Guitar**, then pick a playlist in the sidebar.

1. Click **Preview**. It's a dry run: it shows where each song would go and
   changes nothing in Music.
2. Click **Sort**. The app asks before it changes Music.

While a run is going, **Stop** ends it. Songs already added stay added.

Songs that need an answer are listed under **Needs review**. Select a song to
pick a match or type a tuning. See [review](/guides/review/).

Your answer only stores the tuning. To add the song, select your playlist and
click **Sort** again.

Settings (⌘,) also holds the [source order](/guides/sources/) for each
instrument.

## Quitting

Quitting the app stops its helper, so a running sort is cancelled. Closing the
window quits the app.
