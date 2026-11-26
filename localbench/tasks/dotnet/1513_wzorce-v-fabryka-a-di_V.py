"""wzorce-v-fabryka-a-di — Wzorce: fabryka a wstrzykiwanie zależności (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='wzorce-v-fabryka-a-di', domain='wzorce',
             difficulty=4,
             tags=[],
             title='Wzorce: fabryka a wstrzykiwanie zależności (V)',
             prompt='Kod tworzy obiekty przez fabrykę z instrukcją warunkową, a jednocześnie korzysta z kontenera zależności. Role się mieszają. Kiedy co stosować?',
             max_tokens=950,
             evaluator=must_have([
                 ['tworzenie obiektów', 'tworzenie obiektow', 'odpowiada za tworzenie'],
                 ['wstrzykiwanie zależności', 'wstrzykiwanie zaleznosci', 'dostarczenie'],
                 ['konstruktory', 'tworzenia obiektów', 'polityka wyboru'],
                 ['wstrzyknięta', 'wstrzyknieta', 'rejestracja w kontenerze'],
             ]),
             solution='FABRYKA odpowiada za TWORZENIE obiektów, gdy wybór typu jest częścią logiki (na podstawie danych, konfiguracji, czasu). WSTRZYKIWANIE ZALEŻNOŚCI odpowiada za DOSTARCZENIE gotowych zależności do obiektu i przenosi decyzję o implementacji poza niego. Mieszanie ról kończy się tym, że fabryka sięga do kontenera, a kontener zna szczegóły tworzenia — powstaje ukryta ZALEŻNOŚĆ i kod przestaje być testowalny. Zasada: kontener buduje graf na starcie, a fabryka jest zwykłą zależnością wstrzykniętą tam, gdzie wybór naprawdę zależy od DANYCH. Jeśli fabryka tylko woła konstruktory bez warunków, jest zbędna — wystarczy rejestracja w kontenerze. Jeśli kontener musi znać POLITYKĘ wyboru, to sygnał, że wybór należy do fabryki.',
             expect='FABRYKA odpowiada za TWORZENIE obiektów, gdy wybór typu jest częścią logiki (na podstawie danych, konfiguracji, czasu).')
]


def fill() -> None:
    register(_T)
