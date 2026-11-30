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
from localbench.static_eval import must_have
import re

def _siedem_slow_segregacja(base):
    """Trzy zdania o odpadach po siedem słów oraz osobna porada; heurystyka tematu."""
    import re
    from localbench.util import fold_diacritics
    word = re.compile(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", re.UNICODE)
    topic = re.compile(r'\b(?:odpad|smieci|segreg|recykling|papier|tektur|plastik|butelk|puszk|szkl|sloik|pojemnik|kosz|bioodpad|tworzyw)\w*')
    def _ev(text: str, reference: str = '') -> tuple[float, str]:
        sentences = re.findall(r'[^.!?\n]+[.!?]', text or '')
        valid = [s for s in sentences if len(word.findall(s)) == 7 and topic.search(fold_diacritics(s.lower()))]
        score, detail = base(text, reference)
        if len(valid) < 3:
            return min(score, 0.5), 'wymagane trzy zdania o odpadach po siedem słów'
        return score, detail
    _ev.requires = base.requires
    return _ev

_T: list[Task] = [
    Task(key="instr-v-stala-dlugosc", domain="instrukcje", level=5, tags=["statyczna"],
             title="Instrukcje: każde zdanie tej samej długości (very hard)",
             prompt=(
                 "Napisz trzy zdania o segregacji odpadów, każde dokładnie siedem słów. "
                 "Za słowo uznaj ciąg liter, także z wewnętrznym łącznikiem lub apostrofem. "
                 "Osobno wyjaśnij, jak kontrolować długość i co jest najtrudniejsze."
             ),
             max_tokens=600,
             evaluator=_siedem_slow_segregacja(must_have([
                 ['liczy', 'odlicz', 'przelicz', 'policzyc', 'kontrola liczby'],
                 ['interpunkcj', 'granic zdania', 'granicami zdan', 'kropka konczy'],
                 ['spojnik', 'skrocic', 'dodac slowo', 'usunac slowo', 'poprawk'],
                 ['sens', 'tresci', 'naturaln', 'skladni', 'zubaza'],
                 ['iteracj', 'kilku prob', 'kilka prob', 'szkic', 'dopasow'],
             ])),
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
