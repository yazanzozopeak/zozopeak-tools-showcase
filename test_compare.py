import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

class CompareTest(unittest.TestCase):
    def run_tool(self, before, after):
        with tempfile.TemporaryDirectory() as d:
            a, b = [Path(d)/x for x in ("before.csv","after.csv")]
            a.write_text(before, encoding="utf-8-sig")
            b.write_text(after, encoding="utf-8")
            return subprocess.run([sys.executable, str(Path(__file__).with_name("compare.py")),str(a),str(b)],capture_output=True,text=True)

    def test_duplicates_and_weighted_ctr(self):
        h = "Page,Clicks,Impressions\n"
        p = self.run_tool(h+"https://example.com/a,1,2\nhttps://example.com/a,1,6\nhttps://example.com/b,0,0\n",h+"https://example.com/a,3,10\nhttps://example.com/c,1,4\n")
        self.assertEqual(p.returncode, 0, p.stderr)
        rows = list(csv.DictReader(p.stdout.splitlines()))
        self.assertEqual([(x["status"],x["clicks_delta"],x["ctr_before_pct"],x["ctr_after_pct"]) for x in rows],[("retained","1","25.0000","30.0000"),("missing","0","",""),("new","1","","25.0000")])

    def test_invalid_is_not_a_valid_report(self):
        h = "Page,Clicks,Impressions\n"
        p = self.run_tool(h+"https://example.com/a,2,1\n", h)
        self.assertEqual(p.returncode, 2)
        self.assertEqual(p.stdout, "")
        self.assertIn("line 2", p.stderr)

    def test_missing_header(self):
        p = self.run_tool("Page,Clicks\n", "Page,Clicks,Impressions\n")
        self.assertEqual(p.returncode, 2)
        self.assertIn("expected", p.stderr)

if __name__ == "__main__":
    unittest.main()
