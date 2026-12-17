# Tests ergänzt von TNKR
import unittest

from src.S2734 import foo, bar
from src.s1940 import fun
from src.s2589 import is_positive
from src.s5756 import Calculator, fpn


class TestExample(unittest.TestCase):
    def test_first_number(self):
        for search in (foo, bar):
            self.assertEqual(search(["abc", "12", "3"]), "12")
            with self.assertRaises(ValueError):
                search(["abc"])

    def test_is_positive(self):
        self.assertIs(is_positive(1), True)
        self.assertIs(is_positive(0), False)
        self.assertIs(is_positive(-1), False)

    def test_calculator(self):
        self.assertEqual(Calculator().add(5, 10), 15)

    def test_add_ten(self):
        self.assertEqual(fun(3), 13)
        self.assertEqual(fpn(3), 13)


if __name__ == '__main__':
    unittest.main()
