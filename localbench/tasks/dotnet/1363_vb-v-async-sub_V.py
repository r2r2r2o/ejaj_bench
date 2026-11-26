"""vb-v-async-sub — VB.NET: Async Sub i pożarte wyjątki

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-v-async-sub", domain="vbnet", tags=["statyczna"], difficulty=4,
             title="VB.NET: Async Sub i pożarte wyjątki",
             prompt=(
                 "Procedura obsługi zdarzenia jest asynchroniczna, a wyjątek z niej nie dochodzi do "
                 "bloku przechwytującego w kodzie wywołującym. Wyjaśnij i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["asynchroniczn"],
                 ["unhandled", "nieobsłużon", "zabije proces", "crash"],
                 ["async function", "async task", "zwracaj"],
                 ["try", "catch", "obsłuż wewnątrz"],
                 ["wyjątek", "exception"],
             ]),
             solution='Procedura `Async Sub` jest asynchroniczna, ale nie zwraca niczego do obserwacji — nie ma obiektu zadania, na którym można by `Await` i złapać wyjątek. Wyjątek poleci więc jako UNHANDLED do pętli komunikatów i ZABIJE PROCES, zamiast trafić do `Try` w kodzie wywołującym. Poprawka: używać `Async Function ... As Task` wszędzie, gdzie to możliwe, i `Await`ować wywołanie. W procedurze obsługi zdarzenia, gdzie VB wymusza sygnaturę, trzeba mieć wewnętrzny `Try/Catch` obejmujący całe ciało — inaczej wyjątek z `Await` ucieka poza metodę jako nieobsłużony.',
             expect="Async Sub nie ma Task, więc wyjątek leci jako unhandled; Async Function/Task.")
]


def fill() -> None:
    register(_T)
