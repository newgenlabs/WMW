import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analyze import analyze, main, number  # noqa: E402


class AnalyzeTest(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(number("$1.5K"), 1500)
        self.assertEqual(number("2,400"), 2400)
        self.assertIsNone(number("n/a"))

    def test_filter_ai_dedupe_and_rank(self):
        rows = [
            {"Video ID": "a", "Caption": "#ad good", "Views": "1000", "Revenue": "10"},
            {"Video ID": "b", "Caption": "#ad #aiugc", "Views": "9000", "Revenue": "900"},
            {"Video ID": "c", "Caption": "my cat", "Views": "99999"},
            {"Video ID": "a", "Caption": "#ad good", "Views": "2000", "Revenue": "20"},
        ]
        result = analyze(rows)
        self.assertEqual([v["id"] for v in result["videos"]], ["b", "a"])
        self.assertEqual((result["excluded"], result["duplicates"]), (1, 1))
        self.assertEqual([v["ai"] for v in result["videos"]], ["AI (creator disclosed)", "not flagged"])

    def test_plain_words_are_not_ai(self):
        result = analyze([{"caption": "#ad thai food, said again"}])
        self.assertEqual(result["videos"][0]["ai"], "not flagged")

    def test_hostile_values_are_escaped(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder, "in.csv")
            source.write_text("caption,product,url\n#ad,<img src=x>,javascript:alert(1)\n")
            main([str(source), "--out", folder])
            page = Path(folder, "index.html").read_text()
            self.assertNotIn("<img", page)
            self.assertNotIn("javascript:alert", page)


if __name__ == "__main__":
    unittest.main()
