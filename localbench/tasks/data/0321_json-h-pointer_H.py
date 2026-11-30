# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-h-pointer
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
"""json-h-pointer — JSON Pointer i escapowanie

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="json-h-pointer", domain="json", level=4, tags=["edge", "statyczna"],
             title="JSON Pointer i escapowanie",
             prompt=(
                 "Wskaż, co zwróci odwołanie do dokumentu `{\"a/b\": 1, \"m~n\": 2, \"c\": {\"d\": 3}}` "
                 "ścieżką prowadzącą do klucza zawierającego ukośnik, a potem do klucza z tyldą. "
                 "Wyjaśnij regułę zapisu i powiedz, czego NIE wolno pomylić z tą notacją."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["a~1b", "~1", "escape"],
                 ["~0", "~0n", "tyld"],
                 ["odwrotna kolejno", "najpierw ~1", "~1 przed ~0", "kolejność"],
                 ["jsonpath", "xpath", "kropk"],
             ]),
             solution=(
                 "Klucz zawierający ukośnik zapisujemy z escapowaniem: `a/b` → `a~1b`, więc "
                 "wskaźnik `/a~1b` zwraca 1. Tyldę escapuje się jako `~0` (klucz `m~n` → `m~0n`, "
                 "wskaźnik `/m~0n` zwraca 2). Kolejność ma znaczenie: NAJPIERW zamieniamy `~` na "
                 "`~0`, a potem `/` na `~1`, bo odwrotna kolejność zepsułaby wynik. Tego zapisu "
                 "nie wolno mylić z JSONPath ani XPath — Pointer jest zwykłą ścieżką z ukośnikami, "
                 "bez kropkowej notacji i bez filtrów."
             ),
             expect="""~1 dla ukośnika, ~0 dla tyldy, najpierw ~0 potem ~1; to nie JSONPath.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: odwrotna kolejno, najpierw ~1, ~1 przed ~0, kolejność.""")
]


def fill() -> None:
    register(_T)
