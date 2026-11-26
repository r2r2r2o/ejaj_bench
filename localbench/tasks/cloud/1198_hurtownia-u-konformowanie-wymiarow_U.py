"""hurtownia-u-konformowanie-wymiarow — Hurtownia: wymiary konformowane między hurtowniami (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="hurtownia-u-konformowanie-wymiarow", domain="hurtownia", difficulty=5, tags=["statyczna"],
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
             expect="Wymiar konformowany: wspólny klucz biznesowy, ta sama definicja i historia (+ mapowanie).")
]


def fill() -> None:
    register(_T)
