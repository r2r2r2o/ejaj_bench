# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-u-imieslow-bierny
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
"""pl-u-imieslow-bierny — Polski: imiesłów bierny a strona bierna (U)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_FIRST = re.compile(r'\bdrzwi\s+zostaly\s+zamkniete\b|\bzostaly\s+zamkniete\b|\bpierwsz\w*|\bzdani\w*\s+(?:1|a)\b')
_SECOND = re.compile(r'\bzamkniete\s+drzwi\b|\bdrug\w*|\bzdani\w*\s+(?:2|b)\b')
_PREDICATE = re.compile(r'\borzeczen\w*|\borzecznik\w*|\bstron\w*\s+biern\w*|\bpredykat\w*|\bskladnik\w*\s+orzecz\w*|'
                        r'\bz\s+(?:czasownikiem\s+)?(?:posilkowym\s+)?[„"]?zostal\w*')
_ATTRIBUTE = re.compile(r'\bprzydawk\w*|\bokresla\w*\s+(?:rzeczownik\w*|[„"]?drzwi)|\batrybut\w*|'
                        r'\bfunkcj\w*\s+przymiotnik\w*')
# „Orzeczeniem jest «skrzypiały»” mówi o innym wyrazie drugiego zdania.
_OTHER_PREDICATE = re.compile(r'\borzeczen\w*\s+(?:jest\s+|to\s+|zostaje\s+|nadal\s+)?[\s(„"]*skrzypial\w*|'
                              r'\bskrzypial\w*[”")\s]*(?:jest\s+|to\s+)?orzeczen\w*|\bma\s+(?:wlasne\s+)?orzeczen\w*')
_SAME = re.compile(r'\bt\w*\s+sam\w*\s+funkcj\w*|\bw\s+obu\b[^.;]{0,50}\b(?:przydawk|orzecz)\w*|\bnie\s+ma\s+roznicy')
_CHECK = re.compile(r'\bpytani\w*|\bjakie\s+drzwi\b|\bco\s+(?:sie\s+stalo|zrobiono|zrobil\w*)|\busun\w*|\bpomin\w*|'
                    r'\bopusc\w*|\bzastap\w*|\bpodstaw\w*|\bzamien\w*|\bprzestaw\w*|'
                    r'\bczy\s+(?:towarzysz\w*|wystepuj\w*|jest)\b[^.]{0,40}(?:zostac|zostal\w*|byc|posilkow\w*)')


def _participle_roles(text: str, _ref: str = '') -> tuple[float, str]:
    """Trzy części po 1/3: w pierwszym zdaniu część orzeczenia (strona bierna), w drugim przydawka,
    sposób sprawdzenia. Funkcje zamienione albo „ta sama funkcja” zerują odpowiedź."""
    body = fold_diacritics(presentation_text(text)).casefold()
    if _SAME.search(body):
        return 0.0, 'twierdzi, że funkcja jest taka sama'
    first = second = swapped = False
    for sentence in re.split(r'(?<=[.!?;])\s+|\n+', body):
        marks = sorted([(m.start(), m.end(), 1) for m in _FIRST.finditer(sentence)]
                       + [(m.start(), m.end(), 2) for m in _SECOND.finditer(sentence)])
        for i, (start, end, which) in enumerate(marks):
            left = 0 if i == 0 else end
            right = marks[i + 1][0] if i + 1 < len(marks) else len(sentence)
            span = sentence[left:start] + ' ' + sentence[end:right]
            pred = bool(_PREDICATE.search(_OTHER_PREDICATE.sub(' ', span)))
            attr = bool(_ATTRIBUTE.search(span))
            if which == 1:
                first |= pred and not attr
                swapped |= attr and not pred
            else:
                second |= attr and not pred
                swapped |= pred and not attr
    if swapped:
        return 0.0, 'funkcje w zdaniach są zamienione'
    parts = {'pierwsze: orzeczenie': first, 'drugie: przydawka': second, 'sprawdzenie': bool(_CHECK.search(body))}
    return sum(parts.values()) / 3, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())

_T: list[Task] = [
    Task(key='pl-u-imieslow-bierny', domain='polski',
             level=6,
             tags=[],
             title='Polski: imiesłów bierny a strona bierna (U)',
             prompt='W zdaniach „Drzwi zostały zamknięte” i „Zamknięte drzwi skrzypiały” ten sam wyraz pełni różne funkcje. Wyjaśnij różnicę i podaj, jak to sprawdzić.',
             max_tokens=1100,
             evaluator=_participle_roles,
             solution='W pierwszym zdaniu „zamknięte” jest częścią ORZECZENIA (strona bierna z czasownikiem posiłkowym „zostały”), więc mówi o czynności wykonanej nad podmiotem. W drugim „zamknięte” jest PRZYDWĄKĄ — określa rzeczownik „drzwi”, opisując ich stan, a orzeczeniem jest „skrzypiały”. Formalnie to ten sam IMIESŁÓW BIERNY, ale funkcja zależy od tego, czy towarzyszy mu forma czasownika posiłkowego i czy wyrażenie tworzy orzeczenie. Sprawdzenie: usuń wyraz z zdania — jeśli zdanie traci orzeczenie i się rozpada, był to orzeczeniowy składnik strony biernej; jeśli zdanie nadal ma orzeczenie („skrzypiały”), to przydawka. Druga próba: postaw pytanie „co zrobiono?” (orzeczenie) versus „jakie drzwi?” (przydawka).', expect="""W pierwszym zdaniu „zamknięte” jest częścią ORZECZENIA (strona bierna z czasownikiem posiłkowym „zostały”), więc mówi o czynności wykonanej nad podmiotem. W drugim „zamknięte” jest PRZYDWĄKĄ — określa rzeczownik „drzwi”, opisując ich stan, a orzeczeniem jest „skrzypiały”. Formalnie to ten sam IMIESŁÓW BIERNY, ale funkcja zależy od tego, czy towarzyszy mu forma czasownika posiłkowego i czy wyrażenie tworzy orzeczenie. Sprawdzenie: usuń wyraz z zdania — jeśli zdanie traci orzeczenie i się rozpada, był to orzeczeniowy składnik strony biernej; jeśli zdanie nadal ma orzeczenie („skrzypiały”), to przydawka. Druga próba: postaw pytanie „co zrobiono?” (orzeczenie) versus „jakie drzwi?” (przydawka).""")
]


def fill() -> None:
    register(_T)
