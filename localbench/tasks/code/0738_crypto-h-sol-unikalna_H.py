"""crypto-h-sol-unikalna — Kryptografia: hasła w bazie łamane hurtowo mimo soli

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="crypto-h-sol-unikalna", domain="kryptografia", difficulty=3,
             tags=["edge", "statyczna"],
             title="Kryptografia: hasła w bazie łamane hurtowo mimo soli",
             prompt=(
                 "Baza haseł ma sól, a mimo to po wycieku większość haseł udało się złamać w "
                 "godzinę. Wyjaśnij, gdzie popełniono błąd, i jak dobierać parametry funkcji "
                 "przetwarzającej hasło."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["wspóln", "wspoln", "jedna sól", "ta sama sól", "stała sól", "stala sol", "globaln"],
                 ["unikaln", "osobn", "per użytkownik", "per uzytkownik", "losow", "przypadkow"],
                 ["wolna", "kosztown", "iteracj", "round", "obciążen", "obciazen", "pamięci", "pamieci", "czas"],
                 ["ardzo szybk", "sha256", "sha-256", "md5", "szybk", "ogóln", "ogoln", "jednym przebiegu"],
             ]),
             solution=(
                 "Błąd to WSPÓLNA sól (albo stała w kodzie): przy jednej soli dla wszystkich "
                 "atakujący liczy raz i porównuje z całą bazą — sól przestaje chronić. Sól musi "
                 "być UNIKALNA i LOSOWA dla każdego wpisu, zapisana obok skrótu. Drugi błąd: "
                 "użyto SZYBKIEJ funkcji ogólnego przeznaczenia, projektowanej pod "
                 "przepustowość — a właśnie szybkość jest tym, co napastnik wykorzystuje. "
                 "Właściwe są funkcje celowo WOLNE i KOSZTOWNE: liczba ITERACJI, zużycie PAMIĘCI "
                 "i CZAS dobrane tak, by jedno sprawdzenie trwało dziesiąte części sekundy na "
                 "twoim sprzęcie; parametry zapisuje się razem z hashem i podnosi co kilka lat. "
                 "Do tego klucz pieprzu (pepper) trzymany poza bazą, żeby wyciek samej bazy nie "
                 "wystarczał."
             ),
             expect="Wspólna sól niweluje ochronę; sól unikalna i losowa, funkcja wolna, kosztowna, z jawnymi parametrami.")
]


def fill() -> None:
    register(_T)
