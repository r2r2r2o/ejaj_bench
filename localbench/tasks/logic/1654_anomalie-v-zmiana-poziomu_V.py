# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anomalie-v-zmiana-poziomu
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""anomalie-v-zmiana-poziomu — Anomalie: zmiana poziomu zamiast skoku (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='anomalie-v-zmiana-poziomu', domain='anomalie',
             level=5,
             tags=[],
             title='Anomalie: zmiana poziomu zamiast skoku (V)',
             prompt='Detektor porównujący przyrost między kolejnymi punktami z progiem nie zauważył awarii: każdy krok był mały, a po godzinie wartość była dwa razy większa. Jak wykryć takie zjawisko i jak różni się próg absolutny?',
             max_tokens=950,
             evaluator=must_have([
                 ['dryf', 'drift', 'pełzani', 'pelzani', 'powoln'],
                 ['poziom', 'poziomu', 'bazow'],
                 ['różnic', 'roznicy', 'pochodn', 'przyrost', 'nachyleni'],
                 ['okno', 'dług', 'dlug', 'trend', 'regresj'],
             ]),
             solution='Próg pojedynczego przyrostu może przeoczyć powolny DRYF: małe RÓŻNICE sumują się do dużej zmiany. Bezwzględny próg wartości może natomiast zadziałać po jego przekroczeniu, niezależnie od tempa. Sprawdzaj NACHYLENIE trendu i poziom względem historycznej linii BAZOWEJ lub długiego OKNA; można też użyć kumulatywnej sumy zmian i porównania z oczekiwanym modelem.',
             expect="""Małe przyrosty mogą ominąć próg różnicy; próg absolutny wykrywa przekroczenie. Wykrywaj dryf przez trend, bazę historyczną i długie okno.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: poziom, poziomu, bazow.""")
]


def fill() -> None:
    register(_T)
