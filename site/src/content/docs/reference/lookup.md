---
title: How lookup works
description: Which sources are asked, what happens when they disagree, and where answers are kept.
---

TuneSort reads only what's public. It needs no login and no Ultimate Guitar
account.

## Sources

By default, sources are asked in this order. You can
[change it](/guides/sources/).

| Bass | Guitar |
|---|---|
| 1. Ultimate Guitar: the highest-rated Pro tab whose only instrument is bass | 1. Ultimate Guitar: the highest-rated Pro tab with a guitar part |
| 2. Ultimate Guitar: the highest-rated Bass tab | 2. Ultimate Guitar: the highest-rated guitar Tab |
| 3. Songsterr: the song's bass track | 3. Songsterr: the song's guitar track |

## Disagreements

Every source is asked, so Ultimate Guitar's answer is double-checked against
Songsterr. If two sources both match the song exactly but disagree on the tuning,
the song goes to the [review queue](/guides/review/). So does a song that no
source matches exactly.

## The cache

Answers are cached in `~/.cache/tune-sort/tunings.db`, separately for bass and
guitar. A cached song isn't looked up again. To use another file, pass `--cache`
or set `$TUNE_SORT_CACHE`.

## When a site can't be reached

The song shows as `lookup failed`. It isn't cached or queued, and the next `sort`
tries it again.

There are two exceptions:

- If the sources that did answer already disagree, the song goes to the review
  queue.
- If a lookup fails during `--recheck`, the song was already queued and stays
  queued. A plain `sort` skips it, so pass `--recheck` again.
