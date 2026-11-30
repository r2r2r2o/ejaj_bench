# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=llm-v-kontekst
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
"""llm-v-kontekst — LLM: okno kontekstu a pamięć (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="llm-v-kontekst", domain="llm", level=5, tags=["statyczna"],
             title="LLM: okno kontekstu a pamięć (very hard)",
             prompt=(
                 "Użytkownik mówi: „model ma 128k kontekstu, więc pamięta całą naszą "
                 "rozmowę”.\n"
                 "a) Co dokładnie znaczy okno kontekstu?\n"
                 "b) Co się dzieje z tekstem po przekroczeniu limitu?\n"
                 "c) Dlaczego model nie „pamięta” między sesjami?\n"
                 "d) Czym jest „lost in the middle”?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["token", "żeton", "zeton"],
                 ["okno", "kontekst", "limit"],
                 ["obcię", "obcie", "ucię", "ucie", "usunię", "usunie", "podsumowani"],
                 ["bezstanow", "bez stanu", "stateless", "nie przechowuje", "wagi"],
                 ["środk", "srodk", "początk", "poczatk", "uwag"],
             ]),
             solution=(
                 'a) Okno kontekstu to maksymalna liczba TOKENÓW, które model widzi '
                 'naraz (prompt + odpowiedź) — nie jest to pamięć trwała.\n'
                 'b) Po przekroczeniu limitu najstarsze fragmenty są obcinane (ucięte) lub '
                 'podsumowywane; model ich po prostu nie widzi.\n'
                 'c) Model jest bezstanowy (stateless) — między sesjami nie przechowuje '
                 'niczego; „pamięć” to zwykle wklejanie historii do promptu.\n'
                 'd) „Lost in the middle”: informacje w środku długiego kontekstu są '
                 'wykorzystywane gorzej niż na początku i końcu.'
             ),
             expect="""Tokeny naraz; obcinanie; bezstanowy; lost in the middle.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: okno, kontekst, limit, obcię, obcie, ucię, ucie, usunię, usunie, podsumowani, środk, srodk, początk, poczatk, uwag.""")
]


def fill() -> None:
    register(_T)
