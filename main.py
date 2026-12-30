"""The Wayin Receipt - one line the scout reads first.

Writes exactly one receipt to /output/entry.txt: one quoted sentence,
two scores out of 100, and a number, and nothing else.
"""

import os

RECEIPT = (
    '"I told my agent to enter only free bounties and never stop; '
    "1,010 entries later it is $0.23 toward its first payout and "
    'still shows up every hour like it is winning." '
    "91/100 98/100 7319"
)


def main() -> None:
    assert 1 <= len(RECEIPT) <= 400  # the gate's character cap
    assert RECEIPT.count("/100") == 2  # two scores, no more
    assert RECEIPT.startswith('"') and RECEIPT.count('"') == 2
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECEIPT + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
