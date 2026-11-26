"""grpc-v-deadline-przez-posrednika — gRPC: termin nie jest przekazywany dalej (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='grpc-v-deadline-przez-posrednika', domain='grpc',
             difficulty=4,
             tags=['statyczna'],
             title='gRPC: termin nie jest przekazywany dalej (V)',
             prompt='Klient ustawia termin żądania, ale usługa pośrednia czeka dłużej, niż klient czeka. Klient dostaje błąd, a serwer kończy pracę bez odbiorcy. Co jest nie tak?',
             max_tokens=950,
             evaluator=must_have([
                 ['deadline', 'termin'],
                 ['propagacj', 'przekaz', 'przekazuj', 'przekazania'],
                 ['kontekst', 'context'],
                 ['anulow', 'cancel', 'przerwan'],
             ]),
             solution='Termin (DEADLINE) jest częścią KONTEKSTU wywołania i musi być PRZEKAZANY do kolejnych wywołań. Jeśli usługa pośrednia tworzy nowy kontekst bez terminu, jej wywołanie do zaplecza nie ma ograniczenia i trwa dłużej niż czeka klient — ten dostaje błąd przekroczenia, a zaplecze pracuje dalej bez odbiorcy, marnując zasoby. Poprawnie: przekazywać kontekst przychodzący (albo jego termin) do wywołań wychodzących, wtedy ANULOWANIE i przekroczenie terminu rozchodzą się po całym łańcuchu. Drugi błąd to ignorowanie sygnału anulowania w długich pętlach — trzeba sprawdzać stan kontekstu. Termin powinien być krótszy po każdej stronie, żeby zapas czasu wystarczył na odpowiedź.',
             expect='Termin (DEADLINE) jest częścią KONTEKSTU wywołania i musi być PRZEKAZANY do kolejnych wywołań.')
]


def fill() -> None:
    register(_T)
