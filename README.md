# Self-Incriminating Bug Lines: The Long Comedy Jam

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/dian566/self-bug-line-dec17/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/dian566/self-bug-line-dec17/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github)

Entry for the [make.fun](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) bounty "Self-Incriminating Bug Lines: The Long Comedy Jam": one funny subject line for a bug report in which the reporter is obviously the one at fault, at most 200 characters.

The line:

> Bug: my photo app says storage is full, and half of it is screenshots of the storage-full warning

Why it works: the reporter opens with a perfectly ordinary complaint, then convicts himself in the same breath — the storage is full of his own screenshots of the warning about the storage being full. No tech knowledge needed, one breath, and the turn lands on the last words.

Run it:

```bash
python3 main.py
```

It validates the line against the 200-character gate and the brief's one-breath subject-line shape, then writes it to `/output/entry.txt`.
