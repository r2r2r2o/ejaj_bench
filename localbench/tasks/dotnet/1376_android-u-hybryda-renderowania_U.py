"""android-u-hybryda-renderowania — Android: płynność listy z ciężkimi elementami

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="android-u-hybryda-renderowania", domain="android", difficulty=5,
             tags=["statyczna"],
             title="Android: płynność listy z ciężkimi elementami",
             prompt=(
                 "Lista przewija się z zacięciami, choć dane są w pamięci. Opisz, gdzie powstaje "
                 "opóźnienie i jak je usunąć — od pomiaru po architekturę."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["główn", "glown", "main", "ui thread", "watku ui"],
                 ["16", "60 fps", "frame", "klatk", "jank", "budżet"],
                 ["profil", "trace", "perfetto", "systrace", "pomiar"],
                 ["diffutil", "diff", "paylod", "payload", "zmian"],
                 ["prefetch", "prekompilacj", "asynchroniczn", "poza wątkiem", "poza watkiem",
                  "glide", "coil"],
             ]),
             solution=(
                 "Zacięcia biorą się z pracy na WĄTKU GŁÓWNYM: dekodowanie, pomiar tekstu, "
                 "inflacja widoków muszą zmieścić się w BUDŻECIE KLATKI (~16 ms przy 60 FPS). "
                 "Najpierw POMIAR: Perfetto/Systrace pokazuje, która faza przekracza budżet. "
                 "Potem: (1) liczyć różnice przez DIFFUTIL z PAYLOADAMI, żeby nie odtwarzać "
                 "całych elementów; (2) ciężkie operacje poza WĄTKIEM (PREFETCH, dekodowanie "
                 "asynchroniczne, biblioteki obrazów typu Glide/Coil); (3) cache pomiarów tekstu "
                 "i unikać zagnieżdżonych układów, które wymuszają wielokrotny pomiar."
             ),
             expect="Praca na wątku głównym ponad 16 ms; profil, DiffUtil z payloadami, prefetch.")
]


def fill() -> None:
    register(_T)
