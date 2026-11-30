# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=ts-u-strukturalne-rownanie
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
"""ts-u-strukturalne-rownanie — TypeScript: typowanie strukturalne i klasy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-u-strukturalne-rownanie", domain="typescript", level=6,
             title="TypeScript: typowanie strukturalne i klasy",
             prompt=(
                 "Dwie klasy mają identyczne pola widoczne na zewnątrz, ale część składowych ukryto "
                 "modyfikatorem dostępu. Czy wartość jednej da się użyć tam, gdzie oczekuje się "
                 "drugiej? Opisz regułę języka i skutki dla dublerów używanych w miejscu prawdziwych "
                 "obiektów."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["strukturalnie", "structural", "kształt"],
                 ["prywatn", "private", "#"],
                 ["nominaln"],
                 ["kompatybiln", "zgodn", "przypisywal"],
                 ["mock", "dubler", "zaślepk"],
                 ["dziedzicz", "extends", "pochodn"],
             ]),
             solution=(
                 "TypeScript porównuje typy STRUKTURALNIE — liczy się KSZTAŁT, a nie nazwa klasy, "
                 "więc dwie klasy o tych samych publicznych składowych są wzajemnie "
                 "KOMPATYBILNE i można je przypisać. Wyjątek: składowe PRYWATNE (i `#pola`) muszą "
                 "pochodzić z tej samej deklaracji (z relacji DZIEDZICZENIA przez `extends`), "
                 "inaczej typy przestają być zgodne. To odróżnia TS od języków NOMINALNYCH jak C# "
                 "czy Java. W praktyce łatwo zrobić MOCK o pasującym kształcie i podmienić go w "
                 "teście bez implementowania całej klasy — ale taki mock nie przejdzie, gdy pole "
                 "jest prywatne, bo wtedy wymagane jest prawdziwe dziedziczenie."
             ),
             expect="""Strukturalnie tak, ale prywatne pola wymagają tej samej deklaracji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nominaln, kompatybiln, zgodn, przypisywal, mock, dubler, zaślepk, dziedzicz, extends, pochodn.""")
]


def fill() -> None:
    register(_T)
