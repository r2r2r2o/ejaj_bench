# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-v-trzy-powody-bez-cyfr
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
"""instr-v-trzy-powody-bez-cyfr — Instrukcje: powody bez ani jednej cyfry (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


# Rodzaje powodów. Każdy liczy się raz, także gdy pada w kilku zdaniach.
_REASONS = {
    'wykrywanie błędów i regresji': r'regresj\w*|wykryw\w*|wychwyt\w*|zapobieg\w*[^.;\n,]{0,20}bled\w*|\bbled\w*|\bbug\w*'
                                    r'|usterk\w*|chroni\w* przed',
    'bezpieczne zmiany i refaktoryzacja': r'refaktor\w*|odwag\w*|bezpieczn\w*[^.;\n,]{0,25}(?:zmian|zmien|modyfik|rozwij|rozbudow)\w*'
                                          r'|zmienia\w*[^.;\n,]{0,20}kod\w*|bez (?:obaw|strachu|ryzyka)|pewnos\w*|zaufan\w*',
    'dokumentacja zachowania': r'dokumentacj\w*|opisuj\w*[^.;\n,]{0,25}(?:zachowan|dzialan|oczekiwan)\w*|specyfikacj\w*'
                               r'|pokazuj\w* jak',
    'oszczędność czasu i kosztów': r'oszczedz\w*|oszczednos\w*|koszt\w*|reczn\w*[^.;\n,]{0,15}(?:sprawdz|testow)\w*'
                                   r'|tansz\w*',
    'szybka informacja zwrotna i wdrożenia': r'informacj\w* zwrotn\w*|feedback|ciagl\w* integracj\w*|\bci\b|wdroz\w*|wdraz\w*'
                                             r'|automatyczn\w*[^.;\n,]{0,20}(?:uruchom|sprawdz)\w*',
    'lepszy projekt i utrzymanie kodu': r'projekt\w*|architektur\w*|jakosc\w*|czyteln\w*|modularn\w*|testowaln\w*'
                                        r'|lepsz\w* kod\w*|utrzymani\w*|utrzymywa\w*',
}
_TOO_MANY = r'\b(?:po\s+)?(?:czwart|piat|szost|siodm)\w*\b|\b(?:cztery|piec|szesc) powod\w*'


def _reason_kinds(text: str) -> set[str]:
    """Rodzaje powodów w pozycjach co najmniej dwuwyrazowych: lista samych haseł się nie liczy."""
    body = fold_diacritics(presentation_text(text)).casefold()
    kinds = set()
    for sentence in re.split(r'[;\n!?]|\.(?=\s|$)', body):
        for item in sentence.split(','):
            if len(re.findall(r'\w+', item)) >= 2:
                kinds.update(name for name, rx in _REASONS.items() if re.search(rx, item))
    return kinds


def _bez_cyfr_i_wypunktowania(text: str, _ref: str = '') -> tuple[float, str]:
    """Forma jest warunkiem koniecznym: cyfra, numer rzymski lub wypunktowanie na początku
    wiersza albo więcej niż trzy powody daje 0. Treść: każdy z trzech różnych rodzajów
    powodów to 1/3; nie wymagamy konkretnych powodów, bo polecenie ich nie wskazuje."""
    body = text or ''
    if any(ch.isdigit() for ch in body):
        return 0.0, 'niedozwolone cyfry'
    if re.search(r'(?m)^\s*[-–—*•▪‣◦]', body):
        return 0.0, 'niedozwolone wypunktowanie na początku wiersza'
    if re.search(r'(?m)^\s*\(?[IVX]{1,4}[.)]\s', body):
        return 0.0, 'liczba zapisana numerem rzymskim zamiast słowami'
    if re.search(_TOO_MANY, fold_diacritics(body).casefold()):
        return 0.0, 'więcej niż trzy powody'
    kinds = _reason_kinds(body)
    return min(len(kinds), 3) / 3, f'rodzaje powodów: {sorted(kinds) or "brak"}'


_T: list[Task] = [
    Task(key='instr-v-trzy-powody-bez-cyfr', domain='instrukcje',
             level=5,
             tags=[],
             title='Instrukcje: powody bez ani jednej cyfry (V)',
             prompt='Podaj trzy powody, dla których warto pisać testy automatyczne. Każdą liczbę zapisz słowami, nie cyframi, i nie używaj wypunktowania ani myślników na początku wiersza.',
             max_tokens=950,
             evaluator=_bez_cyfr_i_wypunktowania,
             solution='Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte. Dają ODWAGĘ do REFAKTORYZACJI, bo istniejąca siatka testów zamienia „nie wiem, czy coś zepsułem” na konkretny wynik. Pełnią też rolę DOKUMENTACJI: pokazują, jak system ma się zachowywać w przypadkach brzegowych, których nikt nie opisał w specyfikacji. Wszystkie liczby w tej odpowiedzi są zapisane słowami, tak jak wymagało polecenie.',
             expect="""Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: dokumentacj, opisuje, żywą dokumentacją, zywa dokumentacja, odwag, odwaga do refaktoryzacji, daja odwage, dają odwagę.""")
]


def fill() -> None:
    register(_T)
