"""Write the one-line excuse to the entry file.

The confession is a receipt, not a theory: one flawless run
in the small hours, then a README that protects the record
instead of explaining how anyone else could reproduce it.
Testing it again would only risk the perfect streak.
"""

import os

RECEIPT = "I saw it work once at 3:12 a.m., so the README says "
EXCUSE = "'works on my machine' and I retire undefeated."
LINE = RECEIPT + EXCUSE


def main() -> None:
    """Write the single line with no trailing newline."""
    # The gate allows 1 to 280 characters of real text.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
