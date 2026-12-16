"""One-Liner Laughs entry: writes a single funny one-liner to entry.txt."""

import os

LINE = (
    "I followed the recipe exactly, except for the ingredients, "
    "the timing, and the confidence."
)


def check_line(line):
    # Gate: UTF-8 text of 1 to 200 characters, not only white space,
    # and the brief asks for one single sentence.
    if not 1 <= len(line) <= 200:
        raise ValueError("line outside the 1-200 character gate")
    if not line.strip():
        raise ValueError("line is only white space")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line is not a single sentence")


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    check_line(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
