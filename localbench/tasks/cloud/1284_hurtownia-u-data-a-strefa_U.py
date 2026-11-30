# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-u-data-a-strefa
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
"""hurtownia-u-data-a-strefa — Hurtownia: fakt przypisany do złego dnia (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='hurtownia-u-data-a-strefa', domain='hurtownia',
             level=6,
             tags=['statyczna'],
             title='Hurtownia: fakt przypisany do złego dnia (U)',
             prompt='Raport dzienny pokazuje sprzedaż w innym dniu niż system źródłowy. Wymiary i klucze się zgadzają. Co najczęściej jest przyczyną przy datach i jak to ujednolicić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['stref', 'strefa', 'timezone', 'utc'],
                 ['czas', 'godzin'],
                 ['konwersj', 'konwersje', 'przeliczan'],
                 ['jeden', 'jednolit', 'ujednolic', 'wspóln', 'wspoln'],
                 ['umowa biznesowa', 'umowa'],
                 ['w jednym miejscu', 'jednym miejscu', 'nie w każdym zapytaniu', 'zapytaniu'],
             ]),
             solution='Najczęstsza przyczyna to STREFY CZASOWE: system źródłowy zapisuje CZAS lokalny albo UTC, a hurtownia przelicza inaczej — transakcja z późnego wieczora trafia do następnego albo poprzedniego DNIA. Drugi powód: data dokumentu versus data księgowania. Poprawka: przyjąć JEDNOLITĄ zasadę (najczęściej UTC w warstwie przechowywania, a przeliczanie na czas lokalny dopiero przy raporcie) i ustalić, która GODZINA decyduje o dniu. Wymiar daty powinien mieć zdefiniowaną strefę, a KONWERSJA ma być w jednym miejscu, nie w każdym zapytaniu. Zasada: doba w hurtowni to umowa biznesowa — musi być zapisana i stosowana wszędzie.', expect="""Najczęstsza przyczyna to STREFY CZASOWE: system źródłowy zapisuje CZAS lokalny albo UTC, a hurtownia przelicza inaczej — transakcja z późnego wieczora trafia do następnego albo poprzedniego DNIA. Drugi powód: data dokumentu versus data księgowania. Poprawka: przyjąć JEDNOLITĄ zasadę (najczęściej UTC w warstwie przechowywania, a przeliczanie na czas lokalny dopiero przy raporcie) i ustalić, która GODZINA decyduje o dniu. Wymiar daty powinien mieć zdefiniowaną strefę, a KONWERSJA ma być w jednym miejscu, nie w każdym zapytaniu. Zasada: doba w hurtowni to umowa biznesowa — musi być zapisana i stosowana wszędzie.""")
]


def fill() -> None:
    register(_T)
