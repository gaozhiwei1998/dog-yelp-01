"""Entry for make.fun competition u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.

Writes one text to /output/entry.txt (gate: 200 chars).
"""
import os

LINE = 'The vacuum: one star. It eats my snacks, screams for no reason, and lives in the closet rent-free. The mailman, however, gets five stars for knocking every single day like clockwork. Would bark again.'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
