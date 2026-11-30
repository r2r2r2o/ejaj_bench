# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=powerbi-v-relacja-nieaktywna
# verifier_kind=consistency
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
"""powerbi-v-relacja-nieaktywna — Power BI: relacja nieaktywna nie filtruje (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _pbi_kierunek(text: str, reference: str = '') -> tuple[float, str]:
    import re
    from localbench.util import fold_diacritics

    body = fold_diacritics((text or '').lower()).translate(str.maketrans('', '', '„”"`*'))
    one = r'(?:stron\w*\s+)?(?:jeden|jednej|jednego|1|(?:tabel\w*\s+)?wymiar\w*)'
    many = r'(?:stron\w*\s+)?(?:wiele|wielu|\*|(?:tabel\w*\s+)?fakt\w*)'
    flow = r'(?:od|z|ze)\s+{}\s+(?:do|na|w strone)\s+{}(?!\w)'
    one_way = bool(re.search(flow.format(one, many), body))
    two_way = bool(re.search(
        r'\b(?:both|dwukierunkow\w*)\b[^.!?;\n]{0,70}\b(?:obu|obydwu|dwoch)\s+kierunk\w*', body,
    ))
    setting = bool(re.search(r'\b(?:cross.?filter direction|jednokierunkow\w*|dwukierunkow\w*|single|both)\b', body))
    wrong = bool(re.search(
        r'\b(?:kierun\w*[^.\n]{0,70}(?<!nie )\b(?:ustawia\w*|okresla\w*|wynika|zalezy)'
        r'[^.\n]{0,45}\bon\s+update\s+cascade|poprzez\s+aktualizacj\w*\s+klucz\w*\s+obc\w*)', body,
    )) or bool(re.search(
        rf'\b(?:jednokierunkow\w*|single)\b[^.!?;\n]{{0,70}}' + flow.format(many, one), body,
    ))
    score = 0.5 * setting + 0.5 * (one_way or two_way)
    detail = f'ustawienie={setting} | przepływ={one_way or two_way} | sprzeczność={wrong}'
    return (min(score, 0.25) if wrong else score), detail

_T: list[Task] = [
    Task(key='powerbi-v-relacja-nieaktywna', domain='powerbi',
             level=5,
             tags=['statyczna'],
             title='Power BI: relacja nieaktywna nie filtruje (V)',
             prompt='Dwie tabele są połączone relacją, ale wizualizacja nie reaguje na filtr z jednej z nich, choć w modelu widać połączenie. Co decyduje o kierunku filtrowania?',
             max_tokens=950,
             evaluator=_pbi_kierunek,
             solution='Decyduje ustawienie Cross filter direction relacji w modelu. W relacji jeden-do-wielu tryb Single propaguje filtr od strony „jeden” do strony „wiele”, a Both w obu kierunkach. Sprawdź też aktywność relacji: nieaktywna nie propaguje filtru domyślnie, niezależnie od ustawionego kierunku.',
             expect='Relacja w modelu ma KIERUNEK filtrowania: jednokierunkowy (od strony „jeden” do „wiele”) lub dwukierunkowy.')
]


def fill() -> None:
    register(_T)
