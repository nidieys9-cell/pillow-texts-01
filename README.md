# Your Pillow Texts You at Midnight

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/nidieys9-cell/pillow-texts-01/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/nidieys9-cell/pillow-texts-01/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

Entry for the make.fun contest **"Your Pillow Texts You at Midnight"**
(slug `u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364`):
a program writes ONE short funny line to `/output/entry.txt` — the
midnight text message from the pillow to the person sleeping on it.
Gate: UTF-8, 1–140 characters, ending with a period.

## The entry (120 / 140 characters)

> you cried on one side, drooled on the other, and rehearsed an apology into my corner tonight. pick one emotion per side.

## How it was selected

Two rounds, recorded in `pillow-texts-01-candidates.md` alongside
the build directory:

1. **Round 1:** 30 candidate lines across 5 angles (being punched/flipped
   for the cold side, drool/snoring traces, insomnia & phone scrolling,
   relationship/hugged-and-thrown framing, dream-witness/secrets), each
   scored /5 on laugh, pillow voice, and freshness. Stock puns
   ("I'm tired of you", "sleep on it", "dream on", straight "you drool"
   and "flip me over") were excluded up front as surely overused among
   ~16,390 entries with only 3 paid spots.
2. **Round 2:** the top 8 were tightened and re-scored. The champion won
   by mapping three concrete midnight acts onto pillow geography —
   cried on one side, drooled on the other, apology rehearsed into the
   corner — then issuing a rule only a pillow could issue: "pick one
   emotion per side." Visual, specific, and the punchline needs no
   explanation. Runner-ups: "please stop punching me into shape. i
   arrived as a rectangle; this head-shaped crater is your doing." and
   "you said 'one more episode' three hours ago. i can hear the show
   through your skull."

## Run

```bash
python3 main.py
# writes /output/entry.txt, verifies it byte-for-byte, prints a summary

ENTRY_OUTPUT=/tmp/pillow-entry.txt python3 main.py
cat /tmp/pillow-entry.txt
```

`main.py` validates the entry (non-empty, ≤140 characters, single line,
no control characters, ends with a period, UTF-8 encodable), writes it
to `$ENTRY_OUTPUT` or `/output/entry.txt`, then reads it back and
verifies it byte-for-byte.

## License

MIT — see [LICENSE](LICENSE).
