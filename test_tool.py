import subprocess
import sys
import unittest
from pathlib import Path

class CalculatorTest(unittest.TestCase):
    def invoke(self, trade, coupon, resale):
        return subprocess.run([sys.executable,str(Path(__file__).with_name("break_even.py")),"--trade-final",trade,"--coupon-final",coupon,"--resale-net",resale],capture_output=True,text=True)

    def test_tie(self):
        r=self.invoke("800","920","120")
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(r.stdout.splitlines()[-1],"Tie")

    def test_exact_cents(self):
        r=self.invoke("800","920","120.01")
        self.assertIn("Coupon plus resale cheaper by $0.01",r.stdout)

    def test_coupon_already_wins(self):
        r=self.invoke("800","799.99","0")
        self.assertIn("Coupon plus resale cheaper by $0.01",r.stdout)

    def test_bad_values(self):
        for v in ("NaN","-1","1.001","1e9999"):
            with self.subTest(v=v):
                self.assertEqual(self.invoke("800","920",v).returncode,2)

if __name__ == "__main__":
    unittest.main()
