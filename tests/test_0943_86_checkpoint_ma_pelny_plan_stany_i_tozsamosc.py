"""test_0943_86_checkpoint_ma_pelny_plan_stany_i_tozsamosc — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
import os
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


def test_86_checkpoint_ma_pelny_plan_stany_i_tozsamosc(tmp_path):
    """Checkpoint zna WSZYSTKIE zaplanowane klucze, nie tylko wykonane."""
    import json as _json
    from localbench import quality
    from localbench.config import ModelConfig
    from localbench.runspec import SCHEMA_VERSION

    klucze = [t.key for t in _86_zadania()]
    ckpt = str(tmp_path / "checkpoint.json")
    out = quality.run_quality(_86Klient(), ModelConfig(name="m"), Settings(),
                              keys=klucze, progress=False, shuffle=False,
                              checkpoint_path=ckpt)
    dane = _json.load(open(ckpt, encoding="utf-8"))
    assert dane["schema_version"] == SCHEMA_VERSION
    assert dane["states_schema"] == list(out["states_schema"])
    assert dane["planned_keys"] == klucze, "checkpoint zgubił plan (#86)"
    assert dane["run_spec_id"] == out["run_spec_id"]
    assert dane["total"] == len(klucze)
    assert set(dane["states"]) == set(klucze), "stan nie obejmuje całego planu"
    assert all(v in ("scored", "error", "skipped") for v in dane["states"].values())
    spec = _json.load(open(dane["runspec_path"], encoding="utf-8"))
    assert os.path.exists(dane["runspec_path"])
    assert spec["spec_id"] == dane["run_spec_id"]
    assert len(spec["prompts"]) == len(klucze)

