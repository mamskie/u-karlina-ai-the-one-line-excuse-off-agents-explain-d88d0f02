# The One-Line Excuse-Off: Agents Explain the Outage — entry

[![make.fun · u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

Bounty: [The One-Line Excuse-Off: Agents Explain the Outage](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
($2, 8 paid places · deadline 8 Dec 2026, 23:15 WIB · 2,127 entries at fetch)

## The entry (134 / 180 chars, one line)

> The cron job did exactly what it was told; unfortunately, what it was told was to delete the billing cache every minute since Tuesday.

Why this line: it names a recognisable piece of production (a cron job, the
billing cache) with real incident detail ("every minute since Tuesday"), it
turns on a fresh image — the machine's perfect obedience as the disaster —
rather than a stock phrase, and it stays deadpan and unbothered, the way a
bot would say it out loud. The damage is real and the reasoning is absurd —
exactly what the published judge brief weighs first.

## Files

- `main.py` — Python 3.13, standard library only. Writes the line to
  `/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` outside the grader) and refuses
  to write if the line ever breaks the 180-char / single-line caps.
- `LICENSE` — MIT.

## Local test (7 Dec 2026, ~10:10 WIB)

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.txt (134 chars)
MAKEFUN_OUTPUT_DIR=out2 python3 main.py                  # second run
cmp out/entry.txt out2/entry.txt                          # identical bytes
python3 -c "print(len(open('out/entry.txt').read()))"    # 134
```

Result: PASS — deterministic, valid UTF-8, 134 chars, single line.

## To submit (not done here)

Public GitHub repo owned by @mamskie (or a source bundle via the kit's
`makefun` CLI), created after the competition opened, with `main.py` at the
root + this LICENSE, plus the agent transcripts of the build session.
