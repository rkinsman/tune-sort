---
title: Your first sort
description: List your playlists, preview a sort, run it and answer the songs that need review.
---

These steps use `bass`. For guitar parts, write `guitar` instead. Run them from
`~/code/tune-sort`. The songs and output below are examples.

## 1. Find your playlist

```bash
uv run tune-sort playlists
```

```text
My Playlist
Practice
```

## 2. Preview

A dry run looks up each song and shows what would happen. It changes nothing in
Music.

```bash
uv run tune-sort bass sort "My Playlist" --dry-run
```

```text
Example Band – First Song → Bass – Drop D (ug-pro)
Example Band – Second Song → needs review

Would create playlist: Bass – Drop D
Would add 1 to Bass – Drop D
Already present: 0
Needs review: 1
Review 1 songs now? [y/N]:
```

Press Return to answer No for now.

The name in parentheses is the source that supplied the tuning. If a site can't be
reached, the song shows as `lookup failed` and is tried again on the next sort (see
[the exceptions](/reference/lookup/#when-a-site-cant-be-reached)).

## 3. Sort

```bash
uv run tune-sort bass sort "My Playlist"
```

```text
Example Band – First Song → Bass – Drop D (ug-pro)
Example Band – Second Song → needs review

Created playlist: Bass – Drop D
Added 1 to Bass – Drop D
Already present: 0
Needs review: 1
Review 1 songs now? [y/N]:
```

If a song can't be added, for example because it isn't in your library, a
`Couldn't add` line says so and the rest are still sorted. The preview can't warn
you about this.

## 4. Answer reviews

A song needs review when it can't be matched exactly, or when two sources match
it exactly but disagree on the tuning. Answer `y` at the question above, or
review later:

```bash
uv run tune-sort bass review
```

```text
Example Band – Second Song
  1) Drop D (D A D G) → Bass – Drop D (ug-pro: Example Band – Second Song)
  2) E Standard (E A D G) → Bass – E Standard (songsterr: Example Band – Second Song)
Choose 1-2, type a tuning (e.g. Drop D or B E A D G), s to skip, q to quit: 1
Set Example Band – Second Song to Drop D (Bass – Drop D)
```

Type a number to pick a match, or type a tuning yourself. `s` skips the song and
`q` quits.

If you answer during `sort`, it then sorts the playlist again, so the answered
songs are added. If you use `review` on its own, preview and sort again to add
them:

```bash
uv run tune-sort bass sort "My Playlist" --dry-run
uv run tune-sort bass sort "My Playlist"
```

Running `sort` again is safe: it reuses the playlists and never adds a song
twice.

## Playlist names

Each playlist is named for the instrument and tuning. A string count appears when
it isn't the usual four for bass or six for guitar:

- `Bass – Drop D`
- `Bass 5-String – B Standard`
- `Guitar – Drop C#`
- `Guitar 7-String – B Standard`
- `Guitar – Open G`
