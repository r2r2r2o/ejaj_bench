# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=olap-u-współczynnik-u-dynamiczny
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
"""olap-u-współczynnik-u-dynamiczny — OLAP: udział liczony w kontekście filtra (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="olap-u-współczynnik-u-dynamiczny", domain="olap", level=6, tags=["statyczna"],
             title="OLAP: udział liczony w kontekście filtra (ultra hard)",
             prompt=(
                 "Użytkownik filtruje jeden region, ale chce widzieć udział tej sprzedaży w CAŁEJ "
                 "firmie, a nie w regionie. Jak to zrobić w SQL/DAX i dlaczego naiwna wersja daje 100%?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ['all(', 'allselected', 'removedfrom', 'removed', 'removedfilters'],
                 ['mianownik', 'denominator', 'mianownikiem'],
                 ['całej firmy', 'calej firmy', 'całego', 'globaln', 'wszystkie regiony'],
                 ['licznik', 'numerator'],
                 ['100%', 'sto procent', 'zawsze 100', 'zawsze sto'],
                 ['kontekst filtra', 'kontekście filtra', 'kontekscie filtra', 'w kontekście'],
             ]),
             solution=(
                 "Naiwnie dzielisz sumę przez sumę w tym samym kontekście filtra — po filtrze regionu "
                 "licznik i mianownik są identyczne, więc wynik to zawsze 100%. Poprawka: mianownik "
                 "musi POMIJAĆ filtr regionu. W DAX: `CALCULATE([Sprzedaż], ALL(Region))` albo "
                 "`REMOVEFILTERS`, w SQL: `SUM(kwota) OVER ()` / podzapytanie bez warunku na region "
                 "— czyli jawny suma globalna. Kluczowe: licznik w kontekście filtra, mianownik w "
                 "kontekście CAŁEJ firmy."
             ),
             expect="Mianownik musi ignorować filtr (ALL/OVER()); inaczej licznik = mianownik = 100%.")
]


def fill() -> None:
    register(_T)
