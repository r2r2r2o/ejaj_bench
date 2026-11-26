"""ts-u-strukturalne-rownanie — TypeScript: typowanie strukturalne i klasy

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="ts-u-strukturalne-rownanie", domain="typescript", difficulty=5,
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
             expect="Strukturalnie tak, ale prywatne pola wymagają tej samej deklaracji.")
]


def fill() -> None:
    register(_T)
