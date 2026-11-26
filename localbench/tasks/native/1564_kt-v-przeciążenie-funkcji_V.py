"""kt-v-przeciążenie-funkcji — Kotlin: wywołanie trafia w nieoczekiwaną wersję funkcji

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kt-v-przeciążenie-funkcji", domain="kotlin", difficulty=4,
             title="Kotlin: wywołanie trafia w nieoczekiwaną wersję funkcji",
             prompt=(
                 "Masz dwie wersje funkcji przyjmującej różne typy, a wywołanie z wartością "
                 "liczbową trafia w wersję, której się nie spodziewano. Wyjaśnij regułę wyboru "
                 "i jak pisać kod odporny na takie niespodzianki."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["przeciążen", "przeciazen", "overload", "sygnatur", "liczba parametr"],
                 ["statyczn", "kompilacj", "typ zadeklarowan", "typ zmiennej", "nie wartość", "nie wartosc"],
                 ["najbardziej szczegółow", "najbardziej szczegolow", "najlepiej dopasowan", "bliższ", "blizs", "dokładniejsz", "dokladniejsz"],
                 ["jawn", "rzutowan", "nazwa parametru", "konwersj", "unikaj przeciążeń", "unikaj przeciazen", "jedna funkcj"],
             ]),
             solution=(
                 "Wybór przeciążenia jest STATYCZNY: decyduje TYP ZADEKLAROWANY zmiennej w "
                 "chwili KOMPILACJI, nie rzeczywista wartość. Gdy pasuje kilka wersji, "
                 "kompilator bierze NAJLEPIEJ DOPASOWANĄ (najbardziej szczegółową), a przy "
                 "typach liczbowych dochodzi jeszcze konwersja — i wynik bywa zaskakujący. "
                 "Dlatego kod odporny: używać JAWNYCH RZUTOWAŃ albo argumentów NAZWANYCH, "
                 "unikać przeciążeń różniących się tylko typem liczbowym, a zamiast tego "
                 "stosować JEDNĄ funkcję z parametrem albo typami domenowymi. Uwaga: przy "
                 "wywołaniu przez referencję do funkcji o typie ogólnym wybór też jest "
                 "statyczny, więc „sprytne” uogólnienie potrafi wybrać niewłaściwą gałąź."
             ),
             expect="Wybór statyczny po zadeklarowanym typie; najbardziej szczegółowa wersja. Jawne rzutowania, jedna funkcja.")
]


def fill() -> None:
    register(_T)
