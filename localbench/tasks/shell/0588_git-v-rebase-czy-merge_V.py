# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-v-rebase-czy-merge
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
"""git-v-rebase-czy-merge — Git: scalanie czy przenoszenie na nową podstawę

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-v-rebase-czy-merge", domain="git", level=5,
             title="Git: scalanie czy przenoszenie na nową podstawę",
             prompt=(
                 "Dwie gałęzie rozjechały się, a zespół nie może się zdecydować, którą metodę "
                 "połączenia wybrać. Opisz konsekwencje obu i kiedy która jest właściwa."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["nowy commit", "commit scalaj", "merge commit", "dwa rodzic"],
                 ["histori", "liniow", "rozgałęzion"],
                 ["przepis", "nowe skróty", "zmienia hash", "hash"],
                 ["wypchnięt", "współdzielon", "publiczn", "inni"],
                 ["konflikt", "rozwiązan", "konflikt"],
             ]),
             solution=(
                 "Scalanie tworzy NOWY COMMIT SCALAJĄCY z DWOMA RODZICAMI — historia pokazuje "
                 "faktyczne rozgałęzienie, nic nie jest przepisywane. Przenoszenie na nową podstawę "
                 "PRZEPISUJE commity: powstają nowe o zmienionych SKRÓTACH, a historia staje się "
                 "LINIOWA. Kluczowa różnica praktyczna: rebase na gałęzi już WYPCHNIĘTEJ i "
                 "WSPÓŁDZIELONEJ psuje pracę INNYM, bo ich historia rozjeżdża się z nową. Dlatego "
                 "rebase stosuje się do gałęzi lokalnych i przed wypchnięciem, a merge — do gałęzi "
                 "publicznych. W obu metodach KONFLIKTY rozwiązuje się tak samo, ręcznie."
             ),
             expect="""Merge = commit z dwoma rodzicami; rebase przepisuje skróty, tylko lokalnie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nowy commit, commit scalaj, merge commit, dwa rodzic, histori, liniow, rozgałęzion, wypchnięt, współdzielon, publiczn, inni, konflikt, rozwiązan, konflikt.""")
]


def fill() -> None:
    register(_T)
