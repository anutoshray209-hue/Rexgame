"""Rexgame procedural level generator.

Generate a random dungeon-style tile map with rooms and corridors.
Usage:
    python tools/level_generator.py --width 40 --height 20 --rooms 8 --seed 42
    python tools/level_generator.py --json > level.json
"""
import argparse
import json
import random


def generate_level(width=40, height=20, rooms=8, seed=None):
    if width < 10 or height < 10:
        raise ValueError('width and height must be at least 10')
    rng = random.Random(seed)
    grid = [['#'] * width for _ in range(height)]
    centers = []
    for _ in range(rooms):
        w = rng.randint(3, max(4, width // 5))
        h = rng.randint(3, max(4, height // 4))
        x = rng.randint(1, width - w - 1)
        y = rng.randint(1, height - h - 1)
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                grid[yy][xx] = '.'
        centers.append((x + w // 2, y + h // 2))
    for (x1, y1), (x2, y2) in zip(centers, centers[1:]):
        x, y = x1, y1
        while x != x2:
            grid[y][x] = '.'
            x += 1 if x2 > x else -1
        while y != y2:
            grid[y][x] = '.'
            y += 1 if y2 > y else -1
    if centers:
        sx, sy = centers[0]
        ex, ey = centers[-1]
        grid[sy][sx] = 'S'
        grid[ey][ex] = 'E'
    return [''.join(row) for row in grid]


def main():
    p = argparse.ArgumentParser(description='Generate a Rexgame dungeon level')
    p.add_argument('--width', type=int, default=40)
    p.add_argument('--height', type=int, default=20)
    p.add_argument('--rooms', type=int, default=8)
    p.add_argument('--seed', type=int, default=None)
    p.add_argument('--json', action='store_true', help='output JSON instead of ASCII')
    a = p.parse_args()
    level = generate_level(a.width, a.height, a.rooms, a.seed)
    if a.json:
        print(json.dumps({'width': a.width, 'height': a.height, 'tiles': level}, indent=2))
    else:
        print('\n'.join(level))


if __name__ == '__main__':
    main()
