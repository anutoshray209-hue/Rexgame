"""Rexgame character, place and item name generator.

Usage:
    python tools/name_generator.py --type character --count 10 --seed 1
    python tools/name_generator.py --type item --count 5
"""
import argparse
import random

STARTS = ['Ka', 'Rex', 'Ari', 'Tor', 'Mel', 'Zar', 'Ly', 'Fen', 'Cor', 'Nyx']
MIDDLES = ['an', 'or', 'il', 'en', 'ar', 'is', 'on', 'ur', '']
ENDS = ['a', 'on', 'is', 'or', 'ia', 'ek', 'us', 'ara', 'in']
TITLES = ['the Brave', 'Shadow Walker', 'Storm Caller', 'the Wanderer', 'Ironheart']
ITEMS = ['Blade', 'Shield', 'Amulet', 'Bow', 'Staff', 'Crown', 'Boots']
PLACES = ['Keep', 'Forest', 'Harbor', 'Mountain', 'Ruins', 'Vale', 'Citadel']


def generate_name(kind='character', rng=None):
    rng = rng or random.Random()
    base = rng.choice(STARTS) + rng.choice(MIDDLES) + rng.choice(ENDS)
    if kind == 'character':
        return f"{base} {rng.choice(TITLES)}" if rng.random() < 0.4 else base
    if kind == 'item':
        return f"{rng.choice(ITEMS)} of {base}"
    if kind == 'place':
        return f"{base} {rng.choice(PLACES)}"
    raise ValueError('kind must be character, item or place')


def generate_names(kind='character', count=10, seed=None):
    rng = random.Random(seed)
    return [generate_name(kind, rng) for _ in range(count)]


def main():
    p = argparse.ArgumentParser(description='Generate Rexgame names')
    p.add_argument('--type', choices=['character', 'item', 'place'], default='character')
    p.add_argument('--count', type=int, default=10)
    p.add_argument('--seed', type=int, default=None)
    a = p.parse_args()
    print('\n'.join(generate_names(a.type, a.count, a.seed)))


if __name__ == '__main__':
    main()
