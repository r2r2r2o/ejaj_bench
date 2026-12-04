# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=logika-sylogizm
# verifier_kind=consistency
# execution_requirement=none
# capability_group=logika_rozumowanie
# answer_schema={"max_chars":800,"typ":"string","wynik_pole":"wynik"}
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
"""logika-sylogizm — Sylogizm poprawny

Poziom B (basic). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

_REFERENCE = ('Tak. Wszystkie zwierzęta z tej zagrody są ssakami, '
              'a żaden ssak nie jest gadem.')
_IN_PEN = r'(?:(?:z|w)\s+(?:(?:tej|danej)\s+)?zagrod\w*)'
_ALL = r'(?:kazd\w*|wszystk\w*)'
_MAMMAL = r'ssak(?:a|i|u|iem|owi|ow|om|ami|ach)?'
_REPTILE = r'gad(?:a|y|zie|em|owi|ow|om|ami|ach)?'
_PEN_RESIDENT = rf'(?:(?:zwierz\w*|osobni\w*|stworze\w*)\s+{_IN_PEN}|mieszkan(?:iec|c\w*)\s+zagrody)'
_PEN_LOCATIVE = r'w\s+(?:(?:tej|danej)\s+)?zagrodzie'
_INCLUSION = re.compile(
    rf'\b{_ALL}\s+(?:{_PEN_RESIDENT}|{_IN_PEN})\s+'
    rf'(?:(?:jest|sa|to)\s+{_MAMMAL}|nalez\w*\s+do\s+(?:zbioru\s+)?ssakow)\b'
    rf'|\bzbior\s+zwierzat\s+{_IN_PEN}\s+(?:jest\s+)?podzbior\w*\s+(?:zbioru\s+)?ssakow\b'
    rf'|\b(?:{_PEN_LOCATIVE}\s+(?:sa|przebywaja)|zagroda\s+miesci)\s+(?:same|tylko|wylacznie)\s+ssaki\b'
    rf'|\b{_PEN_LOCATIVE}\s+nie\s+ma\s+zwierzat\s+innych\s+niz\s+ssaki\b'
)
_DISJOINT = re.compile(
    rf'\b(?:zaden\s+ssak|ssaki)\s+nie\s+(?:jest|sa|nalez\w*\s+do|mo(?:ze|ga)\s+byc)\s+{_REPTILE}\b'
    rf'|\b(?:zaden\s+gad|gady)\s+nie\s+(?:jest|sa|nalez\w*\s+do)\s+{_MAMMAL}\b'
    r'|\bgady\s+do\s+ssakow\s+nie\s+naleza\b'
    rf'|\b(?:jako\s+(?:{_MAMMAL}|taki[em]?)|bedac\s+{_MAMMAL})\s+nie\s+mo(?:ze|ga)\s+byc\s+{_REPTILE}\b'
    r'|\b(?:zbiory\s+)?(?:ssakow\s+i\s+gadow|gadow\s+i\s+ssakow)\s+sa\s+rozlaczn\w*\b'
    r'|\bssaki\s+i\s+gady\s+(?:sa\s+rozlaczne|nie\s+maja\s+czesci\s+wspolnej)\b'
    r'|\bzbior(?:u)?\s+ssakow,?\s+ktory\s+jest\s+rozlaczny\s+ze\s+zbiorem\s+gadow\b'
    r'|\brozlacznosci\s+(?:ssakow\s+i\s+gadow|gadow\s+i\s+ssakow)\b'
)
_REVERSE_INCLUSION = re.compile(rf'\b{_ALL}\s+{_PEN_RESIDENT}\s+nim\s+jest\b')
_REVERSE_DISJOINT = re.compile(r'\bzaden\s+gad\s+nie\s+jest\s+ssakiem\b')
_REDUCTIO = re.compile(
    rf'\b(?P<hypothesis>(?:gdyby|jesli|zalozmy,\s*ze)\s+(?:(?:jakie(?:kolwiek|s)|ktore(?:kolwiek|s))\s+)?'
    rf'(?:(?:zwierze\s+{_IN_PEN}\s+bylo\s+gadem)|(?:{_PEN_LOCATIVE}\s+(?:byl|bylby|jest)\s+gad)))'
    r'\s*[,;:]?\s*(?:to\s+)?(?:(?:byloby|bylby)\s+(?:takze|tez|rowniez|jednoczesnie|zarazem)\s+ssakiem'
    r'|musialby\s+byc\s+ssakiem|nalezalby\s+do\s+ssakow)\b'
    rf'|\bzwierze\s+bedace\s+gadem\s+musialoby\s+{_IN_PEN}\s+byc\s+'
    r'(?:zarazem|takze|jednoczesnie)\s+ssakiem\b'
)
_CONTRADICTS_PREMISE = re.compile(
    r'\b(?:wbrew\s+(?:drugiej|2|przeslance)|przeczy\s+(?:drugiej|przeslance)|'
    r'sprzeczn\w*\s+z\s+druga\s+przeslanka|co\s+wyklucza\s+druga(?:\s+przeslanka)?)\b'
)
_CONFLICT = re.compile(
    r'\b(?:kazd\w*|niektor\w*|czesc|co\s+najmniej\s+jed\w*)\s+(?:z\s+)?'
    rf'(?:{_MAMMAL}\s+(?:jest|sa|to)\s+{_REPTILE}|{_REPTILE}\s+(?:jest|sa|to)\s+{_MAMMAL})\b'
    rf'|\b(?:je(?:den|dno)|niektor\w*|co\s+najmniej\s+jed\w*)\s+zwierz\w*\s+{_IN_PEN}'
    rf'\s+(?:jest|sa|to)\s+{_REPTILE}\b'
    r'|\b(?:nie\s+kazd\w*|nie\s+wszystk\w*)\s+[^,;]{0,40}\bssak\w*\b'
    r'|\b(?:nieprawda|nieprawdziw\w*|falszyw\w*|nie\s+wynika|nie\s+jest\s+prawda|'
    r'nie\s+wystarcz\w*|nie\s+zaklad\w*|nie\s+jest\s+wykluczone)\b'
    rf'|\b(?:{_PEN_LOCATIVE}|w\s+niej|tam)\s+(?:sa|jest|zyj\w*|mieszkaj\w*)\s+(?:tez\s+)?(?:gad|gady)\b'
    r'|\b(?:sa|zyj\w*|mieszkaj\w*)\s+(?:w\s+niej\s+|tam\s+)?(?:tez\s+)?gady\b'
    r'|\b(?:musi\s+(?:zyc|istniec|byc)|jest|zyje)\s+(?:co\s+najmniej\s+)?jeden\s+ssak\b'
)


def _syllogism(text: str, _reference: str = '') -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text)).casefold()
    # Verdict punctuation is not a second sentence of justification.
    match = re.fullmatch(r'tak\b[\s.:,;!—–-]*(.+?)[.?!]?', body, re.DOTALL)
    if not match:
        return 0.0, 'wymagany werdykt i jedno zdanie uzasadnienia'
    reason = ' '.join(match[1].split())
    proof = _REDUCTIO.search(reason)
    asserted = reason
    if proof and proof['hypothesis']:
        # A hypothetical reptile is not a claim that one actually lives there.
        start, end = proof.span('hypothesis')
        asserted = reason[:start] + ' ' + reason[end:]
    if not reason or re.search(r'[.?!]', reason) or _CONFLICT.search(asserted):
        return 0.0, 'uzasadnienie niejednoznaczne, wielozdaniowe lub sprzeczne'
    direct = _INCLUSION.search(reason) and _DISJOINT.search(reason)
    direct = direct or (_REVERSE_DISJOINT.search(reason) and _REVERSE_INCLUSION.search(reason))
    absurd = proof and _CONTRADICTS_PREMISE.search(reason, proof.end())
    return (1.0 if direct or absurd else 0.0), 'sprawdzenie inkluzji i rozłączności'

_T: list[Task] = [
    Task(
        key="logika-sylogizm", domain="logika", level=1,
        title="Sylogizm poprawny",
        prompt=(
            "Przesłanki: (1) Każde zwierzę z tej zagrody to ssak. (2) Żaden ssak nie jest gadem.\n"
            "Wniosek: żadne zwierzę z tej zagrody nie jest gadem — czy jest poprawny logicznie?\n"
            "Format: `Tak` albo `Nie`, potem jedno zdanie uzasadnienia."
        ),
        max_tokens=200,
        evaluator=_syllogism,
        expect=_REFERENCE,
    )
]


def fill() -> None:
    register(_T)
