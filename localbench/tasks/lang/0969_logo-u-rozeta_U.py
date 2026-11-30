# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-u-rozeta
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
"""logo-u-rozeta — Logo: rozeta z obróconych figur

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-u-rozeta", domain="logo", level=6,
             title="Logo: rozeta z obróconych figur",
             prompt=(
                 "Narysuj rozetę z dwunastoma ramionami: każde ramię to figura foremna o trzech "
                 "bokach, a po jej narysowaniu żółw odsuwa się od punktu centralnego i skręca tak, by "
                 "kolejne ramię wypadło obok. Zwróć kod w ```logo."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["repeat 12", "12 ["],
                 ["rt 30", "360 / 12"],
                 ["trójkąt", "repeat 3"],
                 ["pu fd", "pd fd", "pu fd 60", "pd", "penup", "pendown", "pióro do góry", "pioro do gory"],
                 ["środk", "wokół"],
                 ["obrót", "kąt"],
             ]),
             solution=(
                 "repeat 12 [\n"
                 "  repeat 3 [fd 40 rt 120]\n"
                 "  pu fd 60 pd\n"
                 "  rt 30\n"
                 "]\n\n"
                 "; 12 ramion, skręt 360 / 12 = 30 stopni po każdej figurze.\n"
                 "; Wzór obraca się WOKÓŁ ŚRODKA, bo po narysowaniu trójkąta żółw odsuwa się od\n"
                 "; punktu centralnego, a potem obraca o kąt 30 i rysuje kolejny."
             ),
             expect="""repeat 12, wewnętrzny trójkąt, skręt 30 stopni.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: rt 30, 360 / 12, pu fd, pd fd, pu fd 60, pd, penup, pendown, pióro do góry, pioro do gory, środk, wokół.""")
]


def fill() -> None:
    register(_T)
