"""Rexgame sprite sheet slicer.

Slice a sprite sheet image into individual frames.
Requires Pillow: pip install Pillow
Usage:
    python tools/sprite_sheet.py hero.png --frame-width 32 --frame-height 32 --out frames/
"""
import argparse
import os


def slice_sprite_sheet(image_path, frame_width, frame_height, out_dir='frames'):
    try:
        from PIL import Image
    except ImportError as exc:
        raise SystemExit('Install Pillow first: pip install Pillow') from exc
    image = Image.open(image_path)
    os.makedirs(out_dir, exist_ok=True)
    cols = image.width // frame_width
    rows = image.height // frame_height
    saved = []
    index = 0
    for row in range(rows):
        for col in range(cols):
            box = (col * frame_width, row * frame_height,
                   (col + 1) * frame_width, (row + 1) * frame_height)
            path = os.path.join(out_dir, f'frame_{index:03d}.png')
            image.crop(box).save(path)
            saved.append(path)
            index += 1
    return saved


def main():
    p = argparse.ArgumentParser(description='Slice a Rexgame sprite sheet')
    p.add_argument('image')
    p.add_argument('--frame-width', type=int, required=True)
    p.add_argument('--frame-height', type=int, required=True)
    p.add_argument('--out', default='frames')
    a = p.parse_args()
    saved = slice_sprite_sheet(a.image, a.frame_width, a.frame_height, a.out)
    print(f'Saved {len(saved)} frames to {a.out}')


if __name__ == '__main__':
    main()
