"""One-Star Earth: print the alien tourist's verdict on planet Earth."""

import os

LINE = (
    "One star: the locals charge rent just to sleep on their own planet "
    "and call it 'the market.' Lovely oceans, shame about the landlords."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
