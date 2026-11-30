# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-precyzja-liczb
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
"""json-h-precyzja-liczb — JSON: duże liczby całkowite

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-h-precyzja-liczb", domain="json", level=4, tags=["edge", "statyczna"],
             title="JSON: duże liczby całkowite",
             prompt=(
                 "W dokumencie jest identyfikator 9007199254740993. Opisz, co się z nim stanie po "
                 "wczytaniu tam, gdzie liczby trzymane są jako wartości zmiennoprzecinkowe, i jak "
                 "temu zapobiec."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["2^53", "2**53", "9007199254740992", "poza zakresem bezpieczn"],
                 ["zaokrągl", "utrac", "zmieni ostatnią cyfrę", "zginie"],
                 ["napisu", "string", "tekst"],
                 ["bigint", "decimal", "bignumber", "parse_float"],
             ]),
             solution=(
                 "Liczba całkowita ponad 2^53 nie mieści się dokładnie w typie double, więc "
                 "9007199254740993 zostanie zaokrąglona do 9007199254740992 — ginie ostatnia "
                 "cyfra. To cicha utrata danych: parser nie zgłasza błędu. Ratunek: trzymać "
                 "identyfikatory jako napis (string) po obu stronach kontraktu albo użyć typu "
                 "dowolnej precyzji (BigInt, decimal, a w Pythonie parse_float i parse_int z "
                 "Decimal)."
             ),
             expect="""Ponad 2^53 precyzja ginie; identyfikatory trzymać jako string.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zaokrągl, utrac, zmieni ostatnią cyfrę, zginie, bigint, decimal, bignumber, parse_float.""")
]


def fill() -> None:
    register(_T)
