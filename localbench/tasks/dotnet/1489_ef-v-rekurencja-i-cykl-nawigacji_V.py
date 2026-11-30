# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ef-v-rekurencja-i-cykl-nawigacji
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=bazy_orm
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
"""ef-v-rekurencja-i-cykl-nawigacji — EF Core: serializacja encji z relacją zwrotną (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ef-v-rekurencja-i-cykl-nawigacji", domain="entityframework", level=5,
             tags=["statyczna"],
             title="EF Core: serializacja encji z relacją zwrotną (V)",
             prompt=(
                 "Encja `Autor` ma listę `Ksiazki`, a `Ksiazka` ma `Autor`. Endpoint zwraca autora "
                 "i kończy się wyjątkiem o cyklu albo zwraca ogromny dokument. Wyjaśnij przyczynę "
                 "i wskaż właściwe rozwiązania — nie tylko obejście."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["cykl", "cykliczn", "pętli", "petli", "zapętlen", "zapetlen", "nieskończon", "nieskonczon"],
                 ["serializ", "json", "nawigacyjn", "obiekt", "graf"],
                 ["dto", "model widoku", "oddzieln", "projekcj", "select", "kontrakt"],
                 ["ignore", "cyc", "referencjehandling", "bezpośredni", "nie zwracaj encj", "nie zwracaj encji"],
                 ["lazy", "leniw", "eager", "include", "ładuj", "laduj", "wczyt"],
             ]),
             solution=(
                 "Przyczyna: SERIALIZATOR idzie po właściwościach NAWIGACYJNYCH i wchodzi w "
                 "PĘTLĘ `Autor → Książki → Autor → …`, aż do przepełnienia stosu lub do "
                 "nieskończenie długiego dokumentu (a przy LAZY LOADING dodatkowo dobija do bazy "
                 "raz na każdy węzeł — N+1). Obejście `ReferenceHandler.IgnoreCycles` ucina "
                 "pętlę, ale nie naprawia projektu: nadal wystawiasz encje i ich wewnętrzny "
                 "kształt. Właściwe rozwiązanie: DTO (model widoku / PROJEKCJA przez `Select`) — "
                 "kontrakt API jest osobnym typem z jawnie wybranymi polami, bez nawigacji "
                 "zwrotnej. Dodatkowo: `Include` dopiero tam, gdzie dane są potrzebne (EAGER), "
                 "a nie globalnie. Zasada: encja to model bazy, DTO to model odpowiedzi — "
                 "mieszanie tych dwóch światów zawsze kończy się cyklem, wyciekiem pól "
                 "wewnętrznych albo dokumentem wielkości bazy."
             ),
             expect="""Serializator wchodzi w pętlę nawigacji; IgnoreCycles to obejście; właściwie DTO/projekcja Select, świadomy Include, bez zwracania encji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: cykl, cykliczn, pętli, petli, zapętlen, zapetlen, nieskończon, nieskonczon.""")
]


def fill() -> None:
    register(_T)
