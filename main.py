"""Entry for the make.fun contest "Just One More Dependency".

Writes the one-line excuse to /output/entry.txt and prints it.
"""

import os

ENTRY = "I only need one more package — the one that deletes the forty I installed to do the same job."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
