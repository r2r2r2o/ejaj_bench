# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logo-v-repcount
# verifier_kind=rubric_judge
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
"""logo-v-repcount — Logo: repcount a licznik pętli (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_COUNTER = r'(?:repcount|licznik\w*(?:\s+(?:petli|powtorzen))?|numer\w*\s+(?:biezacego\s+)?powtorzeni\w*)'
# Przyczyna: stała zamiast licznika, długość liczona raz przed pętlą, licznik bez zwiększania.
_CAUSE = re.compile(
    r'\b(?:stal\w*|ta\s+sama|tej\s+samej|sztywn\w*|wpisan\w*)\b[^.!?\n]{0,40}?\b(?:zamiast|a\s+nie)\s+'
    r'(?:\w+\s+){0,2}?' + _COUNTER + r'|'
    r'\bnie\s+(?:uzywa\w*|korzysta\w*\s+z|wykorzystuje\w*)\s+(?:\w+\s+){0,2}?' + _COUNTER + r'|'
    r'\b(?:oblicz|policz|ustaw|wylicz|przypis|zapis)\w*\b[^.!?\n]{0,40}?\b(?:przed|poza)\s+(?:petl|repeat)\w*|'
    r'\b(?:przed|poza)\s+(?:petl|repeat)\w*[^.!?\n]{0,40}?\b(?:oblicz|policz|ustaw|wylicz|przypis)\w*|'
    r'\b(?:zmienn|licznik)\w*\b[^.!?\n]{0,40}?\bnie\s+(?:jest\s+)?'
    r'(?:zwieksza|aktualizowan|inkrementowan|zmienia)\w*'
)
# Poprawka: odcinek z licznikiem wewnątrz pętli (Logo albo żółw Pythona, numeracja od 1).
_TEXT_FIX = re.compile(r'\b(?:fd|forward)\s+(?:\(\s*)?(?::?\w+\s*\*\s*)?repcount\b')
_OWN_COUNTER = re.compile(r'\brepeat\s+[^\[\n]{1,20}\[[^\]]*?\b(?:fd|forward)\s+:(\w+)[^\]]*?'
                          r'\bmake\s+"\1\s+:\1\s*\+\s*1\b')
_PYTHON_FIX = re.compile(
    r'\bfor\s+(\w+)\s+in\s+range\s*\(\s*1\s*,[^)]*\)\s*:[^\n]*\n(?:[ \t]+[^\n]*\n)*?[ \t]+[^\n]*?'
    r'\b(?:forward|fd)\s*\(\s*\1\s*(?:\*\s*\w+\s*)?\)|'
    r'\bfor\s+(\w+)\s+in\s+range\s*\([^,)]*\)\s*:[^\n]*\n(?:[ \t]+[^\n]*\n)*?[ \t]+[^\n]*?'
    r'\b(?:forward|fd)\s*\(\s*\(?\s*\2\s*\+\s*1\s*\)?\s*(?:\*\s*\w+\s*)?\)'
)


def _repcount(text: str, _ref: str = '') -> tuple[float, str]:
    """Przyczyna 0,5 (stała zamiast licznika lub długość ustalona poza pętlą); poprawka 0,5."""
    body = fold_diacritics(presentation_text(text)).casefold()
    raw = fold_diacritics(text or '').casefold() + '\n'
    cause = bool(_CAUSE.search(body))
    fix = bool(_TEXT_FIX.search(raw) or _TEXT_FIX.search(body) or _OWN_COUNTER.search(raw)
               or _PYTHON_FIX.search(raw))
    return (cause + fix) / 2, f'przyczyna={cause}; poprawka z licznikiem w pętli={fix}'


_T: list[Task] = [
    Task(key='logo-v-repcount', domain='logo',
             level=5,
             tags=[],
             title='Logo: repcount a licznik pętli (V)',
             prompt='W pętli powtórzenia żółw ma rysować odcinki o długości równej numerowi powtórzenia, ale rysuje zawsze ten sam. Co jest nie tak i jak to poprawić?',
             max_tokens=950,
             evaluator=_repcount,
             solution='W Logo numer bieżącego powtórzenia jest dostępny przez REPCOUNT i zwiększa się w każdej iteracji. Jeśli długość odcinka wychodzi zawsze taka sama, to znaczy, że ktoś użył STAŁEJ liczby zamiast repcount — albo wpisał wartość poza pętlą, przez co nie zmienia się przy kolejnych obrotach. Poprawnie: wewnątrz repeat wykonuj forward (RAZY * repcount) albo forward repcount, jeśli długość ma wynosić dokładnie tyle, ile numer powtórzenia. Wartość trzeba liczyć W ŚRODKU pętli, bo dopiero tam repcount ma właściwą wartość. Typowy błąd początkujących: policzenie długości raz przed repeat i użycie jej w całej pętli.',
             expect="""W Logo numer bieżącego powtórzenia jest dostępny przez REPCOUNT i zwiększa się w każdej iteracji.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: repeat, stał, stala, tej samej, nie zmienia, razy, mnoż, mnoz, *, pomnoż, pomnoz.""")
]


def fill() -> None:
    register(_T)
