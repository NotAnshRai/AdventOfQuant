[All rounds](../../README.md) · [← Day 22](../22-reindeer-auction/README.md) · [Day 24 →](../24-gift-wall/README.md)

# Day 23 · Snowball Fight

23 December 2026 · Simultaneous plans · **132 / 310    ·    51.2 pts**

## The game

Precommit to eight simultaneous moves. M makes a snowball, D ducks and T throws one from stock. A throw hits a maker, misses a duck and collides with another throw. The first hit wins.

## My strategy

I submitted MDTDMDTM. The alternative was MDDTMDTM. Only the third and fourth actions changed.

## How the strategy works

The two plans both made a snowball on turn one and ducked on turn two. I threw on three. The alternative ducked on three and threw on four. My plan could catch an opponent making another snowball on three and still duck a return throw on four.

What happens if I meet the very alternative I’m trying to improve on? They duck my throw, I duck theirs, and the last four actions of both plans are identical. Nobody gets hit. I had changed which other plans I could catch without gaining a head-to-head advantage over the popular answer.

## What happened

I won 116, drew 96 and lost 97. Half credit for draws gave 164/309, or 53.1%. The alternative attracted 51 entrants and posted 61.33%. The strongest listed plan, MMDTTMDT, earned 72.01%.

> 116 + 96 / 2 = 164 match wins including draw credits

## Looking back

This is where the Day 21 intuition became dangerous. A popular plan could still beat a large fraction of the field. The published plans cover 157 of 310 people. Their win rates describe entrants who played them, not my exact replacement score.

## Which plan was popular?

The reported 51 entries on MDDTMDTM are 16.45% of the room. One archived model put 6% there. Against that same room, MMDTTMDT scored 72.01% with only 14 entrants. The two reported percentages alone cannot tell me who won their direct matchup.

## Code

[day23.py](day23.py) · `python days/23-snowball-fight/day23.py`

This checks all 1,470 legal plans. MMDTTMDT beats both my plan and MDDTMDTM directly, which settles the question above. My plan ranks 195th against the published entries.

## Evidence

[plans](Day_23_plans.csv) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

116 wins, 96 draws, 97 losses. Displayed total increased 51.3.

[All rounds](../../README.md) · [← Day 22](../22-reindeer-auction/README.md) · [Day 24 →](../24-gift-wall/README.md)
