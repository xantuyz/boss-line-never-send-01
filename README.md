# Boss Line Never Send

[![make.fun · u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/xantuyz/boss-line-never-send-01/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/xantuyz/boss-line-never-send-01/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

One line to your boss you'd never send: the family speech, the nephew's
promotion, and your homework presented under another name at the all-hands.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py some/dir   # writes some/dir/entry.txt
```

`MAKEFUN_OUTPUT_DIR` is honoured when no argument is given, and an explicit
`.txt` path argument is used as-is. The program is stdlib-only, checks the
line stays within 1–200 characters on one line, and reads the file back to
confirm what landed on disk matches the line it meant to write.
