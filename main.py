#!/usr/bin/env python3
"""Apakah semua air sama? — Satu baris jawaban jenaka dan tajam: tidak, karena tiap air punya nasib berbeda — mineral diminum, mata jatuh, hujan turun, PDAM ditagih — lalu punchline "sama-sama H2O, beda nasib" menjawab kenapa air tidak sama. Baris 106 karakter, 18 kata, dalam gate 1-140 karakter; satu baris, tanpa newline di akhir."""
import os
from pathlib import Path
LINE = "Tidak — air mineral diminum, air mata jatuh, air hujan turun, air PDAM ditagih; sama-sama H2O, beda nasib."
# Gate: entry.txt UTF-8, 1-140 chars, bukan hanya whitespace; ditulis tanpa trailing newline.
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")
if __name__ == "__main__":
    main()
