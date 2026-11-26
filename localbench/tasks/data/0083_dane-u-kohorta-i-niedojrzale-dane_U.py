"""dane-u-kohorta-i-niedojrzale-dane — Dane: nowa kohorta wygląda lepiej, bo jest młodsza (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="dane-u-kohorta-i-niedojrzale-dane", domain="dane",
             difficulty=5,
             title="Dane: nowa kohorta wygląda lepiej, bo jest młodsza (U)",
             prompt=(
                 "Firma porównuje retencję użytkowników z dwóch kohort: stara (zarejestrowani "
                 "rok temu) ma 40%, nowa (zarejestrowani miesiąc temu) ma 25%. Zespół ogłasza "
                 "regresję produktu. Analityk twierdzi, że porównanie jest nieprawidłowe i że "
                 "nowa kohorta może być nawet lepsza. Jak to możliwe i co policzyć, żeby "
                 "porównanie miało sens?"
             ),
             max_tokens=1100,
             evaluator=must_have([
                 ["okres", "oknie", "okno", "przedzial", "przedział", "horyzont"],
                 ["ten sam", "takim samym", "tej samej", "tego samego", "porównywaln", "porownywaln"],
                 ["dniu 30", "dniu 7", "dzień 30", "dzień 7", "30 dni", "7 dni"],
                 ["aktywn", "aktywni", "wracaj", "powracaj", "wrócił", "wrocil"],
                 ["zapadaln", "dojrzew", "niedojrza", "niedojrzale", "pełny okres", "pelny okres"],
             ]),
             solution=(
                 "Porównanie zestawia RÓŻNE OKRESY obserwacji, więc liczby mierzą co innego. "
                 "Stara kohorta ma za sobą CAŁY ROK, a nowa — miesiąc; „retencja 40% vs 25%” "
                 "najprawdopodobniej oznacza „odsetek, który był aktywny w danym OKNIE”, a okno "
                 "dla nowej kohorty obejmuje trudniejsze miesiące (np. pierwszy miesiąc po "
                 "rejestracji, gdy odpada najwięcej osób), podczas gdy dla starej liczy się "
                 "zupełnie inny przedział. Żeby porównanie miało sens, trzeba zestawić TEN SAM "
                 "HORYZONT: retencję w DNIU 1, DNIU 7 i DNIU 30 od rejestracji — czyli krzywe "
                 "przeżycia wyrównane względem wieku kohorty. Dopiero wtedy widać, czy nowa "
                 "kohorta jest gorsza: jeśli w dniu 30 ma 25%, a stara miała w dniu 30 np. 20%, "
                 "to nowa jest LEPSZA, choć jej „retencja roczna” jeszcze nie istnieje. Drugi "
                 "problem to NIEDOJRZAŁE dane: dla nowej kohorty po prostu nie ma jeszcze "
                 "obserwacji z długich okresów, więc każda miara wymagająca roku jest z definicji "
                 "nieporównywalna. Poprawna praktyka: liczyć retencję jako funkcję wieku kohorty "
                 "(ZAPADALNOŚĆ), porównywać w tych samych punktach czasu i nigdy nie zestawiać "
                 "kohort o różnym wieku na jednej osi bez wyrównania."
             ),
             expect="Porównanie kohort o różnym wieku i oknie; liczyć retencję w tych samych "
                    "punktach (dzień 1/7/30) — zapadalność, nie surowe odsetki.")
]


def fill() -> None:
    register(_T)
