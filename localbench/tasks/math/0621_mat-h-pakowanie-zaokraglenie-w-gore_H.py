"""mat-h-pakowanie-zaokraglenie-w-gore — Matematyka: 100 osób i auta na 8 miejsc — ile aut (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.tasks._internal.ext import has_num

_T: list[Task] = [
    Task(key="mat-h-pakowanie-zaokraglenie-w-gore", domain="matematyka",
             difficulty=3, tags=["edge"],
             title="Matematyka: 100 osób i auta na 8 miejsc — ile aut (H)",
             prompt=(
                 "Na wyjazd jedzie 100 osób. Każde auto mieści kierowcę i 7 pasażerów, "
                 "czyli 8 osób. Kierowcy są wśród tych 100 osób. Ile aut trzeba wynająć, "
                 "żeby nikt nie został na miejscu?"
             ),
             max_tokens=700,
             evaluator=has_num(13, 0, require_leading=False),
             solution=(
                 "Poprawna odpowiedź to 13 aut. Dzielenie 100 / 8 = 12,5 daje liczbę aut "
                 "potrzebnych „statystycznie”, ale auta są całkowite: 12 aut mieści tylko 96 osób, "
                 "więc cztery osoby zostają. Zaokrąglenie musi iść W GÓRĘ (sufit, ceil), nie do "
                 "najbliższej liczby: 13 aut pomieści 104 osoby. To klasyczna pułapka ILORAZU — "
                 "dzielenie całkowite w dół (100 // 8 = 12) daje wynik, który wygląda poprawnie, "
                 "bo „mieści się” w obliczeniach, a nie w rzeczywistości. Odpowiedź 12,5 jest "
                 "błędna, bo nie można wynająć pół auta, a odpowiedź 12 oznacza, że NIE DA SIĘ "
                 "zabrać wszystkich. Uwaga na drugą pułapkę w treści: kierowcy są wśród tych 100 "
                 "osób, więc nie trzeba doliczać ich osobno — gdyby byli dodatkowi, aut byłoby 13."
             ),
             expect="13 aut — zaokrąglenie ilorazu 12,5 w górę.")
]


def fill() -> None:
    register(_T)
