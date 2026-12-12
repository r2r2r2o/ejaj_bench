# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-h-pakowanie-zaokraglenie-w-gore
# verifier_kind=structured
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":2000,"typ":"number","wynik_pole":"wynik"}
# answerable=true
# answerability_status=heuristic_unverified
# calibration_status=uncalibrated
# channel_a_schema={"additionalProperties":false,"properties":{"pewnosc":{"type":"number"},"wynik":{"type":"number"}},"required":["wynik","pewnosc"],"type":"object"}
# self_grade_weight_in_ranking=0.0
# self_grade_context_requirement=context_cleared
# forbidden_in_prompt_sha256=3fdba35f04dc8c46
# leakage_clean=true
# leakage_shape=liczba
# === TASK-SPEC-V3 END ===
"""mat-h-pakowanie-zaokraglenie-w-gore — Matematyka: 100 osób i auta na 8 miejsc — ile aut (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_EXPECTED_COUNT = 13
_COUNT = r'(?:[+-]?\d{1,40}(?:[.,]\d{1,40}|\s*/\s*\d{1,40})?|trzynascie)'
_CARS = r'(?:aut(?:a|o)?|samochod(?:ow|y)?|pojazd(?:ow|y)?)(?: osobowych)?'
_CONCLUSION = re.compile(
    r'(?:(?:wiec|zatem|stad|dlatego)\s+)?'
    r'(?:(?:(?:poprawna )?odpowiedz|wynik|liczba aut|ostatecznie)\s*(?:to\s+|[:=]\s*)'
    r'|(?:potrzeba|potrzebujemy|wynajmujemy|wystarczy|trzeba wynajac|nalezy wynajac)\s+'
    r'|(?:ceil|sufit)\s*\([^()]*\)\s*=\s*)?'
    rf'(?:(?:co najmniej|najmniej|minimum|minimalnie)\s+)?(?P<count>{_COUNT})'
    rf'(?:\s+{_CARS})?(?:\s+(?:wystarczy|jest potrzebnych))?'
    r'(?:\s*[–—:]\s*.+|\s+(?:bo|gdyz|poniewaz)\s+.+|\s*\([^()]*\))?'
)


def _car_count(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = re.sub(r'\\boxed\s*\{([^{}]*)\}', r'\1', body)
    findings = []
    for clause in re.split(r'[\n;!?⇒]|\.(?!\d)|,\s*(?=(?:wiec|zatem|stad|dlatego)\b)', body):
        match = _CONCLUSION.fullmatch(clause.strip())
        if match:
            count = match['count']
            findings.append(count == 'trzynascie' or scalar(count) == _EXPECTED_COUNT)
    ok = bool(findings) and all(findings)
    return float(ok), 'minimalnie 13 aut' if ok else 'brak jednoznacznego wyniku: 13 aut'


_car_count.kind = 'numeric'  # type: ignore[attr-defined]
_car_count.expected = _EXPECTED_COUNT  # type: ignore[attr-defined]
_car_count.tolerance = 0  # type: ignore[attr-defined]

_T: list[Task] = [
    Task(key="mat-h-pakowanie-zaokraglenie-w-gore", domain="matematyka",
             level=4, tags=["edge"],
             title="Matematyka: 100 osób i auta na 8 miejsc — ile aut (H)",
             prompt=(
                 "Na wyjazd jedzie 100 osób. Każde auto mieści kierowcę i 7 pasażerów, "
                 "czyli 8 osób. Kierowcy są wśród tych 100 osób. Ile aut trzeba wynająć, "
                 "żeby nikt nie został na miejscu?"
             ),
             max_tokens=700,
              evaluator=_car_count,
             solution=(
                 "Poprawna odpowiedź to 13 aut. Dzielenie 100 / 8 = 12,5 daje liczbę aut "
                 "potrzebnych „statystycznie”, ale auta są całkowite: 12 aut mieści tylko 96 osób, "
                 "więc cztery osoby zostają. Zaokrąglenie musi iść W GÓRĘ (sufit, ceil), nie do "
                 "najbliższej liczby: 13 aut pomieści 104 osoby. To klasyczna pułapka ILORAZU — "
                 "dzielenie całkowite w dół (100 // 8 = 12) daje wynik, który wygląda poprawnie, "
                 "bo „mieści się” w obliczeniach, a nie w rzeczywistości. Odpowiedź 12,5 jest "
                 "błędna, bo nie można wynająć pół auta, a odpowiedź 12 oznacza, że NIE DA SIĘ "
                 "zabrać wszystkich. Uwaga na drugą pułapkę w treści: kierowcy są wśród tych 100 "
                  "osób, więc nie trzeba doliczać ich osobno."
             ),
             expect="13 aut — zaokrąglenie ilorazu 12,5 w górę.")
]


def fill() -> None:
    register(_T)
