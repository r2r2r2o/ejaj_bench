# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-h-srednia-a-mediana-dochnen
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
"""stat-h-srednia-a-mediana-dochnen — Statystyka: średnia a mediana (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

def _srednia_mediana_wyplat(text: str, reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics

    body = fold_diacritics(re.sub(r'[*`]', '', text or '').lower())

    def amounts(label: str) -> set[float]:
        pattern = (
            rf'\b{label}(?:[ \t]+(?:arytmetyczna|wynagrodzen\w*|plac\w*|pensj\w*))?'
            r'[ \t]*(?:wynosi|jest|to|[:=])?[ \t]*'
            r'(-?(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+)(?:[.,]\d+)?)'
            r'(?!\d|[.,]\d)(?:[ \t]*(tys\b\.?|tysiecy\b))?'
        )
        return {
            float(re.sub(r'\s+', '', m.group(1)).replace(',', '.')) * (1000 if m.group(2) else 1)
            for m in re.finditer(pattern, body)
        }

    mean, median = amounts('srednia'), amounts('mediana')
    if 4000 in mean and 7600 in median:
        return 0.0, 'jawnie zamieniono średnią z medianą'

    typical = bool(re.search(
        r'\b(?:mediana|wartosc srodkowa)\b[^.!?;\n]{0,80}'
        r'(?:lepiej\s+(?:opisuj\w*|oddaj\w*|reprezentuj\w*)|odporn\w*\s+na\s+skrajn\w*)'
        r'|\btypow\w*[^.!?;\n]{0,60}\blepiej\s+opisuj\w*\s+mediana\b', body,
    ))
    mean_ok, median_ok = mean == {7600}, median == {4000}
    score = 0.375 * (mean_ok + median_ok) + 0.25 * typical
    return score, f'średnia={mean_ok} | mediana={median_ok} | typowa płaca={typical}'

_T: list[Task] = [
    Task(key='stat-h-srednia-a-mediana-dochnen', domain='statystyka', level=4, tags=["edge"],
             title='Statystyka: średnia a mediana (H)',
             prompt='W firmie 9 osób zarabia po 4 tys. zł, a prezes 40 tys. zł. Ile wynosi średnia, ile mediana i która lepiej opisuje „typowe” wynagrodzenie?',
             max_tokens=900,
             evaluator=_srednia_mediana_wyplat,
             solution='Średnia wynosi 7600 zł: (9 × 4000 + 40 000) / 10. Mediana wynosi 4000 zł: po posortowaniu piąta i szósta pensja są równe 4000 zł. Mediana lepiej opisuje typowe wynagrodzenie, bo tyle zarabia dziewięć z dziesięciu osób, a wysoka pensja prezesa podnosi średnią.',
             expect='Średnia 7600 zł, mediana 4000 zł. „Typowe” wynagrodzenie lepiej opisuje mediana — jest odporna na wartość skrajną (pensję prezesa).')
]


def fill() -> None:
    register(_T)
