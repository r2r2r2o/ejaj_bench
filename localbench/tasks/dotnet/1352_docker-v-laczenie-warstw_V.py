# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=docker-v-laczenie-warstw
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
"""docker-v-laczenie-warstw — Docker: każda instrukcja to warstwa (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="docker-v-laczenie-warstw", domain="docker", level=5, tags=["statyczna"],
             title="Docker: każda instrukcja to warstwa (very hard)",
             prompt=(
                 "Obraz ma 1,2 GB, choć aplikacja waży 40 MB. W Dockerfile jest 20 osobnych "
                 "`RUN`-ów, z których jeden pobiera i usuwa archiwum w dwóch krokach. Wyjaśnij "
                 "mechanizm i podaj poprawki."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["warstw", "layer"],
                 ["każda instrukcj", "kazda instrukcj", "osobn", "jedna instrukcja"],
                 ["usuwa w kolejnej", "usunięcie w kolejnej", "nie zmniejsza", "nadal jest", "zostaje w poprzedniej"],
                 ["&&", "jednym run", "jedna instrukcj", "połączy", "polaczy"],
                 ["multistage", "wieloetapow", "wieloetap"],
             ]),
             solution=(
                 "Obraz jest sumą WARSTW: każda instrukcja `RUN` dopisuje warstwę, a pliki usunięte "
                 "w KOLEJNEJ warstwie nadal siedzą w poprzedniej — usunięcie nie zmniejsza obrazu. "
                 "Poprawka: łączyć kroki w jednym `RUN` przez `&&` (pobierz i usuń w tej samej "
                 "warstwie), a zależności budowania wynieść do osobnego etapu MULTISTAGE, żeby do "
                 "finalnego obrazu trafiły tylko artefakty."
             ),
             expect="""Warstwy się sumują; rm w kolejnej warstwie nie pomaga — łączyć && i multistage.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: każda instrukcj, kazda instrukcj, osobn, jedna instrukcja, usuwa w kolejnej, usunięcie w kolejnej, nie zmniejsza, nadal jest, zostaje w poprzedniej.""")
]


def fill() -> None:
    register(_T)
