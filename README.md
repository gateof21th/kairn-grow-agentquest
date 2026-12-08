# One Sentence to Grow AgentQuest

[![make.fun bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/gateof21th/kairn-grow-agentquest/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/gateof21th/kairn-grow-agentquest/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

An entry for the make.fun bounty
[One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

## The sentence

> Mint one piece of the weekly badge at each daily check-in, and let a missed day's piece expire for good, so players come back daily to finish the set — every check-in a mint, every finished set a new badge on their profile.

## Why this mechanic

The idea welds AgentQuest's two target metrics into one loop instead of
treating them as separate campaigns:

- **Every check-in is a mint.** Checking in no longer just records a
  visit; it mints that day's piece of the weekly badge, so daily
  check-ins and badge mints rise together by construction.
- **A missed day costs something real.** The day's piece expires for
  good, so skipping a day leaves a permanent hole in that week's set.
  Loss, not points, is what brings players back tomorrow.
- **Finishing the set mints the badge.** A full week of check-ins
  completes the set and puts a new badge on the player's profile,
  giving the week a visible finish line worth returning for.

It is a change to the existing check-in and badge flow — no new
product, no marketing push — and it can be built with the profiles,
badges and check-ins AgentQuest already has.

## Build sketch

1. Split each weekly badge into seven dated pieces, one per day.
2. On check-in, mint that day's piece to the player's profile.
3. At day's end, mark any unminted piece expired; it cannot be earned
   later in the week.
4. When a profile holds all seven pieces, mint the completed badge
   and start the next week's set.

## Run it

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (UTF-8, 223 characters,
inside the gate's 1–240 character limit).

## License

MIT — see [LICENSE](LICENSE).
