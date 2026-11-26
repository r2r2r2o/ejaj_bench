"""test_0599_parse_flags_from_user_config — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_parse_flags_from_user_config():
    from localbench.server_ctl import parse_flags

    p = parse_flags("-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6")
    assert (p.ngl, p.ncmoe, p.fa, p.batch, p.ubatch, p.ctx, p.threads) == (99, 40, 1, 4096, 2048, 49152, 6)
    assert p.as_text() == "-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6"

