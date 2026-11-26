"""probabilistyka-h-powrot-do-poczatku — Probabilistyka: powrót do początku (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='probabilistyka-h-powrot-do-poczatku', domain='probabilistyka', difficulty=3, tags=["edge"],
             title='Probabilistyka: powrót do początku (H)',
             prompt='Błądzenie losowe po liczbach całkowitych startuje z 0. Z jakim prawdopodobieństwem KIEDYŚ wróci do 0 i ile to trwa w oczekiwaniu?',
             max_tokens=900,
             evaluator=must_have([
                 ['jeden', '1 ', 'pewnosc', 'pewność', '100%'],
                 ['nieskonczon', 'nieskończon'],
                 ['dlug', 'dług', 'wolno', 'logarytm'],
                 ['dwuwymiar', '2d', 'trójwymiar', '3d', 'wymiar'],
             ]),
             solution='W jednym wymiarze symetryczne błądzenie losowe wraca do punktu startu z prawdopodobieństwem JEDEN (pewność), ale OCZEKIWANY CZAS POWROTU jest NIESKOŃCZONY — z prawdopodobieństwem 1 wrócisz, tylko nie ma skończonej średniej. Typowy czas (mediana) rośnie jak kwadrat liczby kroków, a prawdopodobieństwo, że do kroku n nie wrócisz, maleje jak 1/√n — bardzo WOLNO. To wyjaśnia, dlaczego „na pewno wróci” nie znaczy „wróci szybko”. W DWÓCH wymiarach też wracasz z prawdopodobieństwem 1, ale w TRZECH wymiarach już nie (ok. 34%) — to twierdzenie Pólyi. Praktyczny wniosek dla symulacji: test „czy proces wróci” trzeba zamykać limitem kroków, a nie czekaniem na powrót, i raportować odsetek powrotów w limicie.',
             expect='W 1D wracasz z prawdopodobieństwem 1, ale oczekiwany czas powrotu jest nieskończony (typowo rośnie jak n²). W 2D też 1; w 3D już nie (≈34%).')
]


def fill() -> None:
    register(_T)
