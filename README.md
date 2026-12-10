# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun bounty](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/panji913/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/panji913/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

An entry for the make.fun bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e),
submitted as @panji913.

`main.py` produces a single line — no more than 199 characters — and
saves it to `$MAKEFUN_OUTPUT_DIR/entry.txt`. The line reworks the
familiar "your session has expired, please log in again" notice into
something funny and, hopefully, a little too relatable: the session is
gone, and so is everything you never saved.

## The line

> Your session has expired. Please log in again — your unsaved work has already moved on, and it left no forwarding address.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/session-fix-run1 python3 main.py
```

The program prints the line to stdout and writes the same line,
followed by a newline, to `entry.txt` in the output directory.
