"""Wybrane konstrukcje dla F0269; nie jest ogólnym parserem języka."""
import re
from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics


def cleft(text,reference=''):
    body = fold_diacritics(presentation_text(text)).casefold().replace('’', "'")
    it = r"\b(?:it\s+(?:was|is)|it's)\s+the\s+"
    manager = re.search(
        it + r'manager\s+(?:(?:who|that)\s+approved\s+the\s+budget|by whom the budget was approved)\b'
        r'|\bthe\s+(?:person|one)\s+who\s+approved\s+the\s+budget\s+(?:was|is)\s+the\s+manager\b',
        body,
    )
    budget = re.search(
        it + r'budget\s+(?:(?:that\s+)?the\s+manager\s+approved|that\s+was\s+approved\s+by\s+the\s+manager)\b'
        r'|\b(?:what|the\s+(?:thing|item)\s+that)\s+the\s+manager\s+approved\s+(?:was|is)\s+the\s+budget\b',
        body,
    )
    ordered = bool(manager and budget and manager.start() < budget.start())
    prose = re.sub(r'\b(?:emphasis on (?:the )?(?:manager|budget)|(?:manager|budget) focus)\s*:', '', body)
    focus = bool(re.search(
        r'\b(?:different\s+(?:focus|emphasis)|the\s+(?:focus|emphasis)\s+(?:changes|shifts|moves)|'
        r'(?:focus\w*|foreground\w*|emphasi\w*|highlight\w*)\s+(?:on\s+)?(?:the\s+)?'
        r'(?:person|manager|budget|subject|object|different|selected)|'
        r'(?:focal|focused)\s+(?:slot|element)|informacj\w*|akcent\w*)\b', prose,
    ))
    same = bool(re.search(
        r'\b(?:same\s+(?:meaning|proposition|event)|(?:preserv\w*|unchanged|same)\s+'
        r'(?:the\s+|original\s+)*(?:meaning|proposition)|'
        r'(?:meaning|proposition|event|truth\s+conditions)\s+'
        r'(?:does\s+not\s+change|(?:stays?|remains?)\s+(?:the\s+same|unchanged))|'
        r'nie\s+zmienia\s+(?:sie\s+)?znaczeni\w*)\b', prose,
    ))
    contradiction = re.compile(
        r"\b(?:the\s+)?manager\s+(?:rejected|did\s+not\s+approve|didn't\s+approve)\s+(?:it|the\s+budget)\b"
        r'|\b(?:the\s+)?budget\s+was\s+not\s+approved\s+by\s+(?:the\s+)?manager\b'
        r'|\b(?:nobody|no\s+one)\s+approved\s+(?:it|the\s+budget)\b'
        r'|\b(?:who|that)\s+(?:rejected|did\s+not\s+approve|didn\'t\s+approve)\s+the\s+budget\b'
    )
    # Poprawka może zastąpić wcześniejsze błędne zdanie, ale nie późniejsze zaprzeczenie.
    contrary = any(not ordered or match.start() > manager.start()
                   for match in contradiction.finditer(body))
    rewrites = int(bool(manager)) + int(bool(budget))
    score = (rewrites + int(focus) + int(same)) / 4
    if not ordered or contrary:
        score = min(score, 0.5)
    return score, (f'manager={bool(manager)} budget={bool(budget)} kolejność={ordered} '
                   f'focus={focus} tresc={same} sprzecznosc={contrary}')
