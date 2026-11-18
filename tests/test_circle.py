import math
import unittest

from src.circle import area, perimeter


class CircleTestCase(unittest.TestCase):
    def test_area_radius_one(self):
        self.assertAlmostEqual(area(1), math.pi)

    def test_perimeter_radius_one(self):
        self.assertAlmostEqual(perimeter(1), 2 * math.pi)

    def test_area_for_zero_radius(self):
        self.assertEqual(area(0), 0)

    def test_perimeter_for_zero_radius(self):
        self.assertEqual(perimeter(0), 0)


if __name__ == "__main__":
    unittest.main()
