"""ds-v-lokalnosc-pamieci — Struktury: lista wskaźnikowa przegrywa z prostą tablicą

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ds-v-lokalnosc-pamieci", domain="struktury_danych", difficulty=4,
             tags=["statyczna"],
             title="Struktury: lista wskaźnikowa przegrywa z prostą tablicą",
             prompt=(
                 "Dwie implementacje robią to samo, a jedna jest kilka razy szybsza przy tych "
                 "samych operacjach i tym samym rozmiarze danych. Wyjaśnij, co decyduje o różnicy, "
                 "i kiedy wybór mniej oczywisty staje się lepszy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["pamięc podręczn", "pamiec podreczn", "cache", "lokalnośc", "lokalnosc", "ciągłośc", "ciaglosc"],
                 ["tablic", "ciągł", "ciagl", "obok siebie", "zwart"],
                 ["wskaźnik", "wskaznik", "wskazują", "wskazuja", "skok", "rozproszon", "rozproszon"],
                 ["przejści", "przejsc", "iteracj", "sekwencyjn", "dodawan", "na koniec", "wstawian", "usuwanie"],
             ]),
             solution=(
                 "Różnicę robi PAMIĘĆ PODRĘCZNA: TABLICA trzyma elementy CIĄGŁE (obok siebie), "
                 "więc PRZEJŚCIE czyta je SEKWENCYJNIE i procesor wczytuje duże bloki z góry — "
                 "działa LOKALNOŚĆ. Lista WSKAŹNIKOWA rozrzuca elementy po stercie: każde "
                 "przejście to SKOK w nieznane miejsce i oczekiwanie na pamięć, co przy dużych "
                 "zbiorach dominuje nad czasem samego porównania. Wybór mniej oczywisty staje "
                 "się lepszy, gdy operacje to WSTAWIANIE i USUWANIE w środku albo na początku "
                 "oraz łączenie fragmentów — wtedy lista unika DODAWANIA na koniec i przenoszenia "
                 "całych bloków. Wniosek: asymptotyczne koszty bywają równe, a o wyniku decyduje "
                 "wzorzec dostępu do pamięci."
             ),
             expect="Lokalność pamięci podręcznej: ciągła tablica czytana sekwencyjnie; lista wygrywa przy wstawianiu w środku.")
]


def fill() -> None:
    register(_T)
