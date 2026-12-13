# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=json-v-duze-liczby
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""json-v-duze-liczby — JSON: duża liczba całkowita traci precyzję (V)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_NOT_A_BUG = re.compile(r'\bnie\s+(?:jest\s+)?(?:to\s+)?(?:zaden\s+)?(?:bl[ae]d\w*|bug\w*)\b|'
                        r'\bnie\s+(?:w\s+|po\s+stronie\s+)?serializ|serializ\w*\s+(?:jest\s+)?poprawn|'
                        r'\bserwer\w*\s+(?:zapisuje|wysyla|serializuje)\s+poprawn')
_BUG_CLAIM = re.compile(r'\bbl[ae]d\w*\s+(?:w\s+|przy\s+)?serializ')
_DOUBLE = re.compile(r'\b(?:double|ieee|754|zmiennoprzecink\w*|float\w*|number)\b')
_LIMIT = re.compile(r'2\s*\^\s*53|2\*\*53|\b53\b|max_safe_integer|900719925474099\d|mantys')
# F0484: powyżej 2^53 znika ciągłość dokładnych całkowitych, nie dokładność wszystkich.
_ALL_LOSE = re.compile(r'\b(?:wszystk\w*|kazd\w*)\b[^.;\n]{0,50}\bpowyzej\s*2[^.;\n]{0,40}'
                       r'\b(?:trac|zaokragl|niedokladn)|wszystko wieksze traci')
_REMEDY = re.compile(r'\b(?:jako|na|w postaci|typu)\s+(?:string\w*|tekst\w*|ciag\w*|lancuch\w*)|'
                     r'\b(?:przesyl|wysyl|zapis|przekaz|serializ|zwrac|trzym|uzyj|uzywaj|wysl)\w*'
                     r'[^.;\n]{0,40}\b(?:string\w*|tekst\w*|ciag\w* znakow|lancuch\w*)|\bcudzyslow\w*|'
                     r'json-bigint|lossless-json|\breviver\b|context\.source|'
                     r'\bbigint\b[^.;\n]{0,40}\bpars|\bpars\w*[^.;\n]{0,40}\bbigint\b')
_NEGATED_REMEDY = re.compile(r'\bnie\s+(?:(?:uzywaj|przesylaj|stosuj|wysylaj|zapisuj)\w*\W+(?:\w+\W+){0,2})?$')


def _sentences(body: str) -> list[str]:
    return [s for s in re.split(r'(?<=[.;!?])\s+|\n+', body) if s.strip()]


def _verdict(body: str) -> bool:
    for match in _BUG_CLAIM.finditer(body):
        if not re.search(r'\bnie\b', body[max(0, match.start() - 30):match.start()]):
            return False
    return bool(_NOT_A_BUG.search(body))


def _remedy(body: str) -> bool:
    return any(not _NEGATED_REMEDY.search(body[max(0, m.start() - 40):m.start()])
               for m in _REMEDY.finditer(body))


def _big_numbers(text: str, _ref: str = '') -> tuple[float, str]:
    """Trzy części po 1/3: to nie błąd serializacji, przyczyna (double, 2^53), lek (ID jako tekst)."""
    body = fold_diacritics(presentation_text(text)).casefold()
    sentences = _sentences(body)
    windows = [' '.join(sentences[i:i + 2]) for i in range(len(sentences))]
    cause = any(_DOUBLE.search(w) and _LIMIT.search(w) for w in windows) and not _ALL_LOSE.search(body)
    parts = {'werdykt': _verdict(body), 'przyczyna': cause, 'rozwiązanie': _remedy(body)}
    return sum(parts.values()) / 3, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())


_T: list[Task] = [
    Task(key='json-v-duze-liczby', domain='json',
             level=5,
             tags=[],
             title='JSON: duża liczba całkowita traci precyzję (V)',
             prompt='Identyfikator 64-bitowy zapisany w JSON po stronie przeglądarki zmienia ostatnią cyfrę. Czy to błąd serializacji i co zrobić?',
             max_tokens=950,
             # F0484: powyżej 2^53 znika CIĄGŁOŚĆ dokładnych, nie dokładność
             # wszystkich — większe parzyste (2^53+2, 2^54) nadal są dokładne.
             evaluator=_big_numbers,
             solution='To NIE JEST BŁĄD serializacji: specyfikacja JSON nie rozróżnia typów liczb, a JavaScript reprezentuje je jako DOUBLE w standardzie IEEE 754. Powyżej 2^53 znika CIĄGŁOŚĆ dokładnych liczb całkowitych — ale NIE WSZYSTKIE większe tracą dokładność: 9007199254740993 (nieparzysta tuż za granicą) zaokrągla się do 9007199254740992, natomiast większe PARZYSTE (2^53+2, 2^54, potęgi dwójki) są reprezentowane DOKŁADNIE. Identyfikator 64-bitowy przekracza bezpieczny ciągły zakres ±(2^53−1), więc ostatnie cyfry się ZAOKRĄGLAJĄ. Rozwiązanie: przenosić takie wartości jako CIĄG ZNAKÓW (string w cudzysłowach) i konwertować na typ całkowity dopiero w warstwie, która go naprawdę obsługuje (BigInt, long, decimal). Ten sam problem dotyczy kwot pieniężnych i numerów kart. Zasada: w JSON liczby są bezpieczne w sposób ciągły tylko do 2^53, identyfikatory — jako tekst.',
             expect="NIE JEST BŁĄD: specyfikacja JSON nie rozróżnia typów liczb — liczby w JavaScript to double (IEEE 754), a liczby całkowite większe niż 2^53 tracą precyzję, więc końcowe cyfry są zaokrąglane. Indywidualnie sprawdzaj wybrane duże całkowite: dokładność traci się selektywnie, nie globalnie. Pełna precyzja dużych całkowitych: przekazuj ciąg w cudzysłowie (np. \"9007199254740993\").")
]


def fill() -> None:
    register(_T)
