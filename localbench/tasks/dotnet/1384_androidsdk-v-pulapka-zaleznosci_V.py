# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=androidsdk-v-pulapka-zaleznosci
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
"""androidsdk-v-pulapka-zaleznosci — Android SDK: konflikt wersji bibliotek

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="androidsdk-v-pulapka-zaleznosci", domain="androidsdk", level=5,
             tags=["statyczna"],
             title="Android SDK: konflikt wersji bibliotek",
             prompt=(
                 "Po dodaniu biblioteki build przestaje się kompilować z błędem o niekompatybilnej "
                 "klasie, choć każda zależność osobno działa. Wyjaśnij mechanizm i dwa sposoby "
                 "naprawy."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["tranzytywn", "tranzytyw", "przechodn", "pośredni", "posredni"],
                 ["wersj", "version", "konflikt", "podmian", "nadpis"],
                 ["bom", "platform", "constraint", "resolutionstrategy", "force"],
                 ["drzew", "dependencies", "dependencyinsight", "raport zależn"],
                 ["api", "abi", "binarn", "niekompatybiln"],
             ]),
             solution=(
                 "Biblioteki ciągną ZALEŻNOŚCI TRANZYTYWNE, więc dwie różne wersje tej samej "
                 "biblioteki trafiają na classpath i Gradle wybiera najwyższą — co nie zawsze jest "
                 "kompatybilne BINARNIE. Diagnoza: DRZEWO ZALEŻNOŚCI (dependencies, dependencyInsight). "
                 "Naprawa pierwsza: BOM/platforma albo CONSTRAINT wymuszający wspólną wersję. "
                 "Druga: RESOLUTIONSTRATEGY/FORCE na konkretną wersję, gdy biblioteka wymaga "
                 "dokładnie jej. Trzecia: wykluczenie kolidującej zależności TRANZYTYWNEJ."
             ),
             expect="""Zależności tranzytywne i wybór najwyższej wersji; BOM/constraint albo force.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: drzew, dependencies, dependencyinsight, raport zależn, api, abi, binarn, niekompatybiln.""")
]


def fill() -> None:
    register(_T)
