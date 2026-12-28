"""One-line fridge complaint entry for make.fun."""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "I keep the light on for your leftovers; the least you can do is stop "
    "introducing me to new ones at 2 a.m."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote entry to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()