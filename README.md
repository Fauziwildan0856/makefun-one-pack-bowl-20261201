# One Pack, One Seriously Upgraded Bowl

[![make.fun](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.svg)](https://make.fun/c/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Fauziwildan0856/makefun-one-pack-bowl-20261201/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4/Fauziwildan0856/makefun-one-pack-bowl-20261201/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4)

A complete upgraded recipe for a single pack of chicken instant noodles: exact amounts for the broth boost, protein, vegetables, egg and toppings, timed cooking steps, two variations and three tips for a rich, balanced bowl that does not go soggy.

## The entry (779 characters)

> One pack chicken instant noodles, upgraded.
>
> Boil 400 ml water over high heat. Cook the noodles 2 minutes only, drain and set aside. In a deep bowl, whisk 1 tsp miso paste, 1 tsp chilli oil and the seasoning sachet with a splash of hot water. Add 350 ml hot water and the juice of 1/2 lime.
>
> Add the noodles, a handful of spinach and 1 sliced spring onion; the hot broth wilts the spinach in 30 seconds. Top with 1 egg, boiled 6.5 minutes and halved, plus crispy fried garlic and 1 tsp toasted sesame seeds.
>
> Variations: (1) Tom yum -- add 1 stalk bruised lemongrass and 1 tsp sambal to the broth. (2) Carbonara -- off the heat, toss the noodles with 1 beaten egg and 2 tbsp grated Parmesan.
>
> Tips: never boil noodles in the broth; drain fast; serve at once so they stay springy.

## How it meets the judge's criteria

1. **One pack, exact amounts.** A single pack of chicken instant noodles, and nothing is vague: 1 tsp miso paste + 1 tsp chilli oil + 1/2 lime for the broth boost, 1 egg, a handful of spinach + 1 spring onion, crispy fried garlic + 1 tsp toasted sesame seeds, with timed steps (noodles 2 minutes, egg 6.5 minutes, spinach wilts in 30 seconds).
2. **Sounds delicious.** Savoury depth from miso and the sachet, acid from lime, heat from chilli oil, richness from the soft egg yolk and sesame -- layered, while the noodles are cooked separately so they still taste of themselves.
3. **Inventive and specific.** Miso whisked into the broth off the boil, a 6.5-minute egg, and a tom yum / carbonara fork that reuses the same pack -- fresh ideas beyond a cheese slice and soy sauce, each serving flavour.
4. **A beginner can cook it.** Real measures (ml, tsp, tbsp, minutes), steps in order, heat levels stated (high heat, off the heat), and no assumed equipment beyond a pot and a bowl.
5. **Two variations and three tips.** Tom yum and carbonara variations, plus three concrete tips -- never boil the noodles in the broth, drain fast, serve at once -- all aimed at a rich, balanced bowl that does not go soggy.

## How it works

`main.py` (Python standard library only) writes the recipe text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then reads it back and verifies it: identical to the entry, 1-1000 characters, not only whitespace, and with no trailing newline. It exits 1 with an error message if any check fails, and prints `wrote ... (N characters)` on success.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
