"""test_0769_progress_numer_nie_jest_obcinany_przy_duzym_rejestrze — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.tasks import TASKS
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_progress_numer_nie_jest_obcinany_przy_duzym_rejestrze(capsys):
    """Kolumna `#` musi pomieścić CAŁY numer i procent — nie ucinać początku wiersza.

    Zgłoszenie użytkownika: przy 1573 zadaniach wiersz pokazywał
    „1352/1455  9   V   bash-v-pulapka-trap” — kolumna miała 12 znaków, a
    „1352/1573 100%” (14) się nie mieściła i `_progress_render` obcinał ogon,
    czyli NUMER i PROCENT. Szerokość liczymy więc z liczby zadań w rejestrze.
    """
    from localbench.quality import PROGRESS_COLUMNS, _progress_line, _progress_render
    from localbench.tasks import TASKS

    class _T:
        key = "bash-v-pulapka-trap"
        domain = "bash"
        level = 3

    total = len(TASKS)
    assert PROGRESS_COLUMNS[0][1] >= len(f"{total}/{total} 100%"), PROGRESS_COLUMNS[0]

    rec = {"score": 1.0, "decode_tps": 26.4, "tokens_out": 512, "wall_s": 3.2}
    _progress_line(total - 1, total, _T(), [rec], 3.2, 1.0, last=rec)
    out = capsys.readouterr().out
    ostatnia = out.splitlines()[-1]
    assert f"{total - 1}/{total}" in ostatnia, ostatnia

    # komórka szersza niż kolumna jest obcinana, ale NIGDY poniżej pełnego numeru
    szer = PROGRESS_COLUMNS[0][1]
    wiersz = _progress_render([f"{total}/{total} 100%", "V", "x", "y", "+", "1.0%",
                              "1", "1", "1", "1", "1", "—", "—"])
    assert f"{total}/{total} 100%".rjust(szer) in wiersz, wiersz

