# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rx-v-zachlanne-a-leniwe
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
"""rx-v-zachlanne-a-leniwe — Regex: zachłanne i leniwe dopasowanie (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='rx-v-zachlanne-a-leniwe', domain='regex',
             level=5,
             tags=[],
             title='Regex: zachłanne i leniwe dopasowanie (V)',
             prompt='Wzorzec `<.*>` na tekście `<a><b>` dopasowuje całość, a nie dwa znaczniki. Wyjaśnij dlaczego i podaj dwa sposoby naprawy.',
             max_tokens=950,
             evaluator=must_have([
                 ['zachłann', 'zachlann', 'greedy', 'jak najwięcej', 'maksymaln'],
                 ['leniw', 'lazy', 'niechętn', 'niechet', 'jak najmniej', 'minimaln'],
                 ['*?', '+?', '??', 'kwantyfikator leniwy', 'kwantyfikator leniwy'],
                 ['[^>]', '[^]', 'klasa negacji', 'negacji `[^'],
             ]),
             solution='Kwantytator domyślnie jest ZACHŁANNY: próbuje dopasować JAK NAJWIĘCEJ znaków, więc `.*` pożera `<a><b>` do samego końca, a potem cofa się tylko tyle, ile trzeba, by dopasować ostatnie `>` — stąd jeden wielki wynik zamiast dwóch. Dwa sposoby naprawy: (1) kwantyfikator LENIWY, czyli `*?` / `+?` / `??` — dopasowuje JAK NAJMNIEJ znaków, więc kończy się na pierwszym `>`; (2) użycie KLASY NEGACJI `[^>]*`, która w ogóle nie pozwala przekroczyć znaku kończącego. Wariant z klasą negacji jest zwykle szybszy i odporniejszy na katastroficzne cofanie. Uwaga: dla zagnieżdżonych struktur regex nie wystarcza — potrzebny parser, bo HTML i XML nie są językami regularnymi.',
             expect="""Kwantytator domyślnie jest ZACHŁANNY: próbuje dopasować JAK NAJWIĘCEJ znaków, więc `.*` pożera `<a><b>` do samego końca, a potem cofa się tylko tyle, ile trzeba, by dopasować ostatnie `>` — stąd jeden wielki wynik zamiast dwóch.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: leniw, lazy, niechętn, niechet, jak najmniej, minimaln, *?, +?, ??, kwantyfikator leniwy, kwantyfikator leniwy, [^>], [^], klasa negacji, negacji `[^.""")
]


def fill() -> None:
    register(_T)
