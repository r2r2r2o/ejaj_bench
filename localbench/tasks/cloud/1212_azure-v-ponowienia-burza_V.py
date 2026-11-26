"""azure-v-ponowienia-burza — Azure: ponowienia zalewają usługę po chwilowym spadku

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="azure-v-ponowienia-burza", domain="azure", difficulty=4,
             tags=["statyczna"],
             title="Azure: ponowienia zalewają usługę po chwilowym spadku",
             prompt=(
                 "Po kilkusekundowym spadku dostępności usługa w chmurze dostaje wielokrotnie "
                 "więcej żądań niż przed awarią i przewraca się ponownie. Wyjaśnij mechanizm "
                 "i podaj środki po stronie klienta oraz bramy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["ponowie", "retry", "prób", "prob", "powtórz", "powtorz"],
                 ["wykładnicz", "wykladnicz", "exponential", "backoff", "odsunięc", "losow", "jitter"],
                 ["równolegle", "zbieżn", "zbiezn", "wszystkie naraz", "thundering", "synchronicz"],
                 ["bezpieczeństwie", "limit", "ogranicz", "circuit", "bezpiecznik", "przepustowoś", "przepustowosc"],
                 ["kolejk", "bufor", "obciążeni", "obciazeni", "odciąż", "odciaz"],
             ]),
             solution=(
                 "To BURZA PONOWIEŃ: wszyscy klienci dostali błąd w tej samej chwili i wszyscy "
                 "POWTARZAJĄ żądanie RÓWNOLEGLE, więc obciążenie po awarii jest większe niż "
                 "przed nią — typowe zjawisko zbieżności (thundering herd). Środki po stronie "
                 "klienta: WYKŁADNICZY BACKOFF z LOSOWYM odchyleniem (jitter), ograniczona "
                 "liczba prób i LIMIT równoległości. Po stronie bramy: BEZPIECZNIK (circuit "
                 "breaker), który szybko odrzuca ruch w czasie awarii, oraz KOLEJKA/BUFOR "
                 "odciążający usługę i wyrównujący szczyt. Bez jittera nawet backoff nie "
                 "pomaga, bo klienci zsynchronizują się w kolejnych próbach."
             ),
             expect="Burza ponowień; backoff z jitterem, limit równoległości, bezpiecznik i kolejka.")
]


def fill() -> None:
    register(_T)
