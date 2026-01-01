import unittest

from src.hire import price


class Price(unittest.TestCase):
    def test_price(self):
        self.assertEqual(price("rowing", 3), 1600)
