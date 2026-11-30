# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=debug-v-cache-przy-obciazeniu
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
"""debug-v-cache-przy-obciazeniu — Debug: błąd widoczny tylko pod obciążeniem (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='debug-v-cache-przy-obciazeniu', domain='debug',
             level=5,
             tags=[],
             title='Debug: błąd widoczny tylko pod obciążeniem (V)',
             prompt='Funkcja zwraca poprawne wyniki przy jednym użytkowniku, a przy stu zwraca czasem dane innego użytkownika. Testy jednostkowe przechodzą. Co jest najbardziej prawdopodobną przyczyną i jak ją potwierdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['współdziel', 'wspoldziel', 'global', 'statyczn', 'wspóln', 'wspoln'],
                 ['wątk', 'watk', 'równoleg', 'rownoleg', 'kontekst'],
                 ['klucz', 'parametr', 'zależn', 'zalezn', 'argument'],
                 ['obciążeni', 'obciazeni', 'równoległ', 'rownolegl', 'test obciążeniowy'],
             ]),
             solution='Najbardziej prawdopodobna przyczyna to WSPÓŁDZIELONY stan: bufor, CACHE albo pole STATYCZNE trzymane poza żądaniem. Przy jednym użytkowniku nadpisanie jest niewidoczne, przy wielu WĄTKI piszą do tego samego miejsca i jeden odczytuje dane drugiego. Testy jednostkowe przechodzą, bo wywołują funkcję szeregowo i w jednym kontekście. Potwierdzenie: uruchomić funkcję RÓWNOLEGLE z różnymi parametrami (np. identyfikatorem użytkownika) i sprawdzić, czy wynik zależy od KLUCZA, czy od tego, kto wywołał ostatni — wtedy widać przeciek. Naprawa: stan trzymany per żądanie, a klucz cache musi zawierać wszystkie parametry, od których zależy wynik.',
             expect="""Klucz cache bez parametru żądania (np. bez identyfikatora użytkownika).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: współdziel, wspoldziel, global, statyczn, wspóln, wspoln, wątk, watk, równoleg, rownoleg, kontekst, obciążeni, obciazeni, równoległ, rownolegl, test obciążeniowy.""")
]


def fill() -> None:
    register(_T)
