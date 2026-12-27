#!/usr/bin/env python3
"""Validate the shape of `.makefun/freshness.json` before publishing.

The freshness proof only means something if every field is present and
well-formed; a truncated signature or a round pasted as text would
otherwise ship unnoticed. This checker verifies, without printing the
signature or wallet values:

- `scheme`: non-empty string,
- `chain`: 64 lowercase/uppercase hex characters,
- `round`: positive integer (booleans rejected),
- `signature`: even-length hex, at least 64 characters,
- `wallet`: base58 alphabet, 32-44 characters.

Exit code is 1 when any problem is found, 0 when the file is clean.
Standard library only; nothing is fetched from the network.
"""
import json
import re
import sys
from pathlib import Path

_HEX = re.compile(r"^[0-9a-fA-F]+$")
_BASE58 = re.compile(r"^[1-9A-HJ-NP-Za-km-z]+$")


def periksa(data):
    """Return a list of problem strings for a parsed freshness dict."""
    if not isinstance(data, dict):
        return ["isi file bukan objek JSON"]
    masalah = []
    scheme = data.get("scheme")
    if not isinstance(scheme, str) or not scheme.strip():
        masalah.append("scheme kosong atau bukan teks")
    chain = data.get("chain")
    if not isinstance(chain, str) or len(chain) != 64 or not _HEX.match(chain):
        masalah.append("chain harus 64 karakter heksadesimal")
    putaran = data.get("round")
    if isinstance(putaran, bool) or not isinstance(putaran, int) or putaran <= 0:
        masalah.append("round harus bilangan bulat positif")
    tanda = data.get("signature")
    if (not isinstance(tanda, str) or len(tanda) < 64
            or len(tanda) % 2 != 0 or not _HEX.match(tanda)):
        masalah.append("signature harus heksadesimal genap, minimal 64 karakter")
    dompet = data.get("wallet")
    if (not isinstance(dompet, str) or not 32 <= len(dompet) <= 44
            or not _BASE58.match(dompet)):
        masalah.append("wallet harus base58 sepanjang 32-44 karakter")
    return masalah


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    path = argv[0] if argv else ".makefun/freshness.json"
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"Gagal membaca {path}: {e}")
        return 1
    masalah = periksa(data)
    if masalah:
        for m in masalah:
            print(f"- {m}")
        print(f"Ditemukan {len(masalah)} masalah pada {path}.")
        return 1
    print(f"{path} valid: scheme={data['scheme']}, round={data['round']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
