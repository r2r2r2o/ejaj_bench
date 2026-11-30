# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-u-ziarno-faktu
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
"""hurtownia-u-ziarno-faktu — Hurtownia: ziarno faktu i podwójne liczenie (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-u-ziarno-faktu", domain="hurtownia", level=6, tags=["statyczna"],
             title="Hurtownia: ziarno faktu i podwójne liczenie (ultra hard)",
             prompt=(
                 "Tabela faktów `sprzedaz` ma ziarno: jeden wiersz = jedna pozycja "
                 "dokumentu. Ktoś dołączył do niej tabelę `dokument` (nagłówek z kwotą "
                 "całkowitą) i zsumował kolumnę `kwota_dokumentu`.\n"
                 "a) Dlaczego wynik jest zawyżony? Podaj mechanizm.\n"
                 "b) Jak wykryć taki błąd na danych? Podaj konkretne zapytanie/liczbę.\n"
                 "c) Jak zbudować raport poprawnie?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["wielokrotn", "kilka razy", "tyle razy ile pozycji", "duplikacj"],
                 ["join", "złączeni", "zlaczeni", "dołączeni", "dolaczeni"],
                 ["count", "distinct", "liczba pozycji", "porównaj", "porownaj", "sume pozycji"],
                 ["nagłówk", "naglowk", "osobna tabela", "dimension", "osobn"],
                 ["pozycj", "na poziomie pozycji", "ziarno"],
                 ["agregacj", "grupowani", "grupując", "grupujac", "najpierw zsumuj"],
             ]),
             solution=(
                 'a) Dołączenie nagłówka do tabeli pozycji rozmnaża wiersz nagłówka przez '
                 'liczbę pozycji — kwota dokumentu jest liczona tyle razy, ile pozycji '
                 '(fan-out).\n'
                 'b) Wykrycie: porównaj `SUM(kwota_dokumentu)` z `SUM(kwota_pozycji)` '
                 'albo policz `COUNT(*)` vs `COUNT(DISTINCT id_dokumentu)` — jeżeli suma '
                 'po joinie jest wielokrotnością sumy z nagłówka, to fan-out.\n'
                 'c) Poprawnie: agreguj na poziomie ziarna (suma pozycji), a kwotę '
                 'nagłówka trzymaj w osobnej tabeli i łącz dopiero po agregacji; albo '
                 'użyj `SUM(DISTINCT ...)` tylko jeśli wiesz, że to bezpieczne.'
             ),
             expect="""Fan-out nagłówka przez pozycje; wykrycie COUNT vs COUNT(DISTINCT); agregacja na ziarnie.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wielokrotn, kilka razy, tyle razy ile pozycji, duplikacj, join, złączeni, zlaczeni, dołączeni, dolaczeni.""")
]


def fill() -> None:
    register(_T)
