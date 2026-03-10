import unittest
from add import Add

class TestAdd(unittest.TestCase):

    def test_empty_string(self):
        self.assertEqual(Add(""), 0)

    def test_one_number(self):
        self.assertEqual(Add("1"), 1)

    def test_two_numbers(self):
        self.assertEqual(Add("1,2"), 3)

    def test_new_line_separator(self):
        self.assertEqual(Add("1\n2,3"),6)

    def test_invalid_new_line(self):
        with self.assertRaises(ValueError):
            Add("1,\n")

if __name__ == "__main__":
    unittest.main()