# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-u-repozytorium-czesciowe
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""git-u-repozytorium-czesciowe — Git: praca tylko na fragmencie dużego repozytorium

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-u-repozytorium-czesciowe", domain="git", level=6,
             title="Git: praca tylko na fragmencie dużego repozytorium",
             prompt=(
                 "Projekt ma ogromny zbiór wersji i setki tysięcy ścieżek, a zespołowi wystarczy "
                 "jeden katalog. Opisz, jak zmniejszyć ilość ściąganych danych, i jakie to ma skutki."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["sparse", "wybiórcze", "częściow"],
                 ["partial clone", "filtr", "blob:none", "tree"],
                 ["na żądanie", "dociąg", "leniw", "przy pierwszym użyciu"],
                 ["niepełn", "brakuje", "niepełny klon", "dostęp"],
                 ["histor", "skrócon", "shallow", "głębokoś"],
                 ["narzędzi", "nie działa", "kompatybiln", "niekompatybiln"],
             ]),
             solution=(
                 "Dwa niezależne mechanizmy. SPARSE CHECKOUT ogranicza katalog roboczy do wybranych "
                 "ścieżek — reszta nie pojawia się na dysku, choć historia jest cała. PARTIAL CLONE "
                 "z filtrem (`--filter=blob:none`) nie pobiera treści plików od razu, tylko "
                 "DOCIĄGA je NA ŻĄDANIE przy pierwszym użyciu, co radykalnie zmniejsza transfer. "
                 "Trzecia opcja to SKRÓCONA historia (shallow), ale ona ogranicza dostęp do "
                 "przeszłości i psuje operacje, które jej potrzebują. Konsekwencje: narzędzia "
                 "przyzwyczajone do pełnego klonu mogą NIE DZIAŁAĆ albo działać wolno, a część "
                 "operacji wymaga połączenia z siecią."
             ),
             expect="""Sparse checkout + partial clone z filtrem; shallow ogranicza historię.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: na żądanie, dociąg, leniw, przy pierwszym użyciu, niepełn, brakuje, niepełny klon, dostęp, narzędzi, nie działa, kompatybiln, niekompatybiln.""")
]


def fill() -> None:
    register(_T)
