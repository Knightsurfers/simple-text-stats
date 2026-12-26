import unittest

from text_stats import count_text


class TextStatsTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(count_text(""), {"lines": 0, "words": 0, "characters": 0})

    def test_multiple_lines_and_unicode(self):
        self.assertEqual(
            count_text("Hello world!\nCafé\n"),
            {"lines": 2, "words": 3, "characters": 18},
        )

    def test_final_line_without_newline(self):
        self.assertEqual(
            count_text("one\n\nthree"),
            {"lines": 3, "words": 2, "characters": 10},
        )


if __name__ == "__main__":
    unittest.main()
