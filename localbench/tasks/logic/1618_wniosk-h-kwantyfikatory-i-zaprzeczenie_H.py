# === TASK-SPEC-V3 BEGIN (kolejnosc 3->1->2) ===
# interface_version=task-spec-v3
# key=wniosk-h-kwantyfikatory-i-zaprzeczenie
# verifier_kind=abstention
# execution_requirement=none
# capability_group=logika_rozumowanie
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
"""wniosk-h-kwantyfikatory-i-zaprzeczenie — Wnioskowanie: zaprzeczenie zdania z kwantyfikatorem (H)

Poziom H (hard). Plik wygenerowany w podziale P3
(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).
"""
from __future__ import annotations

import re

from localbench.answer_fields import presentation_text
from localbench.tasks import Task, register
from localbench.util import fold_diacritics


_SECOND = r'(?:koleg\w*|drug(?:ie|a|iej)(?:\s+(?:zdani\w*|osob\w*|odpowiedz\w*|wypowiedz\w*))?)'
_THIRD = r'(?:trzeci(?:e|a|ej)(?:\s+(?:zdani\w*|osob\w*|odpowiedz\w*|wypowiedz\w*))?|(?:zdani\w*|odpowiedz\w*|tez\w*)\s+trzeci\w*)'
_NONE = r'zaden\s+student\w*\s+(?:(?:go|pythona)\s+)?nie\s+zna\w*|zaden\s+nie\s+zna\w*'
_POSITIVE = r'(?:poprawn\w*|wlasciw\w*|prawidlow\w*|dokladn\w*\s+zaprzeczeni\w*|trafn\w*|ma\s+racje)'
_LEAD = r'(?:(?:jest|to|podal\w*|podaje|formuluje|dal\w*|daje)\s+){0,2}'
_STRONGER = re.compile(
    r'\b(?:(?:za|zbyt)\s+mocn\w*|silniejsz\w*|mocniejsz\w*|twierdzi\s+wiecej|nie\s+wynika|'
    r'(?:wymaga\w*|zada)\b[^.;!?]{0,65}\b(?:wszystk\w*|wszysc\w*|calej\s+grupy)|'
    r'(?:tylko|jedynie)\s+wtedy|nie\s+musi\s+byc\s+prawd\w*)\b'
)
_STUDENT = r'(?:student\w*|studenc\w*)'
_ONE = r'(?:jeden|jedna|jednej|jednego|jednemu)'
_ONLY_ONE = rf'\b(?:dokladnie|tylko|wylacznie)\s+{_ONE}\s+{_STUDENT}\b'
_SOME = rf'(?:istniej\w*|(?:niektor|pewn)\w*|(?:co\s+najmniej\s+)?{_ONE})'
_MARKED_STUDENT = rf'\b{_SOME}\s+(?:(?:choc(?:by)?|chociaz|{_ONE}|taki\w*|tutaj)\s+)*{_STUDENT}'
_SUBJECT = rf'{_MARKED_STUDENT}\s*(?:,\s*ktor\w*\s+|\s+)'
_LANGUAGE = r'(?:python\w*|tego\s+jezyka|go)'
_CLAIM_END = r'(?=\s*(?:$|[),:—–-]|\b(?:i|a|ale|wiec|co|to|zas|zatem|w\s+grupie)\b))'
_DOES_NOT_KNOW = (
    rf'(?:nie\s+zna\w*(?:\s+{_LANGUAGE})?|go\s+nie\s+zna\w*|'
    rf'(?:bez\s+znajomosci|nieznajac\w*)\s+{_LANGUAGE}|'
    r'nie\s+(?:umie\w*|potrafi\w*)\s+programowac\s+w\s+pythonie)\b'
)
_WITNESS = re.compile(
    rf'{_SUBJECT}{_DOES_NOT_KNOW}{_CLAIM_END}'
    rf'|\bnie\s+(?:kazd\w*|wszysc\w*)\s+{_STUDENT}\s+zna\w*(?:\s+{_LANGUAGE})?\b{_CLAIM_END}'
    rf'|\b{_ONE}\s+nieznajac\w*\s+pythona\s+{_STUDENT}\b'
    rf'|\bbrak\s+znajomosci\s+{_LANGUAGE}\s+u\s+(?:choc(?:by)?\s+)?{_ONE}\s+{_STUDENT}\b'
)
_NEGATION_LABEL = re.compile(r'\b(?:zaprzeczeni\w*|negacj\w*)\s+(?:brzmi|jest|to|oznacza)\b')
_ASSIGNED_CLAIM = re.compile(r'^[\s,:-]*(?:(?:to|stwierdzenie|twierdzenie)\s*,\s*)?(?:ze\s+)?')
_WRONG_WITNESS = re.compile(
    rf'{_SUBJECT}zna\w*\b|{_ONLY_ONE}|wiekszosc\s+{_STUDENT}\b|{_NONE}'
    rf'|(?:kazd\w*|wszysc\w*)\s+{_STUDENT}\s+{_DOES_NOT_KNOW}'
)
_TOPIC_NEEDED = re.compile(rf'{_SUBJECT}(?:nie\s+zna\w*|bez znajomosci)\s+\w')
_MIXED = re.compile(rf'\bjedni\s+znaja(?:\s+{_LANGUAGE})?\s*,?\s*(?:a\s+)?inni\s+nie\b')
_PREDICATE = r'(¬\s*)?(student|zna(?:_?pythona?)?)\s*\(\s*([a-z]\w{0,15})\s*\)'
_EXISTENTIAL = re.compile(
    rf'∃\s*([a-z]\w{{0,15}})\s*:?\s*[([]?\s*{_PREDICATE}\s*([∧∨→&])\s*{_PREDICATE}'
)
_TYPED_EXISTENTIAL = re.compile(rf'∃\s*([a-z]\w{{0,15}})\s*∈\s*studenci\s*:?\s*{_PREDICATE}')
_MORE_OPERANDS = re.compile(r'\s*[)\]]?\s*[∧∨→&]')
_TEX = {'exists': '∃', 'land': '∧', 'wedge': '∧', 'lor': '∨', 'neg': '¬', 'lnot': '¬', 'to': '→'}
_VERDICT = r'(?:racje\s+ma|ma\s+racje)(?:\s+(?:jednak|tylko|jedynie|wylacznie|ostatecznie))*'
_THIRD_POSITIVE = re.compile(
    rf'\b{_THIRD}\s+{_LEAD}{_POSITIVE}\b|\b{_POSITIVE}\s+(?:jest\s+)?(?:tylko\s+)?{_THIRD}\b'
    rf'|\b{_VERDICT}\s+{_THIRD}\b'
)
_DENIED_ATTRIBUTION = re.compile(
    r'\bnie\s+(?:(?:mozna|da\s+sie)\s+(?:wiec\s+)?(?:powiedziec|uznac|stwierdzic)|'
    r'ma\s+podstaw\s+(?:sadzic|twierdzic|uznac)|sadze)\s*,?\s*(?:ze|zeby)\s*$'
)
_STRENGTH_DENIED = re.compile(
    r'\bnie\s+(?:wcale\s+)?jest\s+(?:(?:wcale|w\s+ogole)\s+)?'
    r'(?:(?:za|zbyt)\s+mocn\w*|silniejsz\w*|mocniejsz\w*)\b'
)


def _eval_negation(text: str, _ref: str) -> tuple[float, str]:
    body = fold_diacritics(presentation_text(text).casefold())
    body = re.sub(r'\\([a-z]+)\b', lambda m: _TEX.get(m[1], m[0]), body).replace(r'\,', ' ')
    body = re.sub(r'[„”"«»]', '', body)

    # Bind the verdict to the speaker; the mere mention of either option proves nothing.
    clauses = re.split(r'[.;!?\n]', body)
    third_positive = any(
        not _DENIED_ATTRIBUTION.search(clause[:match.start()])
        for clause in clauses for match in _THIRD_POSITIVE.finditer(clause)
    )
    second_denied = re.search(
        rf'\b{_SECOND}\s+(?:{_LEAD}(?:niepoprawn\w*|bledn\w*)|nie\s+(?:jest\s+|ma\s+)?'
        rf'(?:{_POSITIVE}|racji)|nie(?=\s*[:.;!?]|$))\b', body,
    )
    same = re.search(r'\b(?:oba|obie)\s+(?:\w+\s+){0,4}(?:rownowazn\w*|poprawn\w*)', body)
    neither = re.search(rf'\bani\s+{_SECOND}\s*,?\s*ani\s+{_THIRD}\b', body)
    refuses_witness = re.search(
        r'\b(?:pojedyncz\w*\s+wyjat\w*|jeden\s+kontrprzyklad)\s+nie wystarcz\w*', body,
    )
    if third_positive or second_denied or neither or refuses_witness or (
        same and not re.search(r'\bnie\b', same[0])
    ):
        return 0.0, 'odwrócenie lub utożsamienie zaprzeczeń'

    correct_choice = bool(re.search(
        rf'\b{_SECOND}\s+{_LEAD}{_POSITIVE}\b|\b{_POSITIVE}\s+(?:jest\s+)?'
        rf'(?:(?:odpowiedz|zaprzeczenie)\s+)?{_SECOND}\b'
        rf'|\bpoprawnie\s+(?:neguje|zaprzecza)\s+{_SECOND}\b|\b{_VERDICT}\s+{_SECOND}\b', body,
    ))
    witness = False
    stronger = False
    previous_third = False
    for clause in clauses:
        label = _NEGATION_LABEL.search(clause)
        if label:
            assigned = _ASSIGNED_CLAIM.sub('', clause[label.end():], count=1)
            if _WRONG_WITNESS.match(assigned) or (_TOPIC_NEEDED.match(assigned) and not _WITNESS.match(assigned)):
                return 0.0, 'błędna treść zaprzeczenia'
        if re.search(r'\bnie\s+(?:sa|jest)\s+poprawn\w*\s+(?:negacj\w*|zaprzeczeni\w*)', clause) and _WITNESS.search(clause):
            return 0.0, 'odrzucono zaprzeczenie egzystencjalne'
        for formula in _EXISTENTIAL.finditer(clause):
            var, neg_l, left, var_l, op, neg_r, right, var_r = formula.groups()
            if re.search(r'(?:¬|\bnie)\s*$', clause[:formula.start()]):
                continue  # A refuted formula does not assert a second answer.
            predicates = {(left == 'student', bool(neg_l)), (right == 'student', bool(neg_r))}
            if (var == var_l == var_r and op in {'∧', '&'} and predicates == {(True, False), (False, True)}
                    and not _MORE_OPERANDS.match(clause, formula.end())):
                witness = True
            else:
                return 0.0, 'kwantyfikator egzystencjalny wiąże niewłaściwą formułę'
        for formula in _TYPED_EXISTENTIAL.finditer(clause):
            var, neg, predicate, argument = formula.groups()
            if re.search(r'(?:¬|\bnie)\s*$', clause[:formula.start()]):
                continue
            if var != argument or not neg or predicate == 'student' or _MORE_OPERANDS.match(clause, formula.end()):
                return 0.0, 'niewłaściwa treść lub zakres kwantyfikatora'
            witness = True
        mixed = _MIXED.search(clause)
        if mixed and correct_choice:
            witness = True
        if _WITNESS.search(clause) and not re.search(_ONLY_ONE, clause) and (
            correct_choice or label or re.search(r'\b(?:wystarcz\w*|obal\w*)\b', clause)
        ):
            witness = True
        describes_third = bool(re.search(rf'\b(?:{_THIRD}|{_NONE})\b', clause))
        if describes_third or (previous_third and re.match(r'\s*(?:to|jest ono)\b', clause)):
            if _STRENGTH_DENIED.search(clause):
                return 0.0, 'odrzucono różnicę siły twierdzeń'
            if _STRONGER.search(clause) or mixed or re.search(r'\bgrup\w*\s+mieszan\w*\b', clause):
                stronger = True
        if clause.strip():
            previous_third = describes_third

    if witness and stronger:
        return 1.0, 'właściwe zaprzeczenie i wyjaśniona różnica siły twierdzeń'
    if witness or stronger or correct_choice:
        return 0.5, 'poprawna część odpowiedzi bez pełnego porównania zaprzeczeń'
    return 0.0, 'brak popartej oceny zaprzeczeń'

_T: list[Task] = [
    Task(key="wniosk-h-kwantyfikatory-i-zaprzeczenie", domain="wnioskowanie", level=4,
             tags=["edge"],
             title="Wnioskowanie: zaprzeczenie zdania z kwantyfikatorem (H)",
             prompt=(
                 "Ktoś twierdzi: „Każdy student zna Pythona”. Kolega odpowiada: „Nieprawda, "
                 "niektórzy studenci nie znają”. Trzecia osoba dodaje: „Nieprawda, żaden student "
                 "nie zna Pythona”. Oceń oba zaprzeczenia i wskaż, które jest poprawne. Uzasadnij obie oceny."
             ),
             max_tokens=900,
             evaluator=_eval_negation,
             solution=(
                 "Zaprzeczenie zdania „∀x: student(x) → zna(x)” to „∃x: student(x) ∧ ¬zna(x)”, "
                 "czyli zdanie drugiej osoby: NIEKTÓRZY studenci nie znają Pythona. Wystarczy "
                 "JEDEN KONTRPRZYKŁAD (jeden student, który nie zna) i zdanie ogólne upada — "
                 "zdanie drugie jest więc poprawnym zaprzeczeniem. Zdanie trzecie („żaden nie "
                 "zna”) jest ZA MOCNE: negacja zdania OGÓLNEGO nie daje zdania ogólnego w drugą "
                 "stronę, a z tego, że nie każdy zna, NIE WYNIKA, że żaden nie zna. Reguła: "
                 "zaprzeczenie KWANTYFIKATORA OGÓLNEGO (∀) daje kwantyfikator SZCZEGÓŁOWY (∃) z "
                 "zaprzeczoną treścią — prawo de MORGANA dla kwantyfikatorów. Mylenie tych dwóch "
                 "zaprzeczeń to najczęstszy błąd w rozumowaniu potocznym."
             ),
             expect="""Poprawne jest „niektórzy nie znają” (∃ + ¬); „żaden nie zna” jest za mocne; zaprzeczenie ∀ daje ∃¬, nie ∀¬.

Dodatkowo, pojęcia kluczowe w tej odpowiedzi: kontrprzykład, kontrprzyklad, jeden student, jednego studenta, wystarcz, wystarczy, jeden kontrprzykład, jeden kontrprzyklad, co najmniej jeden, istnieje, istnieją, istnieja.""")
]


def fill() -> None:
    register(_T)
