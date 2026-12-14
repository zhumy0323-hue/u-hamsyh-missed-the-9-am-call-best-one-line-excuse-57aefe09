# Missed the 9 AM Call? Best One-Line Excuse Wins

![make.fun](https://img.shields.io/badge/make.fun-entry-blue)
![make.fun slug](https://img.shields.io/badge/slug-u--hamsyh--missed--the--9--am--call--best--one--line--excuse--57aefe09-purple)
![make.fun format](https://img.shields.io/badge/format-single--line-green)

> I had my notes open and coffee poured at 8:57, then spent the call trapped in my own bathroom because the doorknob chose today to retire.

## What

A single-line excuse for missing a 9 AM call, written to `entry.txt` by `main.py`. One line, 137 characters, no explanation attached.

## Why

The brief asks for an excuse believable enough to sting and funny enough to be forgiven, while dodging the usual alarm-clock and traffic lines. So the first half is a concrete morning detail a real person has lived — notes open, coffee poured, 8:57, ready — which makes the absence sting: this was not someone who forgot. The twist lands in the last clause, where an ordinary doorknob quietly retires and turns readiness into a locked-bathroom story. Tight, specific, and over before anyone can cross-examine it.

## How

Run:

```bash
python3 main.py
```

This validates the line (single line, 120–160 characters, no alarm/traffic clichés) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set, otherwise to `./entry.txt`.
