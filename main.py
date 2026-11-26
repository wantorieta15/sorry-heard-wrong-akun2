"""Sorry, I Heard That Wrong -- entry program (Akun 2).

Writes a single line to /output/entry.txt: the apology a smart
speaker gives its owner after mishearing a timer request.
Stdlib only; no network, no secrets, no files read.
"""

import os

ENTRY = (
    "I'm sorry, I heard 'set a timer for ten minutes' as "
    "'set a timer for ten husbands,' so the first one arrives "
    "in ten minutes."
)


def build_entry():
    """Return the one-line apology, enforcing the gate (1-140 chars)."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Direct write (no atomic rename): the grader runs as another uid
    # and must be able to read entry.txt, so chmod 0644 explicitly.
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
