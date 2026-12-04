"""test_0914_przerwany_przebieg_zachowuje_ocenione_zadania — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_przerwany_przebieg_zachowuje_ocenione_zadania(monkeypatch):
    """Wada #67: wynik zapisywany dopiero po CAŁEJ warstwie — 22 odpowiedzi przepadło.

    Zmierzone na przesłanym pliku `bench-20261114-231035.json` (Windows,
    `mistral-7b-instruct-v0.3`): przebieg przerwał się na zadaniu 23 z 1786,
    a w pliku zostało `"quality": {}` — **zero rekordów**. 22 odpowiedzi modelu,
    które już zostały policzone, nie trafiły nigdzie: ani do JSON-a, ani do
    raportu, ani do CSV. `resume` nie miał czego dokończyć, więc cała praca
    (kilkanaście minut generacji) poszła do kosza.

    Teraz `run_quality` dostaje `checkpoint_path` i zapisuje po KAŻDYM zadaniu
    (atomowo: tmp + `os.replace`). Sprawdzamy scenariusz twardego przerwania,
    którego nie da się obsłużyć w pętli — `KeyboardInterrupt`.
    """
    import json
    import os
    import sys
    import tempfile

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench import quality

    # This test injects every result, so real toolchain readiness is not relevant.
    monkeypatch.setattr("localbench.grader_preflight.unavailable_tasks", lambda *a, **k: {})
    ckpt = os.path.join(tempfile.mkdtemp(), "checkpoint.json")

    class Settings:
        temperature = 0.2
        seed = 1
        answer_chars = 600
        max_tokens_cap = 2400
        continue_on_errors = False

    class Model:
        served_model_name = "mistral-7b"

    class Klient:
        def chat(self, *a, **kw):
            raise quality.LLMError("x")

    oryginal = quality._run_one_task
    licznik = {"n": 0}

    def przerwie_na_trzecim(client, model, settings, task, **kw):
        licznik["n"] += 1
        if licznik["n"] > 2:
            raise KeyboardInterrupt()
        return {"key": task.key, "domain": task.domain, "title": task.title,
                "level": getattr(task, "level", 0),
                "score": 1.0, "detail": "ok", "answer": "x"}

    quality._run_one_task = przerwie_na_trzecim
    try:
        try:
            quality.run_quality(Klient(), Model(), Settings(), domains=["python"],
                                concurrency=1, progress=False, shuffle=False,
                                checkpoint_path=ckpt)
        except KeyboardInterrupt:
            pass                     # dokładnie to robi Ctrl+C w trakcie przebiegu
    finally:
        quality._run_one_task = oryginal

    assert os.path.exists(ckpt), "checkpoint nie powstał"
    dane = json.load(open(ckpt, encoding="utf-8"))
    assert dane["model"] == "mistral-7b", dane["model"]
    assert dane["total"] == 20, dane["total"]
    assert dane["zapisano"] == 2, dane

    # strona NAPRAWY: te dwa zadania MUSZĄ dać się wciągnąć do wyniku przez `resume`
    from localbench.cli import cmd_resume

    tmp = tempfile.mkdtemp()
    base = os.path.join(tmp, "bench.json")
    json.dump({"meta": {}, "models": [{"name": "mistral-7b", "quality": {
        "run_spec_id": dane["run_spec_id"], "planned_keys": dane["planned_keys"], "tasks": []}}]},
              open(base, "w", encoding="utf-8"))
    args = type("A", (), {"base": base, "patch": [ckpt], "report": None,
                          "out": os.path.join(tmp, "out.json")})()
    assert cmd_resume(args) == 0
    scalone = json.load(open(args.out, encoding="utf-8"))
    q = scalone["models"][0]["quality"]
    assert len(q["tasks"]) == 2 and q["coverage_pct"] == 10.0, scalone

