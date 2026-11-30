# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=csv-v-naglowek-bez-naglowka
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
"""csv-v-naglowek-bez-naglowka — CSV: plik z nagłówkiem i bez (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="csv-v-naglowek-bez-naglowka", domain="csv", level=5, tags=["statyczna"],
             title="CSV: plik z nagłówkiem i bez (very hard)",
             prompt=(
                 "W katalogu masz tysiące plików CSV od różnych klientów: część ma nagłówek, "
                 "część nie, a kolumny są w różnej kolejności. Jak zbudować wczytanie, które "
                 "się nie rozjedzie?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["jawn", "schema", "schemat", "nazwy kolumn", "kolumny z nazwy", "mapowanie"],
                 ["brak nagłówka", "bez nagłówka", "bez naglowka", "header=none", "header=None"],
                 ["walidacj", "sprawdz", "weryfik", "asercj"],
                 ["kolejno", "kolejności", "kolejnosci", "po nazwie", "nie po pozycji"],
                 ["wersjon", "rejestr", "konfigurac", "kontrakt", "per klient", "na klienta"],
             ]),
             solution=(
                 "Nie wolno zgadywać po pozycji. Dla każdego źródła trzeba mieć jawny schemat "
                 "(kontrakt): czy plik ma nagłówek (`header=None` dla plików bez niego) i jaka jest "
                 "nazwa każdej kolumny. Dane mapuje się PO NAZWIE, nigdy po indeksie. Do tego "
                 "walidacja przy wczytaniu (liczba i nazwy kolumn), a schematy trzymane w rejestrze "
                 "per klient i wersjonowane."
             ),
             expect="""Schemat per źródło, mapowanie po nazwie, walidacja kolumn.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: brak nagłówka, bez nagłówka, bez naglowka, header=none, header=None, wersjon, rejestr, konfigurac, kontrakt, per klient, na klienta.""")
]


def fill() -> None:
    register(_T)
