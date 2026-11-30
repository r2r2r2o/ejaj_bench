# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-h-cdata-vs-escape
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""xml-h-cdata-vs-escape — XML: CDATA a encje (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="xml-h-cdata-vs-escape", domain="xml", level=4, tags=["edge", "statyczna"],
             title="XML: CDATA a encje (hard)",
             prompt=(
                 "Masz wstawić do XML fragment HTML z tagami (z `<` i `&` w treści). Opisz dwie "
                 "dostępne techniki i różnicę w zachowaniu parsera."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ['cdata', 'blok cdata'],
                 ['&lt;', '&amp;', 'encj', 'entity'],
                 ['literalny', 'dosłown', 'surow'],
                 [']]>', 'nie zagnieżdż', 'nie mozna zagniezdzic', 'kończy blok', 'konczy blok'],
             ]),
             solution=(
                 "CDATA pozwala wstawić tekst z `<` i `&` bez escapowania — parser traktuje "
                 "zawartość jako LITERALNY tekst, nie parsuje jej. Encje (`&lt;`, `&amp;`) dają ten "
                 "sam efekt w treści, ale są „normalnym” tekstem i działają wszędzie. Ograniczenie "
                 "CDATA: nie można w niej zagnieździć innego CDATA (sekwencja `]]>` kończy blok), "
                 "więc tekst zawierający `]]>` trzeba rozbić albo escapować."
             ),
             expect="""CDATA = literalny blok (nie parsowany); nie zagnieżdża się, kończy ją ]]>.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: &lt;, &amp;, encj, entity.""")
]


def fill() -> None:
    register(_T)
