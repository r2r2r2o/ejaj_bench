# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=en-h-false-friends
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
"""en-h-false-friends — English: false friends in Polish-English pairs (hard)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics

# „actually” znaczy „w rzeczywistości”, nie „obecnie”.
_MEANING = re.compile(r'\bactually\b[^.;\n]{0,80}?\b(?:in fact|in reality|really|as a matter of fact|'
                      r'in truth|truly|faktycznie|w rzeczywistosci|naprawde|wlasciwie|w istocie|'
                      r'tak naprawde|w gruncie rzeczy)\b')
_WRONG_MEANING = re.compile(r'\bactually\W+(?:means|=|oznacza|znaczy)\W+(?:currently|now|at present|'
                            r'aktualnie|obecnie|teraz)\b|\b(?:sentence|zdanie)\b[^.;\n]{0,30}\b(?:is fine|is correct|'
                            r'jest poprawne|jest dobre)\b')
_NOW = r'\b(?:currently|at present|presently|at the moment|now|these days|right now|for now)\b'
_BREAK = re.compile(r'.*[.;!?:\n"“”‘’`*→]', re.S)
_CORRECTION = re.compile(r"\bwork(?:s|ing)?\s+in\s+warsaw\b")
_PHENOMENON = re.compile(r'(?<!not an )(?<!not a )\b(?:false[ -]friends?|false cognates?|faux amis|'
                         r'falszyw\w* przyjaci\w*)')
# Inne pary fałszywych przyjaciół (EN, rdzeń PL); para actually/aktualnie się nie liczy.
_PAIRS = (('eventually', 'e[wv]entualn'), ('eventual', 'e[wv]entualn'), ('sympathetic', 'sympatyczn'),
          ('ordinary', 'ordynarn'), ('preservative', 'prezerwatyw'), ('lunatic', 'lunatyk'),
          ('fabric', 'fabryk'), ('pathetic', 'patetyczn'), ('gymnasium', 'gimnazj'), ('chef', 'szef'),
          ('novel', 'nowel'), ('receipt', 'recept'), ('apartment', 'apartament'), ('dress', 'dres'),
          ('provision', 'prowizj'), ('conductor', 'konduktor'), ('camera', 'kamer'), ('lecture', 'lektur'),
          ('affair', 'afer'), ('billion', 'bilion'), ('desk', 'desk'), ('confident', 'konfident'),
          ('sympathy', 'sympati'), ('accord', 'akord'), ('mandate', 'mandat'), ('physician', 'fizyk'),
          ('rent', 'rent'), ('fatal', 'fataln'), ('extra', 'ekstra'), ('baton', 'baton'),
          ('closet', 'klozet'), ('pupil', 'pupil'), ('genial', 'genialn'), ('scholar', 'szkolar'))


def _corrected(body: str) -> bool:
    for match in _CORRECTION.finditer(body):
        before = _BREAK.sub('', body[max(0, match.start() - 50):match.start()])
        after = re.split(r'[.;!?:\n"“”‘’`*]', body[match.end():match.end() + 25])[0]
        if 'actually' not in before and (re.search(_NOW, before) or re.search(_NOW, after)):
            return True
    return False


def _second_pair(body: str) -> bool:
    return any(re.search(rf'\b{en}\b', body) and re.search(rf'\b{pl}', body.replace(en, ' '))
               for en, pl in _PAIRS)


def _false_friends(text: str, _ref: str = '') -> tuple[float, str]:
    """Cztery części po 0,25: znaczenie „actually”, poprawka, nazwa zjawiska, druga para."""
    body = fold_diacritics(presentation_text(text)).casefold()
    if _WRONG_MEANING.search(body):
        return 0.0, 'twierdzi, że „actually” znaczy „obecnie” albo że zdanie jest poprawne'
    parts = {'znaczenie actually': bool(_MEANING.search(body)), 'poprawka': _corrected(body),
             'zjawisko': bool(_PHENOMENON.search(body)), 'druga para': _second_pair(body)}
    return sum(parts.values()) / 4, ', '.join(f'{k}: {"tak" if v else "nie"}' for k, v in parts.items())

_T: list[Task] = [
    Task(key="en-h-false-friends", domain="angielski", level=4, tags=["edge", "statyczna"],
             title="English: false friends in Polish-English pairs (hard)",
             prompt=("A student means ‘Aktualnie pracuję w Warszawie’ but writes "
                     "‘I actually work in Warsaw’. "
                     "Explain the mistake, give a suitable correction, name the lexical "
                     "phenomenon, and give one more Polish-English example."),
             max_tokens=550,
             evaluator=_false_friends,
             solution=("Here `actually` normally means ‘in fact’, not Polish `aktualnie` "
                       "meaning `currently`. A suitable correction is ‘I currently work in Warsaw.’ "
                       "This is a false-friend lexical trap: similar forms need not share meanings. "
                       "Another example: English `eventually` means ‘in the end’, while Polish "
                       "`ewentualnie` can mean ‘possibly’ or ‘alternatively’."),
             expect="""Currently/at present, not actually for aktualnie; false friends; another Polish-English pair.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: eventually, sympathetic, eventual, another pair, inna para.""")
]


def fill() -> None:
    register(_T)
