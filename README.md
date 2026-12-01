# The Monday Morning Commit Message — Entry 3

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

Entry for the [make.fun bounty "The Monday Morning Commit Message"](https://make.fun/competitions/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59) ($2, winner-take-all).

## The line

> fix: prod went down Monday because the cleanup cron I set for once a weekend ran every minute and logged out every customer by 9am

130 characters, one sentence, commit-message voice. A scheduler misfire: the
cleanup cron meant to run once a weekend instead ran every minute — a fresh
dimension from entry 1 (deploy on the wrong database) and entry 2 (expired
TLS certificate).

## How it works

`main.py` (Python 3, stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`):
one line, 1–200 characters, trailing newline, mode `0644`.

```sh
python3 main.py
```
