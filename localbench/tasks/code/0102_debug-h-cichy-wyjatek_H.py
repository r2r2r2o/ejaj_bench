# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-h-cichy-wyjatek
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""debug-h-cichy-wyjatek — Debug: połknięty wyjątek (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="debug-h-cichy-wyjatek", domain="debug", level=4, tags=["edge", "statyczna"],
             title="Debug: połknięty wyjątek (hard)",
             prompt=(
                 "Program kończy pracę z pustym wynikiem i bez błędu, choć dane wejściowe są złe. "
                 "W kodzie jest `except Exception: pass`. Jak diagnozować?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["połkni", "polkni", "polyka", "przechwytuje i milczy", "cicho", "tłumi", "tlumi"],
                 ["log", "logging", "traceback", "raises", "re-raise", "ponownie rzuc"],
                 ["wąsk", "wask", "konkretny wyjątek", "konkretny wyjatek", "typ wyjątku", "typu wyjątku"],
                 ["debugger", "breakpoint", "pdb", "print", "sledz", "śledź", "sledz"],
             ]),
             solution=(
                 "`except Exception: pass` POŁKNĄŁ wyjątek — program milczy i zwraca puste dane, "
                 "bo błąd został CICHO stłumiony. Diagnostyka: tymczasowo dodać `log`/`traceback` "
                 "albo `raise` (ponownie rzucić), żeby zobaczyć prawdziwą przyczynę; można też "
                 "ustawić breakpoint w `pdb` na wyjątku. Docelowo: łapać WĄSKIE typy wyjątków, a "
                 "nie `Exception`, i zawsze logować."
             ),
             expect="""`except: pass` tłumi błąd; dodaj log/re-raise i łap wąskie typy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: debugger, breakpoint, pdb, print, sledz, śledź, sledz.""")
]


def fill() -> None:
    register(_T)
