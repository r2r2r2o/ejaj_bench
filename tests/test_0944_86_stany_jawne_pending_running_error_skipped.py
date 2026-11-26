"""test_0944_86_stany_jawne_pending_running_error_skipped — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
import os
import pytest
import sys
from localbench.tasks import get_tasks

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _86_zadania():
    """Trzy zwykłe zadania tekstowe w kolejności REJESTRU (bez sandboxu)."""
    chciane = {"wiedza-stolice", "basic-dodawanie", "basic-mnozenie"}
    return [t for t in get_tasks() if t.key in chciane][:3]


class _86Klient:
    """Minimalny klient: zapisuje, co NAPRAWDĘ wysłano do serwera."""

    def __init__(self):
        self.wyslane = []

    def reset_context(self):
        return {}

    def chat(self, model, messages, **kw):
        self.wyslane.append((model, messages, kw))

        class R:
            text = "odpowiedz"
            out_tokens = 1
            prompt_tokens = 1
            decode_tps = 1.0
            ttft_s = 0.1
            wall_s = 0.1
            finish_reason = "stop"
            usage = {}
            reasoning = ""
        return R()


def test_86_stany_jawne_pending_running_error_skipped(tmp_path, monkeypatch):
    """Przerwany przebieg: `pending` i `running` nie znikają z planu (#72)."""
    import json as _json
    from localbench import quality
    from localbench.config import ModelConfig

    # Rozgrzej cache manifestu PRZED podmianą `_evaluate` (compute_manifest()
    # też go używa przez sygnaturę zadania).
    from localbench.runspec import _manifest_snapshot
    _manifest_snapshot()
    klucze = [t.key for t in _86_zadania()]
    ckpt = str(tmp_path / "ckpt.json")

    class Przerywacz:
        def __init__(self):
            self.n = 0

        def __call__(self, client, model, settings, task, **kw):
            self.n += 1
            if self.n == 2:
                raise KeyboardInterrupt()
            return {"key": task.key, "domain": task.domain, "title": task.title,
                    "difficulty": task.difficulty, "level": getattr(task, "level", 0),
                    "score": 1.0, "detail": "ok", "answer": "x"}

    oryginal_run_one_task = quality._run_one_task
    monkeypatch.setattr(quality, "_run_one_task", Przerywacz())
    with pytest.raises(KeyboardInterrupt):
        quality.run_quality(_86Klient(), ModelConfig(name="m"), Settings(),
                            keys=klucze, progress=False, shuffle=False,
                            checkpoint_path=ckpt)
    dane = _json.load(open(ckpt, encoding="utf-8"))
    stany = dane["states"]
    assert stany[klucze[0]] == "scored"
    assert stany[klucze[1]] == "running", "zadanie w locie nie ma jawnego stanu"
    assert stany[klucze[2]] == "pending", "niewysłane zadanie zniknęło z planu"
    assert dane["planned_keys"] == klucze

    # `skipped` to POMINIĘCIE infrastruktury, nie błąd modelu.
    monkeypatch.setattr(quality, "_run_one_task", oryginal_run_one_task)
    monkeypatch.setattr(quality, "_evaluate", lambda *a, **kw: (_ for _ in ()).throw(
        PermissionError(5, "Access is denied", "answer.exe")))
    out = quality.run_quality(_86Klient(), ModelConfig(name="m"), Settings(),
                              keys=klucze, progress=False, shuffle=False)
    assert set(out["states"].values()) == {"skipped"}, out["states"]

