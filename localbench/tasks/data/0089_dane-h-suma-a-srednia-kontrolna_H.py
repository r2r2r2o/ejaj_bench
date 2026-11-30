# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=dane-h-suma-a-srednia-kontrolna
# verifier_kind=consistency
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
"""dane-h-suma-a-srednia-kontrolna — Dane: suma kontrolna a średnia (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='dane-h-suma-a-srednia-kontrolna', domain='dane', level=4, tags=["edge"],
             title='Dane: suma kontrolna a średnia (H)',
             prompt='W hurtowni po ponownym wczytaniu tabeli liczba wierszy i suma kwot się zgadzają, ale średnia się zmieniła. Jak to możliwe i czego brakuje w kontroli jakości?',
             max_tokens=900,
             evaluator=must_have([
                 ['null', 'niepust', 'niepustych', 'niepustych wartości', 'count(kwota)', 'count(x)'],
                 ['mianownik', 'count(kwota)', 'count(x)', 'liczba wartości'],
                 ['suma /', 'suma podziel', 'sum/count'],
                 ['sprawdź liczbę null', 'sprawdz liczbe null', 'definicję ważenia', 'definicje wazenia', 'liczbę brak', 'liczbe brak', 'mianownik'],
             ]),
             solution='Dla tej samej populacji niepustych kwot średnia to suma / liczba wartości, więc przy tej samej sumie i mianowniku nie może się zmienić. Jednak COUNT(*) liczy wszystkie wiersze, a AVG i COUNT(kwota) pomijają NULL: [10, NULL] i [5, 5] mają po dwa wiersze i sumę 10, lecz średnie 10 i 5. To tylko jedna hipoteza; sprawdź liczbę NULL i mianownik, definicję ważenia, grupowania i zaokrąglania. Kontroluj też klucze i rozkład, by wykryć zmianę składu danych.',
             expect="""Sprawdź mianownik AVG: COUNT(*) nie musi równać się COUNT(kwota), bo NULL jest pomijany; rozważ także wagi, grupy i zaokrąglanie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: suma /, suma podziel, sum/count.""")
]


def fill() -> None:
    register(_T)
