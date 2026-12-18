import unittest

from manglish_caption_tools import clean_caption, extract_hashtags


class ExtractHashtagsTest(unittest.TestCase):
    def test_order_and_dedup_case_insensitive(self):
        text = "Super day #Kerala #travel #kerala #Food"
        self.assertEqual(
            extract_hashtags(text), ["#Kerala", "#travel", "#Food"]
        )

    def test_no_hashtags(self):
        self.assertEqual(extract_hashtags("verum caption mathram"), [])


class CleanCaptionTest(unittest.TestCase):
    def test_collapses_spaces_and_blank_lines(self):
        text = "innu   super  day\n\n\n\nnalla mazha"
        self.assertEqual(clean_caption(text), "innu super day\n\nnalla mazha")

    def test_punctuation_spacing(self):
        self.assertEqual(
            clean_caption("super ! ellarum varu.next part varum"),
            "super! ellarum varu. next part varum",
        )

    def test_hashtags_moved_to_end_and_deduped(self):
        text = "#kerala innu nalla day #travel #Kerala"
        self.assertEqual(
            clean_caption(text), "innu nalla day\n\n#kerala #travel"
        )

    def test_max_hashtags(self):
        text = "caption #one #two #three"
        self.assertEqual(
            clean_caption(text, max_hashtags=2), "caption\n\n#one #two"
        )

    def test_keep_hashtags_in_place(self):
        text = "innu  #kerala day"
        self.assertEqual(
            clean_caption(text, move_hashtags_to_end=False),
            "innu #kerala day",
        )

    def test_malayalam_text_preserved(self):
        text = "ഇന്ന്   നല്ല ദിവസം ! #കേരളം"
        self.assertEqual(
            clean_caption(text), "ഇന്ന് നല്ല ദിവസം!\n\n#കേരളം"
        )

    def test_empty_input(self):
        self.assertEqual(clean_caption("   \n  "), "")


if __name__ == "__main__":
    unittest.main()
