from pathlib import Path


LINE = (
    "My battery's at 1%; I'm shutting down because that's generational wealth, "
    "and you're staff."
)


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
