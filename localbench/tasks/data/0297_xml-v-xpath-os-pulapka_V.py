# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=xml-v-xpath-os-pulapka
# verifier_kind=rubric_judge
# execution_requirement=none
# capability_group=kod_python_dane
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
"""xml-v-xpath-os-pulapka — XML: XPath i pułapka `//` (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_NUM = r'(\d+|jeden|jedna|jedno|jednego|zero|dwa|dwie|trzy|cztery)'
_COUNTS = {'1': 1, 'jeden': 1, 'jedna': 1, 'jedno': 1, 'jednego': 1, '0': 0, 'zero': 0, '2': 2, 'dwa': 2,
           'dwie': 2, '3': 3, 'trzy': 3, '4': 4, 'cztery': 4}
_ANY_DEPTH = re.compile(r'\bdowoln\w*\s+(?:glebokosc\w*|poziom\w*|miejsc\w*)|\bkazd\w*\s+(?:glebokosc\w*|poziom\w*)|'
                        r'\bgdziekolwiek\b|\bdescendant\w*|\bwszystki\w*\s+potomk\w*|\bcal\w*\s+(?:drzew|dokument)\w*|'
                        r'\bniezaleznie\s+od\s+(?:glebokosc|zagniezdz|poziom)\w*')
_EXACT_PATH = re.compile(r'\bdokladn\w*|\bscisl\w*|\bkonkretn\w*\s+sciezk\w*|\bbezwzgledn\w*|\babsolutn\w*|'
                         r'\bod\s+korzenia\b|\btylko\s+(?:pod\s+)?t(?:a|e)\w*\s+sciezk\w*|\bkrok\s+po\s+kroku\b|'
                         r'\bjedn\w*\s+(?:okreslon\w*\s+)?sciezk\w*')
_NO_DIFFERENCE = re.compile(r'\bnie\s+ma\s+(?:zadnej\s+)?roznicy\b|\boba\s+szukaj\w*\s+na\s+dowoln\w*|\bto\s+samo\b')
_COST = re.compile(r'\b(?:przeszuk|przeglad|odwiedz|przechodz|skanuj|sprawdz|przejrz|przechodzi)\w*[^.;]{0,50}'
                   r'(?:wszystki\w*|cal\w*|kazd\w*|wiele|wiecej)[^.;]{0,30}(?:potomk|wezl|wezel|element|drzew|poddrzew|'
                   r'dokument|poziom)\w*|\bpeln\w*\s+(?:przeszukiwan|przejsci|skan)\w*|\bszersz\w*\s+przeszuk\w*|'
                   r'\bcal\w*\s+(?:drzew|poddrzew|dokument)\w*\s+(?:trzeba|musi|jest)')
_NEEDED = re.compile(r'\b(?:nieznan\w*|nie\s+znamy|nie\s+wiadomo|zmienn\w*|rozn\w*|nieprzewidywaln\w*|'
                     r'zmienia\w*|rekurencyjn\w*)\b[^.;]{0,50}(?:glebokosc\w*|poziom\w*|zagniezdz\w*|struktur\w*|'
                     r'miejsc\w*|polozeni\w*|sciezk\w*)|\b(?:glebokosc\w*|zagniezdzeni\w*|struktur\w*|sciezk\w*)\b'
                     r'[^.;]{0,30}\b(?:nieznan\w*|zmienn\w*|rozn\w*|nie\s+jest\s+znan\w*|sie\s+zmienia)')


def _parts(body: str) -> dict[str, str]:
    """Teksty punktów a), b), c); bez oznaczeń cała odpowiedź trafia do każdego punktu."""
    marks = list(re.finditer(r'(?m)^[\s>*#-]*(?:\(?([abc])[).:]|([abc])\s*[-–—])', body))
    if {m.group(1) or m.group(2) for m in marks} != {'a', 'b', 'c'}:
        return {'a': body, 'b': body, 'c': body}
    parts: dict[str, str] = {}
    for i, mark in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        parts[mark.group(1) or mark.group(2)] = parts.get(mark.group(1) or mark.group(2), '') + body[mark.end():end]
    return parts


def _count(text: str) -> int | None:
    text = re.sub(r'//?[\w/@\[\]()*.-]+', ' ', text)  # wyrażenia XPath nie są liczbą wyników
    match = (re.search(_NUM + r'\s+(?:wez\w*|element\w*|wynik\w*|item\w*|dopasowan\w*)', text)
             or re.search(r'(?:zwroci|zwraca|zwrocone|wynik\w*|odpowiedz)\w*\s*(?:[:=]|to)?\s*' + _NUM + r'\b', text)
             or re.match(r'\s*' + _NUM + r'\b', text))
    return _COUNTS.get(match.group(1)) if match else None


def _axis_trap(text: str, _ref: str = '') -> tuple[float, str]:
    """Cztery części po 0,25: a) jeden węzeł; b) `//` na dowolnej głębokości, a ścieżka dokładnie od
    korzenia; c) dlaczego `//` kosztuje (przejście potomków) i kiedy jest konieczne (nieznana głębokość)."""
    body = fold_diacritics(presentation_text(text)).casefold()
    parts = _parts(body)
    b = parts['b']
    checks = {
        'a) jeden węzeł': _count(parts['a']) == 1,
        'b) dowolna głębokość a dokładna ścieżka': bool(_ANY_DEPTH.search(b) and _EXACT_PATH.search(b)
                                                       and not _NO_DIFFERENCE.search(b)),
        'c) koszt: przejście potomków': bool(_COST.search(parts['c'])),
        'c) konieczne przy nieznanej głębokości': bool(_NEEDED.search(parts['c'])),
    }
    return sum(checks.values()) / 4, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in checks.items())

_T: list[Task] = [
    Task(key="xml-v-xpath-os-pulapka", domain="xml", level=5, tags=["statyczna"],
             title="XML: XPath i pułapka `//` (very hard)",
             prompt=(
                 "Masz dokument z zagnieżdżonymi sekcjami: `<doc><sec><sec><item/></sec>"
                 "</sec></doc>`.\n"
                 "a) Ile węzłów zwróci `//item`?\n"
                 "b) Czym różni się `//item` od `/doc/sec/sec/item`?\n"
                 "c) Dlaczego `//` jest kosztowne i kiedy jest konieczne?"
             ),
             max_tokens=600,
             evaluator=_axis_trap,
             solution=(
                 'a) Jeden — jest tylko jedno `item`.\n'
                 'b) `//item` to skrót od `/descendant-or-self::node()/child::item` — '
                 'szuka na DOWOLNYM poziomie; `/doc/sec/sec/item` to ścieżka bezwzględna '
                 'od korzenia, wymaga dokładnie tej struktury.\n'
                 'c) `//` musi przejść całe drzewo (skan), więc jest wolniejsze i nie '
                 'korzysta z indeksów; jest konieczne, gdy nie znasz głębokości albo '
                 'struktura jest zmienna.'
             ),
             expect="1 węzeł; // = dowolny poziom (kosztowny skan), ścieżka absolutna = dokładna.")
]


def fill() -> None:
    register(_T)
