"""Sorry, I Heard That Wrong -- entry program (Akun 2, revisi).

Writes a single line to /output/entry.txt: the apology a smart
speaker gives its owner after mishearing a lullaby request --
it sang the burglar to sleep instead of the baby.

Revisi atas teks builder ("ten husbands", 124 ch): premis baru ini
lebih tajam -- salah dengar baby/burglar masuk akal secara fonetik,
twist-nya berbalik (ancaman malah ditidurkan), dan laporan datar
"He's asleep on your couch now" terdengar seperti perangkat.
Kemiripan maks vs 4 pemenang Laugh Sprint/Zero Use 0,3717
(builder 0,4034); vs teks Akun 1 0,4000 (builder 0,4683).
Stdlib only; no network, no secrets, no files read.
"""

import os

ENTRY = (
    "Sorry, I heard 'play lullabies for the baby' as "
    "'play lullabies for the burglar.' He's asleep on your "
    "couch now."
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
