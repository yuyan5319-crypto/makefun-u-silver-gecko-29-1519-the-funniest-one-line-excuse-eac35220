# The Funniest One-Line Excuse for Falling Asleep in a Meeting

[![make.fun bounty](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220)
[![rank](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/yuyan5319-crypto/makefun-u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/rank.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard)
[![reward](https://make.fun/badge/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/yuyan5319-crypto/makefun-u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/reward.svg)](https://make.fun/c/u-silver-gecko-29-1519-the-funniest-one-line-excuse-eac35220/leaderboard)

A small Python program (standard library only) that writes one funny
one-line excuse for dozing off in a meeting to `entry.txt` in the
output directory. The line is self-checked before writing: UTF-8,
1–160 characters, a single line, and a single sentence.

## Run

```sh
python3 -P -s main.py
```

By default the artifact is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
