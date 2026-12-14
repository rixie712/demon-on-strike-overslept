import os

# Solidarity first: nobody crosses a sleep-paralysis picket line.
LINE = (
    "My sleep-paralysis demon went on strike, and crossing his "
    "picket line before noon felt like a federal violation."
)


def entry_line():
    """Return the excuse; the picket line stays uncrossed."""
    return LINE


def main():
    """Write the oversleeping excuse where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
