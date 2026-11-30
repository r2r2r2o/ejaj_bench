# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=vb-v-option-strict
# verifier_kind=consistency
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
"""vb-v-option-strict — VB.NET: konwersja bez zgody kompilatora (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='vb-v-option-strict', domain='vbnet',
             level=5,
             tags=['statyczna'],
             title='VB.NET: konwersja bez zgody kompilatora (V)',
             prompt='Przypisanie tekstu do liczby kompiluje się bez błędu i daje zero zamiast wyjątku. Jaka opcja na to pozwala i co się zmieni po jej włączeniu?',
             max_tokens=950,
             evaluator=must_have([
                 ['option strict', 'optionstrict'],
                 ['konwersj', 'konwersje', 'rzutowan'],
                 ['późn', 'pozn', 'late binding', 'późne wiązanie', 'pozne wiazanie'],
                 ['błąd kompilacji', 'blad kompilacji', 'kompilator'],
             ]),
             solution='Za ciche konwersje odpowiada wyłączony OPTION STRICT (domyślnie w projektach dziedziczonych bywa Off). Wtedy kompilator pozwala na KONWERSJE zawężające bez jawnego rzutowania i na PÓŹNE WIĄZANIE, więc błąd wychodzi dopiero w czasie działania albo daje zero. Po włączeniu Option Strict kompilator wymaga jawnej KONWERSJI i zgłasza BŁĄD KOMPILACJI w miejscach, gdzie typy nie pasują. Efekt: błędy typów łapie się na etapie budowania, a nie na produkcji. Włączenie w istniejącym projekcie zwykle ujawnia wiele miejsc — warto to robić stopniowo, projekt po projekcie. Option Strict On nie zastępuje Option Explicit On, który wymaga deklarowania zmiennych.',
             expect='Za ciche konwersje odpowiada wyłączony OPTION STRICT (domyślnie w projektach dziedziczonych bywa Off).')
]


def fill() -> None:
    register(_T)
