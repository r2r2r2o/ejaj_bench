"""windbg-u-warsztat-analizy — WinDbg: zespół nie umie analizować zrzutów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="windbg-u-warsztat-analizy", domain="windbg", difficulty=5,
             tags=["statyczna"],
             title="WinDbg: zespół nie umie analizować zrzutów",
             prompt=(
                 "Zespół dostaje zrzuty, ale analiza kończy się na pierwszych komendach i "
                 "zgadywaniu. Opisz, jak zbudować powtarzalny proces analizy i czego w nim nie "
                 "może zabraknąć."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["procedur", "powtarzaln", "krok", "scenariusz", "lista", "notatk"],
                 ["symbol", "ścieżk", "sciez", "konfiguracj", "skrypt", "startow"],
                 ["hipotez", "potwierdz", "zapis", "wniosk", "dowod", "weryfikacj"],
                 ["zespoł", "zespol", "wiedzy", "szkolen", "przekazywan", "wspóln", "wspoln", "baza"],
                 ["regresj", "zapobiec", "poprawk", "przyczyn", "przyczyna", "napraw"],
             ]),
             solution=(
                 "Zbudować PROCEDURĘ: KROK po kroku lista czynności od zabezpieczenia zrzutu, "
                 "przez KONFIGURACJĘ SYMBOLI i ŚCIEŻEK (na starcie, w SKRYPCIE, żeby nie zależało "
                 "od pamięci operatora), pierwsze komendy, po zapis HIPOTEZ i ich POTWIERDZENIE "
                 "dowodami ze zrzutu. Wymagane elementy procesu: (1) notatka z każdą analizą — co "
                 "sprawdzono i jaki był wniosek, żeby nie powtarzać pracy; (2) WSPÓLNA baza "
                 "wiedzy o znanych objawach i rozwiązaniach; (3) SZKOLENIE i PRZEKAZYWANIE wiedzy "
                 "w ZESPOLE (jedna osoba, która „wszystko wie”, jest wąskim gardłem); (4) "
                 "domykanie pętli: PRZYCZYNA → POPRAWKA → sposób wykrycia REGRESJI, bo bez tego "
                 "ten sam problem wraca. Wniosek: jakość analizy to rezultat procesu i nawyków, "
                 "nie talentu; a najgorszym wynikiem jest „chyba to”, niepoparte dowodem."
             ),
             expect="Powtarzalna procedura z konfiguracją symboli, notatki i hipotezy z dowodami, wspólna baza wiedzy, domykanie poprawką.")
]


def fill() -> None:
    register(_T)
