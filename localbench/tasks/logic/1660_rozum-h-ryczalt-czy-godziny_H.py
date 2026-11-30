# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-h-ryczalt-czy-godziny
# verifier_kind=rubric_judge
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
"""rozum-h-ryczalt-czy-godziny — Rozumowanie: ryczałt a koszt godzin (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rozum-h-ryczalt-czy-godziny', domain='rozumowanie', level=4, tags=["edge"],
             title='Rozumowanie: ryczałt a koszt godzin (H)',
             prompt='Dwie firmy remontowe. Pierwsza bierze 200 zł za roboczogodzinę i 0 zł opłaty stałej. Druga bierze 120 zł za roboczogodzinę plus 400 zł opłaty stałej. Przy jakiej liczbie godzin koszt jest równy i która firma jest tańsza przy krótkiej pracy?',
             max_tokens=900,
             evaluator=must_have([
                 ['pięć godzin', 'pieciu godzin', '5 godzin', '5 godz', 'pięciu godzin'],
                 ['bez opłaty stałej', 'bez oplaty stalej', 'nie płaci się', 'nie placi sie'],
                 ['stawka godzinowa', 'rozkłada', 'rozkłada'],
                 ['1000 zł', '600 zł', 'punkt przecięcia', 'punkt przeciecia'],
             ]),
             solution='Oba koszty to funkcje liniowe: pierwsza firma 200·h, druga 120·h + 400. Równość: 200·h = 120·h + 400, czyli 80·h = 400, więc h = 5 PIĘĆ GODZIN — wtedy obie faktury wynoszą po 1000 zł (200·5 = 120·5 + 400 = 1000). PRZY KRÓTKIEJ PRACY tańsza jest PIERWSZA firma, bo nie płaci się OPŁATY STAŁEJ: przy 3 godzinach 600 zł kontra 760 zł. DRUGA firma wygrywa dopiero powyżej pięciu godzin, bo jej stawka godzinowa jest niższa i rozkłada 400 zł opłaty stałej na więcej godzin. Wniosek ogólny: przy porównywaniu ofert nie wystarczy porównać stawek — trzeba znać przewidywany wolumen, bo punkt przecięcia leży w innym miejscu dla innych kwot.',
             expect="""Równość przy 5 godzinach (1000 zł). Przy krótkiej pracy tańsza pierwsza firma (brak opłaty stałej); druga wygrywa powyżej 5 godzin.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: bez opłaty stałej, bez oplaty stalej, nie płaci się, nie placi sie, stawka godzinowa, rozkłada, rozkłada.""")
]


def fill() -> None:
    register(_T)
