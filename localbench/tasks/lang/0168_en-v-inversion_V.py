# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-v-inversion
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
"""en-v-inversion — English: inversion after negative adverbials (very hard)

Poziom V (very hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics, is_global_flip


_REWRITE = re.compile(r'\bnever\s+have\s+i\s+seen\s+such\s+a\s+thing\b')
_OLD_ORDER = re.compile(r'\bnever\s+i\s+have\s+seen\s+such\s+a\s+thing\b')
_REJECT = re.compile(r'\b(?:nie|not|wrong|bledn\w*|incorrect|odrzucam)\s*[:–—-]?\s*["“„\']?\s*$')
_REJECTED = re.compile(r'^\s*["”\']?\s*(?:is|jest)\s+(?:wrong|incorrect|bledn\w*|niepoprawn\w*)\b')
_ASSERTED = re.compile(r'\b(?:poprawn\w*|correct|ostatecznie)\s*[:–—-]\s*["“„\']?\s*$')
_ASSERTED_AFTER = re.compile(r'^\s*["”\']?\s*(?:is|jest)\s+(?:correct|poprawn\w*)\b')

_NEGATION = r'(?:negativ\w*|restrictiv\w*|negac\w*|negatyw\w*|przeczac\w*|ograniczajac\w*)'
_ADVERBIAL = r'(?:adverb\w*|expressions?|phrases?|przyslow\w*|wyrazen\w*|okreslen\w*)'
_NEGATIVE = re.compile(
    rf'\b(?:{_NEGATION}\s+{_ADVERBIAL}|{_ADVERBIAL}(?:\s+[\w-]+){{0,4}}\s+{_NEGATION})\b'
)
_FIRST = re.compile(
    r'\b(?:front\w*|(?:sentence|clause)[- ]initial|initial position|comes? first|'
    r'begins? with|starts? with|opens? with|at (?:the )?(?:start|beginning|front)|'
    r'na poczatk\w*|na czele|wysuni\w* na poczatek|(?:zaczyna|rozpoczyna) sie od|'
    r'(?:otwiera|rozpoczyna) zdanie)\b'
)
_AUX = r'(?:auxiliar\w*|operator\w*|czasown\w+ (?:posilkow\w*|pomocnicz\w*)|(?:posilkow\w*|pomocnicz\w*) czasown\w+)'
_SUBJECT = r'(?:subject\w*|podmiot\w*)'
_ORDER = re.compile(
    rf'\b{_AUX}\b[^.;\n]{{0,45}}?\b(?:before|in front of|przed|precedes?|poprzedza)\s+(?:the\s+)?{_SUBJECT}\b'
    rf'|\b{_SUBJECT}\b[^.;\n]{{0,35}}?\b(?:after|follows?|po)\s+(?:the\s+)?{_AUX}\b'
    rf'|\bprzed\s+{_SUBJECT}\s+(?:staje|stoi|stawiamy|umieszczamy)\s+{_AUX}\b'
    rf'|\b{_SUBJECT}\s*[-–—]\s*{_AUX}\s+inversion\b'
    rf'|\b(?:invert|swap)\s+(?:the\s+)?(?:{_SUBJECT}\s+and\s+(?:the\s+)?{_AUX}|'
    rf'{_AUX}\s+and\s+(?:the\s+)?{_SUBJECT})\b'
)
_NO_ORDER = re.compile(
    rf'\b(?:{_SUBJECT}\s+(?:(?:must|should|always|still|zawsze|nadal)\s+){{1,3}}(?:come before|precede|poprzedza)'
    rf'\s+(?:the\s+)?{_AUX}|(?:there is|requires?) no inversion|nie wymaga inwersji|'
    r'regardless of (?:adverb|position)|do not have to come first|nie musi stac na poczatku)\b'
)
_TRIGGER = re.compile(
    r'\b(?:hardly|barely|scarcely|no sooner|rarely|seldom|not only|not until|at no time|'
    r'under no circumstances|in no way|on no account|only (?:then|after|when|by|if|later|with)|little(?=\s+did))\b'
)
_EXAMPLES = re.compile(r'\b(?:triggers?|wyzwalacz\w*|also|other|takze|inne|np|such as|for example)\b')


def _inversion(text: str, _ref: str = '') -> tuple[float, str]:
    if is_global_flip(text):
        return 0.0, 'odwrócona konkluzja'
    body = fold_diacritics(presentation_text(text)).casefold()
    clauses = [re.sub(r'\s+', ' ', clause.strip()) for clause in re.split(r'[.;!?\n]+', body)]

    def asserted(clause: str, match: re.Match) -> bool:
        return not (_REJECT.search(clause[:match.start()]) or _REJECTED.match(clause[match.end():]))

    corrected = any(asserted(clause, m) for clause in clauses for m in _REWRITE.finditer(clause))
    for clause in clauses:
        if any(_ASSERTED.search(clause[:m.start()]) or _ASSERTED_AFTER.match(clause[m.end():])
               for m in _OLD_ORDER.finditer(clause)):
            corrected = False

    initial = any(_NEGATIVE.search(clause) and _FIRST.search(clause) for clause in clauses)
    rule = bool(initial and _ORDER.search(body) and not _NO_ORDER.search(body))
    triggers = {
        m[0] for clause in clauses for m in _TRIGGER.finditer(clause)
        if asserted(clause, m) and (
            _EXAMPLES.search(clause) or not clause[:m.start()].strip(' \t–—-*•0123456789)“„"\'')
            or clause[m.start() - 1] in '“„"\''
            or _TRIGGER.match(clause)
        )
    }
    score = (2 * corrected + 2 * rule + min(len(triggers), 2)) / 6
    return score, f'zdanie: {corrected}; reguła: {rule}; inne wyzwalacze: {", ".join(sorted(triggers))}'

_T: list[Task] = [
    Task(key="en-v-inversion", domain="angielski", level=5, tags=["statyczna"],
             title="English: inversion after negative adverbials (very hard)",
             prompt=(
                 "Zdanie „Never I have seen such a thing” jest błędne. Wyjaśnij regułę i podaj "
                 "poprawną formę oraz inne wyzwalacze tej konstrukcji."
             ),
             max_tokens=1050,
              evaluator=_inversion,
             solution=(
                 "Po przysłówku negacyjnym na początku zdania obowiązuje INWERSJA — operator "
                 "(czasownik posiłkowy) staje przed podmiotem: „Never HAVE I seen such a thing”. "
                 "Gdy nie ma operatora, wstawia się `do/does/did`: „Rarely DO I go there”. "
                 "Wyzwalacze: `hardly`, `scarcely`, `no sooner`, `seldom`, `not only`. To szyk "
                 "przestawny, nie zwykłe zdanie oznajmujące."
             ),
             expect="Never have I seen — inwersja z operatorem; także hardly/scarcely/no sooner/seldom.")
]


def fill() -> None:
    register(_T)
