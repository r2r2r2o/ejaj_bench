"""prog-v-kolejnosc-blokad — Programowanie: dwie blokady brane w różnej kolejności (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='prog-v-kolejnosc-blokad', domain='programowanie',
             difficulty=4,
             tags=[],
             title='Programowanie: dwie blokady brane w różnej kolejności (V)',
             prompt='Dwie funkcje biorą dwie te same blokady, ale w odwrotnej kolejności. System działa tygodniami, potem zawiesza się na zawsze. Dlaczego błąd jest tak rzadki i jak go wyeliminować?',
             max_tokens=950,
             evaluator=must_have([
                 ['zakleszcz', 'deadlock', 'wzajemn', 'zawieszen'],
                 ['zajmowania blokad', 'zajmowanie blokad', 'w tej samej'],
                 ['krytyczne okno', 'okno', 'wyścig', 'wyscig', 'timing', 'zbieg'],
                 ['globaln', 'jeden poziom', 'hierarchi', 'wspóln', 'wspoln', 'poziom blokad'],
             ]),
             solution='To ZAKLESZCZENIE (deadlock): pierwszy wątek trzyma blokadę A i czeka na B, a drugi trzyma B i czeka na A — żaden nie może ruszyć. Błąd jest RZADKI, bo wymaga, by oba wątki weszły w krytyczne OKNO niemal jednocześnie; przy małym obciążeniu wywołania są rozsunięte w czasie i kolizja nie zachodzi. Rozwiązanie: narzucić GLOBALNY PORZĄDEK zajmowania blokad — każdy wątek bierze je w tej samej, ustalonej KOLEJNOŚCI (np. według identyfikatora). Wtedy cykl oczekiwania nie może powstać. Alternatywy: jedna blokada na cały wspólny zasób, blokady z limitem czasu i wycofaniem, albo struktura bez blokad (kolejka komunikatów).',
             expect='To ZAKLESZCZENIE (deadlock): pierwszy wątek trzyma blokadę A i czeka na B, a drugi trzyma B i czeka na A — żaden nie może ruszyć.')
]


def fill() -> None:
    register(_T)
