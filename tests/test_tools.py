"""Tests for Rexgame tools. Run: python -m unittest discover -s tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'tools'))

from color_palette import generate_palette
from level_generator import generate_level
from loot_table import roll_dice, roll_loot
from name_generator import generate_names


class TestTools(unittest.TestCase):
    def test_level_shape_and_markers(self):
        level = generate_level(30, 15, rooms=5, seed=42)
        self.assertEqual(len(level), 15)
        self.assertTrue(all(len(row) == 30 for row in level))
        text = ''.join(level)
        self.assertIn('S', text)
        self.assertIn('E', text)

    def test_loot_and_dice(self):
        self.assertEqual(len(roll_loot(5, seed=1)), 5)
        rolls, total = roll_dice('2d6+3', seed=1)
        self.assertEqual(len(rolls), 2)
        self.assertEqual(total, sum(rolls) + 3)

    def test_names(self):
        names = generate_names('character', 5, seed=2)
        self.assertEqual(len(names), 5)
        self.assertTrue(all(names))

    def test_palette(self):
        colors = generate_palette('#3a86ff', 5)
        self.assertEqual(len(colors), 5)
        self.assertTrue(all(c.startswith('#') and len(c) == 7 for c in colors))


if __name__ == '__main__':
    unittest.main()
