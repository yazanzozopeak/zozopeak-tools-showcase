"""Compare two local Search Console page-export CSV files."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
import sys

def load(path):
    counts = defaultdict(lambda: [0, 0])
    with path.open(encoding="utf-8-sig", newline="") as stream:
        r = csv.DictReader(stream)
        if not {"Page", "Clicks", "Impressions"}.issubset(r.fieldnames or []):
            raise ValueError(f"{path.name}: expected Page, Clicks, Impressions")
        for row in r:
            try:
                url = row["Page"].strip()
                c, i = (int(row[k]) for k in ("Clicks", "Impressions"))
                if not url or not 0 <= c <= i or None in row:
                    raise ValueError
            except (AttributeError, TypeError, ValueError):
                raise ValueError(f"{path.name}: invalid data at line {r.line_num}") from None
            counts[url][0] += c
            counts[url][1] += i
    return counts

def diff(before, after):
    for url in sorted(before.keys() | after.keys()):
        c0, i0 = before.get(url, (0, 0))
        c1, i1 = after.get(url, (0, 0))
        yield [url, "new" if url not in before else "missing" if url not in after else "retained",
               c0, c1, c1-c0, i0, i1, i1-i0,
               f"{100*c0/i0:.4f}" if i0 else "", f"{100*c1/i1:.4f}" if i1 else ""]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        before, after = load(args.before), load(args.after)
    except (OSError, ValueError, UnicodeError) as error:
        parser.exit(2, f"{error}\n")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("page status clicks_before clicks_after clicks_delta impressions_before impressions_after impressions_delta ctr_before_pct ctr_after_pct".split())
    writer.writerows(diff(before, after))

if __name__ == "__main__":
    main()
