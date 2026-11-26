"""terraform-h-zaleznosc-cykliczna — Terraform: zależność cykliczna (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="terraform-h-zaleznosc-cykliczna", domain="terraform", difficulty=3, tags=["edge", "statyczna"],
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
             expect="Zasoby wskazują na siebie; rozbić na pośredni zasób zamiast cyklu.")
]


def fill() -> None:
    register(_T)
