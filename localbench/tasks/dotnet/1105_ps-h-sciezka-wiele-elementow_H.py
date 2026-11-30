# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ps-h-sciezka-wiele-elementow
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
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
"""ps-h-sciezka-wiele-elementow — PowerShell: polecenie dostaje listę zamiast jednej wartości

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ps-h-sciezka-wiele-elementow", domain="powershell", level=4,
             tags=["edge", "statyczna"],
             title="PowerShell: polecenie dostaje listę zamiast jednej wartości",
             prompt=(
                 "Funkcja oczekuje jednej wartości, a dostaje kolekcję; raz działa poprawnie, raz "
                 "nie. Wyjaśnij, skąd bierze się ta różnica, i jak zabezpieczyć funkcję."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["rozpakow", "rozpakowuje", "unroll", "pojedyncz", "jeden element", "kolekcj"],
                 ["jeden wynik", "wiele wyników", "liczb", "krotn"],
                 ["parametr", "typ", "deklaracj", "jaw", "tablic", "wymuś", "wymus"],
                 ["pust", "null", "brak wynik", "zwraca nic", "pusta", "zero element"],
             ]),
             solution=(
                 "Rura ROZPAKOWUJE kolekcje: wynik z JEDNYM elementem staje się pojedynczą "
                 "wartością, a z WIELOMA — tablicą. Dlatego zachowanie zależy od LICZBY "
                 "ELEMENTÓW: jeden wynik to wartość, wiele wyników to kolekcja. Funkcja, która raz dostaje obiekt, raz tablicę, działa różnie (a przy "
                 "ZERO wyników dostaje PUSTKĘ). Rozwiązanie: JAWNIE deklarować TYP PARAMETRU i "
                 "wymuszać tablicę, a w środku normalizować wejście — opakowywać w kolekcję i "
                 "obsługiwać przypadek BRAKU wyniku osobno. Ta sama pułapka dotyczy zwracania: "
                 "funkcja powinna jawnie zwracać tablicę (przecinek przed wynikiem), a nie "
                 "polegać na rozpakowaniu. Test: wywołać funkcję dla zera, jednego i wielu "
                 "elementów."
             ),
             expect="""Rura rozpakowuje kolekcje: jeden element staje się wartością; wymusić typ tablicy i obsłużyć pusty wynik.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: jeden wynik, wiele wyników, liczb, krotn.""")
]


def fill() -> None:
    register(_T)
