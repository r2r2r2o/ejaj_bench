# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-v-any-unknown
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""ts-v-any-unknown — TypeScript: any vs unknown (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-v-any-unknown", domain="typescript", level=5, tags=["statyczna"],
             title="TypeScript: any vs unknown (very hard)",
             prompt=(
                 "`let a: any = ...; a.foo.bar();` kompiluje się, "
                 "`let u: unknown = ...; u.foo;` nie.\n"
                 "a) Dlaczego `unknown` jest bezpieczniejszy?\n"
                 "b) Czego wymaga użycie `unknown`?\n"
                 "c) Dlaczego `any` „zaraża” typy?\n"
                 "d) Kiedy `any` jest mimo to uzasadnione?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["nie pozwala", "wymaga zawężeni", "wymaga zawezeni", "wymaga sprawdzeni"],
                 ["typeof", "instanceof", "predykat", "asercj"],
                 ["propaguj", "rozprzestrzen", "zaraż", "zaraz"],
                 ["granic", "migracj", "javascript", "zgodno"],
             ]),
             solution=(
                 'a) `unknown` nie pozwala nic zrobić z wartością, dopóki nie sprawdzisz '
                 'typu — `any` pozwala na wszystko bez sprawdzenia, więc błędy wychodzą '
                 'w runtime.\n'
                 'b) Użycie `unknown` wymaga ZAWĘŻENIA typu (typeof, instanceof, '
                 'predykat, asercja) przed dostępem do właściwości.\n'
                 'c) `any` „zaraża”, bo operacje na `any` dają `any` — typ propaguje się '
                 'po całym łańcuchu, wyłączając sprawdzanie w kolejnych miejscach.\n'
                 'd) `any` jest uzasadnione na granicy z nieztypizowanym JS, w migracjach '
                 'i tam, gdzie naprawdę nie znamy kształtu — ale powinno być lokalne '
                 'i szybko usunięte.'
             ),
             expect="""unknown wymaga zawężenia; any propaguje się; używać lokalnie na granicach.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: typeof, instanceof, predykat, asercj.""")
]


def fill() -> None:
    register(_T)
