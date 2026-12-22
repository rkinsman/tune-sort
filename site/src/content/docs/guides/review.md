---
title: Review songs
description: Why a song is queued for review, how to answer, and how to change a tuning.
---

The examples use `bass`. For guitar parts, write `guitar` instead.

## Why a song is queued

A song goes to the review queue for one of two reasons:

- No source matched it exactly.
- Two sources matched it exactly but disagree on the tuning.

A queued song isn't added to any playlist until it has a tuning: you answer it,
you [`set`](/reference/commands/#set) it, or
[`--recheck`](#look-queued-songs-up-again) finds one.

## Answer the queue

```bash
uv run tune-sort bass review
```

Each song lists the tunings that were found, if any. At the prompt, type one of
these:

| Answer | What it does |
|---|---|
| A number | Picks that match |
| A [tuning](/reference/tunings/), such as `Drop D` or, for bass, `B E A D G` | Uses your tuning, even if matches are listed |
| `s` | Skips the song. It stays in the queue. |
| `q` | Quits |

`review` stores your answers but doesn't add songs to playlists. Preview, then
sort:

```bash
uv run tune-sort bass sort "My Playlist" --dry-run
uv run tune-sort bass sort "My Playlist"
```

## Review during a sort

If songs need review, `sort` asks whether to review them when it finishes. If you
answer at least one, it sorts the playlist again.

- `--review` goes straight to the review without asking.
- `--no-review` skips the review without asking.

```bash
uv run tune-sort bass sort "My Playlist" --dry-run --no-review
uv run tune-sort bass sort "My Playlist" --review
```

## Look queued songs up again

`sort` doesn't look up queued songs again. Pass `--recheck` to ask the sources
once more:

```bash
uv run tune-sort bass sort "My Playlist" --recheck --dry-run
uv run tune-sort bass sort "My Playlist" --recheck
```

## Set or change a tuning

Use [`set`](/reference/commands/#set) for any song, queued or not:

```bash
uv run tune-sort bass set "Nirvana" "Come As You Are" "D Standard"
```

If the song was already sorted, the next sort adds it to the new tuning's
playlist. It stays in the old one too: TuneSort never removes songs from
playlists, so remove it yourself in Music.
