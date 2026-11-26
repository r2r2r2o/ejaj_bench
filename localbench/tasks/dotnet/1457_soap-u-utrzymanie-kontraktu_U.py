"""soap-u-utrzymanie-kontraktu — SOAP: kontrakt współdzielony przez wiele systemów

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="soap-u-utrzymanie-kontraktu", domain="soap", difficulty=5,
             tags=["statyczna"],
             title="SOAP: kontrakt współdzielony przez wiele systemów",
             prompt=(
                 "Jeden kontrakt usługi jest używany przez sześć systemów, w tym przez klienta, "
                 "którego nie da się szybko zmienić. Opisz zasady rozwoju kontraktu i wskaż, co "
                 "jest naprawdę trudne."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["zgodnośc", "zgodnosc", "wstecz", "kompatybiln", "nie łama", "nie lama", "rozszerzan"],
                 ["opcjonaln", "dodawan", "nowe pole", "nowy element", "nie usuwaj", "nie zmieniaj znaczen"],
                 ["wersjonowan", "nowa wersj", "v2", "przestrzeń nazw", "przestrzen nazw", "równolegle", "rownolegle"],
                 ["telemetr", "metryk", "użycie", "uzycie", "któr", "ktory", "monitor", "zużycie", "zuzycie"],
                 ["koordynacj", "uzgodnien", "zespoł", "zespol", "harmonogram", "okres przejściow", "okres przejsciow"],
             ]),
             solution=(
                 "Zasady: (1) ZGODNOŚĆ WSTECZ jako domyślna reguła — dodawanie OPCJONALNYCH "
                 "elementów jest bezpieczne, USUWANIE i zmiana ZNACZENIA pola łamie klientów; (2) "
                 "WERSJONOWANIE przy każdej zmianie niekompatybilnej: nowa wersja RÓWNOLEGLE, "
                 "osobna PRZESTRZEŃ NAZW, wspólna logika pod spodem; (3) TELEMETRIA UŻYCIA "
                 "poszczególnych operacji i WERSJI — bez tego nie wiadomo, kogo blokuje "
                 "wyłączenie starej; (4) uzgodniony HARMONOGRAM i OKRES PRZEJŚCIOWY z datą "
                 "wycofania. Naprawdę trudne: (1) KOORDYNACJA między zespołami, bo każdy ma "
                 "własne priorytety i okno wydania; (2) klient, którego nie da się zmienić — "
                 "wymusza utrzymywanie dwóch światów dłużej, niż się chce; (3) brak telemetrii "
                 "sprawia, że decyzja o wyłączeniu jest zgadywaniem; (4) „drobne” rozszerzenia "
                 "kumulują się w kontrakt, który nikt już nie rozumie. Wniosek: sukces zależy od "
                 "procesu wydawniczego i pomiaru użycia, nie od samego formatu komunikatu."
             ),
             expect="Zgodność wstecz i opcjonalne pola, wersjonowanie równoległe, telemetria użycia, harmonogram; trudna koordynacja.")
]


def fill() -> None:
    register(_T)
