"""py-v-gil-i-watki — Python: wątki nie przyspieszają liczenia (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="py-v-gil-i-watki", domain="python", difficulty=4,
             tags=["edge"],
             title="Python: wątki nie przyspieszają liczenia (V)",
             prompt=(
                 "Program liczy sumy w pętli w czterech wątkach (CPython ze standardowym "
                 "GIL-em) i działa tak samo szybko jak w jednym. Wyjaśnij, dlaczego, jaka "
                 "blokada za to odpowiada, i kiedy wątki w Pythonie naprawdę pomagają."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["gil", "global interpreter lock", "globalnej blokad"],
                 ["wątk", "watk", "współbieżn", "wspolbiezn"],
                 ["i/o", "io", "wejścia", "wejscia", "sieci", "dysku", "czekan", "blokując", "blokujac"],
                 ["proces", "multiprocessing", "wieloprocesow"],
                 # F0415: diagnoza dotyczy CPython ze standardowym GIL-em, nie
                 # buildów free-threaded (od 3.13) — zakres trzeba nazwać.
                 # Dług-09: „ze standardowym" jest w prompcie (wyciek 0.6) —
                 # grupa wymaga nazwania alternatywy/wersji, nie echa promptu.
                 ["free-threaded", "free threaded", "bez gila", "no-gil", "nogil",
                  "3.13", "3.14", "od wersji 3", "buildzie free", "buildzie bez"],
             ]),
             solution=(
                 "W CPythonie ze standardowym GIL-em (GLOBAL INTERPRETER LOCK) — czyli nie w "
                 "buildzie free-threaded dostępnym od wersji 3.13 — w danej chwili tylko jeden "
                 "WĄTEK wykonuje kod Pythona, więc cztery wątki liczące w pętli nie robią nic "
                 "równolegle — dzielą jedną blokadę i suma czasu jest ta sama. Wątki pomagają "
                 "przy operacjach WEJŚCIA/WYJŚCIA (I/O): sieć, dysk, czekanie na odpowiedź — GIL "
                 "jest wtedy zwalniany i inne wątki mogą pracować. Do prawdziwego równoległego "
                 "liczenia używa się PROCESÓW (`multiprocessing`), bo każdy ma własny interpreter "
                 "i własny GIL, albo bibliotek, które zwalniają GIL (NumPy)."
             ),
             expect="GIL dopuszcza jeden wątek naraz przy liczeniu; wątki pomagają przy I/O; "
                    "do równoległości użyć procesów (multiprocessing).")
]


def fill() -> None:
    register(_T)
