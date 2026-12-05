"""Entry for make.fun bounty "Sorry About the API Bill"."""

from pathlib import Path

ENTRY = "Sorry about the API bill. I read 'unlimited' as a challenge and spent the whole month's budget in one afternoon."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
