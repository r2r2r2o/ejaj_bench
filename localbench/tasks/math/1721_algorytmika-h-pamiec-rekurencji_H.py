"""algorytmika-h-pamiec-rekurencji — Algorytmika: rekurencja O(log n) zjada pamięć (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="algorytmika-h-pamiec-rekurencji", domain="algorytmika",
             difficulty=3, tags=["edge"],
             title="Algorytmika: rekurencja O(log n) zjada pamięć (H)",
             prompt=(
                 "Funkcja rekurencyjna dzieli zakres na pół i wywołuje się dwa razy. Czas pracy "
                 "rośnie jak O(n), ale przy n = 1 000 000 program kończy się przepełnieniem "
                 "stosu, a wersja iteracyjna o tym samym czasie działa. Wyjaśnij, gdzie znika "
                 "pamięć, i podaj dwie poprawki."
             ),
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ["stos", "stack"],
                 ["głębokoś", "glebokos", "głębok", "glebok", "poziom"],
                 ["ramk", "stack frame"],
                 ["logarytmiczn", "o(log n)", "log n", "log₂", "log2"],
                 ["iteracyjn", "iteracj", "jawnym stosem", "bufor", "lokaln"],
             ]), [
                 r"glebokosc[^.!?\n]{0,35}(?:rosnie|jest|wynosi)[^.!?\n]{0,20}liniow",
                 r"milion(?:a|ow)?\s+(?:zywych\s+)?(?:poziomow|ramek)",
             ]),
             solution=(
                 "Przy rzeczywistym podziale obu zakresów na pół głębokość stosu jest "
                 "logarytmiczna, także gdy ramki rodziców zachowują wyniki pierwszej gałęzi. "
                 "Dla miliona elementów to około 21 poziomów, nie milion. Przepełnienie "
                 "mogą wyjaśniać duże lokalne bufory lub inna rzeczywista rekurencja; "
                 "bez kodu i rozmiaru ramek nie można wskazać jednej przyczyny. Należy "
                 "sprawdzić implementację. Poprawki: przenieść lub zmniejszyć duże dane "
                 "lokalne oraz zastąpić rekurencję iteracją z jawnym stosem."
             ),
             expect="Przy dzieleniu na pół głębokość to O(log n), także bez TCO; sprawdzić rozmiar ramek i kod. Możliwe poprawki: mniejsze bufory oraz iteracja z jawnym stosem.")
]


def fill() -> None:
    register(_T)
