"""2 A.M. Bank Text: One Liner.

Writes one bank-account text message to /output/entry.txt.
Mechanism: the morning autodebit queue — rent lines up at 7 a.m.
behind the night's impulse purchase.
"""
import os

ENTRY = (
    "Alert 2:08 a.m.: $87 cardboard butler approved. Balance $31.06. "
    "At 7, rent queues behind him — the only one here who looks calm about it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 179, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
