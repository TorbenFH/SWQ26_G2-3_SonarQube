import unittest
from unittest.mock import patch

from src import s1720
from src.s1720 import add_numbers


class TestS1720(unittest.TestCase):
    def test_add_numbers_positive(self):
        """Test adding two positive numbers"""
        self.assertEqual(add_numbers(2, 3), 5)
        self.assertEqual(add_numbers(0, 5), 5)
        
    def test_add_numbers_negative(self):
        """Test adding with negative numbers"""
        self.assertEqual(add_numbers(-1, 1), 0)
        self.assertEqual(add_numbers(-5, -3), -8)
    
    def test_add_numbers_float(self):
        """Test adding floating point numbers"""
        self.assertAlmostEqual(add_numbers(1.5, 2.5), 4.0)
        self.assertAlmostEqual(add_numbers(0.1, 0.2), 0.3, places=1)  # Handling floating point precision
    
    @patch('builtins.input', side_effect=['5', '3'])
    @patch('builtins.print')
    def test_main_function(self, mock_print, mock_input):
        """Test the main function with mocked input and output"""
        s1720.main()
        mock_print.assert_called_with("The sum is: 8.0")
    
    # TNKR: Beide Werte müssen wahr sein.
    def test_test_values(self):
        s1720.test_values(True, True)
        with self.assertRaises(AssertionError):
            s1720.test_values(False, True)
        with self.assertRaises(AssertionError):
            s1720.test_values(True, False)
        with self.assertRaises(AssertionError):
            s1720.test_values(False, False)

    def test_last_element(self):
        self.assertEqual(s1720.noncompliant(), 3)


if __name__ == '__main__':
    unittest.main()
