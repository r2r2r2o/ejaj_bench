# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=regex-u-katastroficzne-cofanie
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
"""regex-u-katastroficzne-cofanie — Regex: katastroficzne cofanie się (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.static_eval import must_have

_T: list[Task] = [
    Task(key='regex-u-katastroficzne-cofanie', domain='regex',
             level=6,
             tags=[],
             title='Regex: katastroficzne cofanie się (U)',
             prompt='Wyrażenie zagnieżdżone z kwantyfikatorami działa na krótkich tekstach, a na dłuższych zawiesza aplikację. Wyjaśnij mechanizm i podaj dwie poprawki.',
             max_tokens=1100,
             evaluator=must_have([
                 ['cofani', 'backtracking', 'cofa'],
                 ['wykładnicz', 'wykladnicz', '2^n', 'eksponenc'],
                 ['zagnieżdżon', 'zagniezdzon', 'kwantyfikator'],
                 ['atomow', 'possessive', 'klas', 'negacj', 'uporz'],
             ]),
             solution='Silnik cofa się (BACKTRACKING) po wszystkich możliwych podziałach tekstu. Przy ZAGNIEŻDŻONYCH KWANTYFIKATORACH (np. (a+)+) liczba kombinacji rośnie WYKŁADNICZO z długością tekstu — stąd zawieszenie na dłuższych danych. Poprawki: (1) usunąć zagnieżdżenie przez KLASĘ NEGACJI albo zmianę struktury, żeby każdy znak był testowany raz; (2) użyć kwantyfikatorów ATOMOWYCH (possessive) albo grup bez cofania, a w silnikach, które to wspierają — trybu liniowego. Trzecia droga: ograniczyć długość danych wejściowych i dodać limit czasu. Zasada: wyrażenie, które „działa na przykłądzie”, może być katastrofalne na danych produkcyjnych — testować na długich, powtarzalnych tekstach.', expect="""Silnik cofa się (BACKTRACKING) po wszystkich możliwych podziałach tekstu. Przy ZAGNIEŻDŻONYCH KWANTYFIKATORACH (np. (a+)+) liczba kombinacji rośnie WYKŁADNICZO z długością tekstu — stąd zawieszenie na dłuższych danych. Poprawki: (1) usunąć zagnieżdżenie przez KLASĘ NEGACJI albo zmianę struktury, żeby każdy znak był testowany raz; (2) użyć kwantyfikatorów ATOMOWYCH (possessive) albo grup bez cofania, a w silnikach, które to wspierają — trybu liniowego. Trzecia droga: ograniczyć długość danych wejściowych i dodać limit czasu. Zasada: wyrażenie, które „działa na przykłądzie”, może być katastrofalne na danych produkcyjnych — testować na długich, powtarzalnych tekstach.""")
]


def fill() -> None:
    register(_T)
