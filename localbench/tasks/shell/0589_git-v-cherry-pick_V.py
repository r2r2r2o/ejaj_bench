# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-v-cherry-pick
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
"""git-v-cherry-pick — Git: przenoszenie pojedynczych commitów

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-v-cherry-pick", domain="git", level=5,
             title="Git: przenoszenie pojedynczych commitów",
             prompt=(
                 "Chcesz przenieść jedną poprawkę z gałęzi wydania na gałąź główną, bez reszty zmian. "
                 "Opisz operację i problemy, które się z tym wiążą."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["nowy commit", "kopi", "nowy skrót", "duplikat"],
                 ["konflikt", "rozwiązan"],
                 ["kontynu", "continue", "abort", "przerwij"],
                 ["-x", "źródł", "skąd", "referencj"],
                 ["zależ", "zależy od", "inny commit", "kolejność"],
             ]),
             solution=(
                 "Operacja tworzy NOWY COMMIT o tej samej treści, ale innym skrócie — to KOPIA, nie "
                 "przeniesienie, więc w historii pojawia się DUPLIKAT zmiany. Jeśli zmiana zależała "
                 "od innych commitów, trzeba je przenieść też, inaczej KONFLIKT albo błąd. Przy "
                 "konflikcie operację wstrzymuje się, a potem wznawia `--continue` albo odwołuje "
                 "`--abort`. Warto użyć `-x`, żeby w wiadomości zapisała się REFERENCJA do "
                 "oryginału — bez tego po miesiącach nie wiadomo, skąd zmiana przyszła."
             ),
             expect="""Nowy commit, kopia i duplikat; konflikty, continue/abort, -x.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zależ, zależy od, inny commit, kolejność.""")
]


def fill() -> None:
    register(_T)
