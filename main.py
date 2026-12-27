import os

ENTRY = (
    "Sorry, I changed it at 2 a.m. to stop myself impulse-buying shoes "
    "— and past me took that job way too seriously."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
