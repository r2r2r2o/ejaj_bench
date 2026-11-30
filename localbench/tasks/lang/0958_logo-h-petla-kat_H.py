# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-h-petla-kat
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""logo-h-petla-kat — Logo: kąt a liczba boków (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key="logo-h-petla-kat", domain="logo", level=4, tags=["edge", "statyczna"],
             title="Logo: kąt a liczba boków (hard)",
             prompt=(
                 "Program: `repeat 8 [forward 50 right 45]`.\n"
                 "a) Jaką figurę narysuje?\n"
                 "b) Ile wynosi suma wszystkich skrętów i dlaczego figura się zamyka?\n"
                 "c) Jak zmienić program, żeby powstał sześciokąt foremny?"
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["ośmiokąt", "osmio", "ośmiobok"],
                 ["360"],
                 ["8 × 45", "8×45", "osiem skrętów", "osiem skretow", "8 skrętów"],
                 ["60"],
             ]),
             solution=(
                 'a) Ośmiokąt foremny (8 boków).\n'
                 'b) Suma skrętów = 8 × 45° = 360°, czyli pełny obrót — dlatego żółw '
                 'wraca do pozycji wyjściowej i figura się zamyka.\n'
                 'c) Sześciokąt foremny: `repeat 6 [forward 50 right 60]` — skręt '
                 'zewnętrzny 60°, bo 360° / 6 = 60°.'
             ),
             expect="""Ośmiokąt foremny; suma 360°; repeat 6 z right 60.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: 8 × 45, 8×45, osiem skrętów, osiem skretow, 8 skrętów.""")
]


def fill() -> None:
    register(_T)
