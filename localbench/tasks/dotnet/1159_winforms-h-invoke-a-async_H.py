# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-h-invoke-a-async
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_natywny_dotnet
# answer_schema={"max_chars":2000,"typ":"string","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"string"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=e3b0c44298fc1c14
# leakage_clean=true
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""winforms-h-invoke-a-async — WinForms: modyfikacja kontrolki z innego wątku (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='winforms-h-invoke-a-async', domain='winforms', level=4, tags=["edge", "statyczna"],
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
             expect="""Kontrolki mają powinowactwo do wątku UI — modyfikacja z innego wątku rzuca wyjątek. Użyj Invoke/BeginInvoke, async/await albo IProgress<T>.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: wątek, watek, thread.""")
]


def fill() -> None:
    register(_T)
