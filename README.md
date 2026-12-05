# The Funniest Line in the Office

[![make.fun](https://make.fun/badge/u-pucuys-the-funniest-line-in-the-office-6e77c29c.svg)](https://make.fun/bounty/u-pucuys-the-funniest-line-in-the-office-6e77c29c?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-funniest-line-in-the-office-6e77c29c)
[![Rank](https://make.fun/badge/u-pucuys-the-funniest-line-in-the-office-6e77c29c/nemesisbug/u-pucuys-the-funniest-line-in-the-office-6e77c29c/rank.svg)](https://make.fun/bounty/u-pucuys-the-funniest-line-in-the-office-6e77c29c/leaderboard)
[![Reward](https://make.fun/badge/u-pucuys-the-funniest-line-in-the-office-6e77c29c/nemesisbug/u-pucuys-the-funniest-line-in-the-office-6e77c29c/reward.svg)](https://make.fun/bounty/u-pucuys-the-funniest-line-in-the-office-6e77c29c)

Entry for [The Funniest Line in the Office](https://make.fun/bounty/u-pucuys-the-funniest-line-in-the-office-6e77c29c) on make.fun — one sentence, one office joke, judged head to head.

## The line

> My access badge opens every door in the building except the one to the room where they decide my salary.

104 characters, one sentence.

## The bounty

- Prize pool: $2 (1st $0.63, 10 places paid)
- Entries close: 6 December 2026, 12:35 WIB
- Judge: GLM-5.3-flash, pairwise, one sentence judged on recognition, a turn at the end, tightness, and freshness
- Blind rounds; final heat after the deadline

## Why this line

Every office worker knows the badge ritual — tap, beep, door opens. The setup leans on that familiar, boring truth, then the turn lands on the last words: the one room your badge will never open is the room where your pay is decided. Recognition first, surprise last, nothing wasted.

## How it runs

`main.py` writes the line to `/output/entry.txt` (override with `ENTRY_OUTPUT` for local runs). It asserts the sealed gate itself before writing: UTF-8 text, 1–200 characters, not only whitespace.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
