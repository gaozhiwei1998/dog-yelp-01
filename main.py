"""Entry for make.fun competition u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.

Writes one text to /output/entry.txt (gate: 200 chars).
"""
import os

LINE = 'The vacuum: one star. It eats my snacks, screams for no reason, and lives in the closet rent-free. The mailman, however, gets five stars for knocking every single day like clockwork. Would bark again.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
