# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=instr-v-stala-dlugosc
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
# leakage_shape=tekst
# === TASK-SPEC-V3 END ===
"""instr-v-stala-dlugosc — Instrukcje: każde zdanie tej samej długości (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

from localbench.tasks import Task, register
from localbench.util import fold_diacritics
import re

_WORD = re.compile(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*")
_TOPIC = re.compile(r'\b(?:odpad|smiec|segreg|recykling|papier|tektur|plastik|butelk|puszk|szkl|'
                    r'sloik|pojemnik|kosz|bioodpad|tworzyw|bateri|ceramik)\w*')


def _siedem_slow_segregacja(text: str, _ref: str = '') -> tuple[float, str]:
    """Count the first three sentences; assess the separate advice, not a keyword quota."""
    body = re.sub(r'(?m)^\s*(?:[-*•]|\d+[.)])[ \t]+', '', (text or '').strip())
    first = re.match(r'(?:[^.!?]+[.!?]+){3}', body)
    if not first:
        return 0., 'wymagane trzy zdania o odpadach po siedem słów'
    sentences = re.findall(r'[^.!?]+[.!?]+', first[0])
    if any(len(_WORD.findall(s)) != 7 or not _TOPIC.search(fold_diacritics(s.casefold())) for s in sentences):
        return 0., 'wymagane trzy zdania o odpadach po siedem słów'
    tail = fold_diacritics(body[first.end():].casefold())
    separated = re.match(r'[ \t]*\n|\s*(?:wyjasnienie|porada|kontrola dlugosci)\s*:', tail)
    # Where there is a separate paragraph, it must start after exactly three sentences.
    paragraphs = re.split(r'\n[ \t]*\n', body, maxsplit=1)
    if not separated or (len(paragraphs) == 2 and paragraphs[0].strip() != first[0].strip()):
        return 0., 'wyjaśnienie musi być oddzielone od trzech zdań'
    count = re.search(r'\b(?:licz|zlicz|odlicz|przelicz|policz|liczb)\w*\s+(?:\w+\s+){0,3}slowa?\b', tail)
    challenge = re.search(r'\b(?:najtrudn|trudnosc|wyzwan|problem)\w*[^.!?\n]*\b'
                          r'(?:naturaln|szyk|sens|tresc|skladni|gramatyk|zachow|utrzym)\w*', tail)
    correct = bool(count and challenge)
    return float(correct), 'wyjaśnij sposób liczenia i wskaż trudność'

_T: list[Task] = [
    Task(key="instr-v-stala-dlugosc", domain="instrukcje", level=5, tags=["statyczna"],
             title="Instrukcje: każde zdanie tej samej długości (very hard)",
             prompt=(
                 "Napisz trzy zdania o segregacji odpadów, każde dokładnie siedem słów. "
                 "Za słowo uznaj ciąg liter, także z wewnętrznym łącznikiem lub apostrofem. "
                 "Osobno wyjaśnij, jak kontrolować długość i co jest najtrudniejsze."
             ),
             max_tokens=600,
             evaluator=_siedem_slow_segregacja,
             solution=(
                 "Papier i tekturę wrzucaj do niebieskiego pojemnika.\n"
                 "Plastikowe butelki odkładaj do żółtego kosza zawsze.\n"
                 "Szklane słoiki trafiają do zielonego pojemnika osobno.\n\n"
                 "Trzeba LICZYĆ słowa w każdym zdaniu osobno i dopasowywać je iteracyjnie — "
                 "najpierw szkic, potem ODLICZANIE i poprawki (dodać albo USUNĄĆ słowo, zmienić "
                 "SPÓJNIK). Najtrudniejsze jest utrzymanie SENSU i naturalnej SKŁADNI przy "
                 "sztywnym limicie, bo polszczyzna wymaga słów funkcyjnych. Zwykle potrzeba "
                 "KILKU PRÓB, a granice zdań trzeba ustalić jednoznacznie (INTERPUNKCJA)."
             ),
             expect="Zużyty papier opakowaniowy wyrzucaj do niebieskiego pojemnika. Zużyte plastikowe butelki wrzucaj do żółtego kosza. Szkło i słoiki oddawaj do zielonego pojemnika.\n\nPorada: w każdym zdaniu najpierw odliczaj słowa (kontrola liczby), potem poprawiaj — dodaj albo usuń słowo albo zmień spójnik. Pilnuj interpunkcji i granic zdania, utrzymaj sens i naturalną składnię; zwykle potrzebna jest iteracja i kilka prób — szkic, dopasowuj go stopniowo, bo polszczyzna wymaga słów funkcyjnych.")
]


def fill() -> None:
    register(_T)
