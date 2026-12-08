import unittest
from main import add


class TestMain(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_add_negative_and_zero(self):
        self.assertEqual(add(-4, 4), 0)
        self.assertEqual(add(0, 7), 7)


if __name__ == "__main__":
    unittest.main()
