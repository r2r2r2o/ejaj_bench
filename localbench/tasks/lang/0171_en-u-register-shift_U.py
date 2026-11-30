# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-u-register-shift
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""en-u-register-shift — English: register shift formal ↔ informal (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-u-register-shift", domain="angielski", level=6, tags=["statyczna"],
             title="English: register shift formal ↔ informal (ultra hard)",
             prompt=(
                 "Przekształć mail „Hey, so we kinda need the report asap, can you like send it?” "
                 "na wersję formalną i wyjaśnij, co dokładnie zmieniasz."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["dear", "i am writing", "writing to"],
                 ["would", "could you", "kindly", "please"],
                 ["as soon as possible", "at your earliest convenience", "as soon as"],
                 ["kinda", "like", "hey", "filler", "wypełniacz", "wypelniacz", "nieformaln"],
                 ["kontrakcj", "contraction", "i'm", "i am"],
                 ["ton", "rejestr", "register", "formaln", "uprzejm"],
             ]),
             solution=(
                 "Wersja: „Dear [Name], Could you please send us the report as soon as possible? "
                 "Thank you for your assistance. Best regards, [Name]”. Zmiany: nieformalne "
                 "„Hey”, „kinda” i wypełniacz „like” zastąpiono formalnym zwrotem i rzeczową "
                 "prośbą; skrót „asap” rozwinięto do „as soon as possible”, zachowując pilność. "
                 "`Could you please` zwiększa uprzejmość, a pozdrowienie i podpis nadają wiadomości "
                 "formalny rejestr. W oryginale nie było kontrakcji do rozwinięcia; nowa wersja "
                 "również ich nie używa."
             ),
             expect="Dear/I am writing, could you please, as soon as possible, bez kinda/like, bez kontrakcji.")
]


def fill() -> None:
    register(_T)
