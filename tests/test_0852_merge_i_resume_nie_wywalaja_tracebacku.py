"""test_0852_merge_i_resume_nie_wywalaja_tracebacku — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_merge_i_resume_nie_wywalaja_tracebacku(tmp_path):
    """Uszkodzony plik wyniku to komunikat, nie traceback.

    Wada zmierzona: `merge` i `resume` czytały JSON bez żadnej ochrony.
    Pusty plik (przebieg przerwany w trakcie zapisu) dawał surowy
    `JSONDecodeError: Expecting value: line 1 column 1` **bez nazwy pliku**;
    `models: "tekst"` dawało `AttributeError: 'str' object has no attribute
    'get'`; rekord bez `key` w `resume` dawał `KeyError: 'key'`. Przy scalaniu
    kilku przebiegów ustalenie, KTÓRY plik jest zepsuty, było zgadywanką.
    """
    import json
    import subprocess
    import sys

    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _run(*args):
        # `cwd` musi być korzeniem projektu: `python -m localbench` szuka pakietu
        # w katalogu roboczym, nie w katalogu testu.
        return subprocess.run([sys.executable, "-m", "localbench", *args],
                              capture_output=True, text=True, cwd=root)

    ok = tmp_path / "ok.json"
    ok.write_text(json.dumps({
        "meta": {"stamp": "t"}, "models": [
            {"name": "m1", "quality": {"run_spec_id": "synthetic", "planned_keys": ["a"], "tasks": [
                {"key": "a", "domain": "math", "level": 1,
                 "score": 1.0, "error": False, "detail": "ok"}]}}]}), encoding="utf-8")

    warianty = {
        "pusty.json": "",
        "urwany.json": '{"meta": {',
        "zlemodels.json": json.dumps({"meta": {}, "models": "tekst"}),
        "bezkel.json": json.dumps({"models": [{"name": "m1", "quality": {"run_spec_id": "synthetic", "planned_keys": ["a"], "tasks": [
            {"domain": "math", "score": 1.0, "error": False}]}}]}),
    }
    for nazwa, tresc in warianty.items():
        (tmp_path / nazwa).write_text(tresc, encoding="utf-8")

    for nazwa in ("pusty.json", "urwany.json", "zlemodels.json"):
        r = _run("merge", str(ok), str(tmp_path / nazwa), "--out", str(tmp_path / "o.md"))
        assert "Traceback" not in r.stderr, f"merge+{nazwa}: traceback"
        assert r.returncode == 2, f"merge+{nazwa}: rc={r.returncode}"
        assert nazwa in r.stdout, f"merge+{nazwa}: komunikat nie wskazuje pliku: {r.stdout!r}"

    for nazwa in ("pusty.json", "urwany.json", "zlemodels.json"):
        r = _run("resume", str(ok), str(tmp_path / nazwa), "--out", str(tmp_path / "r.json"))
        assert "Traceback" not in r.stderr, f"resume+{nazwa}: traceback"
        assert nazwa in r.stdout, f"resume+{nazwa}: komunikat nie wskazuje pliku: {r.stdout!r}"

    # rekord bez `key` nie wywala `resume` — nowa polityka odmawia scalenia
    r = _run("resume", str(ok), str(tmp_path / "bezkel.json"), "--out", str(tmp_path / "r2.json"))
    assert "Traceback" not in r.stderr, r.stderr[:300]
    assert r.returncode == 2 and "rekord bez" in r.stdout, r.stdout[:300]

