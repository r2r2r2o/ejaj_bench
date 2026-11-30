"""Punkt kompozycji verifierów z istniejącą dyspozycją warstwy jakości.

Zależność wskazuje od integracji do quality, nigdy od kontraktu verifierów.
Scoring B jest kierowany przez verifier wskazany w TaskSpec, ale każdy
verifier B deleguje do istniejącego quality._evaluate — bez zmiany kryteriów.
"""
from __future__ import annotations

from .legacy_adapter import LegacyEvaluatorAdapter
from .verifiers import make_verifiers


def quality_verifiers(*, cs_compile: bool = False) -> dict:
    # Import leniwy: nie tworzy cyklu podczas inicjalizacji rejestru tasków.
    from localbench import quality
    adapter = LegacyEvaluatorAdapter(
        lambda task, answer: quality._evaluate(task, answer, cs_compile=cs_compile))
    return make_verifiers(adapter)


def evaluate_response_b(task, answer: str, *, cs_compile: bool = False) -> tuple[float, str]:
    """Centralna dyspozycja po spec, ale zachowuje legacy scoring B 1:1.

    B59: StructuredVerifier.verify ocenia tylko wynik A; nie wolno nim
    zastapic oceny B, ktora moze wymagac uzasadnienia i punktow czesciowych.
    """
    from localbench.client import LLMError
    from .layer import spec_dla_taska
    try:
        spec = spec_dla_taska(task)
        verifier = quality_verifiers(cs_compile=cs_compile)[spec.verifier_kind]
    except (AttributeError, KeyError, TypeError, ValueError) as exc:
        raise LLMError(f"INFRASTRUKTURA: brak dyspozycji verifiera B: {exc}") from exc
    return verifier.evaluate_response_b(spec, answer)
