# Kitchen Perfumery — Inspired-By Black Opium Recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/ukyo9k/kitchen-perfumery-dec19/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/ukyo9k/kitchen-perfumery-dec19/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

Bounty: https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135

## Approach

`main.py` (stdlib only) writes a 961-character beginner DIY perfume recipe to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`.

The recipe is a 30g batch at 15% fragrance in perfumer's alcohol, built only
on Black Opium's public notes: pear and pink pepper on top, jasmine and
orange blossom in the heart, and black coffee, vanilla, patchouli and cedar
in the base. Every ingredient is given in grams weighable on a 0.01g kitchen
scale, with base-first mixing order, a warm-water step for thick absolutes,
3 weeks' maceration plus 1 week's rest, optional filtering, and patch-test
and flammability safety notes.

Run locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/kp-out python3 -P -s main.py
cat /tmp/kp-out/entry.txt
```
