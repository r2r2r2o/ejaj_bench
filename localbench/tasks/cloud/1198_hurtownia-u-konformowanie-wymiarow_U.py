# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=hurtownia-u-konformowanie-wymiarow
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""hurtownia-u-konformowanie-wymiarow — Hurtownia: wymiary konformowane między hurtowniami (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-u-konformowanie-wymiarow", domain="hurtownia", level=6, tags=["statyczna"],
             title="Hurtownia: wymiary konformowane między hurtowniami (ultra hard)",
             prompt=(
                 "Dwie hurtownie (sprzedaż i obsługa klienta) mają raportować wspólny wskaźnik per "
                 "klient. Jak zapewnić zgodność i co konkretnie musi być wspólne?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["konformow", "conformed", "wspóln", "wspoln", "zgodn"],
                 ["ten sam klucz", "wspólny klucz", "wspolny klucz", "klucz biznesowy", "business key",
                  "ten sam identyfikator", "wspólnego klucza", "wspolnego klucza"],
                 ["atrybut", "definicj", "znaczen", "semantyk"],
                 ["magistral", "bus", "szyna", "wspólny wymiar", "wspolny wymiar", "jeden wymiar"],
                 ["mapowanie", "map", "słownik", "slownik", "tabela przełoż", "tabela przeloze"],
                 ["wersjon", "histori", "scd", "daty obowiązywania", "daty obowiazywania"],
             ]),
             solution=(
                 "Potrzebne są wymiary KONFORMOWANE: jeden wspólny wymiar klienta dzielony przez oba "
                 "strumienie, z tym samym KLUCZEM biznesowym i identyczną DEFINICJĄ atrybutów "
                 "(ta sama semantyka, ta sama historia). W praktyce robi się to magistralą "
                 "(data warehouse bus) — wspólny wymiar. Fakty mogą zachować różne ziarna; "
                 "agregujemy je osobno do wspólnego poziomu porównania. Jeśli źródła mają "
                 "różne identyfikatory, konieczna jest tabela MAPOWANIA do wspólnego klucza. "
                 "Do tego uzgodniona WERSJONOWANIE/SCD, inaczej ta sama osoba ma różne atrybuty "
                 "w obu hurtowniach w tym samym dniu."
             ),
             expect="""Wymiar konformowany: wspólny klucz biznesowy, ta sama definicja i historia (+ mapowanie).

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: magistral, bus, szyna, wspólny wymiar, wspolny wymiar, jeden wymiar.""")
]


def fill() -> None:
    register(_T)
