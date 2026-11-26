"""test_0878_report_i_answers_bez_tracebacku_na_uszkodzonym_pliku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_report_i_answers_bez_tracebacku_na_uszkodzonym_pliku(tmp_path):
    """`report` / `answers` na urwanym pliku: BŁĄD + rc=2, nie surowy traceback.

    Wada #27 (zmierzona). `merge` i `resume` dostały tę ochronę w §B.4.5, ale
    `report`, `answers` i `answers --errors-only` robiły `json.load(open(...))`
    bez zabezpieczenia:
      * urwany JSON -> `json.decoder.JSONDecodeError: Expecting property name
        enclosed in double quotes: line 1 column 2 (char 1)`, rc=1, bez nazwy pliku;
      * `models: ["tekst"]` -> `AttributeError: 'str' object has no attribute 'get'`
        w `_entry_layers`, `write_markdown` i `build_rows`;
      * `tasks: ["x"]` / `quality: null` w `--errors-only` -> `AttributeError`
        (iterowanie po znakach / `.get` na stringu);
      * rekord bez `key` -> `KeyError`, a przy częściowym trafieniu do polecenia
        „run --task” trafiałoby `None`.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _run(*argv):
        return subprocess.run([sys.executable, "-m", "localbench", *argv],
                              capture_output=True, text=True, cwd=root)

    def _plik(nazwa, tresc):
        p = tmp_path / f"{nazwa}.json"
        p.write_text(tresc if isinstance(tresc, str) else json.dumps(tresc), encoding="utf-8")
        return str(p)

    urwany = _plik("urwany", "{to nie jest json")
    zly_model = _plik("zly_model", {"meta": {}, "models": ["tekst"]})
    zle_tasks = _plik("zle_tasks", {"meta": {}, "models": [{"name": "m", "quality": {"tasks": ["x"]}}]})
    quality_none = _plik("quality_none", {"meta": {}, "models": [{"name": "m", "quality": None}]})
    bez_klucza = _plik("bez_klucza", {"meta": {}, "models": [{"name": "m", "quality": {"tasks": [
        {"key": "a", "error": True}, {"bez_klucza": 1}]}}]})

    # 1) urwany JSON — każda komenda mówi BŁĄD i rc=2
    for komenda in (["report", urwany, "--out", str(tmp_path / "r.md")],
                    ["answers", urwany],
                    ["answers", urwany, "--errors-only"]):
        r = _run(*komenda)
        assert r.returncode == 2, f"{komenda[0]}: rc={r.returncode}\n{r.stderr[-400:]}"
        assert "Traceback" not in r.stderr, r.stderr[-400:]
        assert "nie jest poprawnym JSON-em" in r.stdout, r.stdout[:300]
        assert urwany in r.stdout, "komunikat nie wskazuje pliku"

    # 2) `models: ["tekst"]` — obie komendy odrzucają z nazwą indeksu
    for komenda in (["report", zly_model, "--out", str(tmp_path / "r.md")], ["answers", zly_model]):
        r = _run(*komenda)
        assert r.returncode == 2, f"{komenda[0]}: rc={r.returncode}\n{r.stderr[-400:]}"
        assert "Traceback" not in r.stderr, r.stderr[-400:]
        assert "'models[0]'" in r.stdout and "str" in r.stdout, r.stdout[:300]

    # 3) `--errors-only` na uszkodzonych `tasks` / `quality: null` — nie wywala się
    for plik in (zle_tasks, quality_none):
        r = _run("answers", plik, "--errors-only")
        assert r.returncode == 0, f"rc={r.returncode}\n{r.stderr[-400:]}"
        assert "Traceback" not in r.stderr, r.stderr[-400:]

    # 4) rekord bez `key` nie trafia do polecenia „run --task” (byłoby tam „None”)
    r = _run("answers", bez_klucza, "--errors-only")
    assert r.returncode == 0, r.stderr[-300:]
    assert "--task a" in r.stdout, r.stdout[:400]
    assert "None" not in r.stdout, r.stdout[:400]

