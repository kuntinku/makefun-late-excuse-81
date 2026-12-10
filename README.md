# makefun-late-excuse-81

[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/kuntinku/makefun-late-excuse-81/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/kuntinku/makefun-late-excuse-81/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

A program that writes one line — the funniest excuse for being late — for
[make.fun's "The Funniest One-Line Excuse for Being Late" bounty](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010).

## The line

> Sorry I'm late — my dog hid my keys, then sat on them, then looked me dead in the eye and did nothing.

102 characters. One line, inside the 1–120 character gate.

## Why it works

It skips every cliché (no traffic, no alarm) and builds a tiny three-beat
story instead: the dog hides the keys, sits on them, and then — the twist —
stares the owner down and does *nothing*. It's specific, visual, and
completely human: anyone who has lived with a dog recognises the look. The
joke lands on the last two words, which turn a mundane delay into a small
act of deliberate sabotage.

## How it runs

Python 3, standard library only, no network, no randomness — the same line
every run.

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`). Before
writing, `main.py` self-checks the line: single line, non-blank, within the
120-character cap. After writing, it re-reads the file from disk and verifies
the round-trip matches exactly.

## License

MIT © 2026 kuntinku
