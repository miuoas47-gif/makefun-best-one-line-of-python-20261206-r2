import os

# The entry: a 31-character quine. Run this line and it prints itself,
# byte for byte -- the line is its own output.
ONE_LINE = "s='s=%r;print(s%%s)';print(s%s)"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ONE_LINE + "\n")
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ONE_LINE + "\n", "entry.txt does not match the one-liner"


if __name__ == "__main__":
    main()
