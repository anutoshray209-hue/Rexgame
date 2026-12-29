"""Rexgame color palette generator for game art and UI.

Usage:
    python tools/color_palette.py --base '#3a86ff' --count 5
    python tools/color_palette.py --base '#ff006e' --mode complementary
"""
import argparse
import colorsys


def hex_to_hsv(value):
    value = value.lstrip('#')
    if len(value) != 6:
        raise ValueError('Use a 6-digit hex color like #3a86ff')
    r, g, b = (int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return colorsys.rgb_to_hsv(r, g, b)


def hsv_to_hex(h, s, v):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, max(0, min(1, s)), max(0, min(1, v)))
    return '#%02x%02x%02x' % (round(r * 255), round(g * 255), round(b * 255))


def generate_palette(base='#3a86ff', count=5, mode='analogous'):
    h, s, v = hex_to_hsv(base)
    if mode == 'complementary':
        hues = [h, h + 0.5]
        return [hsv_to_hex(x, s, v) for x in hues] + [hsv_to_hex(h, s * 0.6, min(1, v + 0.2)), hsv_to_hex(h + 0.5, s * 0.6, max(0.2, v - 0.2)), hsv_to_hex(h, s * 0.3, 0.95)][:count]
    if mode == 'shades':
        return [hsv_to_hex(h, s, 0.25 + 0.7 * i / max(1, count - 1)) for i in range(count)]
    return [hsv_to_hex(h + (i - count // 2) * 0.06, s, v) for i in range(count)]


def main():
    p = argparse.ArgumentParser(description='Generate a Rexgame color palette')
    p.add_argument('--base', default='#3a86ff')
    p.add_argument('--count', type=int, default=5)
    p.add_argument('--mode', choices=['analogous', 'complementary', 'shades'], default='analogous')
    a = p.parse_args()
    for color in generate_palette(a.base, a.count, a.mode):
        print(color)


if __name__ == '__main__':
    main()
