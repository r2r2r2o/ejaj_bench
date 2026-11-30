# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ds-u-wybor-struktury-do-zadania
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=algorytmy_struktury_krypto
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
"""ds-u-wybor-struktury-do-zadania — Struktury: dobór rozwiązań do trzech różnych potrzeb

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-u-wybor-struktury-do-zadania", domain="struktury_danych", level=6,
             title="Struktury: dobór rozwiązań do trzech różnych potrzeb",
             prompt=(
                 "W jednym systemie trzeba szybko odpowiadać, czy element został już widziany, "
                 "obsługiwać kolejkę zadań według wagi zadania i utrzymywać listę ostatnio "
                 "otwieranych elementów. Opisz, jakie rozwiązania wybrać i czym się kierować przy "
                 "tak różnych potrzebach."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["mieszaj", "hash", "słownik", "slownik", "zbiór", "zbior", "bitset", "filt"],
                 ["kopiec", "priorytet", "stog"],
                 ["lista dwukierunkow", "dwukierunkow", "kolejnośc uzyc", "kolejność użycia", "ostatnio używ", "ostatnio uzyw", "lru"],
                 ["złożonośc", "zlozonosc", "koszt", "logarytmiczn", "stał", "staly", "szybkośc", "szybkosc"],
                 ["pamięc", "pamiec", "narzut", "prostot", "utrzyman", "kryteri"],
             ]),
             solution=(
                 "Trzy potrzeby, trzy rozwiązania: przynależność do zbioru — ZBIÓR oparty na "
                 "MIESZANIU (albo bitowy zbiór przy wąskim zakresie wartości, lub FILTR dla bardzo "
                 "dużych zbiorów z tolerancją fałszywych trafień), koszt STAŁY; kolejka według "
                 "priorytetu — KOPIEC z LOGARYTMICZNYM wstawianiem i zdejmowaniem szczytu; "
                 "ostatnio używane elementy — SŁOWNIK plus LISTA DWUKIERUNKOWA wiążąca elementy w "
                 "KOLEJNOŚĆ UŻYCIA, co daje stały koszt przeniesienia na początek. Kryteria "
                 "wyboru: ZŁOŻONOŚĆ operacji, które faktycznie dominują; NARZUT PAMIĘCI; "
                 "PROSTOTA i koszt UTRZYMANIA; zachowanie przy skrajnych rozmiarach. Warto też "
                 "pamiętać, że biblioteki standardowe mają te struktury gotowe — własna "
                 "implementacja ma sens tylko przy nietypowych wymaganiach (np. równoległość), a "
                 "KOSZT utrzymania własnego kodu zwykle przewyższa zysk."
             ),
             expect="Zbiór mieszający/bitset/filtr, kopiec prioritetów, słownik z listą dwukierunkową; kryteria: złożoność, pamięć, prostota.")
]


def fill() -> None:
    register(_T)
