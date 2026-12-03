"""One emoji for your wallet today: a bleeding wallet."""
import os

ENTRY = "🩸"
EXPECTED = 0x1FA78
OUTPUT = "/output/entry.txt"


def main():
    if len(ENTRY) != 1 or ord(ENTRY) != EXPECTED:
        raise ValueError("entry must be exactly one emoji (U+1FA78)")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {OUTPUT}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
