# Contributions and research process

## My contributions

I participated in all 25 daily challenges and five bonus tournaments, finishing fifth overall with 1,986.3 points.

I made the final submission decisions, maintained competition records and investigated the relationship between mathematical optimality and actual participant behaviour.

Some of my strategic contributions included:

- **Day 1.** Using the Nash equilibrium as a reference when adjusting expectations about crowd behaviour.
- **Day 2.** Identifying Antarctica as a potentially decisive region, because the other continents could split 26–26.
- **Day 21.** Anticipating convergence around two popular dice configurations and seeking a counterstrategy against both.
- **Day 22.** Choosing 83 in anticipation of clustering around 82, and subsequently investigating why this decision failed.

## Mathematical and computational work

I worked through the Snowball Duel payoff calculations by hand, compared competing crowd distributions and examined how local changes in opponent behaviour affect optimal decisions. The [paper](paper/README.md) shows an excerpt of my notebook.

I supplied the original Python scripts for the duel and auction analyses, including payoff comparisons, equilibrium calculations and a pairwise reference scorer.

Following Day 6, I also designed [Crowdsim](https://github.com/NotAnshRai/Crowdsim), a Monte Carlo simulator in C for crowd-dependent allocation problems.

## AI assistance

I used ChatGPT and Claude throughout the competition and subsequent research for strategy exploration, mathematical derivations, crowd modelling, programming and editorial assistance.

ChatGPT implemented the vectorised auction replay, extended the experimental comparisons and tests, produced research figures and helped assemble the research paper and season documentation from my records.

The daily scripts, crowd models, forecast scorecard, archived bonus strategies and Crowdsim’s C code were also implemented with AI.

## Research scope

This repository combines competition records, archived models and retrospective analysis. Historical submissions, reconstructed reasoning and synthetic experiments are distinguished throughout the documentation.

The research investigates decision-making under uncertainty within the competition. Generalisable predictive performance has not been established.
