"""test_0964_89_runspec_powstaje_bez_checkpointu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import pathlib
from localbench.config import ModelConfig, Settings
from localbench.tasks import get_tasks
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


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


def _89_korzen():
    import pathlib
    return pathlib.Path(__file__).resolve().parent.parent


def test_89_runspec_powstaje_bez_checkpointu(tmp_path):
    """P1: pełna proweniencja nie może zależeć od włączonego checkpointu."""
    import os
    from localbench import quality, scheduling
    from localbench.config import ModelConfig
    from localbench.runspec import load_runspec, runspec_path_in_dir
    from localbench.tasks import get_tasks

    klucze = [t.key for t in get_tasks()[:3]]
    baza = dict(model=ModelConfig(name="m"), settings=Settings(),
                categories=None, keys=klucze, domains=None, cs_compile=False,
                max_tokens_cap=2400, concurrency=1, shuffle=False,
                shuffle_seed=42, checkpoint_path=None)
    pusty = tmp_path / "pusty"
    p0 = scheduling.przygotuj_plan(**baza)
    assert p0.runspec_path is None and not pusty.exists(), \
        "domyślne wywołanie nie może pisać plików (testy #86 bez I/O)"

    katalog = tmp_path / "wyniki"
    p1 = scheduling.przygotuj_plan(**baza, runspec_dir=str(katalog))
    assert p1.runspec_path == runspec_path_in_dir(str(katalog), p1.spec)
    assert os.path.basename(p1.runspec_path).startswith("runspec-")
    zapisany = load_runspec(p1.runspec_path)
    assert zapisany["spec_id"] == p1.spec.spec_id
    assert zapisany["planned_keys"] == klucze
    assert set(zapisany["prompts"]) == set(klucze)

    # End-to-end przez orchestrator: bez checkpointu, Z plikiem RunSpecu.
    out = quality.run_quality(_86Klient(), ModelConfig(name="m"), Settings(),
                              keys=klucze, progress=False, shuffle=False,
                              checkpoint_path=None, runspec_dir=str(katalog))
    assert out["runspec_path"] and os.path.exists(out["runspec_path"])
    assert out["run_spec_ref"]["runspec_path"] == out["runspec_path"]
    assert load_runspec(out["runspec_path"])["spec_id"] == out["run_spec_id"]
    # Checkpoint MA pierwszeństwo (#86): `resume` szuka pliku obok niego.
    ckpt = str(tmp_path / "checkpoint.json")
    out2 = quality.run_quality(_86Klient(), ModelConfig(name="m"), Settings(),
                               keys=klucze, progress=False, shuffle=False,
                               checkpoint_path=ckpt, runspec_dir=str(katalog))
    assert os.path.dirname(out2["runspec_path"]) == str(tmp_path)
    # CLI zawsze przekazuje katalog wyników, więc produkcyjny przebieg ma plik.
    zrodlo = (_89_korzen() / "localbench" / "runner.py").read_text(encoding="utf-8")
    assert "runspec_dir=outdir" in zrodlo

