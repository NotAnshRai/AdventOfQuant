[Front page](../README.md) · [Read all 30 in order](../season/README.md) · [Compare by theme](../season/THEMES.md)

# The 25 games

Each day folder has one short script that sets up the game, reproduces my result where the data allows it, and answers one question about the decision. They need only numpy and run in seconds. Run them from the top folder.

```bash
python days/18-christmas-market/day18.py
```

| Day | Write-up | Script | Question it answers |
|---:|---|---|---|
| 1 | [Nine elevenths](01-nine-elevenths/README.md) | [day01.py](01-nine-elevenths/day01.py) | How many steps did the room think? |
| 2 | [Gift Delivery](02-gift-delivery/README.md) | [day02.py](02-gift-delivery/day02.py) | What did one reindeer change? |
| 3 | [Stocking Stakes](03-stocking-stakes/README.md) | [day03.py](03-stocking-stakes/day03.py) | How exploitable was my plan? |
| 4 | [Snowball Duel](04-snowball-duel/README.md) | [day04.py](04-snowball-duel/day04.py) | Where does any other step finish? |
| 5 | [Order Book](05-order-book/README.md) | [day05.py](05-order-book/day05.py) | Were my fills worse than average? |
| 6 | [Commodity Exchange](06-commodity-exchange/README.md) | [day06.py](06-commodity-exchange/day06.py) | How sure did I need to be about Toy? |
| 7 | [Wobbly Coins](07-wobbly-coins/README.md) | [day07.py](07-wobbly-coins/day07.py) | Was a ninth flip worth it? |
| 8 | [Gift Rush](08-gift-rush/README.md) | [day08.py](08-gift-rush/day08.py) | Which pair of piles was best? |
| 9 | [Reindeer Derby](09-reindeer-derby/README.md) | [day09.py](09-reindeer-derby/day09.py) | What was each split worth? |
| 10 | [Gingerbread Bank Run](10-gingerbread-bank-run/README.md) | [day10.py](10-gingerbread-bank-run/day10.py) | Which day was best on average? |
| 11 | [Cookie Jar](11-cookie-jar/README.md) | [day11.py](11-cookie-jar/day11.py) | Would moving to 25 have worked? |
| 12 | [North Pole Exchange](12-north-pole-exchange/README.md) | [day12.py](12-north-pole-exchange/day12.py) | Would one route have been better? |
| 13 | [Snowball Cup](13-snowball-cup/README.md) | [day13.py](13-snowball-cup/day13.py) | What did the late switch cost? |
| 14 | [Snow Fort Siege](14-snow-fort-siege/README.md) | [day14.py](14-snow-fort-siege/day14.py) | Did the 11 hires pay? |
| 15 | [Snowman Contest](15-snowman-contest/README.md) | [day15.py](15-snowman-contest/day15.py) | How flat is the top of the curve? |
| 16 | [Ice Quarry](16-ice-quarry/README.md) | [day16.py](16-ice-quarry/day16.py) | Why did the forecast mislead me? |
| 17 | [Reindeer Fly-Off](17-reindeer-fly-off/README.md) | [day17.py](17-reindeer-fly-off/day17.py) | Which flight lost the points? |
| 18 | [Christmas Market](18-christmas-market/README.md) | [day18.py](18-christmas-market/day18.py) | Why did the corner pay so little? |
| 19 | [Late Arrivals](19-late-arrivals/README.md) | [day19.py](19-late-arrivals/day19.py) | How stable was the choice of 20? |
| 20 | [Frozen Chessboard](20-frozen-chessboard/README.md) | [day20.py](20-frozen-chessboard/day20.py) | Was any move worth making? |
| 21 | [Twenty-One Pips](21-twenty-one-pips/README.md) | [day21.py](21-twenty-one-pips/day21.py) | Which dice beat both favourites? |
| 22 | [Reindeer Auction](22-reindeer-auction/README.md) | [day22.py](22-reindeer-auction/day22.py) | What did 83 cost? |
| 23 | [Snowball Fight](23-snowball-fight/README.md) | [day23.py](23-snowball-fight/day23.py) | Which plans beat the popular one? |
| 24 | [Gift Wall](24-gift-wall/README.md) | [day24.py](24-gift-wall/day24.py) | What is the best set of bids? |
| 25 | [Present Raid](25-present-raid/README.md) | [day25.py](25-present-raid/day25.py) | Where do the routes collide? |

Days 2, 5 and 14 use simulated rivals, and Day 17 guesses how rivals flew the second time, because the full fields were never published. Each script says so at the top. [test_days.py](../tests/test_days.py) checks selected calculations for all 25. [charts.py](charts.py) redraws the Day 12, 15 and 16 charts.
