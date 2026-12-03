# Late Line, Big Laugh

[![make.fun](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/rank/u-adzinsyariif-late-line-big-laugh-5cda898d)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/reward/u-adzinsyariif-late-line-big-laugh-5cda898d)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d)

Entry for the [Late Line, Big Laugh](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d) bounty on make.fun: one short line — the funniest excuse for being late to work. An AI judge compares entries in pairs on wit, surprise and punch; the best on-subject line wins.

## The entry

> Sorry I'm late — a goose claimed the bike lane this morning, and I'm not arguing with a goose before 9 a.m.

## How it works

`main.py` (stdlib-only Python) validates the line — a single line, 1–140 characters, valid UTF-8, not only whitespace — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
