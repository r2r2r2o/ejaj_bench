"""soap-h-koperta-blad — SOAP: serwer zwraca błąd zamiast danych, a klient nie widzi treści

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have
from localbench.tasks._internal.soap_review import fault_body

_T: list[Task] = [
    Task(key="soap-h-koperta-blad", domain="soap", difficulty=3,
             tags=["edge", "statyczna"],
             title="SOAP: serwer zwraca błąd zamiast danych, a klient nie widzi treści",
             prompt=(
                 "Wywołanie kończy się niepowodzeniem, a biblioteka klienta pokazuje tylko ogólny "
                 "tekst. Wyjaśnij, gdzie w treści odpowiedzi zapisano przyczynę, czym różni się "
                 "ona od niepowodzenia samego połączenia i jak dotrzeć do sedna."
             ),
             max_tokens=600,
             evaluator=fault_body(must_have([
                 ["kopert", "envelope", "cial", "xml"],
                 ["fault"],
                 ["kod", "code", "opis", "reason", "szczegół", "szczegol", "komunikat"],
                 ["nagłów", "naglow", "header", "surow", "status"],
             ])),
             solution=(
                 "Odpowiedź ma KOPERTĘ z NAGŁÓWKIEM i CIAŁEM, a błąd aplikacyjny wraca w "
                 "ciele jako element FAULT z własnym KODEM i OPISEM — inaczej niż błąd "
                 "transportu, np. braku połączenia lub przekroczenia czasu. Sam status HTTP nie "
                 "wystarcza do klasyfikacji: odpowiedź błędu HTTP może zawierać SOAP Fault. "
                 "Biblioteki często pokazują tylko "
                 "ogólny komunikat i gubią szczegóły, więc trzeba PRZECHWYCIĆ SUROWĄ treść "
                 "odpowiedzi i odczytać FAULT: jego KOD i SZCZEGÓŁY. Praktyka: logować pełną "
                 "kopertę błędu po stronie klienta, rozróżniać błąd protokołu (niedostępny "
                 "serwer) od błędu logiki (nieprawidłowe dane) i mapować KODY z kontraktu na "
                 "własne wyjątki. Bez tego diagnostyka kończy się na „nie działa”."
             ),
             expect="Błąd aplikacyjny w ciele jako Fault z kodem i opisem; przechwycić surową odpowiedź i logować kopertę.")
]


def fill() -> None:
    register(_T)
