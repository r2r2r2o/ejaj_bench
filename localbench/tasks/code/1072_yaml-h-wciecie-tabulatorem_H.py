"""yaml-h-wciecie-tabulatorem — YAML: tabulator a wcięcie (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='yaml-h-wciecie-tabulatorem', domain='yaml', difficulty=3, tags=["edge"],
             title='YAML: tabulator a wcięcie (H)',
             prompt='Plik YAML z wcięciem tabulatorem nie parsuje się, choć w edytorze wygląda poprawnie. Dlaczego i jaka jest reguła?',
             max_tokens=900,
             evaluator=must_have([
                 ['znak tabulatora', 'tylko spacji', 'wyłącznie spacji', 'wylacznie spacji', 'tabów', 'tabow'],
                 ['spacj', 'spacja'],
                 ['yamllint', 'specyfikacja mówi', 'specyfikacja mowi', 'nie wolno używać', 'specyfikacja yaml', 'parser odrzuca'],
                 ['nie wolno', 'niedozwolon', 'błąd', 'blad', 'zakaz', 'zabrania', 'odrzuca'],
             ]),
             solution="W YAML do WCIĘĆ wolno używać WYŁĄCZNIE SPACJI — znak TABULATORA jest niedozwolony w roli wcięcia (specyfikacja mówi o spacjach, a parsery zgłaszają błąd typu „found character '\\t' that cannot start any token”). W edytorze tabulator wygląda jak kilka spacji, stąd złudzenie poprawności. Reguła: ustal liczbę spacji (najczęściej 2 lub 4) i trzymaj się jej w całym pliku; w edytorze włącz zamianę tabulatora na spacje i pokazywanie białych znaków. Dodatkowa pułapka: w BLOKACH tekstowych (| i >) tabulator jest już treścią, ale wcięcie bloku nadal musi być spacjami. Narzędzia: yamllint wskaże dokładną linię i kolumnę. Podobny problem dotyczy mieszania 2 i 4 spacji w różnych częściach pliku — parser tego nie zgłosi, ale struktura będzie inna, niż wygląda.",
             expect='YAML dopuszcza w wcięciach tylko spacje — tabulator jest błędem składni, mimo że w edytorze wygląda jak wcięcie. Ustal liczbę spacji i sprawdzaj yamllint.')
]


def fill() -> None:
    register(_T)
