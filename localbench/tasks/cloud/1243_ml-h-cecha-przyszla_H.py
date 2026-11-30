# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ml-h-cecha-przyszla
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ml-h-cecha-przyszla — ML: model w produkcji działa gorzej niż w testach

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ml-h-cecha-przyszla", domain="ml", level=4,
             tags=["edge", "statyczna"],
             title="ML: model w produkcji działa gorzej niż w testach",
             prompt=(
                 "Model ma świetne wyniki na zbiorze testowym, a po wdrożeniu traci je z dnia na "
                 "dzień. Wyjaśnij, jaka właściwość danych może to powodować, i jak ją wykryć."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["przyszł", "przyszlos", "późniejsz", "pozniejsz", "po zdarzeniu", "z tej samej chwili", "wyprzedza"],
                 ["dostępn", "dostepn", "w chwili", "czasie rzeczywistym", "produkcj", "nie ma"],
                 ["przeciek", "wyciek", "leak", "informacj", "podgląd", "podglad"],
                 ["czas", "chronolog", "kolejnośc", "kolejnosc", "podział", "podzial", "odcięcie", "odciecie"],
             ]),
             solution=(
                 "Najczęstsza przyczyna to CECHY PRZYSZŁE: w zbiorze historycznym jest kolumna, "
                 "która w chwili predykcji nie jest jeszcze DOSTĘPNA (wynik zdarzenia, status po "
                 "rozstrzygnięciu, dane uzupełnione później). Model uczy się z PRZECIEKU i "
                 "wygląda świetnie, a w produkcji tych danych po prostu nie ma. Wykrycie: (1) "
                 "sprawdzić dla każdej cechy, czy jest DOSTĘPNA w chwili decyzji — pytanie do "
                 "właściciela danych, nie do statystyki; (2) dzielić dane po CZASIE, a nie "
                 "losowo, i mierzyć wyniki na przyszłości; (3) test „czy cecha powstała PO "
                 "etykiecie” — jeśli tak, do usunięcia. Objawem bywa też nagły spadek w "
                 "produkcji, gdy system źródłowy przestaje uzupełniać kolumnę."
             ),
             expect="Cechy przyszłe i przeciek informacji; dzielić po czasie, sprawdzać dostępność cechy w chwili decyzji.")
]


def fill() -> None:
    register(_T)
