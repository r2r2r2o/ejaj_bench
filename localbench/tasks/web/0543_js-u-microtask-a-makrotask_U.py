# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=js-u-microtask-a-makrotask
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""js-u-microtask-a-makrotask — JavaScript: kolejność zadań w pętli zdarzeń (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='js-u-microtask-a-makrotask', domain='javascript',
             level=6,
             tags=[],
             title='JavaScript: kolejność zadań w pętli zdarzeń (U)',
             prompt='Obietnica rozwiązana natychmiast wykonuje się przed `setTimeout(..., 0)`, choć oba są „asynchroniczne”. Wyjaśnij kolejność i podaj przykład, w którym to psuje logikę.',
             max_tokens=1100,
             evaluator=must_have([
                 ['mikrozadan', 'microtask', 'mikro'],
                 ['makrozadan', 'macrotask', 'makro'],
                 ['kolejk', 'kolejce', 'kolejności', 'kolejnosci'],
                 ['przed', 'wcześniej', 'wczesniej', 'priorytet'],
             ]),
             solution='Obietnice trafiają do kolejki MIKROZADAŃ, a setTimeout do kolejki MAKROZADAŃ. Po każdej makrozadaniu pętla zdarzeń opróżnia CAŁĄ kolejkę mikrozadań, zanim przejdzie do następnej makrozadani — dlatego rozwiązana obietnica wykonuje się PRZED setTimeout z zerowym opóźnieniem, niezależnie od kolejności zadeklarowania. Logikę psuje to np. wtedy, gdy kod liczy na to, że renderowanie albo zdarzenie I/O zdąży się wykonać przed kontynuacją: łańcuch obietnic może zagłodzić makrozadania, jeśli każda mikrozadanie dokłada kolejną (pętla Promise.resolve().then). Praktyka: do odłożenia na później używać mikrozadań tylko wtedy, gdy chodzi o spójność stanu po synchronizacji; do „oddania sterowania” — setTimeout albo MessageChannel.', expect="""Obietnice trafiają do kolejki MIKROZADAŃ, a setTimeout do kolejki MAKROZADAŃ. Po każdej makrozadaniu pętla zdarzeń opróżnia CAŁĄ kolejkę mikrozadań, zanim przejdzie do następnej makrozadani — dlatego rozwiązana obietnica wykonuje się PRZED setTimeout z zerowym opóźnieniem, niezależnie od kolejności zadeklarowania. Logikę psuje to np. wtedy, gdy kod liczy na to, że renderowanie albo zdarzenie I/O zdąży się wykonać przed kontynuacją: łańcuch obietnic może zagłodzić makrozadania, jeśli każda mikrozadanie dokłada kolejną (pętla Promise.resolve().then). Praktyka: do odłożenia na później używać mikrozadań tylko wtedy, gdy chodzi o spójność stanu po synchronizacji; do „oddania sterowania” — setTimeout albo MessageChannel.""")
]


def fill() -> None:
    register(_T)
