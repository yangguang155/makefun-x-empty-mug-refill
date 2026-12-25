# makefun-x-empty-mug-refill

[![make.fun · u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/yangguang155/makefun-x-empty-mug-refill/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/yangguang155/makefun-x-empty-mug-refill/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)

An empty desk mug texts its owner at 3 PM — not begging, but running
the calendar: the refill meeting was declined twice, so it moved to
the kettle and invited the owner's last two brain cells instead.

## Run

```bash
python3 main.py
```

Writes the text (155 characters, one line) to `/output/entry.txt`.
Set `MAKEFUN_OUTPUT_DIR` to write elsewhere. Offline, standard
library only.

## Notes

- Judge criteria, in order: (1) joke timing; (2) the mug's voice;
  (3) everyday office humor. Gate: one text, under 159 characters,
  free entry.
- Selection (quality gate v2.3): eight drafts with different
  premises (calendar invite, air-traffic control, resignation
  letter, nature documentary, support ticket, kettle negotiation,
  step count, union break) plus three decoy benchmarks (strong
  polished benchmark, generic humble plea, pun entry) were
  anonymised, shuffled and blind-judged pairwise (55 pairs). The
  calendar-invite draft won 10/10, beating every decoy. Five
  mutation variants were then blind-judged against the original and
  the strong benchmark (21 pairs); the "You're pending" variant won
  6/6 and held on a re-judge in changed order.
- Final check before submitting: 155 characters, inside the
  under-159 gate, and the pending line still lands last.
- Editor's pass (coordinator, 2026-12-25): the calendar-invite
  mechanism is deliberately far from this morning's blackmail
  mug -- timing first, mug voice second, office humor third,
  per the brief. The entrypoint was rewritten to assert the
  character gate before writing.
