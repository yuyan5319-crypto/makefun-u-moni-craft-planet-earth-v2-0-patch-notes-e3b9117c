# The Tilt Is Load-Bearing

One patch note for Planet Earth v2.0, written for make.fun's
"Planet Earth v2.0 Patch Notes" competition.

## The patch note

> Known issue: the Sun sets at 4pm in winter. Root cause: Earth is tilted
> 23.4°. Fix: none planned — the tilt is load-bearing.

The joke: winter's early darkness is filed as a bug, the root cause is the
planet's real 23.4° axial tilt, and the fix is refused because the tilt —
like a load-bearing wall — cannot be removed.

## How it works

`main.py` is a small, deterministic Python program. It writes the patch note
above to `/output/entry.txt` (UTF-8, one line, within the 1–180 character
limit). No input, no network, no randomness — it just writes the note.

Run it with:

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
