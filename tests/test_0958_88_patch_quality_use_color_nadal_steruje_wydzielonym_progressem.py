"""test_0958_88_patch_quality_use_color_nadal_steruje_wydzielonym_progressem — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _rows(out):
    return [ln for ln in out.splitlines() if "/" in ln and ln.strip()[:1].isdigit()]


def test_88_patch_quality_use_color_nadal_steruje_wydzielonym_progressem(monkeypatch, capsys):
    """Najbardziej kruchy punkt podziału: test #2208 patchuje quality._use_color.

    Implementacja mieszka w `progress.py`, ale `_kolor()` celowo woła
    `quality._use_color()` (leniwy import), więc szerokość kolumn z ANSI i bez
    pozostaje identyczna.
    """
    import re
    from localbench import quality
    from localbench.quality import _progress_header, _progress_line

    class _T:
        def __init__(self, key, domain, level):
            self.key, self.domain, self.level = key, domain, level

    def _render():
        _progress_header()
        recs = []
        for i, (k, d, l, sc) in enumerate(
            [("mat-dzialania", "matematyka", 1, 1.0),
             ("log-sprzecznosc-klamcy", "logika", 4, 0.5),
             ("mat-godzina", "matematyka", 2, 0.0)], start=1):
            rec = {"score": sc, "decode_tps": 25.0 + i,
                   "tokens_out": 90 * i, "wall_s": 3.0 * i}
            recs.append(rec)
            _progress_line(i, 3, _T(k, d, l), recs, 9.0, 1.0, last=rec)
        return capsys.readouterr().out

    monkeypatch.setattr(quality, "_use_color", lambda: False)
    plain = _render()
    dl_plain = {len(ln) for ln in _rows(plain) + [plain.splitlines()[0]]}
    monkeypatch.setattr(quality, "_use_color", lambda: True)
    colored = _render()
    ansi = re.compile(r"\x1b\[[0-9;]*m")
    dl_color = {len(ansi.sub("", ln)) for ln in _rows(colored)
                + [ansi.sub("", colored.splitlines()[0])]}
    assert dl_plain == dl_color, f"kolory rozjechały kolumny: {dl_plain} vs {dl_color}"
    assert len(dl_plain) == 1
    # Patch musi faktycznie dotrzeć do implementacji (nie tylko istnieć).
    monkeypatch.setattr(quality, "_use_color", lambda: False)
    assert "\x1b[" not in _render()

