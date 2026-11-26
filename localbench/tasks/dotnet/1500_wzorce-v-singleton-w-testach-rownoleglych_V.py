"""wzorce-v-singleton-w-testach-rownoleglych — Wzorce: testy przechodzą pojedynczo, padają razem (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-v-singleton-w-testach-rownoleglych", domain="wzorce",
             difficulty=4,
             title="Wzorce: testy przechodzą pojedynczo, padają razem (V)",
             prompt=(
                 "Testy jednostkowe przechodzą, gdy uruchamiam je pojedynczo, a w całym pakiecie "
                 "kilka z nich pada w losowych miejscach. Kod produkcyjny używa singletonu do "
                 "konfiguracji i klienta HTTP. Wyjaśnij mechanizm i podaj poprawkę, która nie "
                 "polega na wyłączeniu równoległości."
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["stan", "stanu", "stanem", "współdzielon", "wspoldzielon", "globaln"],
                 ["kolejnoś", "kolejnosc", "kolejnosc", "kolejności", "porzadek", "porządek"],
                 ["zanieczyszcz", "przeciek", "przenikanie", "wpływ jednego", "cudzy ślad",
                  "cudzy slad", "ślad", "slad"],
                 ["wstrzykiwan", "wstrzykiw", "wstrzykni", "dependency injection", "fabryk"],
                 ["izolacj", "niezależn", "niezalezn", "nowa instancj", "śwież", "swiez"],
             ]),
             solution=(
                 "Singleton to jeden WSPÓŁDZIELONY obiekt na cały proces, więc jego STAN jest "
                 "wspólny dla wszystkich testów uruchomionych w tym samym procesie. Gdy testy "
                 "idą razem (i równolegle), jeden zostawia w singielonie konfigurację, licznik "
                 "albo podszytą odpowiedź HTTP, a następny czyta cudzy ślad — wynik zależy od "
                 "KOLEJNOŚCI i od czasu, dlatego błędy są losowe i niepowtarzalne. Po uruchomieniu "
                 "osobno każde testy widzą czysty stan i przechodzą. To nie problem testów, "
                 "tylko dowód, że kod ma ukrytą zależność od globalnego STANU. Poprawka: "
                 "odwrócić zależność — WSTRZYKIWAĆ zależność (konstruktor, parametr, fabryka) i "
                 "pozwolić, żeby każdy test zrobił sobie ŚWIEŻĄ instancję; wtedy nie ma stanu "
                 "wspólnego, a testy są NIEZALEŻNE. Jeśli singleton musi zostać, dać mu metodę "
                 "resetującą stan na potrzeby testów (i wywoływać ją w fixture), ale to "
                 "obejście — prawdziwym rozwiązaniem jest IZOLACJA przez wstrzykiwanie. Wyłączanie "
                 "równoległości chowa problem, którego źródłem jest projekt: kod, który działa "
                 "tylko przy jednym kliencie naraz, nie jest gotowy na produkcję."
             ),
             expect="Współdzielony stan singletona + kolejność testów = zależność. Wstrzykiwanie "
                    "zależności i świeża instancja na test.")
]


def fill() -> None:
    register(_T)
