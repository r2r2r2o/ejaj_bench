# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-u-deep-readonly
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
"""ts-u-deep-readonly — TypeScript: rekurencyjny typ tylko do odczytu

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="ts-u-deep-readonly", domain="typescript", level=6,
             title="TypeScript: rekurencyjny typ tylko do odczytu",
             prompt=(
                 "Napisz typ, który rekurencyjnie czyni wszystkie pola tylko do odczytu, poprawnie "
                 "obsługując tablice, krotki i unie."
             ),
             max_tokens=750,
             # F0474: gałąź `(infer U)[] ? ReadonlyArray<U>` gubi krotki (pozycje
             # i długość) — poprawny szkielet jest HOMOMORFICZNY: mapowanie po
             # `keyof T` zachowuje tablice i krotki z natury języka.
             evaluator=reject_specific_claim(must_have([
                 ["mapped", "mapowan"],
                 ["keyof"],
                 ["readonly"],
                 ["extends"],
                 ["krotk", "tuple", "readonlyarray"],
                 ["rekurencj", "rekursj", "zagnieżdż"],
                 ["homomorficz", "k in keyof", "keyof t", "mapowanie zachow"],
             # Wzorce BEZ diakrytyków (body jest foldowane, wzorce nie).
             ]), ["\\(infer U\\)\\[\\] \\? ReadonlyArray", "ReadonlyArray<DeepReadonly<U>>",
                   "infer U[^.]{0,60}plaska"]),
             solution=(
                 "Szkielet to HOMOMORFICZNY typ mapowany: `type DeepReadonly<T> = T extends "
                 "Function ? T : T extends object ? { readonly [K in keyof T]: DeepReadonly<T[K]> } "
                 ": T`. Mapowanie HOMOMORFICZNE (`K in keyof T` wprost po parametrze) ZACHOWUJE "
                 "strukturę: zastosowane do KROTKI daje krotkę (pozycje i długość ocalone), do "
                 "tablicy — tablicę. Dlatego osobna gałąź tablicowa wyciągająca element "
                 "przez infer i zwracająca płaską tablicę tylko do odczytu jest nie tylko "
                 "zbędna, ale SZKODLIWA: mutable `[string, number]` pasuje do niej z "
                 "`U = string | number` i zwraca płaską tablicę unii zamiast krotki. Trzy "
                 "kontrakty. Po pierwsze: funkcje i typy wbudowane (Date, Map) nie są mapowane "
                 "w głąb (gałąź `Function` / jawna lista). Po drugie: unia rozdziela się "
                 "dystrybutywnie, więc warunek trzeba czasem opakować w krotkę, by nie zjadło "
                 "`null`. Po trzecie: REKURENCJA musi mieć warunek stopu (gałąź `: T`), inaczej "
                 "na typach cyklicznych kompilator się zapętli."
             ),
             expect="""Mapped type + readonly + keyof, osobna gałąź dla krotek, warunek stopu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: extends, krotk, tuple, readonlyarray, rekurencj, rekursj, zagnieżdż, homomorficz, k in keyof, keyof t, mapowanie zachow.""")
]


def fill() -> None:
    register(_T)
