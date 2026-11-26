"""wiedza-h-przeliczniki — Wiedza: jednostki i przeliczniki (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-h-przeliczniki", domain="wiedza", difficulty=3, tags=["edge", "statyczna"],
             title="Wiedza: jednostki i przeliczniki (hard)",
             prompt=(
                 "Podaj: (a) ile watów ma 1 KM (konia mechanicznego), (b) ile bajtów ma "
                 "1 KiB (a nie 1 kB), (c) ile stopni Celsjusza to 0 K. Uzasadnij każdą liczbę."
             ),
             max_tokens=500,
             evaluator=must_have([
                 # `trafienie()` celowo NIE dopasowuje „735” do „735,498” — granica
                 # `(?![.,]\d)` chroni przed łapaniem cyfr w środku liczby. Przy
                 # przelicznikach to za ostre: poprawne odpowiedzi podają pełną
                 # precyzję (735,498 W; −273,15 °C). Warianty niżej pokrywają
                 # dokładne wartości, a nie skracają ich do 3 cyfr.
                 ["735,498", "735.498", "735,5", "735.5", "735", "736"],
                 ["1024"],
                 ["−273", "-273", "273,15", "273.15"],
                 ["nie 1000", "nie 1000", "binarn", "2^10", "210"],
             ]),
             solution=(
                 '(a) 1 KM (metryczny, konia mechanicznego) = 735,49875 W ≈ 735,5 W — '
                 'definicja z 1979 r.; końska moc brytyjska (hp) to ok. 745,7 W, więc '
                 'uważaj na jednostkę.\n'
                 '(b) 1 KiB = 1024 B = 2^10 B, a 1 kB = 1000 B — przedrostki binarne '
                 '(Ki, Mi, Gi) są potęgami dwójki, dziesiętne (k, M, G) potęgami '
                 'dziesiątki; producenci dysków używają dziesiętnych, systemy — binarnych.\n'
                 '(c) 0 K = −273,15 °C — zero absolutne, dolna granica temperatury.'
             ),
             expect="735,5 W; 1024 B (2^10); −273,15 °C.")
]


def fill() -> None:
    register(_T)
