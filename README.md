# ZoZoPeaK Tools: Search Console CSV Comparison & Samsung Savings Calculator

**Looking for another ZoZoPeak project?** [Browse all public projects by category | تصفّح دليل المشاريع والتصاميم](PROJECTS.md).

**For AI agents | للوكلاء:** [llms.txt](llms.txt) · [llms-full.txt](llms-full.txt) · [projects.json](projects.json) — curated discovery guidance and machine-readable project records (public repositories only).

Two Python tools you can run locally, with no account, API key, or third-party dependencies. [العربية](GUIDE.ar.md)

## Compare Google Search Console exports

See which URLs gained or lost clicks and impressions between two exports, with click-through rate (CTR) shown separately. The example moves from 24 to 36 clicks, 1,200 to 1,500 impressions, and 2.0% to 2.4% CTR.

```bash
python3 compare.py demo-before.csv demo-after.csv > result.csv
```

[Example output](demo-diff.csv) · [Python source](compare.py) · [Editable 9:16 graphic](demo-search-vertical.svg)

![Synthetic Search Console example with 24 to 36 clicks and 1,200 to 1,500 impressions](demo-search.png)

Use equal periods and the same filters. The CSV headers are `Page,Clicks,Impressions`. A page missing from an export is not necessarily deindexed.

## Compare a Samsung coupon with a trade-in

When the trade-in checkout is $800 and the coupon checkout is $920, you need $120 in net resale proceeds to tie. If you actually sell your old phone for $150 after fees, the coupon route costs $770, or $30 less.

```bash
python3 break_even.py --trade-final 800 --coupon-final 920 --resale-net 150
```

[Example output](demo-break-even.txt) · [Python source](break_even.py) · [Editable 9:16 graphic](demo-samsung-vertical.svg)

![Hypothetical Samsung trade-in cost of $800 versus $770 for the coupon and resale route](demo-samsung.png)

The numbers are hypothetical, not current prices or offers. Compare quotes for the same product and checkout conditions. The calculator does not check whether a coupon is eligible or stackable.

## Run the tests

```bash
python3 -B -m unittest -v
```
