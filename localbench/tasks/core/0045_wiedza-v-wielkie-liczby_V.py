# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-v-wielkie-liczby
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
"""wiedza-v-wielkie-liczby — Wiedza: skale wielkich liczb (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-v-wielkie-liczby", domain="wiedza", level=5, tags=["statyczna"],
             title="Wiedza: skale wielkich liczb (very hard)",
             prompt=(
                 "Ile zer ma bilion w skali długiej (polskiej) i krótkiej (amerykańskiej)?\n"
                 # B.2t: PROMPT PRZEFORMULOWANY — konkretny format. Powód: grupy
                 # łapały liczby „12" i „9" gdziekolwiek w tekście, więc odpowiedź
                 # podająca 12 zer dla OBU skal (merytorycznie błędna) dostawała
                 # pełny punkt, bo „9" trafiało w „USA często mówi się o miliardzie
                 # jako 10^9". Format wymusza przypisanie liczby do skali.
                 "Podaj odpowiedź w formacie: DŁUGA: <liczba zer>, KRÓTKA: <liczba zer>, "
                 "a potem jednym zdaniem wyjaśnij źródło pomyłek."
             ),
             max_tokens=600,
             evaluator=must_have([
                 # B.2t: liczba MUSI stać przy nazwie skali. Wcześniej „12" i „9"
                 # były osobnymi grupami i wystarczało, że gdziekolwiek w tekście
                 # padły — odpowiedź twierdząca, że OBIE skale mają 12 zer,
                 # dostawała pełny punkt (bo „9" trafiało w „10^9" o miliardzie).
                 ["dluga: 12", "długiej: 12", "dlugiej: 12", "dluga ma 12",
                  "długiej ma 12", "polskiej ma 12", "polski bilion ma 12",
                  "dlugiej (polskiej) bilion ma 12"],
                 ["krotka: 9", "krótka: 9", "krotkiej: 9", "krótkiej: 9",
                  "krotka ma 9", "krótkiej ma 9", "amerykanskiej ma 9",
                  "amerykański billion ma 9", "short scale ma 9"],
                 ["skali długiej", "skali dlugiej", "skala dluga", "long scale",
                  "skali krótkiej", "skali krotkiej", "short scale",
                  "dluga", "krotka", "długiej", "krótkiej"],
                 ["miliard", "tysiąc milionów", "tysiac milionow"],
                 # UWAGA: `_norm()` usuwa diakrytyki, więc „pomyłek" -> „pomylek".
                 # Wzorzec „pomyłk" (z ł) NIE trafia — potrzebne obie formy.
                 ["pomylk", "pomylek", "pomyłk", "pomyłek", "roznic", "różnic",
                  "nieporozumien", "nieporozumień"],
             ]),
             solution='DŁUGA: 12, KRÓTKA: 9. Polski bilion ma 12 zer (10^12), amerykański billion ma 9 zer — czyli to, co po polsku nazywamy miliardem (10^9). Stąd pomyłki w tłumaczeniach i w danych: amerykański „1 billion” to polski miliard, a nie bilion.',
             expect="Polski bilion ma 12 zer (skala długa, long scale); amerykański billion ma 9 zer (skala krótka, short scale) i oznacza polski miliard (10^9, tysiąc milionów); różnice skal prowadzą do nieporozumień i pomyłek w obliczeniach.")
]


def fill() -> None:
    register(_T)
