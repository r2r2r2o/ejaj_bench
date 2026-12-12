# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=stat-h-pvalue-to-nie-szanse
# verifier_kind=rubric_judge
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
"""stat-h-pvalue-to-nie-szanse — Statystyka: p = 0,03 nie znaczy „3% szans” (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_REFERENCE = ('Jeśli hipoteza zerowa jest prawdziwa i założenia testu są spełnione, '
              'wynik statystyki co najmniej tak skrajny jak obserwowany wystąpiłby z prawdopodobieństwem 3%. '
              'To nie jest prawdopodobieństwo, że hipoteza zerowa jest prawdziwa: odwrócenie warunku '
              'zawyża pewność wniosku, że metoda działa, i nie mówi nic wprost o wielkości efektu.')


def _conditional_tail(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).casefold()).replace('₀', '0')
    clauses = re.split(r'(?<!\d)\.|\.(?!\d)|[;!?\n]', body)
    null = (r'(?:\bh\s*0\b|hipotez\w*\s+zerow\w*|brak\w*\s+(?:rozni\w*|efekt\w*)|'
            r'nie\s+(?:bylo|ma)\s+(?:\w+\s+){0,2}(?:rozni\w*|efekt\w*)|'
            r'rowni\w*\s+skuteczn\w*|tak\s+samo\s+skuteczn\w*)')
    tail = r'(?:co\s+najmniej\s+tak|lub\s+bardziej)\s+(?:skrajn|ekstremal)\w*'
    conditional = r'(?:gdyby|jesli|jezeli|zaklada\w*|przy|\bpod\b|\|)'
    value = r'(?:\b0[,.]03\b|\b3\s*%|\btrzech\s+procent\w*)'
    definition = any(all(re.search(p, clause) for p in (tail, conditional, null, value)) and
                     not re.search(r'(?:nie\s+pod|zamiast)\s+' + null, clause) for clause in clauses)
    inference = re.search(r'\b(?:nie\s+(?:jest\s+(?:to\s+)?(?:prawdopodobienstw|szans)|znamy|wynika|'
                          r'wolno|mierzy|oznacza|mowi|daje\w*|uzasadnia)|odwroc\w*\s+warun|'
                          r'przecenia|zawyz)\w*', body)
    inverse = re.search(
        r'\b(?:wiec|zatem|stad|to\s+znaczy,\s+ze)\s+[^.;\n]{0,80}'
        r'(?:hipotez\w*[^.;\n]{0,55}\b3\s*%|\b97\s*%[^.;\n]{0,45}\b(?:szans|pewnosc))', body,
    )
    multiplicity = any(re.search(r'\b(?:20|dwudziestu)\s+test\w*[^;!?\n]{0,60}(?:dokladnie\s+)?'
                                 r'\b(?:jeden|jedno)\s+(?:wynik|p\s*<)', c) and
                       not re.search(r'\b(?:srednio|oczekiwan\w*|nie\s+(?:zawsze|wynika|musi))\b', c)
                       for c in clauses)
    score = 0.0 if inverse or multiplicity else (int(definition) + int(bool(inference))) / 2
    return score, 'wymagane: ogon pod hipotezą zerową i konsekwencja odwrócenia warunku'

_T: list[Task] = [
    Task(key="stat-h-pvalue-to-nie-szanse", domain="statystyka", level=4,
             tags=["edge"],
             title="Statystyka: p = 0,03 nie znaczy „3% szans” (H)",
             prompt=(
                 "W badaniu porównano dwie metody leczenia i otrzymano p = 0,03. Autor pisze: "
                 "„jest 3% szans, że różnica wynika z przypadku”. Wyjaśnij, co naprawdę znaczy "
                 "ta liczba i jak błędna interpretacja zmienia wnioski."
             ),
             max_tokens=900,
             evaluator=_conditional_tail, solution=_REFERENCE, expect=_REFERENCE)
]


def fill() -> None:
    register(_T)
