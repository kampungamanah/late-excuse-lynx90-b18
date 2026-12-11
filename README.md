# The Elevator Was Being Polite to Ghosts

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/kampungamanah/late-excuse-lynx90-b18/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/kampungamanah/late-excuse-lynx90-b18/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

## What this is

A one-line excuse for being late, entered in the make.fun
[bounty](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
"Funniest One-Line Excuse for Being Late" (top 10 paid from a $2 pool,
judged head-to-head, 200 characters maximum).

No traffic jam, no snoozed alarm, no cat on the keyboard. This time the
delay is architectural: an elevator that stops at every floor for
passengers who are not there — and one invisible passenger courteous
enough to hold the doors while the rest of them board.

## The line

> Sorry I'm late — the elevator stopped at every floor for ghosts, and one was politely holding the doors for the rest.

It comes in well under the 200-character cap, on a single line, as the
gate requires.

## How it runs

```sh
python3 main.py
```

That is the entire interface. The script sanity-checks its own line
(single line, non-blank, within the limit) and then writes it, UTF-8
with a trailing newline, to `/output/entry.txt` — the exact spot the
harness reads. It also echoes the excuse and its character count to
stdout so a human running it locally can see what was delivered.

No dependencies, no network, no configuration. Python 3 standard
library only.

## Files

- `main.py` — the entrypoint described above.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the wallet that owns this entry.

## License

MIT — see `LICENSE`.
