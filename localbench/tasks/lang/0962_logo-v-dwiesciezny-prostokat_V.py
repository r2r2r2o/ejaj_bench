# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-v-dwiesciezny-prostokat
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=web_api_formaty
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
"""logo-v-dwiesciezny-prostokat — Logo: rekurencyjna spirala z malejącym krokiem

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have, reject_specific_claim

_T: list[Task] = [
    Task(key="logo-v-dwiesciezny-prostokat", domain="logo", level=5,
             title="Logo: rekurencyjna spirala z malejącym krokiem",
             prompt=(
                 "Napisz procedurę `schodki :n :bok`, która dla :n = 0 nic nie rysuje, a dla "
                 ":n > 0 rysuje odcinek i wywołuje się z mniejszym licznikiem oraz zmienionym "
                 "bokiem, za każdym razem skręcając o 90 stopni. Wywołaj ją tak, by powstała "
                 "spirala z 6 odcinków (przy stałym boku powstałby kwadrat, nie spirala)."
             ),
             max_tokens=650,
             # F0455: stały :bok w rekurencji domyka kwadrat po 4 odcinkach i go
             # odtwarza — spirala wymaga zmiany długości boku w każdym wywołaniu.
             # Rekurencja ze stałym bokiem (bez operatora po :bok) to błędna teza.
             evaluator=reject_specific_claim(must_have([
                 ["to schodki", "schodki"],
                 ["if :n > 0", "if 0 < :n", "if :n &gt; 0"],
                 ["schodki :n - 1"],
                 ["rt 90", "right 90"],
                 ["schodki 6", "schodki 6 50", "schodki 6 60", "schodki 6 100"],
                 ["forward :bok", "fd :bok"],
                 [":bok -", ":bok +", ":bok *", ":bok /", "bok - 10", "bok + 10",
                  "make \"bok", "zmniejsz", "skróć", "skroc", "krótszy", "krotszy",
                  "dłuższy", "dluzszy", "maleje", "malej", "rośnie", "rosnie"],
             ]), [r"schodki\s+:n\s*-\s*1\s+:bok(?!\s*[-+*/])"]),
             solution=(
                 "to schodki :n :bok\n"
                 "  if :n > 0 [\n"
                 "    fd :bok\n"
                 "    rt 90\n"
                 "    schodki :n - 1 :bok - 10\n"
                 "  ]\n"
                 "end\n\n"
                 "schodki 6 60"
             ),
             expect="""Rekurencja z warunkiem :n > 0, obrót 90, bok maleje o 10 (60..10), wywołanie schodki 6 60.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: if :n > 0, if 0 < :n, if :n &gt; 0, schodki :n - 1, rt 90, right 90, forward :bok, fd :bok.""")
]


def fill() -> None:
    register(_T)
