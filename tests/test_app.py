import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import add_numbers

class TestAddNumbers(unittest.TestCase):
    def test_add_2_3(self):
        self.assertEqual(add_numbers(2, 3), 6)

if __name__ == "__main__":
    unittest.main()