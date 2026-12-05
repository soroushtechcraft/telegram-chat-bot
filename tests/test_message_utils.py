import unittest

from message_utils import split_message


class SplitMessageTests(unittest.TestCase):
    def test_short_message_is_unchanged(self):
        self.assertEqual(split_message("hello", 10), ["hello"])

    def test_long_message_is_split_within_limit(self):
        text = ("hello world " * 20).strip()
        chunks = split_message(text, 25)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(chunk) <= 25 for chunk in chunks))
        self.assertEqual(" ".join(chunks), text)

    def test_empty_message(self):
        self.assertEqual(split_message(""), [""])

    def test_invalid_limit(self):
        with self.assertRaises(ValueError):
            split_message("hello", 0)


if __name__ == "__main__":
    unittest.main()
