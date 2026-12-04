# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=pl-v-imieslow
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
# leakage_shape=wielopolowe
# === TASK-SPEC-V3 END ===
"""pl-v-imieslow — Polski: imiesłów a podmiot (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.tasks import Task, register
from localbench.util import fold_diacritics


def _participle_subject(text: str, _ref: str = '') -> tuple[float, str]:
    body = fold_diacritics(text).lower()
    examples = re.findall(r'„([^”]+)”|"([^"]+)"', body)
    finite = r'(?:sz(?:ed|l)\w*|idl\w*|idz\w*) do sklepu'
    rain = r'(?:zacz\w* padac(?: deszcz)?|spadl\w* deszcz)'
    non_participle = re.compile(rf'(?:(?:kiedy|gdy)\s+{finite}\s*,\s*{rain}|{finite}\s+i\s+(?:wtedy\s+)?{rain})[.!]?')
    participle = re.compile(r'idac do sklepu\s*,\s*(?:zauwazyl\w*|zobaczyl\w*|poczul\w*|zmokl\w*)\b(.*)')
    corrections = [a or b for a, b in examples]
    plain = any(non_participle.fullmatch(c) for c in corrections)
    attached = any((m := participle.fullmatch(c)) and ('zmokl' in c or re.search(r'\b(?:padac|kropl\w*|deszcz\w*)\b', m[1]))
                   for c in corrections)
    explanation = re.search(r'\bbezosobow\w*|\bbrak\w*[^.;\n]{0,40}\bpodmiot\w*|\bnie wiadomo,? kto idzie', body)
    name = re.search(r'\bimieslowowy rownowaznik zdania\b', body)
    contradiction = re.search(r'\bimieslowy[^.;\n]{0,40}\bzawsze niepoprawne\b|\bidac do sklepu,\s*deszcz\b', body)
    ok = explanation and name and plain and attached and not contradiction
    return (1.0 if ok else 0.0), 'poprawna diagnoza i dwie różne poprawki' if ok else 'brak poprawnej diagnozy lub dwóch poprawek'

_T: list[Task] = [
    Task(key="pl-v-imieslow", domain="polski", level=5, tags=["statyczna"],
             title="Polski: imiesłów a podmiot (very hard)",
             prompt=(
                 "Zdanie: „Idąc do sklepu, zaczęło padać.”\n"
                 "a) Nazwij błąd konstrukcyjny i wyjaśnij, na czym polega.\n"
                 "b) Jak nazywa się konstrukcja, w której taki imiesłów jest poprawny?\n"
                 "c) Popraw zdanie dwoma sposobami."
             ),
             max_tokens=650,
             evaluator=_participle_subject,
             solution=(
                 'a) To błąd oderwania podmiotu: imiesłów współczesny („idąc”) musi '
                 'odnosić się do tego samego wykonawcy co zdanie główne, a wykonawcą '
                 '„zaczęło padać” jest deszcz — więc wychodzi, że deszcz idzie do sklepu.\n'
                 'b) Konstrukcja, w której imiesłów jest poprawny, to imiesłowowy '
                 'równoważnik zdania — dopuszczalny, gdy obie czynności ma ten sam podmiot.\n'
                 'c) Poprawki: „Kiedy szedłem do sklepu, zaczęło padać” albo '
                 '„Idąc do sklepu, zauważyłem, że zaczęło padać”.'
             ),
             expect="Oderwanie podmiotu; imiesłowowy równoważnik zdania; popraw przez zdanie podrzędne.")
]


def fill() -> None:
    register(_T)
