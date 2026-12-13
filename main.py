"""One-line Yelp review from a game character about the player.

Entry for the make.fun bounty "Your Game Character's One-Line Yelp
Review of How You Play". Prints the line and writes it to
/output/entry.txt when that directory is writable.
"""

import os

ENTRY = (
    "★★☆☆☆ Died to the same spike pit 14 times, blamed 'lag' "
    "every time, and still hoards 99 potions for a boss fight "
    "he refuses to start. Would not respawn for him again."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
