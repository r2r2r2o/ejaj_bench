# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=fil-v-problem-zla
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
"""fil-v-problem-zla — Teologia filozoficzna: problem zła

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="fil-v-problem-zla", domain="filozofia", level=5,
             title="Teologia filozoficzna: problem zła",
             prompt=("Sformułuj logiczny problem zła. Czy same zdania o wszechmocy, "
                     "wszechdobroci i istnieniu zła tworzą sprzeczność? Podaj potrzebne "
                     "dodatkowe przesłanki i możliwą odpowiedź na ten argument."),
             max_tokens=600,
             evaluator=must_have([["nie są formalnie sprzeczne", "nie sa formalnie sprzeczne", "same nie są sprzeczne", "same nie sa sprzeczne"],
                                  ["usun", "zapob", "elimin"],
                                  ["wszechmoc", "wszechdobr"],
                                  ["teodyce", "większ", "wieksz", "powód", "powod"]]),
             solution="Same trzy twierdzenia nie są formalnie sprzeczne. Potrzebna jest dodatkowa PRZESŁANKA, że wszechmocny i wszechdobry byt wie o złu i może oraz chce mu ZAPOBIEC, bez nadrzędnego powodu, by je dopuścić. TEODYCEA może kwestionować tę przesłankę, wskazując np. na większe dobro; nie rozstrzyga to automatycznie sporu.",
             expect="""Sprzeczność wymaga dodatkowych przesłanek o wiedzy, mocy i chęci zapobiegania złu; możliwa teodycea.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: nie są formalnie sprzeczne, nie sa formalnie sprzeczne, same nie są sprzeczne, same nie sa sprzeczne, wszechmoc, wszechdobr.""")
]


def fill() -> None:
    register(_T)
