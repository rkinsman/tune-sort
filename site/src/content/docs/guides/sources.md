---
title: Sources
description: Change which sources are asked, and in what order.
---

Every source in your order is asked about each new song. The order decides which
one gets the credit when they agree, and how they're listed in a review when they
disagree. See [how lookup works](/reference/lookup/) for the default order.

## The config file

Create `~/.config/tune-sort/config.toml`:

```toml
[bass]
order = ["songsterr", "ug-bass", "ug-pro"]

[guitar]
order = ["ug-pro", "ug-tab", "songsterr"]
```

To use another file, set `$TUNE_SORT_CONFIG` to its path.

A missing file or section means the default order.

## Source names

| Name | Bass | Guitar |
|---|---|---|
| `ug-pro` | Ultimate Guitar Pro tab | Ultimate Guitar Pro tab |
| `ug-bass` | Ultimate Guitar Bass tab | Not available |
| `ug-tab` | Not available | Ultimate Guitar Tab |
| `songsterr` | Songsterr | Songsterr |

Leave a name out to stop asking that source. An order needs at least one name,
and no name twice.

## For one sort

`--order` replaces the file's order. `--source ug` or `--source songsterr` then
keeps only those sources. The default is `both`.

```bash
uv run tune-sort bass sort "My Playlist" --order songsterr,ug-bass --dry-run
uv run tune-sort bass sort "My Playlist" --source songsterr --dry-run
```

Songs that already have a cached tuning aren't looked up again, so a new order
doesn't change them.

## Check your order

```bash
uv run tune-sort config
```

It shows the config file in use and the order for each instrument.

The [Mac app's](/guides/mac-app/) Settings window saves to the same default file.
Saving from the app drops any comments in it.
