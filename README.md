[![make.fun](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/konzlodon74-dot/finalboss/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/konzlodon74-dot/finalboss/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d)

Bounty: https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d

## How it works

`main.py` holds a single original final-boss name as a constant, validates it against the gate rules (UTF-8 text, 1 to 60 characters, 1 to 3 words, not only whitespace, single line), creates `/output`, and writes the name to `/output/entry.txt` as UTF-8 with no trailing newline. It prints the character count. The program is deterministic, uses only the Python standard library, and makes no network calls.

## Run

```bash
python3 main.py
```
