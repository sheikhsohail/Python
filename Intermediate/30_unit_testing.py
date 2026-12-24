"""Topic 30: Unit testing"""

import unittest


def is_even(number):
    return number % 2 == 0


def divide(a, b):
    if b == 0:
        raise ValueError("b must not be zero")
    return a / b


class MathTests(unittest.TestCase):     # test methods start with test_
    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(5))

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)


if __name__ == "__main__":
    unittest.main()

# PRACTICE
# 1. Write is_palindrome() and test it.
# 2. Make one test fail on purpose and read the message.
