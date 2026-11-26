"""kod-h-idempotentny-klucz — Kod: idempotentny klucz żądania (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='kod-h-idempotentny-klucz', domain='kod', difficulty=3, tags=["edge"],
             title='Kod: idempotentny klucz żądania (H)',
             prompt='Dwa identyczne żądania HTTP wysłano równocześnie i powstały dwa zamówienia. Jaki mechanizm ma to zatrzymać po stronie serwera i dlaczego sam warunek „sprawdź, czy istnieje” nie wystarcza?',
             max_tokens=900,
             evaluator=must_have([
                 ['klucz idempotentno', 'idempotency', 'idempotent'],
                 ['wyścig', 'równolegle', 'rownolegle', 'atomow', 'transakcj'],
                 ['unikaln', 'unique', 'ograniczeni', 'constraint', 'indeks'],
                 ['zapamiętan', 'ten sam wynik', 'odpowiedź z cache', 'odpowiedz z cache'],
             ]),
             solution='Potrzebny jest KLUCZ IDEMPOTENTNOŚCI: klient nadaje żądaniu własny identyfikator, a serwer zapisuje wynik pod tym kluczem i przy powtórzeniu zwraca ZAPAMIĘTANĄ ODPOWIEDŹ, nie tworząc nowej encji. Samo „sprawdź, czy istnieje” nie wystarcza, bo między sprawdzeniem a zapisem jest okno WYŚCIGU — dwa równoległe żądania oba zobaczą „nie ma”, oba utworzą zamówienie. Rozwiązanie: UNIKALNY OGRANICZNIK (indeks) na kluczu w bazie, a zapis w JEDNEJ transakcji/operacji ATOMOWEJ: drugie żądanie dostaje błąd naruszenia ograniczenia i wtedy czyta istniejący rekord. Klucz musi być nadany przez KLIENTA (losowy UUID albo hash treści), bo serwer nie odróżni intencjonalnego powtórzenia od pomyłki. Warto też ustalić czas życia klucza i zakres (per użytkownik).',
             expect='Klucz idempotentności + unikalny ogranicznik w bazie w jednej transakcji; „sprawdź, czy istnieje” ma wyścig między odczytem a zapisem.')
]


def fill() -> None:
    register(_T)
