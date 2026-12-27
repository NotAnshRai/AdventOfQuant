# Contributions and limits

## Competition and notebook

I made the submissions and kept records of the competition. I used AI during the contest. In my Day 21 chat with the AI I raised the possibility that several other players would submit the same suggested dice, and I asked it for a counter to both favourites. The resulting head-to-head wins and the shortfall in my crowd estimate are both in the report.

On Day 22, I chose 83 because I thought other players might pick 82 after seeing it on AI shortlists. I supplied that explanation when reviewing the write-up. The break-even calculation in the report is a retrospective check of my decision.

I worked through the duel by hand, compared the two synthetic crowds, explained why the crossing at 0.8 is irrelevant and considered how moving probability from step 80 to 65 shifts the decision between 63 and 67. The report reproduces a cropped, contrast-adjusted excerpt of my notebook. It documents my work through the calculation. It does not establish when a model was decided or who first proposed every formula.

## Python and research assistance

I supplied the two Python scripts used as the starting point for the replay. The original L2.py contained the duel functions, a sensitivity plot and the SciPy equilibrium calculation. The original day22.py scored all pairs and converted scores into points. ChatGPT and Claude were involved in parts of the mathematical work, coding, transcription and writing. I do not claim independent authorship of every line or derivation.

My archive already included synthetic scenarios, a replay audit and a deterministic regrouping experiment. The later work reconstructs these results. ChatGPT reorganised the scripts into importable modules, added the fast scoring implementation, extended the comparisons and checks, drew the figures and helped me draft the report. It also assembled the season notes from the record. The scripts here are edited versions. The analysis reproduced in this project does not purport to be the code running at the moment I chose an entry.

ChatGPT expanded the 30 round pages, formatted the season book and drew the additional comparisons from the archive. The archived bonus scripts are preserved examples from AI-assisted competition work. Each bonus page describes its version history.

I supplied the Day 1 equilibrium intuition, the role of higher AI estimates, the Day 2 Antarctica argument and the reasons for the Day 21 and 22 counters. The expanded explanations include AI-assisted retrospective comparisons. The worked Day 2 rival is illustrative. No hypothetical opponent was added to the results.

## Future work

I plan to record forecasts, acceptable losses and switch conditions before observing new games. I also want to repeat the room reshuffling under several fixed seeds and report how the valuations move. The existing analysis has one random shuffle and one deterministic deal. Neither plan has been counted as completed research.
