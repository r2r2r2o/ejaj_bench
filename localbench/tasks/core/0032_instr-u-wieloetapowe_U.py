# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-u-wieloetapowe
# verifier_kind=consistency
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""instr-u-wieloetapowe — Instrukcje: łańcuch przekształceń (ultra hard)

Poziom U (ultra hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.answer_fields import labelled_values
from localbench.util import fold_diacritics
import re

def _wieloetapowe(text: str, _reference: str = '') -> tuple[float, str]:
    """Końcowy format i krótki opis trzech etapów; heurystyka językowa."""
    body = fold_diacritics((text or '').lower())
    values = labelled_values(text, ('wynik', 'wynik koncowy'))
    results = values.get('wynik', []) + values.get('wynik koncowy', [])
    # A concise result can also be the only comma-delimited list on its final line.
    if not results:
        final_line = body.rstrip().rsplit('\n', 1)[-1].strip('`. ')
        results = [final_line] if re.fullmatch(r'\d+(?:,\d+)+', final_line) else []
    result = bool(results) and all(v == '2,3,4,3' for v in results)
    assigned = {word: re.findall(rf'\b{word}["”»]?\s*(?:=|:|ma)\s*(\d+)\b', body)
                for word in ('ala', 'ma', 'kota')}
    if any(assigned.values()):
        lengths = all(assigned[word] and all(v == value for v in assigned[word])
                      for word, value in (('ala', '3'), ('ma', '2'), ('kota', '4')))
    else:
        lengths = bool(re.search(r'3\s*,\s*2\s*,\s*4', body))
    sorted_values = bool(re.search(r'2\s*,\s*3\s*,\s*4', body)) and bool(re.search(r'rosnac|sortow|uporzadkow|ul[oó]z', body))
    count = bool(re.search(r'(?:liczb\w*\s+slow|slow\s+(?:jest|to)|slowa?\s+w\s+zdaniu)[^.!?\n]{0,40}\b(?:3|trzy)\b', body))
    good = result and lengths and sorted_values and count
    return (1.0 if good else 0.0), f'wynik={result}, dlugosci={lengths}, sortowanie={sorted_values}, liczba_slow={count}'

_T: list[Task] = [
    Task(key="instr-u-wieloetapowe", domain="instrukcje", level=6, tags=["statyczna"],
             title="Instrukcje: łańcuch przekształceń (ultra hard)",
             prompt=(
                 "Wykonaj dokładnie tę sekwencję na zdaniu „Ala ma kota”:\n"
                 "1) zamień każde słowo na liczbę znaków,\n"
                 "2) uporządkuj rosnąco,\n"
                 "3) dopisz na końcu liczbę słów w zdaniu,\n"
                 "4) podaj wynik jako listę oddzieloną przecinkami, bez spacji.\n"
                 "Podaj wynik i opisz krótko każdy etap."
             ),
             max_tokens=650,
             evaluator=_wieloetapowe,
             solution=(
                 'Krok 1: „Ala”=3, „ma”=2, „kota”=4 → [3, 2, 4].\n'
                 'Krok 2: sortowanie rosnąco → [2, 3, 4].\n'
                 'Krok 3: liczba słów w zdaniu = 3, dopisana na końcu → [2, 3, 4, 3].\n'
                 'Krok 4: wynik bez spacji, oddzielony przecinkami: `2,3,4,3`.\n'
                 'Uwaga na pułapkę: długość „Ala” to 3 litery, „kota” to 4 — nie mylić '
                 'z kolejnością po sortowaniu. Wynik końcowy: 2,3,4,3.'
             ),
             expect="2,3,4,3 — długości 3,2,4 posortowane, + liczba słów 3.")
]


def fill() -> None:
    register(_T)
