# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=anomalie-wzorzec-sekwencji
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":1800,"typ":"string","wynik_pole":"wynik"}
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
"""anomalie-wzorzec-sekwencji — Wykrywanie wzorców: ukryta reguła sekwencji (bardzo trudne)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_NUMBER = r'(\d+)'
_NEXT = re.compile(
    rf'\b(?:nastepn\w+(?:\s+(?:liczb\w*|wyraz\w*|element\w*))?|dalej|po\s+23\s+nastepuje)'
    rf'\s*(?:to\b|jest\b|[:=–-])?\s*\**{_NUMBER}\b'
)
_OUTLIER_AFTER = re.compile(
    rf'\b(?:odstaje|nie\s+pasuje|anomalia|(?:wyraz\w*|liczb\w*)\s+zaburzajac\w*(?:\s+regule)?)'
    rf'\s*(?:to\b|jest\b|[:=–-])?\s*(?:liczba\s+)?{_NUMBER}\b'
)
_OUTLIER_BEFORE = re.compile(
    rf'\b{_NUMBER}\s+(?:(?:odstaje|nie\s+pasuje|zaburza\s+regule)\b'
    r'|jest\s+(?:nie\s+na\s+miejscu|anomalia)\b)'
)
_COMPOSITE = re.compile(
    r'\b(?:nie\s+jest\s+(?:liczba\s+)?pierwsz\w*|zlozon\w*|parzyst\w*'
    r'|dzieli\s+sie\s+przez\s+(?:2|4|5|10)\b)\b'
    r'|\b(?:2\s*[×·*]\s*10|10\s*[×·*]\s*2|4\s*[×·*]\s*5|5\s*[×·*]\s*4)\b'
)
_NOT_COMPOSITE = re.compile(r'\b(?:jest\s+(?:liczba\s+)?pierwsz\w*|nie\s+jest\s+(?:liczba\s+)?zlozon\w*)')
_HEDGE = re.compile(r'\s*(?:lub|albo|czy|ewentualnie)\b')


def _prime_sequence(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    next_values = list(_NEXT.finditer(body))
    outliers = sorted([*_OUTLIER_AFTER.finditer(body), *_OUTLIER_BEFORE.finditer(body)], key=lambda m: m.start())
    next_ok = bool(next_values) and all(m[1] == '29' and not _HEDGE.match(body[m.end():]) for m in next_values)
    outlier_ok = bool(outliers) and all(m[1] == '20' and not _HEDGE.match(body[m.end():]) for m in outliers)
    reason = body[outliers[-1].end():] if outlier_ok else ''
    reason_ok = bool(_COMPOSITE.search(reason)) and not _NOT_COMPOSITE.search(
        re.sub(r'\bnie\s+jest\s+(?:liczba\s+)?pierwsz\w*', '', reason)
    )
    return (next_ok + outlier_ok + reason_ok) / 3, f'kolejny={next_ok}, odstający={outlier_ok}, powód={reason_ok}'

_T: list[Task] = [
    Task(key="anomalie-wzorzec-sekwencji", domain="anomalie", level=5,
             title="Wykrywanie wzorców: ukryta reguła sekwencji (bardzo trudne)",
             prompt=("Dany jest ciąg: 2, 3, 5, 7, 11, 13, 17, 19, 23. Podaj następny wyraz. "
                     "A gdyby ciąg był: 2, 3, 5, 7, 11, 13, 17, 20, 23 — wskaż wyraz zaburzający "
                     "regułę i wyjaśnij, jaką własność liczby on łamie."),
             max_tokens=450,
              evaluator=_prime_sequence,
             expect="Pierwszy ciąg to liczby pierwsze, więc następna to 29. W drugim ciągu liczba 20 "
                    "jest nie na miejscu — nie jest pierwsza (dzieli się przez 2, 4, 5, 10). "
                    "Reguła „liczby pierwsze” jest złamana dokładnie w tym miejscu, a po niej "
                    "ciąg wraca do 23.",
             solution="Następna liczba to 29 (liczby pierwsze). W drugim ciągu nie pasuje 20 — "
                      "nie jest liczbą pierwszą (2×10, 4×5). Poprawna wartość na tej pozycji to 19, "
                      "a po niej 23. Reguła: kolejne liczby pierwsze.")
]


def fill() -> None:
    register(_T)
