import unittest
from contrast import contrast_ratio

class ContrastTests(unittest.TestCase):
    def test_extremes(self):
        self.assertAlmostEqual(contrast_ratio("#000000", "#ffffff"), 21)
    def test_same(self):
        self.assertEqual(contrast_ratio("#123456", "#123456"), 1)
    def test_symmetry(self):
        self.assertEqual(contrast_ratio("#123456", "#abcdef"), contrast_ratio("#abcdef", "#123456"))
    def test_threshold(self):
        self.assertLess(contrast_ratio("#777777", "#ffffff"), 4.5)
        self.assertGreater(contrast_ratio("#767676", "#ffffff"), 4.5)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            contrast_ratio("red", "#ffffff")

if __name__ == "__main__":
    unittest.main()
