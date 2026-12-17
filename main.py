"""Just One More Dependency — make.fun one-liner entry.

Writes one line (1-200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt.
"""

import os

LINE = (
    "I need just one more dependency because this tiny 4KB helper package "
    "comes with 400 transitive friends and a maintainer who has not posted "
    "since 2019."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
