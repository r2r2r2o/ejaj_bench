# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=azure-v-partycja-klucza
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
"""azure-v-partycja-klucza — Azure: baza rozkłada ruch nierówno mimo wielu partycji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-v-partycja-klucza", domain="azure", level=5,
             tags=["statyczna"],
             title="Azure: baza rozkłada ruch nierówno mimo wielu partycji",
             prompt=(
                 "Kolekcja ma dwadzieścia partycji, a mimo to jeden serwer dusi się pod "
                 "obciążeniem. Wyjaśnij, jak to możliwe, i jak dobrać klucz partycjonowania."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["klucz", "partycj", "partition key", "wyróżnik", "wyroznik"],
                 ["rozproszen", "równomiern", "rownomiern", "hot", "gorąc", "gorac", "zgniatanie"],
                 ["zakres", "przedział", "przedzial", "range", "hash", "skrót", "skrot"],
                 ["wysoka", "duża", "duza", "liczność", "licznosc", "kardynaln", "wiele wartości"],
                 ["odczyt", "zapytan", "cross-partition", "wielu partycji", "kosztown"],
             ]),
             solution=(
                 "Partycje rozkładają dane po KLUCZU, a nie po liczbie żądań. Jeśli KLUCZ ma "
                 "mało wartości albo jedna wartość dominuje, cały ruch trafia do jednej partycji "
                 "— powstaje partycja GORĄCA i ZGNIATANIE na jednym serwerze. Klucz dobiera się "
                 "tak, żeby miał WYSOKĄ LICZNOŚĆ (kardynalność) i RÓWNOMIERNY rozkład, a "
                 "jednocześnie pozwalał kierować zapytania do JEDNEJ partycji zakresem. Cena "
                 "złego wyboru jest podwójna: dusi się zapis, a zapytania bez klucza stają się "
                 "ZAPYTANIAMI MIĘDZYPARTYCYJNYMI, czyli drogimi fan-outami."
             ),
             expect="""Klucz o małej liczności daje partycję gorącą; wysoka kardynalność i zapytania jednopartycyjne.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zakres, przedział, przedzial, range, hash, skrót, skrot.""")
]


def fill() -> None:
    register(_T)
