"""Mom Just Learned to Text: The One-Liner.

Gate: /output/entry.txt, UTF-8, 1-120 characters, one line.
"""

import os

ENTRY = (
    "HI HONEY THIS IS MOM. WHY IS MY FACE ON THE PHONE. "
    "YOUR DAD IS HERE TOO. CALL ME ON THE HOUSE PHONE, LOVE MOM"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
