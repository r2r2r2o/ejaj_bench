"""ts-v-infer-warunkowy — TypeScript: infer i dystrybucja

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-v-infer-warunkowy", domain="typescript", difficulty=4,
             title="TypeScript: infer i dystrybucja",
             prompt=(
                 "Napisz typ, który wyciąga typ elementu z tablicy oraz typ zwracany z funkcji, "
                 "także gdy argument jest unią. Opisz, co dzieje się z unią."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["infer"],
                 ["extends"],
                 ["returntype", "return type", "zwracan"],
                 ["dystrybu", "distributive", "każdego członu"],
                 ["never"],
             ]),
             solution=(
                 "Wzorzec opiera się na typie warunkowym z `infer`: `type Elem<T> = T extends "
                 "readonly (infer U)[] ? U : never` oraz `type Ret<T> = T extends (...a: any) => "
                 "infer R ? R : never`. Kluczowe jest to, że typ warunkowy z nagim parametrem "
                 "rozdziela się DYSTRYBUTYWNIE po unii: dla `A | B` wynikiem jest `Elem<A> | "
                 "Elem<B>`, a nie jeden wspólny typ. Dlatego unia funkcji zwraca unię typów "
                 "zwracanych. Jeśli dystrybucji nie chcesz, opakowuje się parametr w krotkę. "
                 "Gałęzie niezgodne dają `never`, które w unii znika."
             ),
             expect="infer w typie warunkowym; dystrybucja po unii; krotka blokuje dystrybucję.")
]


def fill() -> None:
    register(_T)
