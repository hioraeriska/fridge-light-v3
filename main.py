import os

LINE = (
    "'Don't tell,' you mumbled through Nana's pierogies at 3 a.m. "
    "Blame Otto at breakfast. Otto pays the electric bill. "
    "I tell Otto everything."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
