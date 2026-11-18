import unittest

from src.square import area, perimeter


class SquareTestCase(unittest.TestCase):
    def test_area_positive_num(self):
        self.assertEqual(area(5), 25)

    def test_perimeter_positive_num(self):
        self.assertEqual(perimeter(5), 20)

    def test_area_from_zero(self):
        self.assertEqual(area(0), 0)

    def test_perimeter_for_zero(self):
        self.assertEqual(perimeter(0), 0)


if __name__ == "__main__":
    unittest.main()
