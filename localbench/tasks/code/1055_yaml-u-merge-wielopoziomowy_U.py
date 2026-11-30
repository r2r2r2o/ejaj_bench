# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-u-merge-wielopoziomowy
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
"""yaml-u-merge-wielopoziomowy — YAML: merge key w kilku poziomach (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-u-merge-wielopoziomowy", domain="yaml", level=6, tags=["statyczna"],
             title="YAML: merge key w kilku poziomach (ultra hard)",
             prompt=(
                 "Masz trzy definicje: bazową, środowiskową i produkcyjną, gdzie każda dziedziczy "
                 "z poprzedniej. Zaprojektuj to w YAML i omów, co wygrywa przy konflikcie."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["kotwic", "kotwice", "anchor", "&"],
                 ["alias", "*"],
                 ["merge", "<<", "merge key", "klucz merge"],
                 ["własn", "wlasn", "jawn", "explicit", "lokaln", "nadpisuje"],
                 ["kolejno", "kolejność", "kolejnosci", "pierwszy", "wcześniejsz", "wczesniejsz"],
                 ["płytk", "plytk", "shallow", "nie rekurencyj", "nie zagnieżdż", "tylko pierwszy poziom"],
             ]),
             solution=(
                 "Definiuje się KOTWICĘ (`&baza`) na poziomie bazowym, a kolejne poziomy łączą ją "
                 "przez MERGE KEY `<<: *baza` i dopisują własne klucze. Przy konflikcie wygrywa "
                 "wartość JAWNA zapisana w mapie, a nie ta z merge — własny klucz NADPISUJE "
                 "odziedziczony. Przy kilku `<<` (lista aliasów) znaczenie ma KOLEJNOŚĆ: "
                 "wcześniejszy alias ma priorytet nad późniejszym. Uwaga: merge jest PŁYTKI "
                 "(shallow) — nie scala rekurencyjnie zagnieżdżonych map, więc cała sekcja pod "
                 "kluczem jest podmieniana, a nie łączona."
             ),
             expect="Kotwica + << merge; jawny klucz wygrywa, wcześniejszy alias ma priorytet, merge płytki.")
]


def fill() -> None:
    register(_T)
