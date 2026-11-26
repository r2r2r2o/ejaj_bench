"""grpc-h-blad-bez-tresci — gRPC: klient nie wie, co poszło nie tak

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-h-blad-bez-tresci", domain="grpc", difficulty=3,
             tags=["statyczna"],
             title="gRPC: klient nie wie, co poszło nie tak",
             prompt=(
                 "Wywołanie kończy się porażką, ale aplikacja nie potrafi pokazać "
                 "użytkownikowi żadnego sensownego tekstu ani rozróżnić porażki trwałej "
                 "od przejściowej. Wyjaśnij, czego brakuje i jak to uzupełnić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["kod", "status", "code", "kanoniczn", "standardow"],
                 ["szczegół", "szczegol", "detale", "details", "metadan", "binary"],
                 ["rozróżn", "rozrozn", "przejściow", "przejsciow", "trwał", "trwal", "ponow"],
                 ["komunikat", "message", "opis", "wiadomoś", "wiadomos"],
             ]),
             solution=(
                 "Brakuje trzech warstw. (1) Poprawny, KANONICZNY KOD STATUSU — platforma ma "
                 "stały zestaw kodów (np. nieprawidłowy argument, nie znaleziono, wyczerpane "
                 "zasoby, niedostępne), a nie własne liczby; od KODU zależy, czy błąd jest "
                 "PRZEJŚCIOWY i wolno PONOWIĆ. (2) SZCZEGÓŁY błędu w standardowej strukturze "
                 "przypiętej do statusu (details z polami naruszającymi reguły), zamiast "
                 "sklejania tekstu w jeden string. (3) METADANE z identyfikatorem żądania, "
                 "żeby dało się powiązać błąd z logiem serwera; pole MESSAGE niesie KOMUNIKAT "
                 "dla człowieka, a nie tylko kod. Dzięki temu klient rozróżnia "
                 "błąd TRWAŁY (nie ponawiać, pokazać użytkownikowi pole) od PRZEJŚCIOWEGO "
                 "(ponowić z backoffem)."
             ),
             expect="Kanoniczny kod statusu, szczegóły błędu w details, metadane z identyfikatorem żądania.")
]


def fill() -> None:
    register(_T)
