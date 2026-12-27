[All rounds](../../README.md) · [← Bonus 1](../B1-the-maximum-game/README.md) · [Bonus 3 →](../B3-gift-tag-bluff/README.md)

# Bonus 2 · Snowball Truce

15–16 December 2026 · Repeated play · **7 / 330    ·    96.3 pts**

**B2 replaced Day 16   ·   31.4 → 96.3   (+64.9)**

## The game

Play 50 rounds per opponent. Keeping enables cooperation, while throwing can exploit it. Accidental moves make punishment vulnerable to feedback loops.

## My strategy

I entered a second version of the policy. Each intended move had a 5% chance of flipping, which made even a peaceful opponent capable of throwing first.

## How the strategy works

If my opponent threw once and I immediately threw back, two players copying each other could end up trading blows for the rest of the match. Forgiving everything had the opposite problem. A rival could deliberately throw every other round and keep collecting the benefit.

An alternative in the notes tested the rival on round three and tried alternating throws if the rival let it go. That is a useful opponent to test a forgiving policy against. The version I entered was different. The most informative comparison would put an isolated accident and a deliberate pattern side by side.

## What happened

I finished seventh. The 74 entries classified as tit for tat averaged 2.7324, compared with 1.5192 for 14 always-throw entries. These groups reflect responses to test inputs. My exact recovery rule is unverified.

> Under independent slips, 1 − (0.95)^50 ≈ 92.3%

## Looking back

Over 50 rounds, a rival trying to cooperate throughout was likely to slip at least once. I’d compare how long different policies take to restore cooperation after a single error and what that forgiveness costs against a deliberate aggressor.

## What the field tells me

The 74 entries classified as tit for tat averaged 2.7324. The 14 always-throw entries averaged 1.5192. These are descriptive groups based on test inputs. They do not identify my exact implementation. The earlier alternative that tested opponents in round three cannot stand in for the version I used.

## Evidence

[Field summary](field.json) · [Result ledger](../../data/rounds.csv) · [Source notes](../../data/README.md#season-files)

Reported in season summary. No independent receipt check.

[All rounds](../../README.md) · [← Bonus 1](../B1-the-maximum-game/README.md) · [Bonus 3 →](../B3-gift-tag-bluff/README.md)
