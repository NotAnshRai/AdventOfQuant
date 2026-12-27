# All thirty decisions

[Season book](Ansh_Rai_ISTC_Season.pdf) · [Thematic comparison](THEMES.md) · [Results ledger](../data/rounds.csv) · [Daily index](../README.md)

Days 1, 2, 21 and 22 use my account of the choice. Elsewhere I reconstruct how the strategy could work from entries, archived alternatives and results. Hypothetical examples illustrate the trade-offs. They are not additional observations.

Daily scores are shown before replacements. Points follow place only from Day 13. Days 1 to 12 keep the points they were first scored with. Select any heading for that round’s evidence and supporting files.

## [Day 01 · Nine elevenths](../days/01-nine-elevenths/README.md)

**70 / 634    ·    97.5 pts**

### The game

Pick 0–100. The closer you land to nine elevenths of the room mean, the better. If the average were 30, the target would already be down to 24.55.

### My strategy

I entered 19.815 after considering 22 and 21.

### My reasoning

My instinct was to keep lowering my guess towards 19. If everyone picks 22, the target is 18. If everyone anticipates that and picks 18, it falls again to about 14.73. At zero, nobody can get closer by moving alone. That made zero my Nash equilibrium benchmark.

How many times would the room actually do that calculation? The higher answers I saw from AI models led me to consider 22 and then 21. I gave those suggestions some weight but still expected people to reason further down. I settled on 19.815. The decimal makes the choice look more precise than my judgement was.

### What happened

The target landed at 17.767. My error was 2.048, compared with 3.233 for 21 and 4.233 for 22 against that same target. Going lower helped.

> 19.815 × 11 / 9 → 24.218 implied mean

### Looking back

I came closer by going lower, but 19 itself would have been closer still. Working backwards from 19.815 gives an implied room average of 24.22. The actual average was 21.72. I can calculate that implied average today without claiming I forecast it to two decimal places then.

## [Day 02 · Gift Delivery](../days/02-gift-delivery/README.md)

**4 / 582    ·    79.3 pts**

### The game

Split 100 reindeer across seven continents. Whoever sends more to a continent earns its points. Equal forces score zero for both. The higher total wins the match.

### My strategy

I sent 72 to Asia, 21 to South America and five to Antarctica. Africa and North America got one each. I left Europe and Australia empty.

### My reasoning

I expected people to defend the big continents and neglect Antarctica. I could win Asia and still be level if I lost Africa and North America (21 = 13 + 8). Winning South America covered losses in Europe and Australia (5 = 3 + 2). That left the match at 26–26. Suddenly the least valuable continent could decide the match.

Take a hypothetical rival with four in Antarctica and 20 in South America. My five and 21 beat both by a single reindeer. With the other continents split as above, the fifth reindeer in Antarctica turns a draw into a 27–26 win. The two single reindeer were cheap insurance against anyone who left Africa or North America empty.

#### A hypothetical 27–26 match

| Continent | Value | My reindeer | Rival | Points to me | Points to rival |
|---|---:|---:|---:|---:|---:|
| Antarctica | 1 | 5 | 4 | 1 | 0 |
| Australia | 2 | 0 | 4 | 0 | 2 |
| Europe | 3 | 0 | 5 | 0 | 3 |
| South America | 5 | 21 | 20 | 5 | 0 |
| North America | 8 | 1 | 9 | 0 | 8 |
| Africa | 13 | 1 | 13 | 0 | 13 |
| Asia | 21 | 72 | 45 | 21 | 0 |
| **Total** | **53** | **100** | **100** | **27** | **26** |

Moving one reindeer from Antarctica to Asia leaves Antarctica tied at four. Neither player earns its point, and I gain nothing from sending 73 to Asia. The match becomes a draw.

### What happened

I won 453 matches, drew 16 and lost 112. The median allocation to Antarctica was one reindeer. Five cleared that comfortably, although the median alone can’t tell me how often Antarctica decided a match.

> My split from Antarctica to Asia     5  /  0  /  0  /  21  /  1  /  1  /  72

### Looking back

The highest-scoring split moved one reindeer from South America to Asia. Against someone sending 20 to South America, that move would give up five points. Against 72 in Asia, it would gain 21. I’d count which of those changes actually flipped a match.

## [Day 03 · Stocking Stakes](../days/03-stocking-stakes/README.md)

**96 / 540    ·    83.2 pts**

### The game

Both players ante one and receive a private tag. The opener can check or bet one or four. The responder folds or calls. The same opening bet can conceal a very low or a very high tag.

### My strategy

With a hidden tag from 0 to 100, I opened for four on 0–5 and 91–100, for one on 6–12 and 71–90, and checked the middle. Facing a bet, I folded through 42, called one through 71 and called either size above that.

### How the strategy works

A tag of 3 was almost worthless in a showdown. Betting four gave it a way to win the two antes if the other player folded. Using the same bet on a tag of 97 made it expensive for opponents to assume every large bet was a bluff.

With a middling tag I could win a showdown, but a big bet might chase away just the weaker hands and leave the stronger ones calling. That explains the check in the middle. As responder I demanded a better tag to risk four than to risk one. An opponent who bluffed too often would make that caution expensive.

### What happened

A four-unit bet could win through folds at the bottom or through calls at the top. The archive records 437 wins, 20 draws and 80 losses. That is about 81% wins among the recorded matches.

> 437 / 537 ≈ 81.4% outright wins in the archived breakdown

### Looking back

One forecast put wins at 98–99%. Even with a strong result, that forecast was much too optimistic. The subtotals cover 537 of 539 opponents. I’d keep those two outcomes unknown and test against more opponents using similar cutoffs.

## [Day 04 · Snowball Duel](../days/04-snowball-duel/README.md)

**1 / 522    ·    99.8 pts**

### The game

One throw each. Step x hits with probability x/100. The earlier throw goes first and a hit ends the duel. On a miss the rival still gets a shot. Equal steps have zero expected edge.

### My strategy

I chose 63. One reconstructed forecast preferred 67, so I went back to see which opponents could make those four steps matter.

### How the strategy works

The four extra steps from 63 to 67 bought four percentage points of accuracy. What did they cost? Against a player at 80, both choices shoot first and waiting adds 0.072 to expected payoff. Against someone at 65, waiting hands them the first shot. A hit ends the duel before I can use that extra accuracy.

That trade gave me a way to assess the choice afterwards. One rival at 65 offsets the gain from waiting against about eleven rivals at 80. I needed to know how many people I would pass in those four steps. A good estimate of the average step could miss that group entirely.

### What happened

Against step 65 my expected payoff was +0.3895 at 63 and −0.4155 at 67. Differences at 64–66 accounted for 77.3% of the change in the margin between those choices. I shared first. In the replay, 67 placed 333rd. The result page showed 51.71. The later calendar shows 99.8, the share of rivals beaten with ties at half.

> Against 65, the swing from 67 to 63 is 0.3895 + 0.4155 = 0.805

### Looking back

Step 41 finished just 0.00119 behind 63 in mean payoff. Moving a single rival from 64 to 62 made 41 best. I can explain why 63 worked, but I cannot recover which forecast settled the original choice.

## [Day 05 · Order Book](../days/05-order-book/README.md)

**44 / 443    ·    96.8 pts**

### The game

Quote buy and sell prices for the sum of six eight-sided dice. Each unseen die contributes 4.5 to the conditional mean. A trader accepting the quote may know more.

### My strategy

I quoted size ten on both sides. My buy and sell prices were 17.5 away from my estimate with one die visible, two away with two dice and 1.5 away with three.

### How the strategy works

Suppose I see a six and nothing else. My estimate is 28.5, but the trader across from me may have seen two more dice. If they are unusually high, they’ll happily buy at a price I thought was fair. If they are unusually low, they’ll sell to me. The trades I get are a biased sample.

The wide first quote limited that exposure. After seeing three dice I could compete for more trades with a smaller cushion. Size ten made every bad fill costly. Quoting less size with one die was another way to protect myself, at the cost of earning less on the good fills.

### What happened

My profit was 5.63 against a median of 5.01 and a best of 5.66. With one die the average bid offset was 10. With three dice it was 2.5. I quoted wider than the field with little information and tighter with more.

> With one die showing 6, the conditional mean is 6 + 5 × 4.5 = 28.5

### Looking back

I kept size at ten even when I knew least. To tell whether the wider quote protected me, I’d compare the value of crates on trades I actually filled with the value of all crates I saw. The final profit alone cannot answer that.

## [Day 06 · Commodity Exchange](../days/06-commodity-exchange/README.md)

**190 / 469    ·    59.4 pts**

### The game

Split 100 coins across five assets. Aggregate allocations determine payouts. Snow above 20% wipes out that investment and activates insurance. Toy has its own cutoff at 25%.

### My strategy

I allocated 53 to Candy, 42 to Toy and 5 to insurance. Toy paid three times the stake up to a 25% crowd share and half the stake above it. An archived forecast centred on 22.5%.

### How the strategy works

Candy locked in 79.5 coins. If the forecast for Toy held, that stake alone would return another 126. The split looked attractive because I could beat 200 even before any insurance payout. But the forecast left only 2.5 percentage points of room below Toy’s cutoff.

The insurance label was misleading for my portfolio. It paid when Snow melted. Toy could cross its own threshold without Snow melting at all. Even when both events happened, five coins of insurance returned ten against a 105-coin drop in Toy. The allocation was far more exposed than the number of assets suggested.

### What happened

Toy reached 25.9%. My 42 returned 21 instead of 126. That single threshold accounted for a 105-coin swing. I finished with 110.5, while putting the full stake in insurance earned 200.

> 53 × 1.5 + 42 × 0.5 + 5 × 2 = 110.5

### Looking back

I gave too much weight to the distance between the mean forecast and the cutoff. I’d first check every single-asset allocation, then compare my split on both sides of each threshold. A narrow search missed a very simple alternative.

## [Day 07 · Wobbly Coins](../days/07-wobbly-coins/README.md)

**42 / 502    ·    91.8 pts**

### The game

Pay for observations of a biased coin, then quote an interval. A narrow hit pays more. Missing the hidden probability carries a large penalty.

### My strategy

I saw two heads in eight flips and stopped. I submitted 0.15–0.45 for the probability of heads.

### How the strategy works

Two heads in eight made me favour a coin biased towards tails. For scale, the observed sequence is about 30 times as likely if the chance of heads is 0.3 as it is at 0.7. It tells me much less about 0.25 versus 0.35. I could take a side without pretending to know the exact bias.

One more head would move the sample frequency to 3/9 and a tail to 2/9. Both numbers still fit my interval. A ninth flip might help me narrow it, but I would pay for that flip whichever way it landed. That was the argument for stopping.

### What happened

The true probability was 0.2935. My interval covered it and earned 55.58. The other interval in the notes, 0.16–0.46, would also have covered it at exactly the same width.

> 2 / 8 = 0.25 observed frequency, 0.2935 true probability

### Looking back

This result cannot decide which interval was better. The useful comparison is whether buying a ninth flip would have changed my interval enough, averaged over heads and tails, to justify its price.

## [Day 08 · Gift Rush](../days/08-gift-rush/README.md)

**213 / 460    ·    53.5 pts**

### The game

Choose two shares among nine pools. Each pool splits among its claimants. Two have crowd thresholds. Quiet piles and the Sack count prediction can add bonuses.

### My strategy

I chose A and D and predicted 95 for the Sack count. The alternative I considered kept A and took the Sack instead of D.

### How the strategy works

The Sack made me solve two problems at once. I had to estimate how many people would share it and judge whether one more group of entrants would push it past its threshold. D looked easier to price because its payout declined gradually. Keeping A meant I only had to decide where to put the second share.

The catch was that anyone else nervous about the Sack could make the same move. In one archived forecast D took about 10% of picks. It ended up taking about 15%. The crowd I was trying to avoid had another place to go.

### What happened

A paid 49 per share. D attracted 138 shares and paid 18.1. The Sack paid 57.7. My two picks and bonuses gave 82.1. The archived replay puts A plus the Sack at 121.7.

> Sack versus D at the displayed payouts → 57.7 − 18.1 = 39.6

### Looking back

I was careful about the visible cutoff on the Sack and less careful about the possibility that everyone avoiding that cutoff would choose D. The 39.6 gap is a retrospective comparison. I’d vary the two crowd sizes together.

## [Day 09 · Reindeer Derby](../days/09-reindeer-derby/README.md)

**107 / 430    ·    81.3 pts**

### The game

Split 100 chips across five runners with known win probabilities. Winning chips share the pool. Entering early gives up to 5% extra weight.

### My strategy

At 21:03 I put 35, 25, 19, 10 and 11 chips on the five runners. My early multiplier was 1.049.

### How the strategy works

I looked at each runner’s chance of winning relative to its share of the weighted pool. A runner with a 25% chance and 25% of the chips offered roughly the same expected return per chip as one with 10% of each. Simply picking the fastest runner gave me no obvious edge.

The early board looked close to those proportions. Matching them approximately gave me a claim on the pool whichever runner won. Waiting might reveal a bargain, but late chips carried less weight. A small apparent bargain could disappear before I could use it.

### What happened

The archive records 72 players on the same split. Timing could separate otherwise identical entries. My reported profit was 4.92. The final calendar credits 81.3 points, superseding an earlier 75.4 display.

> 100 chips × 1.049 = 104.9 weighted chips

### Looking back

The final return per weighted chip ranged only from roughly 0.97 to 1.01. A concentrated bet on the underpriced runner did better. I would need evidence that I could identify that runner early enough to retain the multiplier.

## [Day 10 · Gingerbread Bank Run](../days/10-gingerbread-bank-run/README.md)

**169 / 420    ·    59.1 pts**

### The game

Withdraw later for more interest. A hidden threshold between 30% and 70% of withdrawals triggers a collapse. Predict the day of collapse for a separate bonus.

### My strategy

I withdrew on day six. Each day I waited earned more interest, provided the bank survived. An archived forecast expected 44% out by day seven and a likely collapse on day eight.

### How the strategy works

The danger came from everyone else trying to get out one day before everyone else. If a lot of players expected trouble on day eight, day seven itself could become crowded enough to trigger the run. Day six put a day between my withdrawal and that rush.

The next day offered 20 more on a 200 payout. Even in a simplified comparison where a collapse pays nothing, waiting would be worthwhile if I could collect 220 more than ten times in eleven. The actual recovery rules and prediction bonus complicate that calculation. The key uncertainty was how quickly withdrawals would accumulate.

### What happened

In the earlier 423-entry snapshot, only 22.2% had planned to leave by day seven. The bank fell on day ten. I collected 200 plus a 20-point prediction bonus. Day nine paid 260 before any bonus.

> 200 paid + 20 prediction bonus = 220

### Looking back

I protected the deposit but left three interest payments available in that field. My records disagree on whether I guessed seven or eight for the collapse. I can assess the withdrawal without pretending to know that second input.

## [Day 11 · Cookie Jar](../days/11-cookie-jar/README.md)

**269 / 408    ·    28.6 pts**  ·  B1 replaced Day 11   ·   28.6 → 100   (+71.4)

### The game

The jar size is the sum of ten dice. The highest eligible guess at or below the sum wins, and everyone on it splits the prize. A lower guess can win outright on more outcomes if its neighbours leave gaps.

### My strategy

I guessed 39, one above what turned out to be the most common answer.

### How the strategy works

At a jar size of 39, my guess beats everyone at 38. At 38, I get nothing. I was giving up the smaller jar for a chance to get ahead of the people who thought 38 was a good guess. That move is valuable only if relatively few people also take the extra step.

I also needed space above me. A guess at 40 cuts off my claim as soon as the jar reaches 40. So I should have looked in both directions, counting the people who would split a win with me and the sums on which 39 could still win. One forecast put 22% on 37–39, well below the eventual share.

### What happened

There were 38 people at 37, 56 at 38 and 46 at 39. That put 140 of 408 on just three numbers. I earned 475.8 cookies against a median of 700.5.

> 140 / 408 = 34.3% on guesses 37–39

### Looking back

The site valued an extra player at 25 at 3,436.7 cookies, above the best actual result of 2,862.6. Adding someone at 25 leaves my guess at 39 in place. Moving my entry removes it. I’d replay that switch before claiming the full difference as a missed gain.

## [Day 12 · North Pole Exchange](../days/12-north-pole-exchange/README.md)

**44 / 389    ·    88.1 pts**

### The game

Send 100 Candy around closed currency routes. Each trade gets worse with traffic. Two routes can carry different names and still suffer the same congestion.

### My strategy

I sent 70 Candy through CTBC and 30 through CTBSC. The letters stand for Candy, Tinsel, Bells and Sugar.

### How the strategy works

My first route took Candy to Tinsel, then Bells, then straight home. The second gave me a way out through Sugar if the direct Bells-to-Candy exchange got crowded. Keeping 70 on the shorter route let me use the direct rate while putting 30 on that alternative exit.

Both routes still used Candy to Tinsel and Tinsel to Bells. Another candidate sent 20 through Sugar at the start instead. That would have protected the first trade while leaving the direct exit exposed. The useful question was which exchange I expected everyone else to use.

### What happened

My routes returned 101.891 Candy. The shorter loop attracted 35.3% of the field’s starting capital. An archived model put about 53% on it. I had more to gain from keeping the direct exit than that forecast suggested.

> 70 × 1.0202 + 30 × 1.0159 = 101.891

### Looking back

At frozen rates, committing all 100 to CTBC would yield 102.02, only 0.129 more. Changing the allocation can itself change rates. That small gap is why I’d recompute congestion before claiming the simpler route would have beaten mine.

## [Day 13 · Snowball Cup](../days/13-snowball-cup/README.md)

**310 / 389    ·    35.3 pts**  ·  B2 replaced Day 13   ·   35.3 → 96.3   (+61)

### The game

Place ten tickets for and ten against teams in a 16-team knockout cup. Net backing changes team strength before the tournament is played once.

### My strategy

I backed Sleigh with six tickets, Wrapping with three and Candy with one. All ten opposing tickets went against Icicle.

### How the strategy works

Backing the strongest team looked obvious until I remembered that every extra supporter made it weaker. I needed a team strong enough to survive the crowd’s enthusiasm. With six tickets on Sleigh, each extra point it earned was worth six to me. Wrapping and Candy gave me two other ways to score.

On the other side I needed Icicle to go out cheaply. Concentrating all ten opposing tickets there meant one deep run could undo several good calls elsewhere. I also had to allow for the fact that other people betting against Icicle could strengthen the very team I wanted eliminated.

### What happened

Sleigh earned three points per ticket and Wrapping one. Candy and Icicle earned zero. That accounts for 6 × 3 + 3 × 1 = 21. My largest positive position worked, but I had no exposure to Mailroom’s 15 points.

> Sleigh’s reported strength fell from 17 to 11.2

### Looking back

A late switch moved three tickets from Cookie to Wrapping. Cookie earned three per ticket. Holding the draw fixed, that change cost six points. It tells me what happened in one bracket, without measuring the odds before the draw.

## [Day 14 · Snow Fort Siege](../days/14-snow-fort-siege/README.md)

**8 / 382    ·    96.3 pts**

### The game

Allocate 100 soldiers across forts worth one through ten. Extra soldiers cost a fee. Each player faces every other allocation. A strong defence can still cost more than the wins it adds.

### My strategy

I hired 11 extra soldiers and sent 2, 4, 4, 4, 3, 3, 26, 30, 33 and 2 to the ten forts. I left the most valuable fort almost undefended. Forts seven through nine absorbed 89 of 111 soldiers.

### How the strategy works

Fort ten was worth the most, which made it the easiest place to imagine an expensive fight. Leaving two soldiers there freed enough to contest three valuable forts together. Against an opponent who spread evenly, a win by one at fort eight paid just as much as a win by twenty.

Winning seven, eight and nine earned 24. I still needed four points for an outright majority of the 55 available. One cheap win at fort four could do that. The small garrisons had a job, and hiring eleven more soldiers only made sense if they tipped enough close battles to cover the fee.

### What happened

The winner placed 25, 31 and 32 on those same forts. The field averages were 19.2, 22.2 and 24.6. My concentration put me above each average and left 22 soldiers for the remaining forts.

> 89 / 111 = 80.2% of soldiers on 43.6% of fort value

### Looking back

Those three forts were worth only 24 of 55 points. Small wins elsewhere still mattered. I’d compare the marginal wins from the last 11 soldiers with the hiring fee. A 54-hire plan in the archive was developed after close.

## [Day 15 · Snowman Contest](../days/15-snowman-contest/README.md)

**298 / 376    ·    35.4 pts**  ·  B3 replaced Day 15   ·   35.4 → 94.7   (+59.3)

### The game

Roll a ten-sided die until the target is reached. Each roll adds height except a one, which destroys the snowman. The tallest survivor among three wins.

### My strategy

I chose 17 as the height at which to stop rolling. The obvious alternative was to stay in longer and aim closer to 30.

### How the strategy works

Every extra roll had a one-in-ten chance of wiping out the whole attempt. Surviving three more rolls had probability 0.9 cubed, about 73%. Stopping at 17 let me collect wins when both rivals pushed their luck and collapsed.

The weakness shows up when just one rival survives. If they aimed for 29 and reached it, a snowman that stopped on first reaching 17 could be at most 26. Even the largest possible final roll couldn’t close that gap. Safety only helped in rooms where a short survivor could actually win.

### What happened

The archived target sweep puts 17 at a 28.09% win rate and 29 at 30.65%. The 11–20 group averaged 27.24%, behind the 21–30 group at 30.19%. My cautious target left too little height.

> The sweep gives 29 an edge of 2.56 percentage points over 17

### Looking back

The sweep puts 46 just above 29, while one summary calls 29 best. They differ by less than 0.01 percentage point in the sweep. The defensible result is the penalty for stopping at 17. I wouldn’t claim a precise optimum from those records.

## [Day 16 · Ice Quarry](../days/16-ice-quarry/README.md)

**330 / 350    ·    31.4 pts**  ·  B5 replaced Day 16   ·   31.4 → 100   (+68.6)

### The game

Spend 50 energy. Each gem costs five to dig and is divided among its diggers. Tickets cost two and share a 20% levy on output. A gem’s number is its value before dilution.

### My strategy

I used all 50 energy to dig gems 3–9 and 17–19. I left out gems 10–16 and bought no tickets.

### How the strategy works

I could afford ten gems. The reason to take a nine instead of a twelve was that fewer people might split it. The same levy applied to both, so nine needed fewer than three quarters as many diggers as twelve. Counting myself in each alternative, the forecast gave roughly 126 against 188. That cleared the test.

With the actual rivals the comparison became 195 against 144. I had guessed the direction of the crowd movement backwards. Changing one low gem for another would have done little to protect me. Several lists that looked different depended on exactly the same belief.

### What happened

Gem 9 drew 194 rivals against a forecast of about 125. Gem 12 drew 143 against about 187. After allowing for my own share, the archived net values were 0.0369 for 9 and 0.0667 for 12.

> Gem 12 after the levy → 0.8 × 12 / 144 = 0.0667

### Looking back

The straightforward 10–19 set won according to the archive. My shortlist gave the impression of several independent options. Keeping a candidate that benefited if my dilution forecast was backwards would have exposed the shared risk.

## [Day 17 · Reindeer Fly-Off](../days/17-reindeer-fly-off/README.md)

**173 / 346    ·    48.0 pts**

### The game

Fly twice under a hidden fog ceiling. Extra height helps until a flight gets lost. Before the second flight each of three players learns only their relative position in the first.

### My strategy

My late choice was 42 / 3 / 12 / 42. I opened at 42, then flew at 3, 12 or 42 depending on whether I came lowest, middle or highest. Earlier candidates included 53 / 9 / 1 / 46 and 57 / 9 / 1 / 46.

### How the strategy works

Opening at 42 gave up some altitude relative to 57 and reduced the chance of flying into the fog. The second choice depended on rank. If I came last, both rivals had chosen at least 42, allowing for ties. A flight at three was a bet that their aggression might leave me as the survivor.

If I came first, repeating 42 could preserve the advantage if both rivals stayed low. That was the fragile branch. The rivals could change course too, and I had learned their relative heights without seeing the ceiling. The alternative opening at 57 would also change how often each branch ran.

### What happened

I scored 1.51. The winner used 56 / 11 / 12 / 14 and scored 1.89. The two plans matched after a middle finish. After a high finish I stayed at 42 while the winner dropped to 14.

> After finishing highest, my second height exceeded the winner’s by 28

### Looking back

Finishing highest tells me about my rivals’ heights. It gives much less direct information about the hidden fog. I regret the late change, but measuring its cost requires replaying both complete policies against identical fog and rival draws.

## [Day 18 · Christmas Market](../days/18-christmas-market/README.md)

**236 / 317    ·    37.0 pts**  ·  B4 replaced Day 18   ·   37 → 40   (+3)

### The game

Pick cocoa, cookies or delivery. For a stall, choose a location from 1 to 100. Nearest stalls capture demand, and a parade can triple footfall in one segment.

### My strategy

I opened a cookie stall at 94. The possible parade would triple demand at positions 61–80, well to my left.

### How the strategy works

A stall near the edge has a useful feature. If nobody opens farther out, I only need to beat the closest seller on my left to serve the whole stretch to the right. That made 94 a bet on having the corner to myself. The parade gave other sellers a reason to concentrate farther left.

The distance to the nearest seller mattered more than the total number of cookie stalls. With a rival at 82 the boundary is 88. Move that rival to 90 and the boundary jumps to 92. Those four positions disappear from my side even though the stall count stays exactly the same. Company on 94 itself is worse, because everyone there splits the same customers.

### What happened

My stall earned 13.2 coins. The median was 25 and the best took 142.5. The corner was full. Four other sellers stood on 94, with stalls at 93 and 96 on either side. That left two positions of demand. The 36 coins at 94 were split five ways, and the 36 at 95 six ways with the stall at 96.

> 36 / 5 + 36 / 6 = 13.2 coins

### Looking back

I replayed the lane with my own stall moved. Alone on 94 I would have made 54, more than twice the median. One neighbour on the square cuts that to 30, and four cut it to 13.2. Cocoa at 49 or 51 would have made 120. The parade changes none of these numbers. The spot was fine and the crowd on it was the problem, so I’d estimate how many others want a corner before I price it.

## [Day 19 · Late Arrivals](../days/19-late-arrivals/README.md)

**22 / 324    ·    87.4 pts**

### The game

Pick an arrival time from 1 to 100. Earlier gifts start better. Later players can take a gift from someone else. The winner finishes with the best of three.

### My strategy

I picked 20. The search in the notes passed through 11, 17 and 18 before reaching that choice.

### How the strategy works

Going first gave me the strongest sack and left two players with a chance to steal. Going last let me inspect their gifts, but my weaker sack put some of the best gifts beyond my reach. Twenty was an attempt to keep a decent range of gifts while arriving after the earliest group.

The distribution near the front made that compromise work. One model put 54% of the field at 20 or earlier. The eventual share was about 71%. That made 20 a relatively late arrival in many three-player groups, even though it was only a fifth of the way along the scale.

### What happened

I won 41.7% against a best of 42.3%. Six people chose 19 and three chose 20. The archived replay favoured 19, with 18 also scoring better than my entry.

> 41.7% versus 42.3% → 0.6 percentage points behind the best

### Looking back

A gap of 0.6 percentage points in win rate still left 21 entrants ahead. I’d keep the full table of arrival times alongside the shortlist. It shows whether a small change in the crowd could reorder a group of close choices.

## [Day 20 · Frozen Chessboard](../days/20-frozen-chessboard/README.md)

**1 / 328    ·    100.0 pts**

### The game

Choose a square on a public board. A blocked square stops a queen’s line of sight. The score is 100 divided by weighted crowd, times a bonus that falls from 1.5 to 1 with the time of the last change.

### My strategy

I chose G6 in the first minute and held it. Another player on my square added three to my crowd. Anyone else my queen could see added one.

### How the strategy works

G6 looked busy if I counted only the people on it. The blocked squares cut off several lines, though, so a quieter square elsewhere could still see a much larger crowd. I priced each candidate after removing myself from G6. Three extra players in sight hurt just as much as one more sharing my square.

I also had something a newcomer couldn’t buy back. My early multiplier stayed attached to my last submission. At midnight, changing from 1.5 to 1 would require cutting my crowd by more than a third. The falling live multiplier showed what a fresh entry could get. Holding preserved the earlier one.

### What happened

The final count was 3 × 18 + 14 = 68. My roughly 1.5 multiplier gave a displayed 2.2. A newcomer joining G6 would have faced 71. With a multiplier of one, a last-minute alternative needed a crowd below about 45.3 to beat my final score.

> 3 × 18 + 14 = 68 for me, 71 for an additional arrival

### Looking back

G6 fell from 21 players to 19 near the close. The board shows net changes only, so it can’t say how many left and how many joined. Each player fewer on my square took three off my crowd. At 21, with the same 14 in sight, I would have scored about 2.0 instead of 2.2. I can’t say whether that would still have been first.

## [Day 21 · Twenty-One Pips](../days/21-twenty-one-pips/README.md)

**21 / 319    ·    86.2 pts**

### The game

Distribute 21 pips over six faces. Compare every face to every opposing face. More winning comparisons wins the match. Equal face values score neither side a win. A tied match counts half.

### My strategy

I submitted 1, 1, 1, 5, 6, 7. I expected at least 100 people to choose one of two popular suggestions and wanted a die that beat both.

### My reasoning

I kept seeing 0, 0, 2, 6, 6, 7 and 0, 1, 1, 6, 6, 7 as plausible answers. Copying one meant drawing against every copy. I went looking for a die that could beat both. I could afford ugly losses to individual faces because the tournament counted the result of each match.

Three ones gave me six wins against the first die’s two zeros. Against the second die they collected three wins and six ties. That left 18 pips for 5, 6 and 7. I needed those high faces to do just enough to win each match. Winning by one comparison counted as much as winning by ten.

### What happened

Against 0, 1, 1, 6, 6, 7 I won 14–13. Against 0, 0, 2, 6, 6, 7 I won 17–16. Equal faces went to neither die. Both predictions about the individual matches held up.

> 40 + 27 = 67 targets among 318 rivals

### Looking back

Only 40 and 27 people chose the two targets. I overestimated their combined count by at least 33. The published table covers 128 of 319 players. Those two narrow wins explain part of the result, and the rest depends on the other dice.

## [Day 22 · Reindeer Auction](../days/22-reindeer-auction/README.md)

**177 / 295    ·    42.6 pts**

### The game

Use the same integer bid from 0 to 100 against every rival. The winner receives 100, a tie pays 50 each, and both always pay their bid. Rank depends on mean net.

### My strategy

I chose 83 after several AI models ranked 82 second or third. I thought enough people would pick 82 to make it worth going one higher.

### My reasoning

Against an 82, raising my bid from 82 to 83 turned a tie worth −32 into a win worth +17. Against an 83 it turned a loss of 82 into a loss of 33. Both changes were worth 49. Against everyone else I paid one more for the same result. Another raise to 84 would buy no extra wins against the 82s.

I spent too much time on that last carrot. Against a bid of 10, both 24 and 83 win the sack, but 24 keeps 76 carrots and 83 keeps 17. To justify the 59 extra carrots I needed more than 59% of opponents between those bids, counting each endpoint at half weight. Against my 294 rivals, that share was only 45.9%.

### What happened

With 294 opponents I needed six bids at 82 or 83 combined. There were five. Reverting to 82 recovered only 0.22 Advent points in the replay. I beat all 176 players ahead of me in the individual auctions.

> Effective share between bids 24 and 83     135 / 294 = 45.9%     ·     Needed over 59%

### Looking back

The bigger error was elsewhere. Of 294 rivals, 94 bid 10–29. That was 31.97% against 11.55% in one model. I identified that band after the reveal. The three winners bid 24. I had mispriced how cheaply they could earn enough wins.

## [Day 23 · Snowball Fight](../days/23-snowball-fight/README.md)

**132 / 310    ·    51.2 pts**

### The game

Precommit to eight simultaneous moves. M makes a snowball, D ducks and T throws one from stock. A throw hits a maker, misses a duck and collides with another throw. The first hit wins.

### My strategy

I submitted MDTDMDTM. The alternative was MDDTMDTM. Only the third and fourth actions changed.

### How the strategy works

The two plans both made a snowball on turn one and ducked on turn two. I threw on three. The alternative ducked on three and threw on four. My plan could catch an opponent making another snowball on three and still duck a return throw on four.

What happens if I meet the very alternative I’m trying to improve on? They duck my throw, I duck theirs, and the last four actions of both plans are identical. Nobody gets hit. I had changed which other plans I could catch without gaining a head-to-head advantage over the popular answer.

### What happened

I won 116, drew 96 and lost 97. Half credit for draws gave 164/309, or 53.1%. The alternative attracted 51 entrants and posted 61.33%. The strongest listed plan, MMDTTMDT, earned 72.01%.

> 116 + 96 / 2 = 164 match wins including draw credits

### Looking back

This is where the Day 21 intuition became dangerous. A popular plan could still beat a large fraction of the field. The published plans cover 157 of 310 people. Their win rates describe entrants who played them, not my exact replacement score.

## [Day 24 · Gift Wall](../days/24-gift-wall/README.md)

**36 / 297    ·    79.7 pts**

### The game

Allocate 100 coins over 20 gifts. Each gift goes to the 30 highest bids. Winners pay what they bid. Add the value of gifts won to unused coins.

### My strategy

I bid 6, 17, 20, 21 and 36 on gifts 4, 7, 8, 9 and 15. An earlier version had four gifts. The receipt confirms these five.

### How the strategy works

I could bid on an expensive gift and still earn a good return. Gift 15 was worth 75, so paying 36 left 39. Gift 4 was worth 20. A bid of six offered 14 if it cleared, and losing left the six in my pocket. That made a cheap fifth attempt attractive.

The real cost of that attempt was the chance to spend those six coins elsewhere. If a larger bid on another gift moved me from 31st to 30th, it could be worth the transfer. If I was already winning that gift, six more coins would just reduce my profit.

### What happened

I lost gift 4. The other four cost 94 and returned gifts worth 195. The six unspent coins took me to 201 against a median of 150. The best actual entrant finished at 240.

> 195 + (100 − 94) = 201 final coins

### Looking back

The site’s hindsight calculation reached 316. A lost bid left me the coins, while an unnecessarily high winning bid cost me the excess. I’d estimate the price of the 30th slot separately for each gift before dividing the budget.

## [Day 25 · Present Raid](../days/25-present-raid/README.md)

**46 / 278    ·    73.8 pts**

### The game

Race two opponents through 78 houses. Finish at the shed within 32 moves. The first arrival takes each house’s presents. Two routes can collide far from their starting squares.

### My strategy

I started at I1. The main alternative started at B12. Both routes had to leave enough moves to get back to the shed.

### How the strategy works

The earlier route comparison favoured B12 unless enough people copied it. I1 offered a different opening. A route could look excellent on an empty map and be nearly worthless if a rival followed the same path one move ahead of me. That made the first few houses especially important.

Imagine two routes that both visit one valuable house. The route reaching it on move three can collect everything before the other arrives on move four. I’d accept a smaller prize nearby if it let me reach the next contested house first and still make it back to the shed.

### What happened

I averaged 62.46 presents per race, above the 57.91 median and 2.69 behind the leader. The published start counts show 16 at I1, including me, and 15 at B12. Switching starts alone offered no obvious escape from congestion.

> 65.15 − 62.46 = 2.69 presents per race behind the best

### Looking back

An archived candidate route continues from I1, but the receipt does not verify every move. I’d compare arrival times at each contested house. The number sharing my starting square cannot tell me how long their routes overlapped mine.

## [Bonus 1 · The Maximum Game](../bonus/B1-the-maximum-game/README.md)

**1 / 397    ·    100.0 pts**  ·  B1 replaced Day 11   ·   28.6 → 100   (+71.4)

### The game

The largest private signal in a room of ten sets the prize. The top bidder pays their own bid. Winning cheaply and learning that the prize was small can happen together.

### My strategy

Ten bidders saw private signals. The prize was worth the largest signal. My recorded policy used stepped bids from roughly 68 to 92, letting a higher personal signal raise the bid.

### How the strategy works

With a signal of 20 I knew the prize was at least 20, but there were nine more chances for somebody to see a much higher number. Bidding only a fraction of my own signal would throw away almost every auction like that. A common bid for several low signals let me compete for that upside.

The trap was that I only got to buy when all nine others bid less or tied me. If the high signals always produced high bids, winning with a low signal was bad news about the prize. At a high personal signal I had a firmer lower bound and could raise my bid with less of that risk.

### What happened

I placed first. The reported best payoff was 0.5048 against a median of 0.2627. The signal mattered twice. It gave a floor for the prize and affected the chance that a rival could outbid me.

> Best payoff 0.5048 · median 0.2627

### Looking back

Winning also changes what I should believe about the other nine signals. The archived table bids 68 through signal 62 and jumps from 74 to 82 at signal 77. Its exact submitted cutoffs are uncertain, so a constant-bid test from the next night stays separate.

## [Bonus 2 · Snowball Truce](../bonus/B2-snowball-truce/README.md)

**7 / 330    ·    96.3 pts**  ·  B2 replaced Day 13   ·   35.3 → 96.3   (+61)

### The game

Play 50 rounds per opponent. Keeping enables cooperation, while throwing can exploit it. Accidental moves make punishment vulnerable to feedback loops.

### My strategy

I entered a second version of the policy. Each intended move had a 5% chance of flipping, which made even a peaceful opponent capable of throwing first.

### How the strategy works

If my opponent threw once and I immediately threw back, two players copying each other could end up trading blows for the rest of the match. Forgiving everything had the opposite problem. A rival could deliberately throw every other round and keep collecting the benefit.

An alternative in the notes tested the rival on round three and tried alternating throws if the rival let it go. That is a useful opponent to test a forgiving policy against. The version I entered was different. The most informative comparison would put an isolated accident and a deliberate pattern side by side.

### What happened

I finished seventh. The 74 entries classified as tit for tat averaged 2.7324, compared with 1.5192 for 14 always-throw entries. These groups reflect responses to test inputs. My exact recovery rule is unverified.

> Under independent slips, 1 − (0.95)^50 ≈ 92.3%

### Looking back

Over 50 rounds, a rival trying to cooperate throughout was likely to slip at least once. I’d compare how long different policies take to restore cooperation after a single error and what that forgiveness costs against a deliberate aggressor.

## [Bonus 3 · Gift Tag Bluff](../bonus/B3-gift-tag-bluff/README.md)

**9 / 304    ·    94.7 pts**  ·  B3 replaced Day 15   ·   35.4 → 94.7   (+59.3)

### The game

The larger of two private tags sets the prize. Each player can raise or call and sell. What a rival was willing to pay gives information about the common prize.

### My strategy

The archived program opened at one. It treated a slow series of raises differently from a sudden jump. My own tag also changed the price at which it would stop.

### How the strategy works

My own tag gave me a floor on the prize. At tag 30, seeing the price reach 40 didn’t automatically make buying a mistake. If the rival kept raising because their tag was high, their willingness to pay was evidence about the prize. But they could also be trying to sell it to me at an inflated price.

The archived policy makes that tension concrete. After unit raises up to 49 it stops with tag 20 and offers 50 with tag 30. It also checks how the bidding got there. A sudden large jump needn’t convey the same information as dozens of small raises.

### What happened

I placed ninth. A rival still willing to raise at a high price has given me information about their tag. A threshold based only on my own tag can miss that change in the value of continuing.

> The 38 policies classified as stopping at their tag averaged −9.265

### Looking back

I’d measure the payoff of the final raise by my tag and the current price. An archived description of the winning threshold belongs to a different entry. My placement alone cannot tell me which branch of my program earned it.

## [Bonus 4 · Lowest Unique Gift](../bonus/B4-lowest-unique-gift/README.md)

**176 / 263    ·    40.0 pts**  ·  B4 replaced Day 18   ·   37 → 40   (+3)

### The game

Choose from 1 to 100. The lowest number chosen by exactly one player wins. Each strategy sees the previous histogram and fresh randomness. Rooms reshuffle 500 times.

### My strategy

I explored several ways of scoring small numbers from the last round, including a policy that randomised among nine choices. Each room lasted 20 rounds with about 15 players.

### How the strategy works

The tempting move was to look for the first empty number in the last round. The problem was that everyone in the room saw exactly the same gap. If two players rushed to fill it, they cancelled each other out. A number picked twice last round might be a better bet if both players moved away.

The nine-choice candidate used the previous counts, the first gap and the lowest singleton to adjust its probabilities. Randomising reduced the chance of always following the same rival. It also spent some rounds on high numbers that could win only if every lower choice was absent or duplicated.

### What happened

I won 602 of 10,000 rounds. My 0.0602 payoff trailed the 0.0623 median by 21 wins and the leader by 250. Numbers 2 and 3 each accounted for roughly 18% of rounds with a winner.

> The best fixed policy earned 0.0852, matching the overall best

### Looking back

A fixed policy matched the best payoff of 0.0852. I’d test constant picks before fitting another table. Several versions survive. I cannot pin the result on the earlier indexing error or a particular final policy.

## [Bonus 5 · Wrapped Boxes](../bonus/B5-wrapped-boxes/README.md)

**1 / 245    ·    100.0 pts**  ·  B5 replaced Day 16   ·   31.4 → 100   (+68.6)

### The game

Bid over a sequence of 100 boxes with a fixed budget. The winner sees the next box first. Buying information competes with saving enough to act on it.

### My strategy

Two players bid from budgets of 2,525 over 100 boxes. Winning one box also gave first sight of the next. My Claude-assisted policy matched checks on version five. It opened at 44 and separated rival bids by who had the preview.

### How the strategy works

An even budget gave me 25.25 per box. Opening at 44 spent almost two ordinary bids if I won, but it bought a look at the next box. That preview could tell me when to save money on a poor box or fight for a valuable one. Winning again could extend the advantage.

I needed to read the opponent’s bids differently depending on who had seen the box. A high bid from an informed rival could mean the box was valuable. A high bid from a blind rival might mean they wanted the next preview. On the final box that reason to pay extra disappeared.

### What happened

I placed first. The archived payoff was 3,121.38, ahead of 3,112.23 by 9.15. A win had an information benefit for the following auction, but spending too much reduced my ability to use it.

> Opening bid 44 · room mean 38.68 · 243 valid entries

### Looking back

I’d run the same policy with the preview switched off to isolate its value. Matching the diagnostic answers does not prove every line of the submitted code. The 100 points here replaced Day 16’s 31.4 and added 68.6 to my total.
