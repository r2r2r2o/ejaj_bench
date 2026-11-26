"""pl-v-imieslow — Polski: imiesłów a podmiot (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="pl-v-imieslow", domain="polski", difficulty=4, tags=["statyczna"],
             title="Polski: imiesłów a podmiot (very hard)",
             prompt=(
                 "Zdanie: „Idąc do sklepu, zaczęło padać.”\n"
                 "a) Nazwij błąd konstrukcyjny i wyjaśnij, na czym polega.\n"
                 "b) Jak nazywa się konstrukcja, w której taki imiesłów jest poprawny?\n"
                 "c) Popraw zdanie dwoma sposobami."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["oderwan", "niedozwolon", "nie ma wspólnego", "nie ma wspolnego"],
                 ["wykonawc", "ten sam", "to samo"],
                 ["równoważnik", "rownowaznik"],
                 ["kiedy szedł", "kiedy szedlem", "szedłem do sklepu", "szedlem do sklepu",
                  "zauważyłem", "zauwazylem"],
                 ["zaczęło padać", "zaczelo padac", "padać", "padac"],
             ]),
             solution=(
                 'a) To błąd oderwania podmiotu: imiesłów współczesny („idąc”) musi '
                 'odnosić się do tego samego wykonawcy co zdanie główne, a wykonawcą '
                 '„zaczęło padać” jest deszcz — więc wychodzi, że deszcz idzie do sklepu.\n'
                 'b) Konstrukcja, w której imiesłów jest poprawny, to imiesłowowy '
                 'równoważnik zdania — dopuszczalny, gdy obie czynności ma ten sam podmiot.\n'
                 'c) Poprawki: „Kiedy szedłem do sklepu, zaczęło padać” albo '
                 '„Idąc do sklepu, zauważyłem, że zaczęło padać”.'
             ),
             expect="Oderwanie podmiotu; imiesłowowy równoważnik zdania; popraw przez zdanie podrzędne.")
]


def fill() -> None:
    register(_T)
