# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=mat-vhard-4-funkcja-kwadratowa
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""mat-vhard-4-funkcja-kwadratowa — Matematyka: wierzchołek i miejsca zerowe

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import numbers
import re

def _two_numbers(a: float, b: float):
    """Dwie przypisane wielkości; krótka para bez etykiet jest w kolejności pytania."""
    import re
    from localbench.util import fold_diacritics
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = fold_diacritics((text or '').lower()).replace('−', '-').replace('**', '')
        first = re.compile(r'(?<!\w)(?:y_?w|wspolrzedn\w*\s+(?:y|wierzcholk\w*)|wierzcholek\w*\s+(?:ma\s+)?y)\s*(?:=|:|wynosi|to)\s*')
        second = re.compile(r'\bsum\w*(?:\s+(?:obu\s+)?miejsc\s+zerowych)?\s*(?:=|:|wynosi|to)\s*')
        def assigned(pattern):
            values = []
            for match in pattern.finditer(body):
                tail = re.split(r'[;\n]|,(?!\d)|\.(?!\d)', body[match.end():], maxsplit=1)[0]
                tail = re.split(r'\b(?:suma|natomiast|a\s+suma)\b', tail, maxsplit=1)[0]
                vals = numbers(tail)
                if vals:
                    values.append(vals[-1])
            return values
        vertex, total = assigned(first), assigned(second)
        if vertex and total:
            ok = all(abs(v-a) < .01 for v in vertex) and all(abs(v-b) < .01 for v in total)
            return (1.0, 'wartości przypisane do wielkości') if ok else (0.0, 'błędne przypisanie wartości')
        if not vertex and not total and re.fullmatch(r'\s*-?\d+(?:[.,]\d+)?\s*(?:,|;|\s+i\s+)\s*-?\d+(?:[.,]\d+)?\s*[.!]?\s*', body):
            vals = numbers(body)
            ok = len(vals) == 2 and abs(vals[0]-a) < .01 and abs(vals[1]-b) < .01
            return (1.0, 'para w kolejności pytania') if ok else (0.0, 'błędna para wyników')
        return 0.0, 'brak rozpoznawalnych dwóch przypisań'
    return _ev

_T: list[Task] = [
    Task(key="mat-vhard-4-funkcja-kwadratowa", domain="matematyka", level=5,
             title="Matematyka: wierzchołek i miejsca zerowe",
             prompt=("Dana jest funkcja f(x) = 2x² − 12x + 10. Podaj y-ową współrzędną wierzchołka "
                     "paraboli (y_w) oraz sumę obu miejsc zerowych. Napisz obie liczby."),
             max_tokens=800,
             evaluator=_two_numbers(-8.0, 6.0),
             expect="y_w = −8, suma miejsc zerowych = 6. Wierzchołek: x_w = 12/4 = 3, "
                    "f(3) = 18 − 36 + 10 = −8. Miejsca zerowe: x² − 6x + 5 = 0 → x=1, x=5, suma 6.",
             solution="x_w = −b/(2a) = 12/4 = 3, więc y_w = f(3) = 2·9 − 36 + 10 = −8. "
                      "Miejsca zerowe: 2x² − 12x + 10 = 0 → x² − 6x + 5 = 0 → (x−1)(x−5) = 0, "
                      "więc x = 1 i x = 5. Suma = 6.")
]


def fill() -> None:
    register(_T)
