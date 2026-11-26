"""Wybrane konstrukcje dla F0269; nie jest ogólnym parserem języka."""
import re
from localbench.util import fold_diacritics

def cleft(text,reference=''):
    b=fold_diacritics(text or '').lower().replace('’',"'")
    it=r"(?:it\s+(?:was|is)|it's)\s+the\s+"
    managers=list(re.finditer(it+r'manager\s+(?:who|that)\s+approved\s+the\s+budget\b|\bthe\s+(?:person|one)\s+who\s+approved\s+the\s+budget\s+was\s+the\s+manager\b',b))
    budgets=list(re.finditer(it+r'budget\s+(?:that\s+)?the\s+manager\s+approved\b|\bwhat\s+the\s+manager\s+approved\s+was\s+the\s+budget\b',b))
    manager=bool(managers);budget=bool(budgets)
    ordered=bool(manager and budget and managers[0].start() < budgets[0].start())
    focus=bool(re.search(r'\b(?:focus\w*|foreground\w*|emphasi\w*|contrast\w*|informacj\w*|akcent\w*)\b',b))
    same=bool(re.search(r'\b(?:same\s+meaning|(?:preserv\w*|unchanged|same)\s+(?:the\s+|original\s+)*(?:meaning|proposition)|does\s+not\s+change|nie\s+zmienia\s+(?:sie\s+)?znaczeni\w*)\b',b))
    contradiction=re.search(r'\b(?:the\s+)?manager\s+(?:rejected|did\s+not\s+approve)\s+(?:it|the\s+budget)\b|\b(?:the\s+)?budget\s+was\s+not\s+approved\s+by\s+(?:the\s+)?manager\b',b)
    # Wczesny błędny wariant może zostać następnie poprawiony obiema konstrukcjami.
    contrary=bool(contradiction and (not ordered or contradiction.start() > budgets[0].end()))
    return (1.0 if ordered and focus and same and not contrary else 0.0),f'manager={manager} budget={budget} kolejność={ordered} focus={focus} tresc={same} sprzecznosc={contrary}'
