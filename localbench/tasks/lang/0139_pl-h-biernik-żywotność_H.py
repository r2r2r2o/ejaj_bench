# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-h-biernik-żywotność
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=jezyk_instrukcje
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
"""pl-h-biernik-żywotność — Polski: biernik a żywotność (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_CASE_ABBR = {'b': 'biernik', 'd': 'dopelniacz', 'm': 'mianownik'}
_MARKERS = re.compile(r'(?P<inanim>\bniezywotn\w*|\bnieozywion\w*|\binanimat\w*)'
                      r'|(?P<anim>\bzywotn\w*|\bozywion\w*|\banimat\w*)'
                      r'|(?P<gen>\bdopelniacz\w*|\bgenitiv\w*|\bgenetiv\w*)'
                      r'|(?P<nom>\bmianownik\w*|\bnominativ\w*)')
_KOTA_OK = (r'kota\W{0,3}\s*(?:jest\s+|to\s+)?(?:poprawn|prawidlow|wlasciw)'
            r'|(?:poprawn\w*|prawidlow\w*|wlasciw\w*)(?:\s+(?:jest|forma|brzmi|mowimy|mowi sie))?\W{0,4}\s*widze kota\b'
            r'|widze kota\W{0,4}\s*\(?\s*(?:a\s+)?nie\s+\W?(?:widze\s+)?kot\b')
_KOT_BAD = (r'widze kot\b\W{0,3}\s*(?:jest\s+|to\s+)?(?:\w+\s+){0,2}(?:blad|bled|niepoprawn|nieprawidlow|niegramatyczn)'
            r'|(?:blad\w*|bled\w*|niepoprawn\w*|nieprawidlow\w*)(?:\s+(?:jest|forma))?\W{0,4}\s*widze kot\b')
_CONTRARY = (r'widze kot\b\W{0,3}\s*(?:jest\s+)?(?:poprawn|prawidlow)'
             r'|kota\W{0,3}\s*(?:jest\s+|to\s+)(?:blad|bledn|niepoprawn)|\bobie\s+(?:formy\s+)?(?:sa\s+)?poprawn')


def _normalised(text: str) -> str:
    body = presentation_text(text)
    body = re.sub(r'\b([BDM])\.\s*=\s*([BDM])\.?',
                  lambda m: f'{_CASE_ABBR[m[1].lower()]} = {_CASE_ABBR[m[2].lower()]}', body)
    return fold_diacritics(body).casefold()


def _assignments(body: str) -> list[tuple[str, str]]:
    """Pary (żywotność, przypadek) w obrębie zdania: najbliższy przypadek po grupie
    znaczników żywotności, a gdy go brak — najbliższy przed nią."""
    pairs = []
    for sentence in re.split(r'[;\n]|\.(?=\s|$)', body):
        tokens = [(m.lastgroup, m.start()) for m in _MARKERS.finditer(sentence)]
        groups = []  # [animacy, index of first token, index of last token]
        for i, (kind, _) in enumerate(tokens):
            if kind in ('anim', 'inanim'):
                if groups and groups[-1][0] == kind and groups[-1][2] == i - 1:
                    groups[-1][2] = i
                else:
                    groups.append([kind, i, i])
        for g, (kind, first, last) in enumerate(groups):
            stop = groups[g + 1][1] if g + 1 < len(groups) else len(tokens)
            after = [t for t, _ in tokens[last + 1:stop] if t in ('gen', 'nom')]
            begin = groups[g - 1][2] + 1 if g else 0
            before = [t for t, _ in tokens[begin:first] if t in ('gen', 'nom')]
            case = after[0] if after else (before[-1] if before else None)
            if case:
                pairs.append((kind, case))
    return pairs


def _accusative(text: str, _ref: str = '') -> tuple[float, str]:
    """Trzy niezależne twierdzenia, po 1/3: „widzę kota” poprawne („widzę kot” błędne),
    męskie żywotne mają biernik = dopełniacz, męskie nieżywotne biernik = mianownik.
    Twierdzenie przeciwne zeruje swoją część."""
    body = _normalised(text)
    pairs = _assignments(body)
    contrast = bool(re.search(_KOTA_OK, body) or re.search(_KOT_BAD, body)) and not re.search(_CONTRARY, body)
    animate = ('anim', 'gen') in pairs and ('anim', 'nom') not in pairs
    inanimate = ('inanim', 'nom') in pairs and ('inanim', 'gen') not in pairs
    checks = {'kota/kot': contrast, 'żywotne = D.': animate, 'nieżywotne = M.': inanimate}
    return sum(checks.values()) / 3, ' | '.join(f"{k}={'ok' if v else 'NIE'}" for k, v in checks.items())


_T: list[Task] = [
    Task(key="pl-h-biernik-żywotność", domain="polski", level=4, tags=["edge", "statyczna"],
             title="Polski: biernik a żywotność (hard)",
             prompt=(
                 "Wyjaśnij różnicę między „widzę kot” a „widzę kota” i podaj regułę biernika dla "
                 "rzeczowników męskich."
             ),
             max_tokens=500,
             evaluator=_accusative,
             solution=(
                 "W liczbie pojedynczej biernik rzeczowników męskich ŻYWOTNYCH (osoby, zwierzęta) "
                 "jest równy DOPEŁNIACZOWI: „widzę KOTA” (nie „kot”). Rzeczowniki męskie "
                 "nieżywotne mają biernik równy MIANOWNIKOWI: „widzę stół”. Reguła jest "
                 "skrótem: „kota” dostaje wszystko, co żywe — stąd popularne „widzę kot” jest "
                 "błędem."
             ),
             expect="Żywotne: biernik = dopełniacz (kota); nieżywotne: biernik = mianownik (stół).")
]


def fill() -> None:
    register(_T)
