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

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

# Karta 130 core-v1: wartości wiązane z ostatnią deklaracją średniej i mediany, werdykt z porównania.
_CUT = re.compile(r'\.(?!\d)|;|\n|,\s|\s[–—-]\s|:\s(?!\d)')
_MEAN = re.compile(r'\bsredni(?:a|ej)\b')
_MEDIAN = re.compile(r'\bmedian\w*')
_FILLER = re.compile(r'\s*(?:(?:arytmetyczn|wynagrodzen|plac|pensj|zarobk|pensji)\w*\s*)*'
                     r'(?:wynosi|jest\s+rowna|rowna\s+sie|jest|to)?\s*')
_NUMBER = re.compile(r'\(?\s*(\d{1,3}(?:[   ]\d{3})+|\d+)(?:[.,](\d+))?(?![\d])\s*(tys\w*)?')
_ALT = re.compile(r'\b(?:lub|albo|czy|or|ewentualnie)\b')
_MEASURE = re.compile(r'(?P<m>\bmedian\w*|\bwartosc\w*\s+srodkow\w*)|(?P<s>\bsredni(?:a|ej)\b)')
_BETTER = re.compile(r'\b(?:lepiej|lepsz\w*|trafniej|wierniej|wlasciwsz\w*|odpowiedniejsz\w*|'
                     r'bardziej\s+(?:adekwatn|reprezentatywn|miarodajn)\w*)')
_ROBUST = re.compile(r'(?:\bmedian\w*|\bwartosc\w*\s+srodkow\w*)[^.;\n]{0,40}?\bodporn\w*\s+na\s+'
                     r'(?:skrajn|wartosc\w*\s+skrajn|odstaj|wartosc\w*\s+odstaj)')


def _amount(segment: str) -> float | None:
    """Ostatni człon łańcucha „= … = 7600 zł”; liczba na jego początku, z „tys.”."""
    if _ALT.search(segment) or re.match(r'\s*nie\b', segment):
        return None
    member = re.split(r'=|≈', segment)[-1]
    match = _NUMBER.match(member)
    if not match or re.match(r'\s*[+*·×/^-]\s*\d', member[match.end():]):
        return None
    value = float(re.sub(r'\s', '', match.group(1)) + ('.' + match.group(2) if match.group(2) else ''))
    return value * 1000 if match.group(3) else value


def _declared(label: re.Pattern, body: str) -> float | None:
    """Wartość przy ostatniej deklaracji miary, po której stoi liczba albo łańcuch „=”."""
    value = None
    for match in label.finditer(body):
        rest = body[match.end():]
        rest = rest[_FILLER.match(rest).end():]
        if not re.match(r'[:=≈(]?\s*\(?\s*\d', rest):
            continue
        amount = _amount(_CUT.split(rest.lstrip(':=≈ '), maxsplit=1)[0])
        value = amount if amount is not None else -1.0
    return value


def _chosen(body: str) -> set[str]:
    """Miary wskazane jako lepsze („mediana lepiej opisuje”, „lepiej opisuje … mediana”), bez zanegowanych."""
    chosen = set()
    for sentence in re.split(r'[.!?;\n]+', body):
        for better in _BETTER.finditer(sentence):
            before = [m for m in _MEASURE.finditer(sentence[:better.start()])
                      if not re.search(r'\b(?:niz|od)\s*$', sentence[:m.start()])]
            after = [m for m in _MEASURE.finditer(sentence, better.end())
                     if not re.search(r'\b(?:niz|od)\s*$', sentence[:m.start()])]
            if before and better.start() - before[-1].end() <= 40:
                measure, between = before[-1], sentence[before[-1].end():better.start()]
            elif after and after[0].start() - better.end() <= 70:
                measure, between = after[0], sentence[better.end():after[0].start()]
            else:
                continue
            if re.search(r'\bnie\b', between) or re.search(r'\bnie\s*$', sentence[:better.start()]):
                continue
            chosen.add('mediana' if measure.group('m') else 'srednia')
        for robust in _ROBUST.finditer(sentence):
            if not re.search(r'\bnie\b', robust.group(0)):
                chosen.add('mediana')
    return chosen


def _srednia_mediana_wyplat(text: str, reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    mean, median = _declared(_MEAN, body), _declared(_MEDIAN, body)
    if mean == 4000 and median == 7600:
        return 0.0, 'jawnie zamieniono średnią z medianą'
    chosen = _chosen(body)
    typical = chosen == {'mediana'}
    mean_ok, median_ok = mean == 7600, median == 4000
    score = 0.375 * (mean_ok + median_ok) + 0.25 * typical
    return score, f'średnia={mean} | mediana={median} | lepsza miara={sorted(chosen)}'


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
