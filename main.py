"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message from an empty desk mug begging its owner
for an afternoon refill to /output/entry.txt (falling back to a local
entry.txt when /output is not writable, e.g. when run by hand).
"""

import os

TEXT = (
    "3 PM, urgent from your mug: empty since 11:47, ring stain setting "
    "in, morale 2%. Refill me \u2014 the kettle asked about you. "
    "I said you're going through something."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert TEXT.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
