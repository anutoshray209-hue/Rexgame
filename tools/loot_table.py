"""Rexgame weighted loot table and dice roller.

Usage:
    python tools/loot_table.py --rolls 5 --seed 7
    python tools/loot_table.py --dice 2d6+3
"""
import argparse
import random
import re

DEFAULT_LOOT = [
    ('Gold coins', 40), ('Health potion', 25), ('Iron sword', 15),
    ('Magic scroll', 10), ('Gem', 7), ('Legendary blade', 3),
]


def roll_loot(count=1, seed=None, table=None):
    table = table or DEFAULT_LOOT
    rng = random.Random(seed)
    names = [n for n, _ in table]
    weights = [w for _, w in table]
    return rng.choices(names, weights=weights, k=count)


def roll_dice(expression, seed=None):
    m = re.fullmatch(r'(\d+)d(\d+)([+-]\d+)?', expression.strip().lower())
    if not m:
        raise ValueError('Use dice notation like 2d6 or 1d20+3')
    count, sides = int(m.group(1)), int(m.group(2))
    modifier = int(m.group(3) or 0)
    rng = random.Random(seed)
    rolls = [rng.randint(1, sides) for _ in range(count)]
    return rolls, sum(rolls) + modifier


def main():
    p = argparse.ArgumentParser(description='Roll Rexgame loot or dice')
    p.add_argument('--rolls', type=int, default=5)
    p.add_argument('--seed', type=int, default=None)
    p.add_argument('--dice', help='dice notation, e.g. 2d6+3')
    a = p.parse_args()
    if a.dice:
        rolls, total = roll_dice(a.dice, a.seed)
        print(f'{a.dice}: {rolls} = {total}')
    else:
        for i, item in enumerate(roll_loot(a.rolls, a.seed), 1):
            print(f'{i}. {item}')


if __name__ == '__main__':
    main()
