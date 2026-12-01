# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-vhard-1-berkeley
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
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
"""stat-vhard-1-berkeley — Statystyka: paradoks Berkeley na liczbach (ekstremalne)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from fractions import Fraction
import re

from localbench.answer_fields import presentation_text, scalar
from localbench.util import fold_diacritics


_SECTION = re.compile(r'(?<!\w)(?:(?:na\s+|kierunek\s+)?([ab])\s*:|(lacznie)\b\s*:?)')
_RATE = r'\d+\s*/\s*\d+|\d+(?:[.,]\d+)?\s*%'
_REFERENCE = ('A: mężczyźni 60%, kobiety 50% — A faworyzuje mężczyzn.\n'
              'B: mężczyźni 10%, kobiety 40% — B faworyzuje kobiety.\n'
              'Łącznie: mężczyźni 13/30, kobiety 65/150 — remis.\n'
              'To nie jest odwrócenie Simpsona: warstwy idą w przeciwnych kierunkach, '
              'a łączny wynik daje remis.')


def _berkeley(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).lower())
    sections = list(_SECTION.finditer(body))
    values = {key: ([], []) for key in ('a', 'b', 'lacznie')}
    summary = []
    for i, marker in enumerate(sections):
        key = marker[1] or marker[2]
        segment = body[marker.end():sections[i + 1].start() if i + 1 < len(sections) else len(body)]
        for sex, bucket in zip((r'mezczyzn\w*', r'kobiet\w*'), values[key]):
            bucket.extend(scalar(m) for m in re.findall(rf'\b{sex}\s*[:=]?\s*({_RATE})', segment))
        if key == 'lacznie' and not any(values[key]):
            summary.extend(scalar(m) for m in re.findall(_RATE, segment))

    def correct(bucket, target, tolerance: int | Fraction = 0):
        return bool(bucket) and all(v is not None and abs(v - target) <= tolerance for v in bucket)

    a = all(correct(v, p) for v, p in zip(values['a'], (Fraction(3, 5), Fraction(1, 2))))
    b = all(correct(v, p) for v, p in zip(values['b'], (Fraction(1, 10), Fraction(2, 5))))
    total, tolerance = Fraction(13, 30), Fraction(1, 2000)
    both = all(correct(v, total, tolerance) for v in values['lacznie'])
    both |= not any(values['lacznie']) and len(summary) == 2 and correct(summary, total, tolerance)
    reason = bool(re.search(r'przeciwn\w*\s+kierunk', body) and re.search(
        r'\b(?:nie (?:jest|ma|odwraca|zachodzi)|brak)\b[^.\n]{0,40}\bodwroc\w*', body))
    if not both and not reason:
        return 0.0, 'brak wyniku łącznego i wniosku, same dane wejściowe nie wystarczą'
    wrong = re.search(r'\b(?:a (?:faworyzuje|sprzyja) kobiet|b (?:faworyzuje|sprzyja) mezczyzn)', body)
    score = sum((a, b, both, reason)) / 4
    return (score if a and b and both and reason and not wrong else min(score, 0.5)), f'A={a}, B={b}, łącznie={both}, odwrócenie={reason and not wrong}'

_T: list[Task] = [
    Task(key="stat-vhard-1-berkeley", domain="statystyka", level=6,
             tags=["edge"],
             title="Statystyka: paradoks Berkeley na liczbach (ekstremalne)",
             prompt=("Przyjęcia na dwa kierunki:\n"
                     "• Kierunek A: mężczyźni 60/100, kobiety 25/50.\n"
                     "• Kierunek B: mężczyźni 5/50, kobiety 40/100.\n"
                     "Dla każdej płci jest łącznie 150 zgłoszeń. "
                     "Policz odsetki przyjęć dla obu płci na każdym kierunku i porównaj z wynikiem "
                     "łącznym. Który kierunek faworyzuje kobiety, a który mężczyzn? Sprawdź na "
                     "liczbach, czy wynik łączny rzeczywiście ODWRACA kierunek zależności między "
                     "płcią a przyjęciem, i nazwij to, co pokazują te liczby. Wyniki zapisz w "
                     "wierszach `A: mężczyźni <odsetek>, kobiety <odsetek>`, `B: ...`, "
                     "`Łącznie: ...`. Użyj procentów lub ułamków i dodaj uzasadnienie."),
             max_tokens=600,
             evaluator=_berkeley,
             expect="Kierunek A faworyzuje mężczyzn (60/100 = 60% vs 25/50 = 50%), kierunek B "
                    "faworyzuje kobiety (40/100 = 40% vs 5/50 = 10%). Łącznie obie płcie mają "
                    "dokładnie 43,3% (65/150, remis), bo kobiety częściej aplikowały na "
                    "trudniejszy kierunek. To NIE jest klasyczne odwrócenie Simpsona: warstwy "
                    "idą w przeciwnych kierunkach, a agregacja daje remis, nie odwrócenie.",
             solution=_REFERENCE)
]


def fill() -> None:
    register(_T)
