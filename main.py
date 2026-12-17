"""Write a grandma's one-line text message to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

ENTRY = "A man called pretending to be you. He was so polite I knew it wasn't you. We talk on Sundays now. Love, Grandma"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
