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

from localbench.tasks import Task, register
from localbench.static_eval import must_have
import re

def _bez_cyfr_i_wypunktowania(base):
    import re
    def _ev(text, reference=''):
        body = text or ''
        if any(ch.isdigit() for ch in body):
            return 0.0, 'niedozwolone cyfry'
        if re.search(r'(?m)^\s*[-–—*•▪‣◦]', body):
            return 0.0, 'niedozwolone wypunktowanie na początku wiersza'
        return base(body, reference)
    _ev.requires = base.requires
    return _ev

_T: list[Task] = [
    Task(key='instr-v-trzy-powody-bez-cyfr', domain='instrukcje',
             level=5,
             tags=[],
             title='Instrukcje: powody bez ani jednej cyfry (V)',
             prompt='Podaj trzy powody, dla których warto pisać testy automatyczne. Każdą liczbę zapisz słowami, nie cyframi, i nie używaj wypunktowania ani myślników na początku wiersza.',
             max_tokens=950,
             evaluator=_bez_cyfr_i_wypunktowania(must_have([
                 ['regresj'],
                 ['refaktor', 'refaktoryzac', 'zmian'],
                 ['dokumentacj', 'opisuje', 'żywą dokumentacją', 'zywa dokumentacja'],
                 ['odwag', 'odwaga do refaktoryzacji', 'daja odwage', 'dają odwagę'],
             ])),
             solution='Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte. Dają ODWAGĘ do REFAKTORYZACJI, bo istniejąca siatka testów zamienia „nie wiem, czy coś zepsułem” na konkretny wynik. Pełnią też rolę DOKUMENTACJI: pokazują, jak system ma się zachowywać w przypadkach brzegowych, których nikt nie opisał w specyfikacji. Wszystkie liczby w tej odpowiedzi są zapisane słowami, tak jak wymagało polecenie.',
             expect="""Testy chronią przed REGRESJĄ: zmiana w jednym miejscu nie psuje zachowania opisanego wcześniej, bo psucie zostaje natychmiast wykryte.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: dokumentacj, opisuje, żywą dokumentacją, zywa dokumentacja, odwag, odwaga do refaktoryzacji, daja odwage, dają odwagę.""")
]


def fill() -> None:
    register(_T)
