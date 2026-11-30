# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-preposition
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""en-h-preposition — English: dependent prepositions (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="en-h-preposition", domain="angielski", level=4, tags=["edge", "statyczna"],
             title="English: dependent prepositions (hard)",
             prompt=(
                 "Uzupełnij: „I'm good ___ maths, depend ___ you, interested ___ art”. Wyjaśnij, dlaczego przyimki są tu problematyczne dla Polaków."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ['good at', 'at maths'],
                 ['depend on', 'on you'],
                 ['interested in', 'in art'],
                 ['brak reguły', 'trzeba zapamiętać', 'zależne od słowa', 'idiomatyczn'],
             ]),
             solution=(
                 "Poprawnie: „good AT maths”, „depend ON you”, „interested IN art”. Przyimki "
                 "zależą od konkretnego słowa (dependent prepositions) i NIE DA SIĘ ich "
                 "wytłumaczyć regułą ani przełożyć z polskiego — trzeba zapamiętać całe zwroty. "
                 "To Idiomatyczne połączenia, dlatego Polak przekłada „zainteresowany sztuką” "
                 "dosłownie i wychodzi „interested with”."
             ),
             expect="""at / on / in — zależne od słowa, idiomatyczne, do zapamiętania.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: good at, at maths, depend on, on you, interested in, in art.""")
]


def fill() -> None:
    register(_T)
