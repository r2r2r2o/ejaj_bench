"""kod-v-kolejka-i-ponowienia — Kod: to samo zadanie wykonane trzy razy (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="kod-v-kolejka-i-ponowienia", domain="kod",
             difficulty=4,
             title="Kod: to samo zadanie wykonane trzy razy (V)",
             prompt=(
                 "Zadania pobierane z kolejki mają politykę ponawiania: przy błędzie wracają do "
                 "kolejki z opóźnieniem, maksymalnie trzy próby. Zdarza się, że odbiorca "
                 "przetworzył wiadomość, ale nie zdążył jej potwierdzić, więc trafia do niego "
                 "ponownie. Efekt: e-mail wysłany trzy razy. Nie ma błędu w kodzie wysyłki. Co "
                 "trzeba zmienić i gdzie?"
             ),
             max_tokens=1000,
             evaluator=must_have([
                 ["potwierdzen", "potwierdz", "ack", "potwierdza"],
                 ["at-least-once", "co najmniej raz", "przynajmniej raz", "dokładnie raz",
                  "dokladnie raz", "at least once"],
                 ["idempotenc", "idempotentn", "idempotencji", "klucz"],
                 ["przed wysyłką", "przed wysylka", "zapisz stan", "oznacz jako przetworzon",
                  "znacznik przetworzen", "znacznik przetworzen"],
                 ["deduplikacj", "dedup", "nie wysyłaj ponownie", "nie wysylaj ponownie",
                  "sprawdź, czy już", "sprawdz, czy juz"],
             ]),
             solution=(
                 "Kolejka daje gwarancję CO NAJMNIEJ RAZ (at-least-once), a nie dokładnie raz: "
                 "jeśli odbiorca przetworzy wiadomość i padnie PRZED POTWIERDZENIEM (ACK), "
                 "broker uzna ją za nieprzetworzoną i dostarczy ponownie. To nie błąd, tylko "
                 "kontrakt. Rozwiązanie musi więc być po stronie odbiorcy i opierać się na "
                 "IDEMPOTENCJI: przed wykonaniem akcji zapisać znacznik PRZETWORZENIA pod "
                 "unikalnym KLUCZEM wiadomości i sprawdzać go przy każdej próbie — jeśli "
                 "znacznik istnieje, potwierdzić i pominąć. Ważne: znacznik musi być zapisany "
                 "RAZEM z efektem akcji (ta sama transakcja albo wzorzec outbox), inaczej "
                 "powstaje to samo okno między wysyłką a zapisem. Alternatywy: (1) broker z "
                 "deduplikacją po kluczu (np. kolejka z oknem deduplikacji), (2) wysyłka przez "
                 "usługę, która przyjmuje klucz IDEMPOTENCJI i sama odrzuca duplikaty, (3) "
                 "potwierdzenie PRZED wysyłką — ale wtedy ryzykujesz utratę wiadomości przy "
                 "awarii, czyli zamieniasz duplikat na brak, co zwykle jest gorsze. Wniosek: "
                 "DEDUPLIKACJA musi być częścią logiki biznesowej przetwarzania, bo "
                 "„dokładnie raz” w systemie rozproszonym nie istnieje."
             ),
             expect="At-least-once: brak potwierdzenia = ponowienie. Potrzebny znacznik "
                    "przetworzenia pod kluczem (idempotencja) w tej samej transakcji.")
]


def fill() -> None:
    register(_T)
