# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=yaml-v-wartosc-null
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""yaml-v-wartosc-null — YAML: pusto, null i tylda (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-v-wartosc-null", domain="yaml", level=5, tags=["statyczna"],
             title="YAML: pusto, null i tylda (very hard)",
             prompt=(
                 "W pliku widzisz `klucz:` bez wartości, gdzie indziej `klucz: null` i `klucz: ~`. "
                 "Czy te trzy przypadki znaczą to samo? Jak odróżnić nieobecność od wartości "
                 "zerowej długości?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ['równoważne', 'rownowazne', 'równoważn', 'rownowazn', 'identyczne znaczenie', 'wszystkie trzy zapisy'],
                 ['wartość pusta', 'wartosc pusta', 'none', 'nil', 'nullem'],
                 ['nieobecny w mapie', 'nie ma go w mapie', 'klucza nie ma', 'nie istnieje w mapie', 'nie należy', 'nie nalezy'],
                 ['pusty napis', 'pustym napisem', 'zerowej długości', 'zerowej dlugosci', 'pusty łańcuch'],
                 ['składnia `in`', 'operator in', 'klucz in ', 'get(', 'sprawdzać obecność', 'sprawdzac obecnosc', '" in mapa', "' in mapa", 'obecność badaj', 'obecnosc badaj'],
             ]),
             solution=(
                 "`klucz:` (bez wartości), `klucz: null` i `klucz: ~` są równoważne — to wartość pusta "
                 "(w Pythonie `None`). Natomiast nieobecny w mapie klucz to inna sytuacja niż klucz z "
                 "wartością pustą: pierwsza oznacza, że klucza nie ma w mapie, druga, że jest, ale pusty. "
                 "Trzecia możliwość to pusty napis (`''` albo `\"\"`), czyli inaczej pusty łańcuch, który nie jest "
                 "nullem. Dlatego w kodzie sprawdzaj `klucz in mapa` (albo `get` z sensownym "
                 "domyślnym), a nie samo `if wartosc`."
             ),
             expect="Klucz z wartością null (równoważne zapisy: `klucz:`, `klucz: null`, `klucz: ~`) oznacza wartość pusta / None — klucz jest obecny w mapie. To nie to samo co pusty napis (\"\") ani co nieobecny w mapie (brak klucza). Obecność badaj operatorem `in` (klucz in mapa) albo przez `.get('klucz')`.")
]


def fill() -> None:
    register(_T)
