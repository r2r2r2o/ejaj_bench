# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-v-async-sub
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
"""vb-v-async-sub — VB.NET: Async Sub i pożarte wyjątki

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="vb-v-async-sub", domain="vbnet", tags=["statyczna"], level=5,
             title="VB.NET: Async Sub i pożarte wyjątki",
             prompt=(
                 "Procedura obsługi zdarzenia jest asynchroniczna, a wyjątek z niej nie dochodzi do "
                 "bloku przechwytującego w kodzie wywołującym. Wyjaśnij i popraw."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["asynchroniczn"],
                 ["unhandled", "nieobsłużon", "zabije proces", "crash"],
                 ["async function", "async task", "zwracaj"],
                 ["try", "catch", "obsłuż wewnątrz"],
                 ["wyjątek", "exception"],
             ]),
             solution='Procedura `Async Sub` jest asynchroniczna, ale nie zwraca niczego do obserwacji — nie ma obiektu zadania, na którym można by `Await` i złapać wyjątek. Wyjątek poleci więc jako UNHANDLED do pętli komunikatów i ZABIJE PROCES, zamiast trafić do `Try` w kodzie wywołującym. Poprawka: używać `Async Function ... As Task` wszędzie, gdzie to możliwe, i `Await`ować wywołanie. W procedurze obsługi zdarzenia, gdzie VB wymusza sygnaturę, trzeba mieć wewnętrzny `Try/Catch` obejmujący całe ciało — inaczej wyjątek z `Await` ucieka poza metodę jako nieobsłużony.',
             expect="""Async Sub nie ma Task, więc wyjątek leci jako unhandled; Async Function/Task.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: asynchroniczn, try, catch, obsłuż wewnątrz.""")
]


def fill() -> None:
    register(_T)
