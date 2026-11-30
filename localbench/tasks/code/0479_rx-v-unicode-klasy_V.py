# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-v-unicode-klasy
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
"""rx-v-unicode-klasy — Regex: litery spoza alfabetu łacińskiego

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="rx-v-unicode-klasy", domain="regex", level=5,
             title="Regex: litery spoza alfabetu łacińskiego",
             prompt=(
                 "W Pythonie 3 dla wzorców `re` obejmujących tekst `str`: `[a-z]` nie łapie "
                 "polskich znaków ani cyrylicy. Opisz, jak pisać klasy znaków dopasowujące litery "
                 "spoza `a-z` i czego pilnować (flagi, `\\w`, standardowe `re` kontra biblioteka `regex`, "
                 "normalizacja NFC/NFD)."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["unicode", "\\p{", "właściwość", "property"],
                 ["p{l}", "p{L}", "litera", "letter"],
                 ["flag", "tryb", "opcj"],
                 ["diakrytyk", "ogonk", "znaki narodow", "łacińs"],
                 ["normalizacj", "nfc", "nfd", "złożon"],
             ]),
             solution=(
                 "Zakres `[a-z]` obejmuje jedynie małe litery łacińskie bez DIAKRYTYKÓW, więc polskie "
                 "znaki i CYRYLICA wypadają. W Pythonie 3 dla `str` Unicode jest domyślny; `re.UNICODE` "
                 "to redundantna flaga, a `re.ASCII` ogranicza `\\w` do ASCII. W standardowym `re` `\\w` "
                 "to cyfry, podkreślenie i znaki alfanumeryczne Unicode, nie tylko litery; prostą klasą "
                 "prawie-wszystkich-liter, w tym znaki z diakrytykiem, jest `[^\\W\\d_]`. Standardowe `re` "
                 "nie obsługuje `\\p{L}`; właściwości liter Unicode z diakrytykiem oferuje np. biblioteka `regex`. "
                 "Osobna pułapka: ten sam znak może być złożony z bazy i znaku z diakrytykiem albo zapisany "
                 "pojedynczo, więc przed porównaniem ujednolić NORMALIZACJĘ (NFC/NFD)."
             ),
             expect="W Pythonie 3 dla `str` Unicode jest domyślny; `re.ASCII` to flaga ograniczająca `\\w`. `[^\\W\\d_]` dopasowuje litery z diakrytykiem poza `a-z`; litera nie jest tym samym co `\\w`. Standard `re` nie obsługuje `\\p{L}` (biblioteka `regex` tak); normalizacja NFC/NFD.")
]


def fill() -> None:
    register(_T)
