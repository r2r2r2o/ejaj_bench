"""test_0813_blad_ewaluatora_to_pominiecie_nie_zero_modelu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.client import LLMError
from localbench.quality import _evaluate
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_blad_ewaluatora_to_pominiecie_nie_zero_modelu():
    """Wyjątek w oceniaczu to awaria HARNESSU, nie zła odpowiedź modelu.

    Regresja: `except Exception: return 0.0, "blad evaluatora: ..."` — czyli
    błąd oceny stawał się zerem modelu i wchodził do mianownika. W przebiegach
    archiwalnych trafiło tak 4 zadania (20261111-214702) i 7 (20261112-045256),
    wszystkie `git-real-*` / `git-*`, z komunikatem `preexec_fn is not supported
    on Windows platforms` (błąd `sandbox._limits_kwargs`, naprawiony później).
    11 zadań × waga = 0,23% i 0,39% wyniku policzone jako porażka modelu.

    Awaria wewnątrz rubryki nie wchodzi do mianownika, ale nie jest też
    klasyfikowana jako brak kompilatora na podstawie samego komunikatu.
    """
    from localbench.quality import LLMError, _evaluate
    from localbench.infra import is_infra_error
    from localbench.tasks import Task

    def psujacy(text, ref=""):
        raise ValueError("preexec_fn is not supported on Windows platforms")

    zad = Task(key="test-ewaluator", domain="git", level=2, lang="pl",
               title="t", prompt="p", max_tokens=100, evaluator=psujacy)

    try:
        _evaluate(zad, "git tag -a v1.0 -m 'wydanie'")
    except LLMError as exc:
        assert not is_infra_error(exc)
        assert "błąd ewaluatora" in str(exc)
        assert "preexec_fn" in str(exc), "zgubiony powód"
    else:
        raise AssertionError("błąd ewaluatora został połknięty jako ocena modelu")

