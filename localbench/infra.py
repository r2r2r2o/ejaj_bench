"""Klasyfikacja błędów oceniania: BRAK NARZĘDZIA vs RZECZYWISTY BŁĄD.

`quality._evaluate()` sygnalizuje brak toolchainu/izolacji wyjątkiem
``LLMError("INFRASTRUKTURA: ...")`` (albo ``ToolchainMissing`` z `native` /
`native_ext`). W pętli benchmarku taki wyjątek jest celowy: zadanie wypada
z mianownika jako INFRASTRUKTURA, nie dostaje zera.

Narzędzia audytowe (`tools/validate_tasks.py`, `tools/audit_answers.py`)
pracują jednak poza pętlą i wcześniej NIE obsługiwały go wcale — jeden brakujący
`rg` albo `kotlinc` kończył cały skrypt nieobsłużonym tracebackiem, więc bramka
nie potrafiła odróżnić „maszyna nie ma narzędzia" od „wzorzec jest zły".

Ten moduł daje jedno, współdzielone źródło prawdy. Nie zmienia zachowania
`_evaluate()` — tylko pozwala narzędziom pominąć zadanie zamiast się wywrócić.
"""
from __future__ import annotations

from .client import LLMError


class GradingInfrastructure(LLMError):
    """The grading environment, not the model or the rubric, failed."""

    def __init__(self, reason: str):
        super().__init__('INFRASTRUKTURA: ' + reason)

# Fragmenty komunikatów, które oznaczają WINĘ ŚRODOWISKA, a nie błąd kodu
# oceniającego ani złą odpowiedź modelu. Świadomie wąskie: samo
# `INFRASTRUKTURA: błąd ewaluatora: KeyError: ...` to REGRESJA, nie pominięcie.
_INFRA_MARKERS = (
    "brak ", "niedostępne", "niedostepne", "brak zweryfikowanej izolacji",
    "POMINIĘTO: INFRASTRUKTURA", "POMINIETO: INFRASTRUKTURA",
    "ToolchainMissing", "WorkerUnavailable",
    "ModuleNotFoundError", "ImportError", "No module named",
    "command not found", "nie wykonał", "skrypt się nie wykonał",
    "EXIT=127", "EXIT=126", "EXIT=2",
)


def is_infra_error(exc: BaseException) -> bool:
    """Czy `exc` oznacza brak narzędzia/izolacji (zadanie do pominięcia).

    Obsługuje dwie różne klasy `ToolchainMissing` (`native`, `native_ext`)
    bez importowania ich modułów w tym miejscu — obie mają tę samą nazwę.
    """
    # `preexec_fn is not supported on Windows` i podobne też są winą środowiska,
    # ale w `_evaluate` są już opakowane w LLMError z prefiksem INFRASTRUKTURA.
    if isinstance(exc, GradingInfrastructure) or type(exc).__name__ == "ToolchainMissing":
        return True
    if not isinstance(exc, LLMError):
        return False
    msg = str(exc)
    if "INFRASTRUKTURA" not in msg:
        return False
    return any(marker in msg for marker in _INFRA_MARKERS)


def infra_reason(exc: BaseException) -> str:
    """Krótki, czytelny powód pominięcia (do logu audytu)."""
    return str(exc).replace("\n", " ")[:180]
