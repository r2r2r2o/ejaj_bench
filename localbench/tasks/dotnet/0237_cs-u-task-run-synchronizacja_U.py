# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=cs-u-task-run-synchronizacja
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""cs-u-task-run-synchronizacja — C#: `Task.Run` wokół kodu synchronicznego (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='cs-u-task-run-synchronizacja', domain='csharp',
             level=6,
             tags=[],
             title='C#: `Task.Run` wokół kodu synchronicznego (U)',
             prompt='Metoda synchroniczna jest opakowana w `Task.Run` i wywoływana z kodu asynchronicznego. Aplikacja pod obciążeniem przestaje odpowiadać. Co jest źle i jak to naprawić?',
             max_tokens=1100,
             evaluator=must_have([
                 ['przenosi pracę', 'przenosi prace', 'nie czyni jej asynchroniczną', 'nie czyni'],
                 ['puli wątków', 'puli watkow', 'wątki puli', 'watki puli'],
                 ['zajm', 'blokuj', 'wyczerp', 'wyczerpuj', 'dusz', 'głod'],
                 ['async', 'await', 'prawdziwie asynchroniczn', 'i/o'],
             ]),
             solution='`Task.Run` tylko PRZENOSI pracę na inny WĄTEK z PULI — nie czyni jej asynchroniczną. Wywoływany kod blokuje wątek na czas operacji wejścia/wyjścia, więc przy dużym obciążeniu wszystkie wątki puli są ZAJĘTE i kolejne żądania czekają, aż się zwolnią — aplikacja przestaje odpowiadać (wyczerpanie puli wątków). Naprawa: sięgnąć do PRAWDZIWIE asynchronicznych API (metody z Async i await), zamiast opakowywać kod synchroniczny. Task.Run jest uzasadniony tylko dla pracy CPU — i wtedy trzeba ograniczać równoległość. Dodatkowa pułapka: await bez ConfigureAwait(false) w bibliotece potrafi przenieść kontynuację na wątek wywołujący i pogłębić problem.', expect="""`Task.Run` tylko PRZENOSI pracę na inny WĄTEK z PULI — nie czyni jej asynchroniczną. Wywoływany kod blokuje wątek na czas operacji wejścia/wyjścia, więc przy dużym obciążeniu wszystkie wątki puli są ZAJĘTE i kolejne żądania czekają, aż się zwolnią — aplikacja przestaje odpowiadać (wyczerpanie puli wątków). Naprawa: sięgnąć do PRAWDZIWIE asynchronicznych API (metody z Async i await), zamiast opakowywać kod synchroniczny. Task.Run jest uzasadniony tylko dla pracy CPU — i wtedy trzeba ograniczać równoległość. Dodatkowa pułapka: await bez ConfigureAwait(false) w bibliotece potrafi przenieść kontynuację na wątek wywołujący i pogłębić problem.""")
]


def fill() -> None:
    register(_T)
