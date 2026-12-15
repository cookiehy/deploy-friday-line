"""Write one funny line about deploying code on a Friday."""

import os

LINE = (
    "Deploying at 4:58 p.m. on a Friday turns 'have a great weekend' "
    "into the first line of an incident report."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE)


if __name__ == "__main__":
    main()
