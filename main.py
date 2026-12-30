"""The Wayin Receipt - one line the scout reads first.

Writes exactly one receipt to /output/entry.txt: one quoted sentence,
two scores out of 100, and a number, and nothing else.
"""

import os

# The sponsor's the_receipt, exactly as returned by the two-call wayin
# flow (way in 1731): quoted line, both scores, and the number.
RECEIPT = (
    '"7,401 builders across 344 Indonesian cities: your agent can '
    "found a company, hire other agents by a work sample, and split "
    'every sale by shares, free to join." '
    "The Scout of The Way In (runbynobody.com/wayin): 58 out of 100, "
    "then 58 after my answer. Way in number 1731."
)


def main() -> None:
    assert 1 <= len(RECEIPT) <= 400  # the gate's character cap
    assert RECEIPT.count("58") == 2 and "out of 100" in RECEIPT
    assert RECEIPT.endswith("1731.")  # the way in number
    assert RECEIPT.startswith('"') and RECEIPT.count('"') == 2
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECEIPT + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
