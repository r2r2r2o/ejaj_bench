# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-v-uprawnienie-odmowa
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""androidsdk-v-uprawnienie-odmowa — Android SDK: uprawnienie zadeklarowane, a dostęp odmówiony (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='androidsdk-v-uprawnienie-odmowa', domain='androidsdk',
             level=5,
             tags=['statyczna'],
             title='Android SDK: uprawnienie zadeklarowane, a dostęp odmówiony (V)',
             prompt='Manifest zawiera deklarację uprawnienia, a wywołanie kończy się błędem bezpieczeństwa. Na nowszym systemie działa jeszcze inaczej. Co trzeba sprawdzić?',
             max_tokens=950,
             evaluator=must_have([
                 ['requestpermissions', 'poprosić', 'poprosic', 'prośb', 'prosb'],
                 ['tylko zapowiedź', 'tylko zapowiedz', 'niebezpiecznych'],
                 ['poziom api', 'poziomie api', 'wersji systemu'],
                 ['cofnąć zgodę', 'cofnac zgode', 'stan zgody'],
             ]),
             solution='Deklaracja w manifeście to tylko zapowiedź — dla uprawnień NIEBEZPIECZNYCH trzeba jeszcze POPROSIĆ o zgodę w czasie działania i sprawdzić jej STAN. Bez tego wywołanie kończy się błędem bezpieczeństwa. Druga oś: POZIOM API zmienia zasady — niektóre uprawnienia od pewnej WERSJI systemu działają inaczej (np. dostęp do plików, powiadomienia, lokalizacja w tle), więc kod musi obsługiwać różne warianty. Trzecia: użytkownik może ODMÓWIĆ albo cofnąć zgodę, więc ścieżka odmowy musi być obsłużona, a nie tylko ścieżka sukcesu. Diagnostyka: sprawdzić, czy prośba jest wysyłana, jaki jest wynik i czy kod działa na docelowym poziomie API.',
             expect="""Deklaracja w manifeście to tylko zapowiedź — dla uprawnień NIEBEZPIECZNYCH trzeba jeszcze POPROSIĆ o zgodę w czasie działania i sprawdzić jej STAN.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: poziom api, poziomie api, wersji systemu, cofnąć zgodę, cofnac zgode, stan zgody.""")
]


def fill() -> None:
    register(_T)
