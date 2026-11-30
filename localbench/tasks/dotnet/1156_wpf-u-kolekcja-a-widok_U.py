# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wpf-u-kolekcja-a-widok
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
"""wpf-u-kolekcja-a-widok — WPF: dodanie do listy nie odświeża widoku (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wpf-u-kolekcja-a-widok', domain='wpf',
             level=6,
             tags=['statyczna'],
             title='WPF: dodanie do listy nie odświeża widoku (U)',
             prompt='Lista w widoku nie pokazuje nowych elementów, choć w kodzie są dodawane. Zmiana istniejących działa. Czym różni się aktualizacja elementu od zmiany kolekcji?',
             max_tokens=1100,
             evaluator=must_have([
                 ['observablecollection', 'observable'],
                 ['zwykła lista', 'zwykla lista', 'milczy', 'nie robi'],
                 ['observablecollection', 'zgłasza takie zmiany'],
                 ['asymetria', 'element powiadamia', 'kolekcja nie wie'],
             ]),
             solution='Widok obserwuje dwa różne powiadomienia. Zmiana KOLEKCJI wymaga kolekcji, która powiadamia o dodaniu i usunięciu — zwykła lista tego nie robi, więc widok nie wie o nowych elementach. OBSERVABLECOLLECTION zgłasza takie zmiany. Zmiana WŁAŚCIWOŚCI istniejącego elementu to inny mechanizm: element musi implementować INOTIFYPROPERTYCHANGED, bo kolekcja nie wie o modyfikacji pola. Stąd asymetria: aktualizacja istniejących działa (element powiadamia), a dodawanie nie (lista milczy). Naprawa: używać OBSERVABLECOLLECTION dla listy i implementować powiadomienia w elemencie. Uwaga: podmiana całej kolekcji pod tym samym obiektem też nie odświeży widoku, jeśli nie zgłosi się zmiany właściwości.', expect="""Widok obserwuje dwa różne powiadomienia. Zmiana KOLEKCJI wymaga kolekcji, która powiadamia o dodaniu i usunięciu — zwykła lista tego nie robi, więc widok nie wie o nowych elementach. OBSERVABLECOLLECTION zgłasza takie zmiany. Zmiana WŁAŚCIWOŚCI istniejącego elementu to inny mechanizm: element musi implementować INOTIFYPROPERTYCHANGED, bo kolekcja nie wie o modyfikacji pola. Stąd asymetria: aktualizacja istniejących działa (element powiadamia), a dodawanie nie (lista milczy). Naprawa: używać OBSERVABLECOLLECTION dla listy i implementować powiadomienia w elemencie. Uwaga: podmiana całej kolekcji pod tym samym obiektem też nie odświeży widoku, jeśli nie zgłosi się zmiany właściwości.""")
]


def fill() -> None:
    register(_T)
