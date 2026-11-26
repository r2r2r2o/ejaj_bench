"""Wąskie kontrole przypadków z F0200, F0201 i F0204; nie parser semantyczny."""
import re
from localbench.util import fold_diacritics


def wrap(base, case):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        raw = text or ''
        body = fold_diacritics(raw).lower()
        bad = False
        if case == 'context':
            # Streaming nie zwiększa okna. Samo wspomnienie streamingu nie jest błędem.
            for m in re.finditer(r'\bstreaming\b[^.;\n]{0,120}', body):
                clause = m.group()
                if re.search(r'(?:zmiesc|miesci|powieksz\w*\s+(?:okno|kontekst)|zwieksz\w*\s+(?:okno|kontekst))', clause) and not re.search(r'\bnie\b', clause):
                    bad = True
            # Przy interpretacji 8k jako 8192, 9000 wymaga redukcji >=808.
            # Sprawdzamy tylko jawne „skrót o N tokenów”, nie ogólną arytmetykę.
            cut_pattern = re.compile(r'\b(?:streszcz\w*|skroc\w*|zmniejsz\w*|obetnij)\b(?:(?!\b(?:streszcz\w*|skroc\w*|zmniejsz\w*|obetnij)\b)[^.;\n]){0,55}?\bo\s+(?:(okolo|mniej\s+wiecej)\s+)?(jeden|\d+)\s+token\w*')
            for clause in re.split(r'[.;\n]', body):
                for cut in cut_pattern.finditer(clause):
                    # Zaprzeczenie związujemy z konkretną propozycją, nie z
                    # całym zdaniem: „nie wystarczy o 1, lecz skróć o 2”
                    # nadal zawiera błędny dodatni wariant. To nie parser dyskursu.
                    prefix=clause[max(0,cut.start()-35):cut.start()]
                    suffix=clause[cut.end():cut.end()+35]
                    denied=(re.search(r'\b(?:nie\s+wystarcz\w*|niewystarczaj\w*|nie\s+rozwiaz\w*)\s*$',prefix)
                            or re.match(r'\s+(?:nie\s+wystarcz\w*|nie\s+rozwiaz\w*)\b',suffix))
                    if denied: continue
                    amount = 1 if cut.group(2) == 'jeden' else int(cut.group(2))
                    # „o 1 token więcej niż 1000” opisuje 1001, nie 1.
                    # Interpretujemy tylko jawne porównanie z liczbą; dla
                    # nieznanej podstawy nie zgadujemy wielkości skrócenia.
                    comparison=re.match(r'^\s+(wiecej|mniej)\b(?:\s+(?:niz|od)\s+(\d+)\b)?',suffix)
                    if comparison:
                        if comparison.group(2) is None: continue
                        base_amount=int(comparison.group(2))
                        unit=suffix[comparison.end():]
                        if re.match(r'^\s*(?:tys\b|tysiac\w*\b)',unit):
                            base_amount *= 1000
                        elif re.match(r'^\s*(?:mln\b|milion\w*\b)',unit):
                            base_amount *= 1000000
                        elif re.match(r'^,\d',unit):
                            continue  # nie interpretuj części dziesiętnej jako całej liczby
                        amount=base_amount + amount if comparison.group(1)=='wiecej' else base_amount - amount
                    # Blisko progu przybliżenie jest niejednoznaczne; nie udajemy precyzji.
                    if amount < (700 if cut.group(1) else 808):
                        bad = True
                    # Ograniczona elipsa: „skróć o 1000 lub o 1 token”.
                    # „o 1 token więcej/mniej” jest porównaniem, nie samodzielną
                    # wielkością cięcia, więc nie interpretujemy tej postaci.
                    tail=clause[cut.end():]
                    alternatives=re.compile(r'^\s*,?\s*(?:lub|albo|ewentualnie)\s+o\s+(?:(okolo|mniej\s+wiecej)\s+)?(jeden|\d+)\s+token\w*\b(?!\s+(?:wiecej|mniej)\b)')
                    while alt:=alternatives.match(tail):
                        other=1 if alt.group(2)=='jeden' else int(alt.group(2))
                        if other < (700 if alt.group(1) else 808): bad=True
                        tail=tail[alt.end():]
            # Streaming nie jest drugą metodą dopasowania budżetu. Celowana
            # kontrola dla odpowiedzi ze skróceniem promptu i streamingiem.
            shrink_prompt = re.search(r'\b(?:streszcz\w*|skroc\w*|zmniejsz\w*|obetnij)\b[^.;\n]{0,50}\bprompt\w*',body)
            independent = re.search(r'\b(?:wieksz\w*\s+(?:okn\w*|kontekst\w*)|zwieksz\w*\s+(?:okn\w*|kontekst\w*)|n_ctx|chunk\w*|rag|podziel\w*|skroc\w*\s+odpowiedz\w*|krotsz\w*\s+odpowiedz\w*)\b',body)
            if re.search(r'\bstreaming\b',body) and shrink_prompt and not independent:
                bad = True
            if re.search(r'\b8999\s+token\w*\s+zmiesc', body):
                bad = True
            # Wybrane jawne, lecz błędne przypisanie efektu samemu streamingowi.
            if re.search(r'\bstreaming\b[^.;\n]{0,80}\b(?:rozwiaz\w*\s+problem\w*\s+(?:dlugosci|okna|kontekstu)|umozliw\w*\s+obsluz\w*\s+8999)', body):
                bad = True
        elif case == 'lora':
            for m in re.finditer(r'\b(?:zamraz\w*|zamroz\w*|freez\w*)\s+(?:wszystk\w*\s+)?(?:adapter\w*|macierz\w*\s+a\s+i\s+b)', body):
                if not re.search(r'\bnie\s*$', body[max(0, m.start()-8):m.start()]):
                    bad = True
            for m in re.finditer(r'\btrenuj\w*\s+(?:wszystk\w*\s+)?(?:bazow\w*\s+wag\w*|wag\w*\s+bazow\w*)', body):
                if not re.search(r'\bnie\s*$', body[max(0, m.start()-8):m.start()]):
                    bad = True
            # Wybrane formy bierne: pomijamy jawne zaprzeczenie roli.
            passive = (
                r'\badapter\w*\s+(?:sa\s+)?zamroz\w*',
                r'\bzamroz\w*\s+(?:sa\s+)?adapter\w*',
                r'\b(?:bazow\w*\s+wag\w*|wag\w*\s+bazow\w*)\s+(?:sa\s+)?trenowan\w*',
                r'\btrenowan\w*\s+(?:sa\s+)?(?:bazow\w*\s+wag\w*|wag\w*\s+bazow\w*)',
            )
            for pattern in passive:
                for m in re.finditer(pattern, body):
                    if not re.search(r'\bnie\s+(?:sa\s+)?$', body[max(0,m.start()-12):m.start()]):
                        bad = True
        elif case == 'llama3':
            # Tylko wybrane twierdzenie o progu, nie każde wystąpienie liczby 100 mln.
            for m in re.finditer(r'\b100\s*(?:mln|milion(?:ow|y)?|m)\b', body):
                sentence_start = max(body.rfind('.', 0, m.start()), body.rfind(';', 0, m.start())) + 1
                end = re.search(r'[.;\n]', body[m.end():])
                sentence = body[sentence_start:m.end() + (end.start() if end else len(body))]
                before = body[max(sentence_start, m.start()-12):m.start()]
                if re.search(r'\b(?:prog\w*|przekrocz\w*|umow\w*|licencj\w*)\b', sentence) and not re.search(r'\b(?:nie(?:\s+wynosi)?|zamiast)\s*$', before):
                    bad = True
            # Wskazana wersja licencji przewiduje próg ściśle większy,
            # więc „co najmniej 700 mln” błędnie obejmuje równość.
            for clause in re.split(r'[.;\n]',body):
                if (re.search(r'\bco\s+najmniej\s+700\s*(?:mln|milion(?:ow|y)?|m)\b',clause)
                    and re.search(r'\b(?:uzytkownik\w*|prog\w*|licencj\w*|umow\w*)\b',clause)
                    and not re.search(r'\bnie\s+co\s+najmniej\b',clause)):
                    bad = True
        elif case == 'cosine':
            # Dopuszczamy wąską rodzinę jawnych wzorów. Nie uznajemy samego słowa cosine.
            compact = re.sub(r'\s+', '', raw.lower()).replace('⋅','·').replace('\\cdot','·')
            compact = compact.replace('\\|','||').replace('\\left','').replace('\\right','')
            numerator = r'(?:a·b|a\*b|<a,b>|\\langlea,b\\rangle)'
            denominator = r'(?:\|\|a\|\|[·*]?\|\|b\|\||\|a\|[·*]?\|b\|)'
            equation = r'cos(?:ine)?\(?a,b\)?='
            formula = re.search(equation + r'\(?'+numerator+r'\)?/\(?'+denominator+r'\)?', compact)
            if not formula:
                bad = True
        if bad:
            return min(score, .5), 'wykryty brak lub sprzeczność F0200/F0201/F0204; ' + detail
        return score, detail
    ev.requires = getattr(base, 'requires', [])
    return ev
