"""anom-u-szum-zygzak — Anomalie: skok, którego nie ma w danych (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="anom-u-szum-zygzak", domain="anomalie", difficulty=5,
             tags=["edge"],
             title="Anomalie: skok, którego nie ma w danych (U)",
             prompt=(
                 "Szereg pomiarów: 10,0; 10,1; 14,8; 10,2; 10,1; 10,3; 10,2. Jedna wartość "
                 "odstaje. Naiwne rozwiązanie wyrzuca ją jako błąd pomiaru. Wyjaśnij, dlaczego "
                 "to może być zła decyzja, jak odróżnić pojedynczy skok od prawdziwego zdarzenia, "
                 "i co zrobić, gdy takie wartości powtarzają się w seriach."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["szum", "zakłóc", "zakloc", "artefakt", "błędem pomiaru", "bledem pomiaru"],
                 ["prawdziw", "rzeczywist", "zdarzen", "impuls", "iskrzen", "przepięc", "przepiec"],
                 ["kontekst", "domen", "dziedzin", "sens fizyczn", "sens"] ,
                 ["hampel", "median", "odporn", "robust", "filtr"],
                 ["nie usuwa", "nie usuwaj", "nie wyrzuc", "zachowaj", "adnotacj", "zbadaj"],
             ]),
             solution=(
                 "Wyrzucenie wartości 14,8 „bo odstaje” jest ryzykowne: POJEDYNCZY skok może "
                 "być (a) SZUMEM czy ZAKŁÓCENIEM, ale też (b) prawdziwym, krótkim ZDARZENIEM "
                 "(iskrzenie, impuls, chwilowy przeciążenie). Same dane nie rozstrzygają tego "
                 "bez KONTEKSTU — liczby nie wiedzą, czy mierzą temperaturę pokoju, czy prąd "
                 "silnika. Rozróżnienie: skok izolowany, po którym seria wraca do poziomu, to "
                 "najczęściej artefakt; prawdziwe zdarzenie zostawia ślad w SENSIE domenowym "
                 "(kolejne pomiary też drgną) i bywa, że powtarza się w SERII kolejnych próbek "
                 "albo w innych kanałach. Postępowanie: NIE USUWAJ po cichu — ZBADaj, "
                 "SPRAWDŹ kontekst i ZACHOWAJ wartość z adnotacją; przy powtarzających się "
                 "skokach w seriach stosuje się model odporny (mediana, filtr Hampela) zamiast "
                 "obcinania punktów, bo usuwanie ich zmienia rozkład i zaniża wariancję."
             ),
             expect="Pojedynczy skok może być szumem albo prawdziwym zdarzeniem — decyduje "
                    "kontekst; nie usuwać po cichu, badać, przy seriach model odporny.")
]


def fill() -> None:
    register(_T)
