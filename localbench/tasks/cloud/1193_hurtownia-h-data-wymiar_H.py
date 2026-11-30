# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-h-data-wymiar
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
"""hurtownia-h-data-wymiar — Hurtownia: wymiar czasu zamiast daty w fakcie (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-h-data-wymiar", domain="hurtownia", level=4, tags=["edge", "statyczna"],
             title="Hurtownia: wymiar czasu zamiast daty w fakcie (hard)",
             prompt=(
                 "Po co w hurtowni osobny wymiar daty, skoro datę można trzymać w tabeli faktów? "
                 "Co daje klucz do wymiaru czasu?"
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["atrybut", "opis", "kolumn"],
                 ["święt", "swiet", "dzień tygodnia", "dzien tygodnia", "kwartał", "kwartal", "rok szkolny"],
                 ["rol", "wielokrotn", "kilka dat", "kilka wymiar", "data zamówienia", "data wysyłki",
                  "sprzedaży i dostawy"],
                 ["zapytan", "filtrow", "grupowan", "slic", "raport"],
             ]),
             solution=(
                 "Wymiar czasu trzyma atrybuty, których nie ma w samej dacie: dzień tygodnia, "
                 "miesiąc, kwartał, święta, dni robocze, rok fiskalny. Dzięki temu raporty "
                 "filtrują i grupują po tych atrybutach bez liczenia ich w locie. Poza tym jedna "
                 "tabela faktów ma często KILKA dat (zamówienia, wysyłki, dostawy) — każda "
                 "wskazuje na inny wymiar pełniący inną rolę (role-playing dimension)."
             ),
             expect="""Atrybuty czasu + role-playing dla kilku dat + szybkie filtrowanie/grupowanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: święt, swiet, dzień tygodnia, dzien tygodnia, kwartał, kwartal, rok szkolny.""")
]


def fill() -> None:
    register(_T)
