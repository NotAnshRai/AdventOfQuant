# Contributions

This is a retrospective, AI-assisted study. I made the competition decisions in December. The analysis and most of the code were written afterwards to test them. The exceptions are the archived bonus policies and the saved crowd models behind the [forecast scorecard](forecasts/README.md).

## My work

- **Entries and records.** I made every submission and kept the competition records.
- **Days 1 and 2.** I supplied the equilibrium intuition for Day 1 and the Antarctica argument for Day 2.
- **Day 4.** I worked through the duel by hand and compared the two synthetic crowds. I explained why the crossing at 0.8 is irrelevant and how moving probability from step 80 to 65 shifts the decision between 63 and 67. The paper shows a cropped, contrast-adjusted excerpt of my notebook.
- **Day 21.** I expected many players to submit the same suggested dice, so I asked AI for a counter to both favourites. The paper reports the two narrow wins and how far I overestimated the crowd.
- **Day 22.** I chose 83 because I thought others would pick 82 after seeing it on AI shortlists. The break-even calculation came later as a check.
- **Starting code.** I supplied the two scripts the paper grew from. L2.py had the duel functions, a sensitivity plot and the equilibrium calculation. day22.py scored every pair and converted the results into points.

## AI assistance

I used ChatGPT and Claude during the contest and for the analysis. They helped with strategy, parts of the mathematics, transcription and writing. Beyond my two starting scripts, the code was implemented with AI. That covers the paper’s modules and tests, the daily scripts, the bonus policies, the crowd models and the forecast scorecard. AI also drew the figures, expanded the round pages, formatted the season book and helped me draft the paper.

## Future work

I plan to record forecasts, acceptable losses and switch conditions before observing new games. I also want to repeat the room reshuffling under several fixed seeds and report how the valuations move. The existing analysis has one random shuffle and one deterministic deal.
