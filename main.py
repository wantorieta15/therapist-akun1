#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis -- entry writer (Akun 1, @walta-exchange).

Writes one single-line diagnosis (<= 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only. Writes the file directly with open() and sets mode 0644
(no atomic rename: a temp file + os.replace would leave mode 0600).

Entry choice (5 candidates weighed against the judge brief):
the winner opens with a calm clinical label ("Diagnosis:"), turns a
concrete human habit (47 open tabs) into a deadpan finding, and lands
the laugh at the very end -- the browser history itself needs a
therapist. 108 characters, one line, nothing wasted.
"""

import os

ENTRY = (
    "Diagnosis: you don't have anxiety, you have 47 open tabs "
    "and a browser history that needs its own therapist."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} out of range 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
