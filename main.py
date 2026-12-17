"""Write the Kitchen Perfumery Libre entry for the make.fun bounty."""

from pathlib import Path

ENTRY = """Libre-inspired kitchen perfume, 40.0g bottle at 20% (public notes, my own blend): clean lavender, orange blossom, warm vanilla-musk.
Skin-safe fragrance oils, 0.1g scale, half-gram steps.
Top 2.0g: mandarin 1.0g, blackcurrant accord 0.5g, petitgrain 0.5g.
Heart 3.5g: lavender 1.5g, orange blossom 1.5g, jasmine 0.5g.
Base 2.5g: vanilla 1.0g, musk 0.5g, cedarwood 0.5g, ambergris accord 0.5g. Oils 8.0g; 8+32=40g.
1. Tare a 50ml dark bottle. Weigh in base, heart, then top, taring after each; swirl 30 seconds.
2. Add 32.0g perfumer's alcohol (40.0g total), cap, shake 1 minute, label, date.
3. Macerate cool, dark 21 days; shake 10 seconds daily in week 1, rest 2 days. Cloudy? Rest 3 days, coffee-filter.
Patch-test one drop inside your elbow, wait 24 hours; wear only with no redness or itching."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
