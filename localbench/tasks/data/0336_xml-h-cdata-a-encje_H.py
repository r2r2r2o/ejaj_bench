# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-h-cdata-a-encje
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
"""xml-h-cdata-a-encje — XML: CDATA a encje (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='xml-h-cdata-a-encje', domain='xml', level=4, tags=["edge"],
             title='XML: CDATA a encje (H)',
             prompt='W dokumencie XML treść zawiera znak < oraz &. Jak zapisać ją poprawnie w dwóch sposobach i czego NIE wolno wewnątrz CDATA?',
             max_tokens=900,
             evaluator=must_have([
                 ['![cdata', 'sekcja cdata', 'cdata['],
                 ['&lt;', '&amp;', 'encj'],
                 [']', ']]', 'nie wolno', 'zakończen'],
                 ['nie parsowan', 'bez parsowania', 'dosłown', 'doslown', 'surow'],
             ]),
             solution='Dwa sposoby: (1) ENCJE znaków — `<` zapisujemy jako `&lt;`, a `&` jako `&amp;` (podobnie `&gt;`, `&quot;`, `&apos;`); (2) sekcja CDATA — `<![CDATA[ treść ]]`, w której parser NIE PARSOWANIA zawartości, czyli traktuje ją DOSŁOWNIE (surowy tekst). Ograniczenie CDATA jest jedno i twarde: wewnątrz NIE WOLNO umieścić sekwencji zamykającej `]]>` — bo to natychmiast kończy sekcję, a dalsza treść staje się zwykłym XML-em (zwykle skończy się błędem składni). Dlatego CDATA nie nadaje się do treści, która może zawierać dowolny fragment XML. Encje są bezpieczniejsze, ale trzeba je poprawnie zakodować; encje liczbowe (`&#60;`) działają zawsze. Uwaga na pułapkę: `&` musi być zawsze zakodowany jako `&amp;`, nawet gdy wygląda nieszkodliwie.',
             expect='Encje (`&lt;`, `&amp;`) albo sekcja CDATA (treść bez parsowania); w CDATA nie wolno umieścić `]]>`, bo natychmiast zamyka sekcję.')
]


def fill() -> None:
    register(_T)
