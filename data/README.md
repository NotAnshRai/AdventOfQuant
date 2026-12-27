# Where the numbers came from

The original records are my ISTC Advent of Quant 2026 screenshots, season notes, strategy archives and closing results. This directory contains aggregate extracts. No raw screen recordings, chat logs, other players' code or names are included. The input checksums identify this release, not when an idea was first formed.

| File | Status and units | Origin |
|---|---|---|
| day04_field.csv | 522 entries, three at 63 including mine, steps 1–100 | Full-season archive, Real_crowd_data/Day_04_steps.csv. Counts also checked against the result display and a separately published table. |
| day22_field.csv | 295 entries, four at 83 including mine, bids 0–100 | Real_crowd_data/Day_22_bids.csv. Result-chart extraction and recorded win, tie and loss counts agree. |
| day21_partial.csv | Ten reported dice, counts and displayed winning percentages. 128 of 319 players. | Real_crowd_data/Day_21_dice.csv. Unlisted dice have unknown counts. |
| day04_model.csv | Reconstructed opponent probabilities. Synthetic. | Crowd_simulations/sample_rooms/Day_04_share_of_players_per_step.csv, simulated column only. The rounded percentages add to 99.997 and were normalised. |
| day22_rooms.csv.gz | 53,760 synthetic histograms. The first columns are ID, family, weight and rival count, followed by counts at bids 0–100. | Archived ISTC_Day22_Bid_5 research files opponents.npz and out/fresh_counts.npz, exported by the study starter. IDs are storage order. |
| day22_model.csv | Probability of each bid for one randomly selected rival | Weighted mean of within-room shares in the preceding file. Recomputed and checked in reproduce.py. |
| day22_second.csv | Percent by bid band in a distinct synthetic model | Round 22, simulated mean column from Crowd_simulations/simulated_against_real.csv. No observed shares used in this extract. |
| rounds.csv and bonus_accounting.csv | Reported decisions, places, rounded scores and replacements | Season Scoreboard.csv, later closing records (06_Calendar, 07_Closing_results, Day 24 gift receipt) and individual result screens, compiled in the replay audit. The ledger notes where records differ. |

The tournament source is [ISTC Advent of Quant](https://advent.istc.co/). The field histograms were compared to the corresponding Day 4 and Day 22 data in [a public competition write-up](https://github.com/technostannn/advent-of-quant-2026). Same-event reports are corroboration of the transcription only. Multiple copies of the same model array count once. Hypothetical entries were excluded.

## What was known when

I explained my choice of 83 during the post-competition review. I remember several AI models ranking 82 second or third. That recollection explains my decision. I did not use the shortlists as independent observations of rival bids. The counts at 82 and 83 come from the revealed field after removing my own 83.

The submitted actions and displayed results are history. A model in an archive is evidence for a set of assumptions. It is not proof of a frozen prediction. In particular one saved write-up recommends 63, but the reconstructed base mean favours 67. The extra-cluster variant is a separate comparison. The duel code reconstructs both from the archived ai_clusters.py and micro.py specifications using 30,000 mixtures, seeds 42 and 7. The assumed first group weight is uniform from 0.50 to 0.85. It was never measured. Each model component and both Dirichlet parameter vectors are visible in duel.py.

## Which days use the points curve

The [contest rules](https://advent.istc.co/rules) set points from place from Day 13 onwards. Days 1 to 12 keep the points they were first scored with. Day 4’s result page showed 51.71. The later calendar shows 99.8, which equals 520 / 521, the share of rivals beaten with ties at half. Day 17 is listed at 48.0 in 173rd place, and an earlier calendar read 47.8. The curve gives at most 47.6 for that place. I kept the displayed figures.

The rules also give a day score of exactly zero 30 points. My Day 22 net was 8.33, so that rule doesn’t touch it.

## Seven auction families

| Family | Rooms | Total weight |
|---|---:|---:|
| gmain | 18,000 | 1/3 |
| assumed | 9,000 | 1/6 |
| steps | 7,560 | 1/6 |
| two_centres | 4,800 | 1/12 |
| hierarchy | 4,800 | 1/12 |
| forecast_reply | 4,800 | 1/12 |
| repeated_reply | 4,800 | 1/12 |

The archive combines a main model, assumed distributions, strategic steps, concentration near two centres, a reasoning hierarchy and two ways of replying to forecasts. Family labels identify scenario sets. Each row has equal weight **within** its family. Room sizes vary. Do not give larger rooms more weight by pooling counts. No survey established these family weights.

## What the files can reproduce

The code starts at recorded action counts and archived rooms. It recomputes payoffs, place, ties, points, perturbations and model sensitivities. It does not regenerate the original seven simulators or recover the unreleased remainder of Day 21. Reports of strategies across other days are historical notes. The numeric results in the two main cases are replays. Check the recorded limitations before inferring the reasons for an individual move.

## Reading the output tables

- In both replay tables, each row is a candidate action. The rivals column counts opponents at that action, excluding my submission. Place is one plus the number strictly ahead. Other ties enter the Day 22 curve at half weight.
- The synthetic table uses fractions for the below-40 columns. The alternate zero rule is labelled separately. In the band table, original_pct, other_pct and rivals_pct are percentages. The last band includes 100.
- The duel move table expresses the difference from the best step in integer payoff units summed across opponents. Divide by 5,210,000 for a mean. Origins are occupied rival steps. Equal best actions are printed using the smallest step.
- Auction family values are mean points within a family. The weights table gives the full list of optimality intervals. The omissions table reweights the six remaining families in their original proportions.

## Season files

Round folders contain aggregate results from my archive, Real_crowd_data. The first eleven games were captured on December 12 and can include players absent from later counts. The December 24–26 exports record the closing games and bonuses. Day 25 omits an unconfirmed route. Day 18 stall counts were read off the result chart. Replaying them gives back the published best, median and my own 13.2 coins. The season_totals.csv file contains reported field benchmarks.

Treat Day 1 bins, Day 2 bar heights, Day 7 coin counts and Day 11 frequencies as chart estimates. The Day 3 heatmap columns measure colour intensity, not counts. Day 6 lists Candy Bonds as Bonds in the file and as Candy in the text. Day 16 includes a model forecast alongside observed counts. Day 17 contains a comparison of three policies. Day 21 and 23 cover selected entries only. Bonus style groups are classifications from test inputs, not authenticated source code. Day 15’s sweep and the reported winner need not agree. The original study checksums cover only the research inputs.

The strategy narratives draw on Scoreboard.csv, archived daily summaries, my own review and the ledger. Alternative outcomes attributed to the archive have not all been independently replayed. Raw chat logs and recordings are not included.
