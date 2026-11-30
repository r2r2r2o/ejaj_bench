# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-present-perfect-past
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""en-h-present-perfect-past — English: present perfect vs past simple (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-present-perfect-past", domain="angielski", level=4, tags=["edge", "statyczna"],
             title="English: present perfect vs past simple (hard)",
             prompt=(
                 'Zdanie „I have seen him yesterday” jest niepoprawne. Wyjaśnij dlaczego i podaj dwie poprawne wersje z różnym znaczeniem.'
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['określony czas', 'konkretny czas', 'finished time', 'zamknięty czas'],
                 ['saw him', 'past simple'],
                 ['have seen', 'present perfect'],
                 ['nie podano kiedy', 'bez czasu', 'nieokreślony', 'doświadczen'],
             ]),
             solution=(
                 "„Yesterday” wskazuje OKREŚLONY, zamknięty czas w przeszłości, a present perfect "
                 "nie łączy się z takimi określeniami. Poprawnie: „I saw him yesterday” (past "
                 "simple z konkretnym czasem). Gdy NIE PODANO KIEDY liczy się doświadczenie: „I "
                 "have seen him” — bez „yesterday”. Różnica: past simple = fakt w zamkniętym "
                 "czasie, present perfect = doświadczenie bez wskazania czasu."
             ),
             expect="""Yesterday wyklucza present perfect; „saw” z czasem, „have seen” bez czasu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: określony czas, konkretny czas, finished time, zamknięty czas, saw him, past simple.""")
]


def fill() -> None:
    register(_T)
