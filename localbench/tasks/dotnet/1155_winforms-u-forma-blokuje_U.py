# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=winforms-u-forma-blokuje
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
"""winforms-u-forma-blokuje — WinForms: okno zamarza podczas długiej operacji (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='winforms-u-forma-blokuje', domain='winforms',
             level=6,
             tags=['statyczna'],
             title='WinForms: okno zamarza podczas długiej operacji (U)',
             prompt='Po kliknięciu przycisku okno przestaje reagować, nie odrysowuje się i nie da się go przesunąć, choć operacja trwa poprawnie. Jaka jest przyczyna i dwa sposoby naprawy?',
             max_tokens=1100,
             evaluator=must_have([
                 ['wątek interfejsu', 'watku interfejsu', 'ui', 'główn'],
                 ['blokuj', 'blokad', 'zajęt', 'zajet', 'czeka'],
                 ['backgroundworker', 'task', 'async', 'await', 'wątek robocz'],
                 ['progres', 'postęp', 'postep', 'enable', 'raportuj'],
             ]),
             solution='Długa operacja wykonuje się w WĄTKU INTERFEJSU, który w tym czasie nie obsługuje komunikatów — okno nie odrysowuje się i nie reaguje, bo pętla komunikatów jest ZAJĘTA. Dwa sposoby: (1) przenieść pracę do wątku roboczego (BackgroundWorker, Task) i raportować POSTĘP przez powiadomienia do wątku interfejsu; (2) napisać operację asynchronicznie z await, jeśli składa się z operacji wejścia/wyjścia. W obu wariantach trzeba zablokować ponowne kliknięcie (wyłączyć przycisk) i pokazać postęp, żeby użytkownik wiedział, że program pracuje. Zasada: wątek interfejsu ma tylko rysować i obsługiwać zdarzenia — nigdy czekać.', expect="""Długa operacja wykonuje się w WĄTKU INTERFEJSU, który w tym czasie nie obsługuje komunikatów — okno nie odrysowuje się i nie reaguje, bo pętla komunikatów jest ZAJĘTA. Dwa sposoby: (1) przenieść pracę do wątku roboczego (BackgroundWorker, Task) i raportować POSTĘP przez powiadomienia do wątku interfejsu; (2) napisać operację asynchronicznie z await, jeśli składa się z operacji wejścia/wyjścia. W obu wariantach trzeba zablokować ponowne kliknięcie (wyłączyć przycisk) i pokazać postęp, żeby użytkownik wiedział, że program pracuje. Zasada: wątek interfejsu ma tylko rysować i obsługiwać zdarzenia — nigdy czekać.""")
]


def fill() -> None:
    register(_T)
