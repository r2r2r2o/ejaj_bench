"""algorytmika-h-dwa-stosy-kolejka — Algorytmika: kolejka z dwóch stosów (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="algorytmika-h-dwa-stosy-kolejka", domain="algorytmika", difficulty=3,
             tags=["edge"],
             title="Algorytmika: kolejka z dwóch stosów (H)",
             prompt=(
                 "Masz dwa stosy i żadnej innej struktury. Zaprojektuj kolejkę FIFO tak, żeby "
                 "operacje były zamortyzowanie tanie. Wyjaśnij, dlaczego pojedyncza operacja "
                 "może być kosztowna, a średni koszt i tak jest stały."
             ),
             max_tokens=800,
             evaluator=must_have([
                 # prompt mówi „dwa stosy" i „zamortyzowanie" — punkt musi wymagać
                 # OPISU MECHANIZMU (przerzucanie, warunek pustego stosu, O(1)),
                 # a nie powtórzenia nazw z treści zadania
                 ["przerzuc", "przelew", "przenosz", "przenies", "odwracaj", "odwrócenie kolejno",
                  "odwrocenie kolejno"],
                 ["gdy pusty", "jest pusty", "pusty stos", "tylko wtedy", "dopiero gdy"],
                 ["o(1)", "stały koszt", "staly koszt", "stała", "stala", "raz w życiu", "raz w zyciu",
                  "jednokrotn"],
                 ["każdy element", "kazdy element", "łącznie o(n)", "lacznie o(n)", "n operacji",
                  "sumaryczn"],
             ]),
             solution=(
                 "Dwa STOSY: `wejściowy` i `wyjściowy`. Dodawanie (enqueue) odkłada element na "
                 "STOS wejściowy. Pobieranie (dequeue): jeśli STOS wyjściowy jest pusty, "
                 "PRZERZUCAMY na niego całą zawartość wejściowego — odwracając kolejność — i "
                 "zdejmujemy z wierzchu. Pojedyncze pobranie może być kosztowne (O(n), gdy "
                 "przerzucamy n elementów), ale każdy element jest przerzucany RAZ w swoim życiu, "
                 "więc koszt jest AMORTYZOWANY: n operacji kosztuje O(n) łącznie, czyli STAŁY "
                 "średni koszt O(1) na operację. WARUNEK: przerzucać tylko wtedy, gdy stos "
                 "wyjściowy jest PUSTY — inaczej psuje się kolejność FIFO."
             ),
             expect="Dwa stosy: enqueue na wejściowy, dequeue przerzuca wszystko na wyjściowy "
                    "gdy pusty; koszt amortyzowany O(1), każdy element przerzucany raz.")
]


def fill() -> None:
    register(_T)
