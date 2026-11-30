# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=terraform-h-zaleznosc-cykliczna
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""terraform-h-zaleznosc-cykliczna — Terraform: zależność cykliczna (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-h-zaleznosc-cykliczna", domain="terraform", level=4, tags=["edge", "statyczna"],
             title="Terraform: zależność cykliczna (hard)",
             prompt=(
                 "`terraform plan` kończy się błędem o zależności cyklicznej między dwoma zasobami. "
                 "Skąd się to bierze i jak przerwać cykl?"
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["cykl", "cycle", "cykliczn", "pętl", "petl"],
                 ["referencj", "odwołani", "odwolan", "atrybut", "wartość z"],
                 ["rozdziel", "rozbij", "pośredni", "posredni", "oddzieln", "osobny zasob"],
                 ["depends_on", "jawn", "jawna zależność", "jawna zaleznosc", "output", "data"],
             ]),
             solution=(
                 "Cykl powstaje, gdy dwa zasoby ODWOŁUJĄ się do siebie nawzajem (atrybut jednego "
                 "jest potrzebny do utworzenia drugiego i odwrotnie) — graf zależności nie ma "
                 "wtedy porządku. Przerwanie: ROZDZIELIĆ zależność przez dodatkowy, POŚREDNI "
                 "zasób (np. osobny security group rule, osobny zasób łączący) albo wynieść "
                 "wspólną wartość do `data`/`locals` i użyć `depends_on` tylko tam, gdzie naprawdę "
                 "trzeba jawnej kolejności."
             ),
             expect="""Zasoby wskazują na siebie; rozbić na pośredni zasób zamiast cyklu.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: referencj, odwołani, odwolan, atrybut, wartość z, depends_on, jawn, jawna zależność, jawna zaleznosc, output, data.""")
]


def fill() -> None:
    register(_T)
