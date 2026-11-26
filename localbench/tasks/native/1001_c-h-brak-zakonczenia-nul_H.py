"""c-h-brak-zakonczenia-nul — C: napis bez zakończenia NUL wypisuje śmieci (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="c-h-brak-zakonczenia-nul", domain="c",
             difficulty=3, tags=["edge"],
             title="C: napis bez zakończenia NUL wypisuje śmieci (H)",
             prompt=(
                 "Program: `char buf[5]; memcpy(buf, \"hello\", 5); printf(\"%s\", buf);` "
                 "wypisuje „hello” i jeszcze kilka przypadkowych znaków. Rozmiar jest przecież "
                 "poprawny — pięć liter i pięć bajtów. Wyjaśnij, co poszło nie tak i jak to "
                 "naprawić."
             ),
             max_tokens=900,
             # F0424: pięć bajtów to nie napis — wypisanie blokiem bajtów (fwrite
             # z jawną liczbą) jest pełnoprawną naprawą obok terminowanego napisu.
             evaluator=must_have([
                 ["zakończeni", "zakonczeni", "terminator", "null", "nul", "\\0"],
                 ["6 bajt", "6 bajtów", "5 + 1", "pięć bajtów plus", "o jeden większ",
                  "fwrite", "jawnej liczby", "jawna liczba", "jawną liczb", "z długością",
                  "z dlugoscia", "liczbą bajtów", "liczba bajtow"],
                 ["poza bufor", "za bufor", "poza granic", "czyta dalej", "nie wie, gdzie",
                  "nie zna końca", "nie zna konca"],
                 ["strncpy", "snprintf", "buf[4]", "buf\\[4\\]", "= 0", "= '\\\\0'", "fwrite"],
                 ["długoś", "dlugos", "strlen", "liczbę znak", "liczbe znak"],
             ]),
             solution=(
                 "W C napis to ciąg znaków ZAKOŃCZONY bajtem zerowym, a nie tylko ciąg znaków. "
                 "Tablica `char buf[5]` pomieści pięć znaków, ale na TERMINATOR (NUL, bajt "
                 "`\\0`) nie ma już miejsca — `memcpy` skopiował 5 bajtów i tyle, bez zera. "
                 "`printf` z `%s` nie zna DŁUGOŚCI bufora: wypisuje kolejne znaki, dopóki nie "
                 "trafi na bajt zerowy, więc CZYTA DALEJ POZA BUFOR, dopóki takiego bajtu nie "
                 "znajdzie (albo nie zginie). Stąd ogon „przypadkowych znaków” i możliwy "
                 "crash. Poprawki: (1) zarezerwować miejsce na terminator — `char buf[6]` i "
                 "kopiować napis z zerem, (2) użyć `snprintf(buf, sizeof buf, \"%.4s\", źródło)`, "
                 "które zawsze kończy napis i nie przepełnia bufora, albo `strncpy` z jawnym "
                 "`buf[sizeof buf - 1] = 0;`, (3) jeśli bufor ma nie być napisem, tylko blokiem "
                 "bajtów, to wypisywać go przez `fwrite` z jawną LICZBĄ ZNAKÓW, a nie `%s`. "
                 "Zasada: rozmiar tablicy musi być o jeden większy niż najdłuższy napis; "
                 "`sizeof` liczy bajty, a nie znaki napisu — i to jest źródło pomyłki."
             ),
             expect="Brak terminatora NUL: printf czyta poza bufor. Potrzeba miejsca na \\0 lub "
                    "snprintf z jawną długością.")
]


def fill() -> None:
    register(_T)
