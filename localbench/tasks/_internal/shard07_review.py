"""Wybrane ograniczone kontrole shard07, bez wykonywania kodu modelu."""
import re

def _without_js_comments(body):
    # Zachowujemy literały łańcuchowe, aby `//` w stringu nie ucinało kodu.
    # Nie jest to kompletny lexer JS (w szczególności regexp/template z ${}).
    pattern = re.compile(r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|(/\*[\s\S]*?\*/|//[^\n]*)''')
    return pattern.sub(lambda m: m.group(1) if m.group(1) is not None else re.sub(r'[^\n]', ' ', m.group(2)), body)


def zero_fallback(base):
    """Sprawdza własne przypadki getCount w izolowanym workerze Node.

    Akceptuje kompletną funkcję o zadanej nazwie albo pojedynczy fragment
    return; użycie ?? i wyjaśnienie nadal sprawdzane są ograniczenie tekstowo.
    """
    from localbench.tasks._internal.ext import js_eval
    node_check = js_eval('', '''
const cases = [
  [{}, 0], [{count: undefined}, 0], [{count: null}, 0],
  [{count: 0}, 0], [{count: 7}, 7], [{count: -4}, -4],
  [{count: false}, false], [{count: ''}, ''], [{count: NaN}, NaN]
];
for (const [cfg, expected] of cases) {
  const got = getCount(cfg);
  if (!Object.is(got, expected)) throw Error('getCount nie zachowuje wymaganej wartości');
}
console.log('PASS');
''')
    def ev(text,reference=''):
        from localbench.util import extract_code
        original = text or ''
        code = extract_code(original, ('js', 'javascript', 'mjs', 'node')) or ''
        if not code:
            # Referencja i część odpowiedzi to pojedynczy return w tekście.
            match = re.search(r'\breturn\s+[^;\n`]+;?', original)
            code = match.group(0) if match else ''
        clean = _without_js_comments(code)
        # `??` w cytowanym tekście nie jest operatorem. Pomijamy zawartość
        # zwykłych literałów; template z ${...} nie jest tu w pełni parsowany.
        operator_text = re.sub(r'''"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`''', ' ', clean)
        if not code.strip() or '??' not in operator_text:
            return 0., 'brak kodu z operatorem ?? poza komentarzem i stringiem'
        if not re.search(r'\b(?:function\s+getCount|(?:const|let|var)\s+getCount\b|(?:export\s+)?(?:async\s+)?function\s+getCount)', clean):
            if re.fullmatch(r'\s*return\s+[^;\n]+;?\s*', clean):
                code = 'function getCount(cfg) {\n' + code + '\n}'
            else:
                return 0., 'brak rozpoznanej funkcji getCount lub pojedynczego return'
        runtime, runtime_detail = node_check('```js\n' + code + '\n```', '')
        if runtime < 1:
            return 0., 'test getCount: ' + runtime_detail
        # Bazowa rubryka nadal wymaga wyjaśnienia błędu 0/falsy; nie wymagamy
        # identycznego zapisu dostępu do właściwości po przejściu testów.
        score, detail = base(original + '\ncfg.count ?? 0', reference)
        # Konkretna sprzeczność w objaśnieniu, niezależnie od działającego kodu.
        text = original.lower().replace('`', '')
        incorrect_zero = bool(re.search(r'\b0\s*\|\|\s*10\s*(?:daje|zwraca|wynosi|=|→)\s*0\b', text))
        return (min(score,.5) if incorrect_zero else score), f'test getCount: {runtime_detail}, błędny wynik 0||10={incorrect_zero} | {detail}'
    ev.requires_exec = True
    return ev


def pipefail(text,reference=''):
    from localbench.util import fold_diacritics
    body=fold_diacritics(text or '').lower()
    # Wybrane warianty polskie; kontrola tekstowa nie jest wykonaniem Bash.
    default=bool(re.search(r'\b(?:domysln\w*|bez\s+pipefail)\b[^.;\n]{0,100}\bostatni\w*\b',body))
    right=bool(re.search(r'\b(?:ostatni\w*|praw\w*|najbardziej\s+na\s+prawo)\b[^.;\n]{0,85}\b(?:niezerow\w*|bled\w*|nieudan\w*)\b|\b(?:niezerow\w*|bled\w*|nieudan\w*)\b[^.;\n]{0,85}\b(?:ostatni\w*|praw\w*)\b',body))
    wrong=bool(re.search(r'\bpierwsz\w*\s+(?:niezerow\w*|bledn\w*|nieudan\w*)',body) and not re.search(r'\bpierwsz\w*\s+(?:niezerow\w*|bledn\w*|nieudan\w*)\s+od\s+prawej',body))
    sentences=[s for s in re.split(r'[.!?]+',body) if s.strip()]
    ok=default and right and not wrong and len(sentences)<=3
    return (1.0 if ok else 0.0),f'domyslny={default} pipefail={right} sprzecznosc={wrong} zdan={len(sentences)}'


def redirection(base):
    def ev(text,reference=''):
        from localbench.util import fold_diacritics
        body=fold_diacritics(text or '').lower()
        score,detail=base(text,reference)
        wrong=bool(re.search(r'\bcel\w*\s+deskryptora\s+2\s+na\s+miejsce\s+deskryptora\s+1\b',body))
        return (min(score,.5),'odwrocone przypisanie deskryptorow | '+detail) if wrong else (score,detail)
    return ev
