"""grpc-v-deadline-propagacja — gRPC: termin nie dociera do dalszej usługi

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="grpc-v-deadline-propagacja", domain="grpc", difficulty=4,
             tags=["statyczna"],
             title="gRPC: termin nie dociera do dalszej usługi",
             prompt=(
                 "Klient ustawia termin wywołania, ale usługa pośrednia wywołuje kolejną bez "
                 "terminu; po przekroczeniu czasu pracy nie ubywa. Wyjaśnij, jak termin powinien "
                 "podróżować i co się dzieje, gdy go zgubimy."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["propagacj", "przekaz", "przekaż", "dziedzicz", "przenos", "nagłów", "naglow"],
                 ["pozostał", "pozostal", "budżet", "odejmij", "zmniejsz", "resztk", "część", "czesc"],
                 ["osierocon", "sierot", "dalej pracuj", "pracuje mimo", "marnuj", "zużywa", "zuzywa"],
                 ["anulow", "cancel", "przerwij", "rozgłoś", "rozglos", "kaskad"],
                 ["mniejsze", "krótsz", "krotsz", "nie dłuższ", "nie dluzsz", "najkrótsz", "najkrotsz",
                  "minimum", "min("],
             ]),
             solution=("Termin jest częścią kontekstu RPC. Usługa pośrednia powinna zachować lub "
                       "przekazać kontekst oraz pozostały budżet i ustawić deadline nie dłuższy niż "
                       "przychodzący. Automatyczna propagacja zależy od implementacji: według dokumentacji "
                       "gRPC Java i Go mają ją domyślnie, w C++ wymaga włączenia; nie zawsze trzeba ręcznie "
                       "tworzyć nagłówek. Gdy zgubimy termin, osierocone wywołania dalej pracują i marnują "
                       "zasoby. Obsłuż anulowanie i zakończ pracę po upływie minimum z pozostałego "
                       "budżetu i lokalnego limitu."),
             expect="Zachować kontekst i pozostały budżet; propagacja zależy od runtime, obsłużyć anulowanie i zapobiec osieroconym wywołaniom.")
]


def fill() -> None:
    register(_T)
