# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-v-gerund-infinitive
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
"""en-v-gerund-infinitive — English: gerund vs infinitive (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.tasks._internal.meaning_guards import wrap as meaning_guard
from localbench.util import fold_diacritics

_GERUND = re.compile(r'\bstop(?:ped|s|ping)?\s+smoking\b|\bstop\s*\+\s*(?:-?ing|gerund\w*)')
_INFINITIVE = re.compile(r'\bstop(?:ped|s|ping)?\s+to\s+smoke\b|\bstop\s*\+\s*(?:to\b|infinitive|bezokolicznik\w*)')
_CESSATION = re.compile(r'\b(?:przesta\w*|rzuci\w*|zaprzesta\w*|quit\w*|gave up|give up|ceased?|no longer|'
                        r'nie\s+pal\w*\s+juz|juz\s+nie\s+pal\w*|skonczy\w*\s+z\s+palen\w*)\b')
_PURPOSE = re.compile(r'\b(?:zatrzyma\w*|(?:a|ze)?by\s+(?:sobie\s+)?(?:za)?pal\w*|w\s+celu|celem|\bcel\w*|'
                      r'purpose|in order to|so as to|to have a (?:smoke|cigarette)|paused?)\b')
_SAME = re.compile(r'\b(?:znacz\w*|oznacza\w*)\s+(?:to\s+samo|tak\s+samo)|\bwymienn\w*|'
                   r'\bnie\s+zmienia\w*\s+(?:sie\s+)?znaczeni\w*|\bbez\s+roznicy\s+znaczeni\w*|'
                   r'\bmean\s+the\s+same|\bno\s+difference\s+in\s+meaning')
_VERB = r'\b(?:remember|forget|regret|try|go on|mean|need)'
_VERBS = re.compile(_VERB + r'\b')
_MEANING = re.compile(r'\b(?:znacz\w*|znacze\w*|oznacza\w*|rozni\w*|roznic\w*|zmienia\w*|mean\w*|differ\w*|sens\w*)')
# Kontrast form poza samym przykładem ze „stop”: nazwy form albo para „remember doing / remember to do”.
_CONTRAST = (re.compile(r'-ing\b|\bgerund\w*|' + _VERB + r'\s+\w+ing\b'),
             re.compile(r'\bto\s*\+|\+\s*to\b|\binfinitive\w*|\bbezokolicznik\w*|' + _VERB + r'\s+to\s+\w+'))


def _spans(body: str):
    """W każdym zdaniu tekst należy do najbliższej wcześniejszej formy (przed pierwszą: do pierwszej)."""
    for sentence in re.split(r'[.!?;\n]+', body):
        marks = sorted([(m.start(), m.end(), 'ing') for m in _GERUND.finditer(sentence)]
                       + [(m.start(), m.end(), 'to') for m in _INFINITIVE.finditer(sentence)])
        for i, (start, end, form) in enumerate(marks):
            left = 0 if i == 0 else end
            right = marks[i + 1][0] if i + 1 < len(marks) else len(sentence)
            yield form, sentence[left:start] + ' ' + sentence[end:right]


def _stop_forms(text: str, _ref: str = '') -> tuple[float, str]:
    """Trzy części po 1/3: znaczenie „stopped smoking”, znaczenie „stopped to smoke”, reguła dla innych czasowników."""
    body = fold_diacritics(presentation_text(text)).casefold()
    if _SAME.search(re.split(r'\b(?:regul\w*|rule)\b', body)[0]):
        return 0.0, 'twierdzi, że obie formy znaczą to samo'
    gerund = to = swapped = False
    for form, span in _spans(body):
        stop, aim = bool(_CESSATION.search(span)), bool(_PURPOSE.search(span))
        if form == 'ing':
            gerund |= stop and not aim
            swapped |= aim and not stop
        else:
            to |= aim
            swapped |= stop and not aim
    if swapped:
        return 0.0, 'znaczenia form są zamienione'
    # Reguła: czasownik z listy w zdaniu o znaczeniu albo z parą przykładów, plus nazwy obu form.
    pair = bool(re.search(_VERB + r'\s+\w+ing\b', body) and re.search(_VERB + r'\s+to\s+\w+', body))
    stated = any(_VERBS.search(s) and _MEANING.search(s) for s in re.split(r'[.!?;\n]+', body))
    rule = (pair or stated) and all(p.search(body) for p in _CONTRAST) and not _SAME.search(body)
    parts = {'stopped smoking = przestał': gerund, 'stopped to smoke = cel': to, 'reguła dla innych czasowników': rule}
    return sum(parts.values()) / 3, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())

_T: list[Task] = [
    Task(key="en-v-gerund-infinitive", domain="angielski", level=5, tags=["statyczna"],
             title="English: gerund vs infinitive (very hard)",
             prompt=(
                 "Wyjaśnij różnicę znaczeniową: „I stopped smoking” a „I stopped to smoke”. "
                 "Podaj regułę dla podobnych czasowników."
             ),
             max_tokens=1050,
             evaluator=meaning_guard(_stop_forms, 'try'),
             solution=(
                 "„I stopped smoking” znaczy PRZESTAŁEM PALIĆ (gerund = czynność, którą przerwano). "
                 "„I stopped to smoke” znaczy ZATRZYMAŁEM SIĘ, ABY ZAPALIĆ (infinitive = cel). "
                 "Reguła: po `stop` GERUND mówi, co przestało się dziać, a INFINITIVE — po co się "
                 "zatrzymano. Czasowniki różnią się znaczeniem: `remember doing` dotyczy "
                 "wspomnienia czynności, a `remember to do` pamiętania o jej wykonaniu. "
                 "`try doing` proponuje wypróbowanie sposobu, także w przyszłości: "
                 "Try sleeping earlier tomorrow; `try to do` oznacza próbę wykonania czynności. "
                 "Nie należy mechanicznie przenosić jednej reguły czasowej na wszystkie czasowniki."
             ),
             expect="""stop + -ing = przestać; stop + to = zatrzymać się, by. To samo: remember/forget/regret.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: przestał palić, rzucił palenie, quit, przestał, zatrzymał się, aby zapalić, w celu, purpose, cel, gerund, forma -ing, czasownik z -ing, infinitive, bezokolicznik, to +.""")
]


def fill() -> None:
    register(_T)
