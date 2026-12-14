"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I set myself to defrost instead of wake at seven—"
    "three hours later, I'm still cold in the middle."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
