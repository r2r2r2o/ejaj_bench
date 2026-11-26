"""tool-v-docker-kontekst-budowania — Narzędzia: kontekst budowania i jego rozmiar

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="tool-v-docker-kontekst-budowania", domain="narzedzia", difficulty=4,
             title="Narzędzia: kontekst budowania i jego rozmiar",
             prompt=(
                 "Budowanie obrazu trwa długo jeszcze przed wykonaniem pierwszej instrukcji, a ilość "
                 "danych przekazywanych do budowania idzie w setki megabajtów. Wyjaśnij i popraw."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["kontekst", "context", "wysyłan"],
                 ["wielk", "rozmiar", "megabajt", "mb"],
                 ["ignore", "pomiń", "wyklucz"],
                 ["daemon", "klient", "zdaln", "wysyła"],
                 ["tylko potrzebn", "ogranicz", "zawęzi"],
             ]),
             solution=(
                 "Klient wysyła do demona CAŁY KONTEKST budowania, czyli katalog wraz z "
                 "podkatalogami, jeszcze zanim cokolwiek się wykona — przy dużym katalogu z danymi "
                 "i artefaktami to setki megabajtów i realny czas. Do tego ROZMIAR kontekstu "
                 "powoduje, że każda zmiana unieważnia pamięć podręczną. Poprawka: plik ignorujący "
                 "wyklucza zbędne katalogi (dane, artefakty, repozytorium), a sam kontekst "
                 "OGRANICZA się do katalogu z potrzebnymi plikami — im mniejszy, tym szybciej i "
                 "stabilniej. Warto też jawnie wskazać kontekst zamiast budować z katalogu "
                 "nadrzędnego."
             ),
             expect="Kontekst wysyłany w całości; ignorowanie i zawężenie katalogu.")
]


def fill() -> None:
    register(_T)
