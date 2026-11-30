# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=windbg-u-heap-nie-usunieta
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
"""windbg-u-heap-nie-usunieta — WinDbg: pamięć rośnie mimo zwalniania (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key='windbg-u-heap-nie-usunieta', domain='windbg',
             level=6,
             tags=['statyczna'],
             title='WinDbg: pamięć rośnie mimo zwalniania (U)',
             prompt='Aplikacja zużywa coraz więcej pamięci, a w kodzie widać zwolnienia. Jak ustalić, co naprawdę zajmuje pamięć, nie zgadując?',
             max_tokens=1100,
             evaluator=reject_specific_claim(must_have([
                 ['heap', 'stert'],
                 ['statystyk', '!heap -s', '-stat'],
                 ['wyciek', 'rośnie', 'rosnie'],
                 ['alokacj', 'stack', 'wywołań', 'wywolan'],
             ]), [r"jesli rozmiar rosnie,? to wyciek"]),
             solution='Zamiast zgadywać, porównaj STATYSTYKI STERTY w kilku porównywalnych fazach obciążenia, np. po rozgrzaniu i po powtarzalnych cyklach pracy. Wzrost to trop, nie samodzielny dowód WYCIEKU: może oznaczać żywe obiekty, cache albo rezerwacje alokatora. Włącz śledzenie ALOKACJI, porównaj stosy wywołań i sprawdź własność, czas życia oraz ścieżki zwalniania rosnących obiektów. Dopiero nieuzasadnione zatrzymywanie pamięci po przewidzianym czasie życia potwierdza problem.', expect="""Zamiast zgadywać, porównaj STATYSTYKI STERTY w kilku porównywalnych fazach obciążenia, np. po rozgrzaniu i po powtarzalnych cyklach pracy. Wzrost to trop, nie samodzielny dowód WYCIEKU: może oznaczać żywe obiekty, cache albo rezerwacje alokatora. Włącz śledzenie ALOKACJI, porównaj stosy wywołań i sprawdź własność, czas życia oraz ścieżki zwalniania rosnących obiektów. Dopiero nieuzasadnione zatrzymywanie pamięci po przewidzianym czasie życia potwierdza problem.""",
        )
]


def fill() -> None:
    register(_T)
