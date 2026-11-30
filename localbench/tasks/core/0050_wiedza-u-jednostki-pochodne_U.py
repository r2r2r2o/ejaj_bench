# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-u-jednostki-pochodne
# verifier_kind=consistency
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
"""wiedza-u-jednostki-pochodne — Wiedza: jednostki pochodne i ich sens (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-u-jednostki-pochodne", domain="wiedza", level=6, tags=["statyczna"],
             title="Wiedza: jednostki pochodne i ich sens (ultra hard)",
             prompt=(
                 'Jak powiązane są jednostki: niuton, dżul i wat? Zilustruj to przykładem podniesienia ciężarka o znanej masie na wysokość jednego metra w różnym czasie.'
             ),
             max_tokens=1200,
             evaluator=must_have([
                 ['kg·m/s', 'kg*m/s', 'siła to'],
                 ['energia', 'praca'],
                 ['moc', 'j/s', 'na sekundę'],
                 ['grawitacj', '9,8', '10 m/s'],
                 ['500', 'przyspieszeni'],
             ]),
             solution=(
                 "NIUTON (N) = kg·m/s² to jednostka SIŁY. DŻUL (J) = N·m to jednostka PRACY i "
                 "energii — siła razy droga. WAT (W) = J/S to MOC, czyli energia na SEKUNDĘ. "
                 "Przykład: podniesienie 50 kg na 1 m to praca ok. 500 J (50 kg × 10 m/s² "
                 "GRAWITACJA × 1 m). Jeśli zrobisz to w 1 SEKUNDĘ, MOC wynosi ok. 500 W — czyli "
                 "ponad pół kilowata."
             ),
             expect="N = kg·m/s² (siła), J = N·m (energia), W = J/s (moc); 50 kg na 1 m ≈ 500 J.")
]


def fill() -> None:
    register(_T)
