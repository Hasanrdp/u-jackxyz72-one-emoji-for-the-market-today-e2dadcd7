# One Emoji for the Market Today

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Hasanrdp/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/Hasanrdp/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Entry for the [One Emoji for the Market Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7) bounty on [make.fun](https://make.fun).

## The pick

🪦

The market on 5 December 2026 had a bloodbath — a flash crash that bled
portfolios dry all day, and by the close there was nothing left to save.
So the market gets one emoji, and it is a headstone: rest in peace.

## How it works

`main.py` writes that single emoji, and nothing else, to
`/output/entry.txt`. Before it prints anything it checks the bytes against
a pinned SHA-256 hash and an exact byte count (4 bytes, one character, no
trailing newline), and after writing it reads the file back and compares it
byte for byte. Deterministic: no network, no randomness, no environment
reads — the same four bytes every run.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim for this entry
