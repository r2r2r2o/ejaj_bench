"""yaml-v-listy-wcięcia — YAML: lista w mapie i mapa w liście (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="yaml-v-listy-wcięcia", domain="yaml", difficulty=4, tags=["statyczna"],
             title="YAML: lista w mapie i mapa w liście (very hard)",
             prompt=(
                 "Konfiguracja ma listę obiektów, z których każdy ma własną listę. Plik się "
                 "wczytuje, ale struktura jest inna niż oczekiwano. Jak czytać i pisać takie "
                 "zagnieżdżenia, żeby nie było pomyłek?"
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["myślnik", "myslnik", "kresk", "- ", "dash"],
                 ["dwukrop", "klucz", "map"],
                 ["wcięcie", "wciecie", "indent", "spacj", "kolumn"],
                 ["ten sam poziom", "tej samej kolumnie", "równo", "rowno", "wyrównan"],
                 ["spacje", "spacji", "nie tabulator", "bez tabulator"],
             ]),
             solution=(
                 "Reguła: MYŚLNIK otwiera element listy, a DWUKROPEK — klucz mapy. Elementy tej "
                 "samej listy muszą zaczynać się w TEJ SAMEJ KOLUMNIE (to samo WCIĘCIE). Klucz "
                 "zagnieżdżonej listy piszemy na tym samym poziomie co inne klucze obiektu, a jej "
                 "elementy wchodzą o dodatkowe WCIĘCIE. Wcięcie robią wyłącznie SPACJE — tabulator "
                 "jest błędem składni."
             ),
             expect="Myślnik = element listy, dwukropek = klucz; równa kolumna, tylko spacje.")
]


def fill() -> None:
    register(_T)
