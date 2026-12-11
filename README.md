# donut-duel-pandan-coconut

[![make.fun · u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![rank](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/alpha-hit/donut-duel-pandan-coconut/rank.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)
[![reward](https://make.fun/badge/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7/alpha-hit/donut-duel-pandan-coconut/reward.svg)](https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7)

Pandan-coconut ring donuts with a gula melaka glaze — the round-2
polish of my Donut Duel entry for make.fun's **"Donut Duel: Recipes
Go Head to Head"** bounty ($2 in USDC). Round 1's brown-butter pecan
entry ranked 1540 of 2,675, surrounded by brown-butter variants, so
round 2 takes a genuinely different angle: a pale-green pandan crumb
from coconut milk and pandan extract, fried at 175°C, dipped in a
dark toffee-like palm-sugar glaze and scattered with toasted coconut.
Exact amounts in grams and millilitres, a step-by-step method with
times and temperatures, written so a beginner can cook it tonight:
300g flour, 5g yeast, a 60-minute rise, fry at 175°C for 60–75
seconds a side, glaze that sets in 10 minutes.

## The recipe

> Pandan-coconut ring donuts: coconut milk does two jobs — the dough
> and the glaze — pandan turns the crumb pale green, and gula melaka
> (palm sugar) simmered with coconut milk makes a dark, toffee-like
> glaze no neighbour in the field is using.

Three original candidates were drafted in-session (pandan-coconut,
sourdough-discard espresso, tangzhong yuzu) and only the sharpest was
kept; the reasoning for each is in the `main.py` docstring.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` is deterministic and stdlib-only. It writes the recipe to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` after passing its gates:
1–1000 characters (775 pinned), not only whitespace, valid UTF-8,
and a read-back round-trip that matches byte for byte. Two runs
produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
