import unittest

from duration import format_duration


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

    def test_rejects_negative_integers(self):
        with self.assertRaises(ValueError):
            format_duration(-1)

    def test_rejects_noninteger_types(self):
        for value in (True, False, 1.0, "60", None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    format_duration(value)


if __name__ == "__main__":
    unittest.main()
