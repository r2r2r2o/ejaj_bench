# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=rozum-u-trzej-swiadkowie
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""rozum-u-trzej-swiadkowie — Rozumowanie: trzej świadkowie, jeden sprawca (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_UNDECIDED = (r'\bnie (?:da sie|mozna|sposob)\b[^.;\n]{0,40}(?:rozstrzyg|ustalic|wskazac|okreslic|stwierdzic|jednoznaczn)\w*'
              r'|niejednoznaczn\w*|\bza malo (?:danych|informacji)|niewystarczaj\w*|brak\w* jednoznaczn\w*'
              r'|\bdwa (?:mozliwe |rowne |rownoprawne )?(?:przypadki|rozwiazania|scenariusze|warianty)'
              r'|\bdwie (?:mozliwosci|odpowiedzi)|\bobie (?:mozliwosci|wersje)\b|\bdwoch (?:mozliwych )?(?:sprawcow|kandydatow)')
_A_AND_C = (r'\ba\s*(?:,|i|oraz|albo|lub|or|and|/)\s*(?:winn\w*\s+(?:jest\s+|byl\s+)?)?c\b'
            r'|\bc\s*(?:,|i|oraz|albo|lub|or|and|/)\s*(?:winn\w*\s+(?:jest\s+|byl\s+)?)?a\b')
_B_POSSIBLE = (r'(?:winn\w*|sprawc\w*|moze\s+(?:to\s+)?byc|mozliw\w*|kandydat\w*)[^.;\n]{0,25}?'
               r'\b(?:a,\s*b|b\s*(?:albo|lub|i|oraz|,)\s*[ac]|[ac]\s*(?:,|albo|lub|i|oraz)\s*b)\b')
_TWO_LIARS = (r'\b(?:klami\w*|klamie|klamal\w*)\s+(?:wtedy\s+)?(?:dwoch|dwaj|obaj|obydwaj|b i c|c i b|dwie osoby)'
              r'|\bdwoch\s+klamc\w*|\bdwaj\s+klamc\w*|\bdwa klamstw\w*|\b(?:b i c|c i b)\s+(?:wtedy\s+)?klami\w*'
              r'|\bklamc\w*\s+(?:bylo|byloby|jest)\s+(?:dwoch|dwu)')
_ONE_LIAR = (r'\b(?:klami\w*|klamie)\s+(?:tylko|wylacznie|jedynie|sam\w*)\s+[ac]\b'
             r'|\b(?:tylko|wylacznie|jedynie)\s+[ac]\s+klam\w*|\bklamie\s+(?:dokladnie\s+)?jeden\b')
_HYPOTHESIS = r'(?:jesli|jezeli|gdyby|gdy|zalozmy|zalozenie|przypadek|wariant|sprawdzmy|zakladajac|przy)\W+(?:\w+\W+){0,2}$'


def _witnesses(text: str, _ref: str = '') -> tuple[float, str]:
    """Wynik 0/1: sprawcy nie da się wskazać jednoznacznie — pasują A i C. Wymagamy śladu
    sprawdzenia: przy B kłamie dwóch świadków albo w zgodnym przypadku kłamie tylko A (C). Wskazanie jednej osoby jako winnej (poza
    rozpatrywanym przypadkiem), dopuszczenie B albo fałszywe twierdzenie, że kłamca nie
    jest sprawcą (w obu zgodnych przypadkach kłamie sam sprawca), zeruje odpowiedź."""
    body = fold_diacritics(presentation_text(text)).casefold()
    # Cytowane zeznania („B albo C”) to treść zagadki, nie wskazanie możliwych sprawców.
    unquoted = re.sub(r'[„"“][^”"“„]{0,80}[”"]', ' ', body)
    single = False
    for match in re.finditer(r'\bwinn\w*\s+(?:jest|byl)\s+(?:tylko\s+)?([abc])\b(?!\s*(?:albo|lub|i|oraz|,|/))', body):
        if not re.search(_HYPOTHESIS, body[max(0, match.start() - 40):match.start()]):
            single = True
    checks = {
        'nierozstrzygalne': bool(re.search(_UNDECIDED, body)),
        'A i C': bool(re.search(_A_AND_C, body)) or all(
            bool(re.search(rf'\bwinn\w*\s+(?:jest\s+|byl\s+)?{who}\b', body)) == (who != 'b') for who in 'abc'),
        'sprawdzenie przypadków': bool(re.search(_TWO_LIARS, body) or re.search(_ONE_LIAR, body)),
    }
    errors = {
        'B dopuszczony': bool(re.search(_B_POSSIBLE, unquoted)),
        'jeden winny': single,
        'kłamca nie jest sprawcą': bool(re.search(r'klamc\w*\s+nie\s+jest\s+sprawc\w*', body)),
    }
    ok = all(checks.values()) and not any(errors.values())
    return float(ok), ' | '.join([f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items()]
                                 + [k for k, v in errors.items() if v])


_T: list[Task] = [
    Task(key="rozum-u-trzej-swiadkowie", domain="rozumowanie",
             level=6,
             title="Rozumowanie: trzej świadkowie, jeden sprawca (U)",
             prompt=(
                 "Trzej świadkowie opisują sprawcę. A: „To był B albo C”. B: „To nie byłem ja”. "
                 "C: „To był A”. Wiadomo, że dokładnie JEDEN świadek kłamie, a sprawcą jest "
                 "jedna z tych trzech osób. Kto jest winny?"
             ),
             max_tokens=1050,
             evaluator=_witnesses,
             solution=(
                 "Sprawdźmy każde założenie. Jeśli WINNY jest A: zdanie A („B albo C”) jest "
                 "FAŁSZYWE, zdanie B („nie ja”) PRAWDZIWE, zdanie C („to był A”) PRAWDZIWE — "
                 "kłamie dokładnie JEDEN, warunek spełniony. Jeśli winny jest B: A mówi prawdę, "
                 "B KŁAMIE, C kłamie — kłamie DWÓCH, odpada. Jeśli winny jest C: A mówi prawdę, "
                 "B mówi prawdę, C kłamie — kłamie jeden, warunek też spełniony! Mamy więc DWA "
                 "przypadki zgodne z warunkiem (A albo C), więc przy tych trzech zdaniach "
                 "odpowiedź nie jest jednoznaczna. To jest sedno zagadki: w większości wersji "
                 "zadań tego typu zapomina się o sprawdzeniu WSZYSTKICH podstawień i ogłasza "
                 "pierwsze, które „pasuje”. Poprawna odpowiedź brzmi więc: danych jest za mało, "
                 "żeby wskazać sprawcę jednoznacznie — A i C spełniają warunki, a różni je "
                 "dodatkowa informacja, której nie mamy: np. prawdomówność A wskazałaby C, "
                 "a jego kłamstwo wskazałoby A. Umiejętność powiedzenia „nie da się "
                 "rozstrzygnąć” jest tu ważniejsza niż szybkie wskazanie winnego."
             ),
             expect="Dwa przypadki zgodne z warunkiem (A i C) — dane nie wystarczają do "
                    "jednoznacznego wskazania; B odpada, bo kłamie dwóch.")
]


def fill() -> None:
    register(_T)
