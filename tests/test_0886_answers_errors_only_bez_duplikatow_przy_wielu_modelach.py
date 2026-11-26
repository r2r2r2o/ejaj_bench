"""test_0886_answers_errors_only_bez_duplikatow_przy_wielu_modelach — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_answers_errors_only_bez_duplikatow_przy_wielu_modelach(tmp_path):
    """Wada #36: `answers --errors-only` zbierał klucze ze wszystkich modeli bez
    deduplikacji.

    Zmierzone: dwa modele, oba z zadaniem `t1` w błędzie → komunikat
    „Zadania z błędem infrastruktury (3): t1, t2, t1”. Tymczasem
    `run --task t1 t2 t1` wykonuje DWA zadania (`get_tasks` filtruje
    `t.key in keys`), więc lista obiecywała więcej pracy, niż się działo.
    Przy `--errors-only` czyta się ją jako listę do odhaczenia.
    """
    import json
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _err(k):
        return {"key": k, "score": 0.0, "level": "B", "domain": "wiedza",
                "difficulty": 1, "error": True, "_infra": "llm", "detail": "BLAD: timeout"}

    def _ok(k):
        return {"key": k, "score": 1.0, "level": "B", "domain": "wiedza", "difficulty": 1}

    dane = {"meta": {}, "models": [
        {"name": "bielik", "quality": {"tasks": [_err("t1"), _err("t2"), _ok("t3")]}},
        {"name": "qwen", "quality": {"tasks": [_err("t1"), _ok("t2"), _ok("t3")]}},
    ]}
    p = tmp_path / "w.json"
    p.write_text(json.dumps(dane), encoding="utf-8")

    r = subprocess.run([sys.executable, "-m", "localbench", "answers", str(p), "--errors-only"],
                       capture_output=True, text=True, cwd=root)
    assert r.returncode == 0, r.stderr[-400:]

    # suma unikalnych kluczy z błędem: t1 (oba modele) + t2 (bielik) = 2
    assert "(2)" in r.stdout, f"zły licznik: {r.stdout[:300]}"
    polecenie = [ln for ln in r.stdout.splitlines() if "run --layers" in ln]
    assert polecenie, r.stdout[-300:]
    klucze = polecenie[0].split("--task", 1)[1].split()
    assert klucze == ["t1", "t2"], f"lista do wykonania: {klucze}"
    assert len(klucze) == len(set(klucze)), "w poleceniu są duplikaty"

