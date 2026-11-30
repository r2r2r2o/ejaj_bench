# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=git-u-haki-lokalne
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
"""git-u-haki-lokalne — Git: egzekwowanie reguł przed commitem

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="git-u-haki-lokalne", domain="git", level=6,
             title="Git: egzekwowanie reguł przed commitem",
             prompt=(
                 "Zespół chce, by żadna zmiana nie weszła bez sprawdzeń i formatowania. Opisz "
                 "warstwy, które to zapewniają, i ich słabe punkty."
             ),
             max_tokens=1350,
             evaluator=must_have([
                 ["hook", "haczyk"],
                 ["pre-commit", "pre push"],
                 ["lokaln", "po stronie klienta", "można obejść", "pomin"],
                 ["serwer", "zdaln", "ci"],
                 ["no-verify", "pomiń", "obejś"],
                 ["wersjonowan", "core.hookspath", "udostępni"],
             ]),
             solution=(
                 "Haki lokalne (`pre-commit`, `pre-push`) działają PO STRONIE KLIENTA, więc każdy "
                 "może je OBEJŚĆ przez `--no-verify` — nie są zabezpieczeniem, tylko wygodą. "
                 "Dlatego reguły muszą być też na SERWERZE albo w CI, które sprawdza to samo, ale "
                 "już nieusuwalnie. Problem praktyczny: katalog haków nie jest WERSJONOWANY "
                 "domyślnie, więc trzeba ustawić `core.hooksPath` na katalog w repozytorium albo "
                 "używać narzędzia, które instaluje haki przy starcie. Wniosek: hak lokalny = "
                 "szybka informacja, CI = faktyczna bramka."
             ),
             expect="""Haki lokalne można ominąć --no-verify; bramką jest CI/serwer, hookspath.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: pre-commit, pre push, wersjonowan, core.hookspath, udostępni.""")
]


def fill() -> None:
    register(_T)
