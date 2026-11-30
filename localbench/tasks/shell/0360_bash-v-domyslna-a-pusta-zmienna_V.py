# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=bash-v-domyslna-a-pusta-zmienna
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=infra_chmura_devops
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
"""bash-v-domyslna-a-pusta-zmienna — Bash: `${x:-y}` a `${x-y}` (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='bash-v-domyslna-a-pusta-zmienna', domain='bash',
             level=5,
             tags=[],
             title='Bash: `${x:-y}` a `${x-y}` (V)',
             prompt='Skrypt ma użyć wartości domyślnej, gdy zmienna jest pusta. W jednym miejscu działa, w innym nie. Wyjaśnij różnicę między dwoma wariantami rozszerzenia i kiedy który stosować.',
             max_tokens=950,
             evaluator=must_have([
                 ['nieustawion', 'nie jest ustawion', 'brak ustawienia'],
                 [':-'],
                 ['-}', '${x-y', 'bez dwukropka', 'bez okrężnego', 'bez okreznego'],
                 ['wartość zastępcz', 'wartosc zastepcz', 'fallback', 'podstawia'],
             ]),
             solution='Wariant z dwukropkiem `${x:-y}` podstawia DOMYŚLNĄ wartość w dwóch przypadkach: gdy x jest NIEUSTAWIONA albo gdy jest PUSTA. Wariant bez dwukropka `${x-y}` reaguje tylko na brak ustawienia — jeśli x istnieje i jest pustym napisem, wynikiem będzie pusty napis, a nie wartość zastępcza. To wyjaśnia różnicę w działaniu: przy `x=""` pierwszy wariant da y, drugi da nic. Do wartości domyślnych prawie zawsze chodzi o `${x:-y}`. Wariant `-` bez dwukropka przydaje się, gdy pusta wartość jest świadomą decyzją użytkownika i nie wolno jej nadpisywać. Analogicznie `${x:=y}` dodatkowo przypisuje wartość do zmiennej.',
             expect="""Wariant z dwukropkiem `${x:-y}` podstawia DOMYŚLNĄ wartość w dwóch przypadkach: gdy x jest NIEUSTAWIONA albo gdy jest PUSTA.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: -}, ${x-y, bez dwukropka, bez okrężnego, bez okreznego.""")
]


def fill() -> None:
    register(_T)
