[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/seviragrup45/session-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/seviragrup45/session-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

# Your Session Has Expired: The One-Line Version That Hurts

A one-line rewrite of the "your session has expired, please log in again"
notice — as funny and as painful as possible, in under 199 characters.

## The entry

> Your session has expired. Please log in again — your unsaved work just waved goodbye from behind this screen.

109 characters, one line. The setup sounds like the usual polite notice; the
punchline lands on the last words — your work didn't just vanish, it waved
goodbye from behind the very screen that replaced it.

## How it works

`main.py` (Python 3.13, standard library only) builds the entry line,
validates it against the bounty rules (UTF-8 text, 1–199 characters, a single
line, not blank), then writes it deterministically to `entry.txt` inside the
output directory. Every run writes the exact same bytes.

## Running it

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. To use a different
directory, set `OUTPUT_DIR`:

```bash
OUTPUT_DIR=./out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
