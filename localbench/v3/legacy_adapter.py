"""Granica między kontraktem verifiera a wstrzykniętym legacy evaluator.

Ten moduł nie importuje quality. Kompozycja w quality_bridge wstrzykuje
wykonanie; testy mogą podać własną implementację. Brak konfiguracji lub
błąd ewaluatora nie jest przedstawiany jako zero jakości modelu.
"""
from __future__ import annotations

import math
from typing import Any, Callable
from localbench.client import LLMError
from .protocols import Verdict


class LegacyEvaluatorAdapter:
    def __init__(self, evaluate: Callable[[Any, str], tuple[float, str]] | None = None):
        self._evaluate = evaluate

    def evaluate_response_b(self, task: Any, answer: str) -> tuple[float, str]:
        """Zachowuje oryginalny wynik, pełny detail i wyjątki ścieżki B.

        Żadnego parsowania A ani zaokrągleń: te wywołania są produkcyjnym
        scoringiem B, a nie diagnostycznym werdyktem verifiera A.
        """
        if task is None or self._evaluate is None:
            raise LLMError("INFRASTRUKTURA: brak taska lub konfiguracji evaluatora B")
        return self._evaluate(task, answer)

    def verify_task(self, task: Any, answer: str) -> Verdict:
        if task is None:
            return Verdict(0.0, 0.0, infra=True, zrodlo="brak-legacy-task")
        if self._evaluate is None:
            return Verdict(0.0, 0.0, infra=True, zrodlo="brak-konfiguracji-evaluatora")
        # Nie wymagamy task.evaluator: dyspozytor legacy obsługuje także code,
        # sql, postgres i inne po samym kind; brak evaluator jest tam normalny.
        try:
            score, detail = self.evaluate_response_b(task, answer)
            if isinstance(score, bool):
                raise ValueError("wynik bool nie jest ocena")
            score = float(score)
            if not math.isfinite(score) or not 0.0 <= score <= 1.0:
                raise ValueError("wynik evaluatora poza [0,1] lub niefinitywny")
            return Verdict(score, score, zrodlo=str(detail)[:120])
        except LLMError as exc:
            return Verdict(0.0, 0.0, infra=True, zrodlo=f"exec:{str(exc)[:80]}")
        except Exception as exc:  # noqa: BLE001 — nie zamieniaj błędu harnessu w zero modelu
            return Verdict(0.0, 0.0, infra=True,
                           zrodlo=f"exec:{type(exc).__name__}: {str(exc)[:70]}")
