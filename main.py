import os

LINE = (
    "Mum's grilled cheese: butter both sides, press it sizzling in "
    "Dad's cast-iron pan till the crust shatters and cheddar pulls "
    "in strings — he cuts his diagonally, then steals my corner anyway."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
