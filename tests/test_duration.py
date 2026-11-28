import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from duration import format_duration  # noqa: E402


class FormatDurationTests(unittest.TestCase):
    def test_formats_boundaries(self):
        cases = {
            0: "0:00:00",
            59: "0:00:59",
            60: "0:01:00",
            3600: "1:00:00",
            3661: "1:01:01",
            360000: "100:00:00",
        }
        for seconds, expected in cases.items():
            with self.subTest(seconds=seconds):
                self.assertEqual(format_duration(seconds), expected)

    def test_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            format_duration(-1)

    def test_non_integers_raise_type_error(self):
        for value in ("5", 1.0, None, True, False):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    format_duration(value)


if __name__ == "__main__":
    unittest.main()
