# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wiedza-u-porownanie-skal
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
"""wiedza-u-porownanie-skal — Wiedza: porównanie skal astronomicznych (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="wiedza-u-porownanie-skal", domain="wiedza", level=6, tags=["statyczna"],
             title="Wiedza: porównanie skal astronomicznych (ultra hard)",
             prompt=(
                 "Ile razy Księżyc jest bliżej Ziemi niż Słońce? Jak to policzyć z typowych danych "
                 "i dlaczego wynik jest zaskakujący?"
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["384", "384 000", "384000", "tysięcy kilometrów", "tysiecy kilometrow"],
                 ["150", "149", "milionów", "milionow", "au"],
                 ["400", "czterysta"],
                 ["średnic", "srednic", "rozmiar", "kątow", "katow"],
                 ["zaćmien", "zacmien", "zasłani", "zaslani", "pokrywa"],
                 ["przypadek", "zbieg", "zbieżnoś", "zbieznos", "zdumiewaj"],
             ]),
             solution=(
                 "Księżyc jest średnio ok. 384 000 km od Ziemi, a Słońce ok. 150 MILIONÓW km — "
                 "czyli Słońce jest około 400 RAZY dalej. Zaskakujące jest to, że Słońce ma też "
                 "około 400 razy większą ŚREDNICĘ, więc na niebie oba ciała mają niemal ten sam "
                 "rozmiar KĄTOWY — dlatego podczas ZAĆMIENIA Księżyc niemal dokładnie ZASŁANIA "
                 "Słońce. To ZBIEG okoliczności (przypadek), a nie reguła fizyki."
             ),
             expect="""384 tys. km vs 150 mln km → ~400×; Słońce też ~400× większe → ten sam rozmiar kątowy.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: zaćmien, zacmien, zasłani, zaslani, pokrywa, przypadek, zbieg, zbieżnoś, zbieznos, zdumiewaj.""")
]


def fill() -> None:
    register(_T)
