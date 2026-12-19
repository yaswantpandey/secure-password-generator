import string
import unittest

from password_generator import AMBIGUOUS, SYMBOLS, generate_password


class TestGenerator(unittest.TestCase):
    def test_length(self):
        self.assertEqual(len(generate_password(32)), 32)

    def test_contains_each_set(self):
        for _ in range(50):
            p = generate_password(8)
            self.assertTrue(any(c in string.ascii_lowercase for c in p))
            self.assertTrue(any(c in string.ascii_uppercase for c in p))
            self.assertTrue(any(c in string.digits for c in p))
            self.assertTrue(any(c in SYMBOLS for c in p))

    def test_digits_only(self):
        p = generate_password(20, lower=False, upper=False, symbols=False)
        self.assertTrue(p.isdigit())

    def test_exclude_ambiguous(self):
        p = generate_password(500, exclude_ambiguous=True)
        self.assertFalse(set(p) & AMBIGUOUS)

    def test_errors(self):
        with self.assertRaises(ValueError):
            generate_password(10, False, False, False, False)
        with self.assertRaises(ValueError):
            generate_password(2)


if __name__ == "__main__":
    unittest.main()
