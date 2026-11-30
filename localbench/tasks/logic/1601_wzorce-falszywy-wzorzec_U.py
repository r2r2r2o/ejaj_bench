# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wzorce-falszywy-wzorzec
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""wzorce-falszywy-wzorzec — Wykrywanie wzorców: kiedy wzorzec jest przypadkiem (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wzorce-falszywy-wzorzec", domain="wzorce", level=6,
             title="Wykrywanie wzorców: kiedy wzorzec jest przypadkiem (ekstremalne)",
             prompt=("W 20 kolejnych rzutach monetą wypadło: O O R R O R R R O O R O R R O R R O R R "
                     "(O=orzeł, R=reszka). Kolega mówi: „Widać wyraźny wzorzec, co drugi to reszka, "
                     "moneta jest tendencyjna”. Podaj dwa powody, dla których to nadinterpretacja, "
                     "i wyjaśnij rolę wielokrotnego testowania."),
             max_tokens=600,
             evaluator=must_have([
                 [["przypadk", "losow", "losowy"]],
                 # „20" jest w treści (20 rzutów) — wymagamy OCENY, że próba jest za mała
                 [["krotk", "krótk", "mala prob", "mała próba", "za malo", "za mało",
                   "zbyt malo", "zbyt mało", "20 rzutow to", "20 rzutów to", "malo danych"]],
                 [["wielokrotn", "wielu test", "wielu porownan", "wielu porównań", "multiple",
                   "testowan", "testowań", "szukanie wzorc"]],
                 [["p-value", "istotnos", "istotność", "probabilit", "prawdopodobienstw",
                   "prawdopodobieństw"]],
             ]),
             expect="1) Wzorzec może być czystym przypadkiem — przy 2^20 możliwych ciągów zawsze "
                    "znajdziemy jakiś „ładny” fragment. 2) W tej krótkiej próbie 12 reszek z 20 "
                    "nie daje mocnych dowodów tendencyjności; moc testu zależy od wielkości efektu. "
                    "3) Szukanie wzorca PO zobaczeniu danych to "
                    "wielokrotne testowanie — trzeba by z góry ustalić hipotezę i policzyć p-value "
                    "z poprawką na liczbę porównań (Bonferroni).",
             solution="(1) Krótka próba (20 rzutów) — taki „wzorzec” łatwo wyjdzie przypadkiem. "
                      "(2) Wzorzec dostrzeżony po fakcie to wielokrotne testowanie: przeglądając "
                      "wiele fragmentów, zawsze coś „pasi”. Bez z góry postawionej hipotezy i "
                      "p-value z poprawką na liczbę porównań to nadinterpretacja.")
]


def fill() -> None:
    register(_T)
