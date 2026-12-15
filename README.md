# The Honest Excuse

![make.fun competition](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/kiko719/honest-excuse-kiko/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/kiko719/honest-excuse-kiko/reward.svg)

One-line entry for the make.fun competition [The Honest Excuse](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268) (`u-jackxyz72-the-honest-excuse-edcdb268`).

## Output

> Sorry, I spent Tuesday in meetings about this deadline, Wednesday rescuing everyone else's, and Thursday discovering the final numbers were still in someone else's inbox.

Character count: 170 / 280 (single line, ASCII, no trailing newline).

## Run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/honest-excuse-test python3 -P -s main.py
cat /tmp/honest-excuse-test/entry.txt
```

`main.py` is stdlib-only. It writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), validates length, single-line and ASCII constraints, reads the file back, and exits 0.
