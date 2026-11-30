# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-u-avl-a-hash
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-u-avl-a-hash — Struktury: drzewo zbalansowane czy tablica mieszająca (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='ds-u-avl-a-hash', domain='struktury_danych',
             level=6,
             tags=[],
             title='Struktury: drzewo zbalansowane czy tablica mieszająca (U)',
             prompt='System przechowuje sto tysięcy rekordów i potrzebuje wyszukiwania po kluczu oraz szybkiego przeglądania w porządku. Tablica mieszająca jest szybka, a mimo to wybrano drzewo. Kiedy który wybór jest lepszy?',
             max_tokens=1100,
             evaluator=must_have([
                 ['zapytania zakresowe', 'zakresow', 'od-do', 'przedziały', 'przedzialy'],
                 ['tablica mieszająca', 'hash', 'o(1)'],
                 ['o(log n)', 'log n', 'gwarancję', 'gwarancje'],
                 ['sortowanej', 'losowej', 'przeglądanie zwraca'],
             ]),
             solution='Wybór zależy od OPERACJI, nie od samego wyszukiwania. Drzewo zbalansowane daje operacje w O(log n), ale utrzymuje PORZĄDEK kluczy — więc obsługuje zapytania ZAKRESOWE (od-do), PRZEDZIAŁY i przeglądanie w kolejności sortowanej. Tablica mieszająca daje O(1) średnio, ale nie ma pojęcia porządku: żeby dostać rekordy od-do, trzeba przejrzeć wszystko, a PRZEGLĄDANIE zwraca klucze w kolejności losowej. Dlatego przy zapytaniach zakresowych drzewo wygrywa, mimo gorszej stałej i gorszej złożoności punktowej. Ważna uwaga: O(1) tablicy jest średnie, a najgorszy przypadek przy złej funkcji mieszającej to O(n) — drzewo ma gwarancję O(log n) zawsze. Wniosek: pytać o operacje; jeśli dominują wyszukiwania punktowe, hash; jeśli zakresy i sortowanie — drzewo.', expect="""Wybór zależy od OPERACJI, nie od samego wyszukiwania. Drzewo zbalansowane daje operacje w O(log n), ale utrzymuje PORZĄDEK kluczy — więc obsługuje zapytania ZAKRESOWE (od-do), PRZEDZIAŁY i przeglądanie w kolejności sortowanej. Tablica mieszająca daje O(1) średnio, ale nie ma pojęcia porządku: żeby dostać rekordy od-do, trzeba przejrzeć wszystko, a PRZEGLĄDANIE zwraca klucze w kolejności losowej. Dlatego przy zapytaniach zakresowych drzewo wygrywa, mimo gorszej stałej i gorszej złożoności punktowej. Ważna uwaga: O(1) tablicy jest średnie, a najgorszy przypadek przy złej funkcji mieszającej to O(n) — drzewo ma gwarancję O(log n) zawsze. Wniosek: pytać o operacje; jeśli dominują wyszukiwania punktowe, hash; jeśli zakresy i sortowanie — drzewo.""")
]


def fill() -> None:
    register(_T)
