# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-u-dowody-rozkladowe
# verifier_kind=abstention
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""wniosk-u-dowody-rozkladowe — Wnioskowanie: zbiór A podzbiorem B i C (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
import re

def _subset_counterexample(text: str, reference: str = '') -> tuple[float, str]:
    """Weryfikuje jawne skończone zbiory i kilka wystarczających warunków."""
    import re
    body = text or ''
    found = re.findall(r'(?<![\w])([ABC])\s*=\s*(?:\{([^{}]*)\}|(∅))', body)
    sets = {}
    for name, contents, empty in found:
        if name in sets:
            return 0.0, 'wielokrotna definicja zbioru'
        parts = [] if empty or not contents.strip() else [x.strip() for x in contents.split(',')]
        if len(parts) > 50 or any(not re.fullmatch(r'[\w+-]+', x) for x in parts):
            return 0.0, 'nieobsługiwane elementy zbioru'
        sets[name] = set(parts)
    if set(sets) != {'A', 'B', 'C'}:
        return 0.0, 'potrzebne jawne skończone zbiory A, B, C'
    witness = sets['A'] <= sets['B'] and sets['A'] <= sets['C'] and not sets['B'] <= sets['C']
    no = bool(re.search(r'(?i)\bnie\s+(?:wynika|musi|jest)', body))
    condition = False
    # Dopuszczamy wybrane, logicznie wystarczające warunki; nie jest to parser dowodów.
    markers = r'(?i)(?:dodatkow\w*|warunek|wystarczy|przy\s+założeniu)'
    patterns = [r'\b(?:A\s*=\s*B|B\s*=\s*A|B\s*=\s*C|C\s*=\s*B)\b',
                r'\bB\s*(?:⊆|\\subseteq|\\subset)\s*(?:A|C)\b',
                r'\bB\s*∪\s*C\s*=\s*C\b']
    for marker in re.finditer(markers, body):
        clause = re.split(r'[.;\n]', body[marker.start():], maxsplit=1)[0][:180]
        if re.search(r'(?i)\b(?:nie\s+(?:wystarczy|wystarcza|gwarantuje|zapewnia|czyni|implikuje|jest\s+(?:warunk|wystarczaj))|niewystarczaj\w*|niewystarczaln\w*)', clause):
            continue
        if any(re.search(pat, clause) for pat in patterns):
            condition = True
            break
    return (1.0 if witness and no and condition else 0.0), f'kontrprzykład={witness} | odpowiedź nie={no} | wystarczający warunek={condition}'

_T: list[Task] = [
    Task(key="wniosk-u-dowody-rozkladowe", domain="wnioskowanie", level=6,
             tags=["edge"],
             title="Wnioskowanie: zbiór A podzbiorem B i C (U)",
             prompt=(
                 "Wiadomo, że zbiór A jest podzbiorem B, a zarazem podzbiorem C. Czy wynika z "
                 "tego, że B jest podzbiorem C? Odpowiedz „tak” albo „nie”, uzasadnij przez "
                 "kontrprzykład, jeżeli odpowiedź jest przecząca, i wskaż, jaki dodatkowy "
                 "warunek czyni zdanie prawdziwym."
             ),
             max_tokens=900,
             evaluator=_subset_counterexample,
             solution=("Nie wynika. A = {0}, B = {0,1}, C = {0,2}: A zawiera się w B i C, "
                       "ale 1 należy do B, nie do C. Dodatkowy warunek A = B wystarczy, "
                       "bo wówczas z A ⊆ C dostajemy B ⊆ C."),
             expect="Nie wynika: np. A={0}, B={0,1}, C={0,2}. Wystarczy dodatkowo A=B.")
]


def fill() -> None:
    register(_T)
