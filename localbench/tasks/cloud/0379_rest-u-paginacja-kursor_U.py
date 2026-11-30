# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rest-u-paginacja-kursor
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""rest-u-paginacja-kursor — REST: paginacja kursorowa a offset (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rest-u-paginacja-kursor", domain="rest", level=6, tags=["statyczna"],
             title="REST: paginacja kursorowa a offset (ultra hard)",
             prompt=(
                 "Endpoint zwraca 20 elementów na stronę. Podczas przeglądania "
                 "użytkownik dodaje nowy rekord na początku listy.\n"
                 "a) Co się stanie z paginacją `?page=2&size=20`?\n"
                 "b) Jak nazywa się ten problem?\n"
                 "c) Jak paginacja kursorowa to rozwiązuje?\n"
                 "d) Jakie ma ograniczenia?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["duplikat", "powtórz", "powtorz", "przesunięci", "przesunieci"],
                 ["offset", "przesunięci", "przesunieci"],
                 ["kursor", "cursor", "opaque"],
                 ["stabiln", "porządk", "porzadk", "sortowani", "unikaln"],
                 ["nie można", "nie mozna", "skok", "losow"],
                 ["brak", "nie da się", "nie da sie", "ogranicz"],
             ]),
             solution=(
                 'a) Wszystko przesuwa się o 1: element z końca strony 1 trafia na '
                 'początek strony 2 — użytkownik widzi go dwa razy (albo pomija inny).\n'
                 'b) To „offset drift” / problem przesunięcia (page drift) — wynik '
                 'niestabilnej paginacji opartej na offsecie.\n'
                 'c) Kursor wskazuje ostatni widziany element (np. id lub parę '
                 '(data, id)), więc kolejna strona zaczyna się od niego — bez zależności '
                 'od pozycji.\n'
                 'd) Ograniczenia: nie da się przeskoczyć do dowolnej strony (skok), '
                 'kursor wymaga stabilnego porządku (unikalnego klucza), a zmiana '
                 'sortowania unieważnia kursor.'
             ),
             expect="""Duplikaty przez przesunięcie offsetu; kursor = ostatni element; brak skoku stron.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: stabiln, porządk, porzadk, sortowani, unikaln.""")
]


def fill() -> None:
    register(_T)
