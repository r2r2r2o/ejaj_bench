"""winforms-h-invoke-a-async — WinForms: modyfikacja kontrolki z innego wątku (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='winforms-h-invoke-a-async', domain='winforms', difficulty=3, tags=["edge", "statyczna"],
             title='WinForms: modyfikacja kontrolki z innego wątku (H)',
             prompt='Aktualizacja etykiety z wątku roboczego rzuca InvalidOperationException. Jaki mechanizm stoi za tym i jak to zrobić poprawnie?',
             max_tokens=900,
             evaluator=must_have([
                 ['wątek', 'watek', 'thread'],
                 ['invoke', 'begininvoke', 'marshaling'],
                 ['ui', 'interfejs', 'kontrolk'],
                 ['asynchroniczn', 'async', 'await', 'progress', 'progressbar'],
             ]),
             solution='Kontrolki WinForms są powiązane z WĄTKIEM, który je utworzył (wątek UI), i mogą być modyfikowane wyłącznie z niego — to nie jest ostrożność, a wymuszenie: win32 uchwyty okien mają powinowactwo wątku. Modyfikacja z innego wątku rzuca wyjątek (a przed wprowadzeniem CheckForIllegalCrossThreadCalls mogła cicho psuć rysowanie). Poprawnie: kontrolka.Invoke(...) (synchronicznie) albo BeginInvoke (asynchronicznie) — te MARSHALUJĄ wywołanie do wątku UI. W nowoczesnym kodzie lepiej użyć async/await: „await Task.Run(...)” zwraca sterowanie do wątku UI, więc po await można aktualizować kontrolki bez Invoke. Do raportowania postępu jest IProgress<T>/Progress<T>, który sam robi marshaling. Uwaga na zakleszczenie: Invoke czeka na wątek UI, więc nie wolno go wołać, gdy wątek UI czeka na wątek roboczy (Control.Invoke + .Result = klasyczny deadlock).',
             expect='Kontrolki mają powinowactwo do wątku UI — modyfikacja z innego wątku rzuca wyjątek. Użyj Invoke/BeginInvoke, async/await albo IProgress<T>.')
]


def fill() -> None:
    register(_T)
