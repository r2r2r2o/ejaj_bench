"""Ograniczone kontrole sprzecznych tez w F0156, F0158 i F0170."""
import re
from localbench.util import fold_diacritics


def partial_review(base, case):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower().replace('−', '-')
        bad = False
        if case == 'fpt_xp':
            # Nie łączymy FPT z równaniem z następnego fragmentu XP i odwrotnie.
            scope = r'(?:(?!\b(?:fpt|xp)\b)[^.;\n]){0,120}'
            xp_bound = r'n\s*\^\s*\{?\s*f\s*\(\s*k\s*\)\s*\}?'
            fpt_bound = r'f\s*\(\s*k\s*\)\s*[·⋅*]?\s*n\s*\^\s*\{?\s*c\s*\}?'
            for cls, wrong_bound in [('fpt', xp_bound), ('xp', fpt_bound)]:
                for m in re.finditer(r'\b' + cls + r'\b' + scope + wrong_bound, body):
                    if not re.search(r'\b(?:nie|not)\b', m.group()):
                        bad = True
        elif case == 'copies':
            patterns = [r'\b(?:suma|liczba|koszt)\s+(?:kopii|kopiowania)\b[^.;\n]{0,50}?(?:mniej\s+niz|<)\s*n\b(?!\s*[-+*/^])',
                        r'<\s*n\s+(?:kopii|kopiowan\w*)\b']
            for pat in patterns:
                for m in re.finditer(pat, body):
                    before = body[max(0, m.start()-40):m.start()]
                    sentence_start = max(body.rfind('.', 0, m.start()), body.rfind(';', 0, m.start()), body.rfind('\n', 0, m.start())) + 1
                    end = re.search(r'[.;\n]', body[m.end():])
                    sentence = body[sentence_start:m.end() + (end.start() if end else len(body))]
                    qualified = bool(re.search(r'\b(?:jesli|gdy|jezeli|dla)\b[^.;\n]{0,60}\b(?:poteg\w*\s+(?:dwoch|2)|n\s*=\s*2\s*\^)', sentence))
                    if not re.search(r'\bnie\s*$', before) and not re.search(r'\bnie\b', m.group()) and not qualified:
                        bad = True
        elif case == 'git_push':
            # Podaj oba warianty: sukces na osobnych refach i ryzyko NFF.
            separate = bool(re.search(r'\b(?:osobn\w*|wlasn\w*|rozn\w*|oddzieln\w*|inn\w*)\s+(?:zdaln\w*\s+)?(?:galez\w*|branch\w*|ref\w*)', body))
            success = bool(re.search(r'\b(?:oba|obie|obydwa|obydwie)\b[^.;\n]{0,70}\b(?:udac|sukces|przyj\w*|powiesc|przejsc)\w*', body))
            if not (separate and success):
                bad = True
            # Tylko wyraźna uniwersalna teza, nie opis warunkowego konfliktu.
            pat = r'\b(?:kazd\w*\s+drug\w*\s+push|drug\w*\s+push)[^.;\n]{0,65}\bzawsze\b[^.;\n]{0,65}\bkonflikt'
            for m in re.finditer(pat, body):
                before = body[max(0, m.start()-15):m.start()]
                if not re.search(r'\bnie\s*$', before) and not re.search(r'\bnie\b', m.group()):
                    bad = True
        if bad:
            return min(score, .5), 'rozpoznana sprzeczna teza: ' + detail
        return score, detail
    ev.requires = getattr(base, 'requires', [])
    return ev
