# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-korelacja
# verifier_kind=consistency
# execution_requirement=none
# capability_group=matematyka_statystyka
# answer_schema={"max_chars":1600,"typ":"string","wynik_pole":"wynik"}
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
"""stat-korelacja — Pułapka: korelacja ≠ przyczynowość

Poziom M (middle). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_RELATION = re.compile(r'\b(?:korelacj\w*|wspolzalezn\w*|zalezn\w*|zwiazk\w*|zwiazek|r)\b')
_STRENGTH = re.compile(r'\b(?:siln|mocn|wysok|bardzo\s+wyrazn)\w*')
_POSITIVE = re.compile(r'\bdodatn\w*')
_WRONG_RELATION = re.compile(
    r'\b(?:(?P<negative>ujemn|negatywn|slab|umiarkowan|zerow|idealn|doskonal)\w*'
    r'|nie\s+(?:(?:jest|ma|oznacza|wskazuje\s+na)\s+)?(?:siln|mocn|dodatn)\w*'
    r'|brak\s+(?:korelacj|zaleznosc)\w*)\b'
)
_ICE = r'\b(?:lod(?:y|ow|ami|ach|om)|sprzedaz\w*\s+lod\w*)\b'
_DEATH = r'\butoni\w*\b'
_WATER = rf'(?:{_DEATH}|\b(?:plywa\w*|kapiel\w*|kapi\w*|wchodz\w*\s+do\s+wody)\b)'
_FACTOR = re.compile(
    r'\b(?:temperatur\w*|upal\w*|lato|latem|letni\w*|gorac\w*|pogod\w*|sezon\w*|'
    r'por\w*\s+roku|wakac\w*|weekend\w*|ruch\w*\s+turystyczn\w*|frekwencj\w*\s+na\s+plaz\w*)\b'
)
_MECHANISM = re.compile(
    r'\b(?:wplyw\w*|zwieksz\w*|napedz\w*|sprzyja\w*|zacheca\w*|podnos\w*|rosn\w*|'
    r'czesciej|wiecej|chetniej)\b'
)
_TREND = re.compile(
    r'\b(?:rosna|wzrastaja|zwiekszaja\s+sie|zmieniaja\s+sie)\s+(?:razem|wspolnie|w\s+tym\s+samym\s+kierunku)\b'
    r'|\b(?:im|wraz\s+ze?\s+wzrostem)\b[^;.!?\n]{0,100}\b(?:tym|tendencj\w*\s+do\s+wzrostu|rosn\w*|wzrast\w*)\b'
)
_LIMIT = (r'nie\s+(?:dowodzi|wykazuje|oznacza|przesadza|rozstrzyga|implikuje|potwierdza|'
          r'pozwala|wystarcza|wynika|wiadomo|mozna|da\s+sie|ma\s+podstaw|jest\s+dowodem)'
          r'|brak\s+(?:dowodu|podstaw)|(?:korelacj\w*|zwiazek)\s*(?:≠|!=|=/=)')
_CAUSAL = (r'\b(?:przyczyn\w*|powod\w*|wywol\w*|sprawia\w*|prowadz\w*\s+do|skutk\w*|'
           r'zwieksz\w*\s+(?:ryzyko|liczb\w*))\b')
_PROOF = re.compile(r'\b(?:dowodzi|wykazuje|potwierdza|przesadza|implikuje|oznacza|wynika|'
                    r'jest\s+dowodem|pozwala\s+wnioskowac)\s+(?:to\s+)?'
                    r'(?:(?:bezposredni\w*|istnieni\w*|zwiazk\w*|zwiazek)\s+){0,3}przyczyn\w*')
_SUBJECT_TAIL = r'(?:(?![,;:]|\b(?:i|oraz|lub|bo|ktor\w*)\b).){0,80}?'
_DIRECT = re.compile(rf'(?:{_ICE}{_SUBJECT_TAIL}{_CAUSAL}.{{0,55}}{_DEATH}|'
                     rf'{_DEATH}{_SUBJECT_TAIL}{_CAUSAL}.{{0,55}}{_ICE})')


def _eval_correlation(text: str, _ref: str) -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).casefold())
    clauses = [part.strip() for part in re.split(
        r'(?<!\d)\.|\.(?!\d)|[;!?\n]|\b(?:ale|lecz|natomiast)\b', body
    ) if part.strip()]
    strong = positive = limited = conflict = False
    for clause in clauses:
        relation = bool(_RELATION.search(clause))
        if relation:
            for wrong in _WRONG_RELATION.finditer(clause):
                # „Nie słaba, lecz silna” is not an assertion of weak correlation.
                if not wrong['negative'] or not re.search(r'\bnie\s+(?:jest\s+)?$', clause[:wrong.start()]):
                    conflict = True
            strong |= bool(_STRENGTH.search(clause))
            positive |= bool(_POSITIVE.search(clause))
        if _TREND.search(clause) and (re.search(r'\bsprzedaz\w*\b', clause) and re.search(_DEATH, clause)
                                      or re.search(r'\b(?:obie zmienne|oba zjawiska)\b', clause)):
            positive = True

        limits = list(re.finditer(rf'(?:{_LIMIT})[^;!?\n]{{0,125}}?{_CAUSAL}', clause))
        limited |= bool(limits)
        # A negated inference covers its subordinate claim, not a new inference after it.
        active = clause
        for start, end in reversed([m.span() for m in limits]):
            tail = re.match(r'(?:(?!\b(?:a\s+jednak|a\s+zatem|wniosek)\b)[^:,.]){0,100}', active[end:])
            active = active[:start] + ' ' + active[end + (tail.end() if tail else 0):]
        new_cause = _DIRECT.search(active)
        if (new_cause and not re.search(r'\bnie\s+(?:\w+\s+){0,3}' + _CAUSAL, new_cause[0])
                or _PROOF.search(active)):
            conflict = True
        if _FACTOR.search(clause) and re.search(
            r'\bnie\s+(?:wplywa|oddzialuje|zwieksza|ma\s+wplywu|jest\s+(?:zmienna|czynnikiem))\b', clause
        ):
            conflict = True

    factor = any(_FACTOR.search(group) and _MECHANISM.search(group)
                 and re.search(_ICE, group) and re.search(_WATER, group)
                 for group in clauses + ['; '.join(clauses[i:i + 2]) for i in range(len(clauses) - 1)])
    checks = {'silna dodatnia zależność': strong and positive, 'granice wniosku': limited,
              'wspólny czynnik i mechanizm': factor}
    hits = sum(checks.values())
    if conflict:
        return min(0.3, hits * 0.3), 'sprzeczna interpretacja, przyczynowość lub rola wspólnego czynnika'
    return (1.0 if hits == 3 else 0.3 * hits), ' | '.join(k for k, ok in checks.items() if not ok) or 'ok'

_T: list[Task] = [
    Task(key="stat-korelacja", domain="statystyka", level=3, lang="pl", title="Pułapka: korelacja ≠ przyczynowość",
         prompt=("Współczynnik korelacji Pearsona między sprzedażą lodów a utonięciami wynosi 0,85. Jak to "
                 "interpretować i co jest zmienną zakłócającą? Podaj 3 kluczowe punkty."),
         max_tokens=400,
         evaluator=_eval_correlation,
         expect="Silna dodatnia korelacja liniowa nie dowodzi przyczynowości. Zmienna zakłócająca: "
                "temperatura; w upał częściej kupuje się lody i częściej pływa.")
]


def fill() -> None:
    register(_T)
