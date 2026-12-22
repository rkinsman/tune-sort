---
title: Commands
description: Every tune-sort command, its options, defaults and an example.
head:
  # Keep option names like --dry-run on one line in this page's tables.
  - tag: style
    content: '.sl-markdown-content td:first-child code { white-space: nowrap; }'
---

Run these from `~/code/tune-sort`.

`sort`, `review` and `set` go after `bass` or `guitar`. Each instrument has its
own cached tunings, review queue, playlists and sources. The examples use
`bass`.

Two environment variables change where files are kept:

| Variable | What it sets | If unset |
|---|---|---|
| `TUNE_SORT_CONFIG` | The config file, which holds the source order | `~/.config/tune-sort/config.toml` |
| `TUNE_SORT_CACHE` | The tuning cache file | `~/.cache/tune-sort/tunings.db` |

A path given as a command option wins over the variable.

## playlists

```text
uv run tune-sort playlists [options]
```

Prints each of your playlist names on its own line.

| Option | What it does | Default |
|---|---|---|
| `--cache` PATH | Tuning cache file. Accepted, but this command doesn't use it. | `$TUNE_SORT_CACHE`, else `~/.cache/tune-sort/tunings.db` |

```bash
uv run tune-sort playlists
```

## sort

```text
uv run tune-sort bass sort PLAYLIST [options]
uv run tune-sort guitar sort PLAYLIST [options]
```

Looks up the tuning of each song in PLAYLIST and adds the songs to one playlist
per tuning. It prints one line per song, then a summary.

Sorting again is safe. It reuses the playlists and never adds a song twice.
Songs waiting for review aren't looked up again unless you ask. A song whose
lookup failed is tried again next time (see
[the exceptions](/reference/lookup/#when-a-site-cant-be-reached)).

A song may fail to be added to its playlist, for example when it isn't in your
library. The rest are still sorted. The summary ends with a line for each one:

```text
Couldn't add <artist> – <title> to <playlist>: <error>
```

A dry run doesn't try to add songs, so it can't warn you about this.

If any songs need review, it asks whether to review them now. The default answer
is No. If you answer at least one, it sorts the playlist again.

It stops with an error if PLAYLIST doesn't exist, if the config file or the
source order is invalid, or if no sources are left to ask.

| Option | What it does | Default |
|---|---|---|
| `--dry-run` | Show what would change. Nothing changes in Music. | Off |
| `--order` NAMES | Source order for this run, comma-separated, such as `songsterr,ug-pro` | The order in the config file |
| `--source` VALUE | `ug` keeps only Ultimate Guitar sources, `songsterr` keeps only Songsterr, `both` keeps all | `both` |
| `--review` | Review songs that need it, without asking | Ask |
| `--no-review` | Don't review, and don't ask | Ask |
| `--recheck` | Look up songs waiting for review again | Off |
| `--config` PATH | Config file | `$TUNE_SORT_CONFIG`, else `~/.config/tune-sort/config.toml` |
| `--cache` PATH | Tuning cache file | `$TUNE_SORT_CACHE`, else `~/.cache/tune-sort/tunings.db` |

Preview first, then sort:

```bash
uv run tune-sort bass sort "My Playlist" --dry-run
uv run tune-sort bass sort "My Playlist"
```

## review

```text
uv run tune-sort bass review [options]
uv run tune-sort guitar review [options]
```

Goes through the songs that couldn't be sorted automatically. For each one it
shows the tunings it found, if any. Answer with a number, a tuning such as
`Drop D` or `B E A D G`, `s` to skip or `q` to quit. It stores your answers but
doesn't add songs to playlists, so sort again afterwards.

| Option | What it does | Default |
|---|---|---|
| `--cache` PATH | Tuning cache file | `$TUNE_SORT_CACHE`, else `~/.cache/tune-sort/tunings.db` |

```bash
uv run tune-sort bass review
```

## set

```text
uv run tune-sort bass set ARTIST TITLE TUNING [options]
uv run tune-sort guitar set ARTIST TITLE TUNING [options]
```

Sets a song's tuning by hand. It stores the tuning as confirmed. It stops with an
error if it doesn't understand TUNING.

| Option | What it does | Default |
|---|---|---|
| `--cache` PATH | Tuning cache file | `$TUNE_SORT_CACHE`, else `~/.cache/tune-sort/tunings.db` |

```bash
uv run tune-sort bass set "Nirvana" "Come As You Are" "D Standard"
```

## config

```text
uv run tune-sort config [options]
```

Prints the config file path, then the source order for bass and for guitar. It
says when the file is missing and the default order is used. It stops with an
error if the file is invalid.

| Option | What it does | Default |
|---|---|---|
| `--config` PATH | Config file | `$TUNE_SORT_CONFIG`, else `~/.config/tune-sort/config.toml` |

```bash
uv run tune-sort config
```

```text
Config file: /Users/you/.config/tune-sort/config.toml (not found, using defaults)
bass: ug-pro, ug-bass, songsterr
guitar: ug-pro, ug-tab, songsterr
```

## serve

```text
uv run tune-sort serve [options]
```

This is the helper that the Mac app runs. It isn't meant for you to use
directly. It reads one JSON request per line and writes JSON replies, until its
input ends.

| Option | What it does | Default |
|---|---|---|
| `--config` PATH | Config file | `$TUNE_SORT_CONFIG`, else `~/.config/tune-sort/config.toml` |
| `--cache` PATH | Tuning cache file | `$TUNE_SORT_CACHE`, else `~/.cache/tune-sort/tunings.db` |

For example, to run it on a scratch cache:

```bash
uv run tune-sort serve --cache /tmp/tunings.db
```

The example waits for JSON requests on stdin. End the input (Ctrl-D) to stop it.
