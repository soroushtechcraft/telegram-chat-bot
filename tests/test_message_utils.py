import unittest

from message_utils import split_message


class SplitMessageTests(unittest.TestCase):
    def test_short_message_is_unchanged(self):
        self.assertEqual(split_message("hello", 10), ["hello"])

    def test_long_message_is_split_within_limit_and_preserved(self):
        text = ("hello world " * 20).strip()
        chunks = split_message(text, 25)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(chunk) <= 25 for chunk in chunks))
        self.assertEqual("".join(chunks), text)

    def test_newlines_and_spaces_are_preserved(self):
        text = "first line\nsecond line with spaces\nthird line"
        self.assertEqual("".join(split_message(text, 12)), text)

    def test_long_unbroken_text_is_split(self):
        text = "x" * 41
        chunks = split_message(text, 10)
        self.assertTrue(all(len(chunk) <= 10 for chunk in chunks))
        self.assertEqual("".join(chunks), text)

    def test_empty_message(self):
        self.assertEqual(split_message(""), [""])

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            split_message("hello", 0)


if __name__ == "__main__":
    unittest.main()
