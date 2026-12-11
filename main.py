import os

ENTRY = (
    "I tested against the cache from Tuesday's demo \u2014 1,412 green checks, "
    "zero fresh requests \u2014 so at 09:03 the CEO's first click was also "
    "the code's first run."
)


def validate(text: str) -> bool:
    return (
        isinstance(text, str)
        and 1 <= len(text) <= 200
        and text.strip() != ""
        and "\n" not in text
    )


def main() -> None:
    assert validate(ENTRY), "entry must be one non-empty line of at most 200 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
