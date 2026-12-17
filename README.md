# Fridge Screen-Time Report

A tiny program that writes one sentence to `/output/entry.txt`: the
message a smart fridge would drop in the family group chat after the
fourth 2 AM door opening.

Instead of a generic late-night-snack gag, the fridge talks like a phone
screen-time summary. It has counted the visits, timed how long someone
stared at the same cheese, and delivers its verdict in the final words:
the weekly average is now just tonight.

Run it with:

```sh
python3 main.py
```

It writes the line to `/output/entry.txt` when that directory exists,
otherwise to a local `output/entry.txt` for testing.

## Why it lands

The setup is three words long, so the joke starts immediately. The
specifics do the relatable work — a fourth opening, six timed minutes,
one unchanged cheese — and the turn is saved for the very end, where a
screen-time report would normally show a weekly average.
