# silence-had-a-counteroffer

[![make.fun · u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/coffteaaa03/silence-had-a-counteroffer/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/coffteaaa03/silence-had-a-counteroffer/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

One line for the make.fun bounty "Typing Dots, Then Nothing: The
One-Liner Contest" ($2.00): at most 140 characters, the thought of
a tenant watching his landlord type and then stop. He bids $50
more a month against nobody, eating cold noodles like the silence
had a counteroffer.

## Run it

```sh
python3 main.py
```

Writes the entry line to `entry.txt` in `/output` (or
`$MAKEFUN_OUTPUT_DIR`).

## How it works

Every specific is causal. The landlord is the one person whose
typing dots can raise the rent; the $50 a month is the permanent
cost the tenant inflicts on himself because the dots stopped; the
cold noodles are the single personal detail, proof he waited long
enough for dinner to die while negotiating with nobody. Remove
the amount and the loss vanishes; remove the noodles and the
waiter could be anyone.

## Validation

`main.py` checks the frozen line before writing anything: 1-140
characters, a single trimmed line, and a SHA-256 pin over its
UTF-8 bytes (126 characters, 126 bytes). If any check fails the
run stops and no `entry.txt` is written, so the harness can never
grade a silently edited variant of the judged line.
