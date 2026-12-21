"""Wąskie kontrolery etykiet i kształtu dla wybranych zadań shardu 08.

Nie są parserem ogólnej odpowiedzi ani dowodem semantycznym. Obsługiwane są
jawne formaty z polecenia; niejednoznaczna składnia może otrzymać za mało.
"""
import ast,re
from unicodedata import normalize
from localbench.answer_fields import labelled_values, presentation_text, scalar
from localbench.tasks._internal.single_answer import CORRECTION, decimal_field, decimal_result
from localbench.util import fold_diacritics

def norm(s):return fold_diacritics(s or '').lower().replace('−','-').replace('₂','2').replace('₃','3')
def score(flags):return sum(flags)/len(flags),'kryteria='+str(flags)+' (ograniczone dopasowanie etykiet)'

def numbered(text,ids, *, prepare=norm):
 s=prepare(text); found={}
 # Each numbered field ends at the next label, newline or end; comma stays in
 # the field so decimal punctuation and explanatory text remain available.
 pattern=r'(?<![\w(])('+ '|'.join(map(str,ids)) +r')\s*[).:]\s*'
 ms=list(re.finditer(pattern,s))
 for i,m in enumerate(ms):
  val=s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)].strip(' ,;\n')
  k=int(m.group(1))
  if k in found:found[k]='' # ambiguous duplicated labels are not accepted
  else:found[k]=val
 return found

_HTTP_AUTH = (r'(?:uwierzyteln\w*|poswiadcze\w*|logowan\w*|token\w*|hasl\w*|klucz\w*\s+api|'
              r'(?:naglow\w*\s+)?authorization|kod\w*\s+(?:(?:drugiego|dodatkowego)\s+'
              r'(?:skladnik\w*|czynnik\w*)|mfa|2fa|jednorazow\w*))')
_HTTP_RATE = r'(?:zadan\w*|zapytan\w*|wywolan\w*|odczyt\w*|request\w*)'
_HTTP_MISSING_AUTH = (
    rf'\b(?:brak\w*|bez|niewazn\w*|bledn\w*|niepoprawn\w*|nieprawidlow\w*|wygasl\w*|'
    rf'wymag\w*|pomin\w*|nie\s+(?:ma|pod\w*|dostarcz\w*|jest|wysl\w*))[^.;,]{{0,52}}\b{_HTTP_AUTH}\b'
    rf'|\b{_HTTP_AUTH}\b[^.;,]{{0,25}}\b(?:wymag\w*|brak\w*|niepoprawn\w*|niewazn\w*|wygasl\w*)\b'
    r'|\b(?:nie\s+zalogow\w*\s+sie|niezalogowan\w*|nie udalo sie potwierdzic tozsamosci|'
    r'uwierzyteln\w*\s+nie\s+(?:powiodl\w*|udalo)\s+sie)\b'
)
_HTTP_PERMANENT = r'(?:na stale|na dobre|\b(?:trwal|stal|permanent)\w*)'
_HTTP_MOVE = r'(?:przekierow|przenies|adres|url|uri|zmien)'
_HTTP_TEMPORARY = (r'(?:tymczasow\w*|chwilow\w*|na krotko|na czas\s+\w+|'
                   r'do konca\s+\w+|(?:tylko|wylacznie|jedynie)\s+na\s+(?:weekend|\d+\s+\w+))')
_HTTP_DENIED_TEMPORARY = re.compile(
    rf'\bnie\s+(?:jest\s+)?(?:to\s+)?(?:przekierowan\w*\s+)?(?:tylko\s+)?{_HTTP_TEMPORARY}\b'
)
_HTTP_AUTH_SUCCEEDED = r'\buwierzyteln\w*\s+(?:sie\s+)?(?:powiodl\w*|udalo)\b'
_HTTP_MEANING = {
 '301': rf'\bmoved permanently\b|{_HTTP_PERMANENT}[^.;]{{0,60}}{_HTTP_MOVE}'
        rf'|{_HTTP_MOVE}[^.;]{{0,60}}{_HTTP_PERMANENT}',
 '401': _HTTP_MISSING_AUTH,
    '403': r'\b(?:forbidden|(?:brak\w*|bez|nie ma)\s+(?:odpowiedni\w*\s+)?(?:uprawn\w*|autoryzacj\w*)|'
        r'dostep\s+(?:jest\s+)?(?:zabron\w*|wzbron\w*)|odmow\w*\s+dostep\w*|'
        r'(?:odmawia|odrzuc\w*|blokuj\w*)[^.;]{0,45}(?:dostep\w*|zadan\w*)|odmawia\s+(?:jego\s+)?wykonania|'
        r'zadan\w*\s+(?:jest\s+)?odrzucon\w*)\b',
 '429': rf'\b(?:rate[- ]limit\w*|too many requests|(?:za (?:duzo|wiele)|zbyt (?:duzo|wiele)|nadmiar\w*)'
        rf'\s+{_HTTP_RATE}|{_HTTP_RATE}\s+zbyt\s+czesto|zbyt\s+czesto[^.;]{{0,32}}{_HTTP_RATE}|'
        rf'(?:przekrocz\w*|osiagn\w*|wyczerp\w*)[^.;]{{0,40}}\blimit\w*|'
        rf'limit\w*\s+(?:liczb\w*\s+)?{_HTTP_RATE})\b',
}
_HTTP_WRONG = {
 '301': rf'\b(?:{_HTTP_TEMPORARY}|nie\s+(?:jest\s+)?{_HTTP_PERMANENT})\b',
 '401': rf'\b(?:z\s+(?:wazn\w*|poprawn\w*|prawidlow\w*)\s+[^.;]{{0,25}}{_HTTP_AUTH}|'
        rf'{_HTTP_AUTH}\s+(?:jest\s+)?(?:poprawn\w*|prawidlow\w*|wazn\w*)|'
        rf'nie\s+wymag\w*[^.;,]{{0,25}}{_HTTP_AUTH})\b|{_HTTP_AUTH_SUCCEEDED}',
 '403': r'\b(?:nie\s+(?:odmawia|odrzuca|blokuje)|przyznaje\s+dostep|dostep\s+dozwolon\w*)\b',
 '429': r'\b(?:nie\s+(?:przekrocz\w*|dotyczy|oznacza|ma\s+zwiazku)|za malo|zbyt malo)\b',
}
_HTTP_SCENARIO = {
 '301': r'\b(?:przenies\w*|migracj\w*|przekierow\w*|zmian\w*|zmien\w*|zastap\w*|'
        r'star\w*\s+(?:kart\w*|stron\w*|link\w*|domen\w*|sciezk\w*)|'
        r'(?:now\w*|star\w*)\s+(?:adres\w*|url|domen\w*|sciezk\w*)|https?://)',
 '403': r'\b(?:(?:bez|brak\w*|nie ma)\s+(?:\w+\s+){0,2}(?:uprawn\w*|rol[aeio]\w*)|'
        r'(?:zwykl\w*\s+(?:uzytkown\w*|pracown\w*)|nie moze)[^.;]{0,55}\b(?:admin\w*|zasob\w*)|'
        r'(?:bez|brak|odmow\w*|ogranicz\w*|blokuj\w*)[^.;]{0,40}\bdostep\w*|'
        r'adres\w*\s+ip\s+spoza\s+list\w*|list\w*\s+blokad)\b',
 '429': rf'\b(?:przekracz\w*|przekrocz\w*|osiagn\w*|wyczerp\w*)[^.;]{{0,40}}\blimit\w*\b'
        rf'|\b(?:{_HTTP_RATE})\b[^.;]{{0,35}}\b(?:w|na)\s+(?:\d+\s+)?(?:sekund\w*|minut\w*|godzin\w*)\b'
        rf'|\b(?:spam\w*|petl\w*|seria|serie|seryjn\w*|masow\w*)\b[^.;]{{0,35}}{_HTTP_RATE}\b',
}
_HTTP_EXAMPLE = re.compile(r'\b(?:np\.|na przyklad\b|przyklad\s*:)')
_HTTP_EXAMPLE_BOUNDARY = re.compile(r';|\(|\b(?:gdy|kiedy)\s+')
_HTTP_COUNT = r'(?:\d{1,3}(?:[ \xa0\u202f]\d{3}){1,3}|\d{1,12})(?!\d)'
_HTTP_WINDOW = (r'(?:(?:\s+(?:w|na)\s+|\s*/\s*)(?:(\d{1,6})\s+)?'
                r'(s|sekund\w*|min|minut\w*|h|godzin\w*)\b)?')
_HTTP_OBSERVED_RATE = re.compile(rf'\b({_HTTP_COUNT})\s+{_HTTP_RATE}\b{_HTTP_WINDOW}')
_HTTP_LIMIT_RATE = re.compile(
    rf'\b(?:limi(?:t\w*|cie)\s*(?:(?:wynosi|to|rowny)\s+|[:=]\s*)?|maksymalnie\s+)({_HTTP_COUNT})\b'
    rf'(?:\s+{_HTTP_RATE}\b)?{_HTTP_WINDOW}'
)


def _http_exceeds_stated_limit(scenario: str) -> bool | None:
    limit = _HTTP_LIMIT_RATE.search(scenario)
    if limit is None:
        return None  # No explicit comparison; assess the qualitative example instead.
    observed = _HTTP_OBSERVED_RATE.search(scenario[:limit.start()]) or _HTTP_OBSERVED_RATE.search(
        scenario, limit.end(),
    )
    if observed is None:
        return None

    def window(match: re.Match[str]) -> int | None:
        if match[3] is None:
            return None
        seconds = {'s': 1, 'm': 60, 'h': 3600, 'g': 3600}[match[3][0]]
        return int(match[2] or 1) * seconds

    observed_window, limit_window = window(observed), window(limit)
    if observed_window is None:
        observed_window = limit_window if limit_window is not None else 1
    if limit_window is None:
        limit_window = observed_window
    observed_count = int(''.join(observed[1].split()))
    limit_count = int(''.join(limit[1].split()))
    return (observed_window > 0 and limit_window > 0
            and observed_count * limit_window > limit_count * observed_window)


def _http_example_matches(code: str, meaning: str, scenario: str) -> bool:
    if code == '401':
        # A specific credential can complete an elliptical "brak ... np. klucza API".
        if re.search(_HTTP_AUTH_SUCCEEDED, scenario):
            return False
        return bool(re.search(_HTTP_MISSING_AUTH, scenario) or (
            re.search(r'\bbrak\w*\b', meaning) and re.fullmatch(_HTTP_AUTH, scenario)
        ))
    if code == '403' and re.search(_HTTP_MISSING_AUTH, scenario):
        return False  # The example describes missing/invalid authentication, not refusal after it.
    if code == '429':
        exceeds = _http_exceeds_stated_limit(scenario)
        if exceeds is not None:
            return exceeds
    return bool(re.search(_HTTP_SCENARIO[code], scenario))


def http_codes(text, _=''):
    body = norm(text).replace('**', '').replace('`', '')
    fields = {}
    for line in body.splitlines():
        if not line.strip():
            continue
        field = re.fullmatch(r'\s*(?:[-*]\s+)?(301|401|403|429)\s*:\s*(\S.*)', line)
        if not field or field[1] in fields:
            return 0.0, 'wymagane cztery osobne, jednoznaczne wiersze z kodami'
        fields[field[1]] = field[2]

    def valid(code, value):
        example = _HTTP_EXAMPLE.search(value) or _HTTP_EXAMPLE_BOUNDARY.search(value)
        if not example:
            return False
        meaning = value[:example.start()].strip(' ,;:.')
        scenario = value[example.end():].strip(' ,;:.()')
        if code == '301':
            meaning = _HTTP_DENIED_TEMPORARY.sub('', meaning)
            scenario = _HTTP_DENIED_TEMPORARY.sub('', scenario)
        if re.search(_HTTP_WRONG[code], meaning) or (
            code != '401' and re.search(_HTTP_WRONG[code], scenario)
        ):
            return False
        # A restatement or an unrelated sentence is not an example.
        return (bool(re.search(_HTTP_MEANING[code], meaning))
                and len(re.findall(r'\w+', scenario)) >= 2 and scenario != meaning
                and _http_example_matches(code, meaning, scenario))

    checks = {code: valid(code, fields.get(code, '')) for code in _HTTP_MEANING}
    correct = sum(checks.values())
    return (1.0 if correct == 4 else correct / 5), 'poprawne wiersze: ' + ', '.join(
        code for code, ok in checks.items() if ok
    )

def complexity(text,_=''):
 s=norm(text); ms=list(re.finditer(r'(?<![\w(])([123])\s*[).:]\s*',s)); fields={1:[],2:[],3:[]}
 for i,m in enumerate(ms):fields[int(m.group(1))].append(s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)])
 expected={1:r'o\(log(?:2|_2)?\(?n\)?\)',2:r'o\(n\)',3:r'o\(1\)'}
 flags=[]
 for i in (1,2,3):
  hits=[set(re.findall(r'o\((?:log(?:2|_2)?\(?n\)?|n|1)\)',part.replace(' ',''))) for part in fields[i]]
  wanted=re.compile(expected[i])
  def matches(part,h):
   if not h or not any(wanted.fullmatch(x) for x in h):return False
   if all(wanted.fullmatch(x) for x in h):return True
   # dict's expected average and worst case may both be explicitly stated.
   return i==3 and h=={'o(1)','o(n)'} and 'sredni' in part and 'najgorsz' in part
  flags.append(bool(hits) and all(matches(part,h) for part,h in zip(fields[i],hits)))
 return score(flags)

_RANK_LABEL = re.compile(
    r'\b(?:rzad(?:\s+macierzy)?|rank(?:\s*\(\s*a\s*\))?)\s*(?:[:=]|\b(?:to|wynosi)\b)\s*'
)


def rank(text, _=''):
    body = norm(presentation_text(text))
    markers = list(_RANK_LABEL.finditer(body))
    if not markers:
        return 0.0, 'brak deklaracji rzędu macierzy'
    corrections = list(CORRECTION.finditer(body, markers[0].end()))
    if corrections:
        body = body[corrections[-1].end():].lstrip()
        markers = list(_RANK_LABEL.finditer(body))
        if not markers:
            value = decimal_result(decimal_field(body))
            return float(value == 2), 'rząd po poprawce'
    values = [
        decimal_result(decimal_field(body[marker.end():end]).rstrip('; '))
        for marker, end in zip(markers, [*(m.start() for m in markers[1:]), len(body)])
    ]
    return float(all(value == 2 for value in values)), 'oczekiwano jednoznacznej deklaracji rzędu 2'

_I3 = r'i\s*(?:_\s*)?3'
_IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
_I_ARRAY = re.compile(rf'(?:\b{_I3}\s*=\s*|^\s*)\[\s*((?:\[[^\[\]]*\]\s*,\s*)*\[[^\[\]]*\])\s*\]')
_I_TEX = re.compile(r'\\begin\{([bpv]?matrix)\}(.*?)\\end\{\1\}', re.DOTALL)
_I_VECTORS = re.compile(rf'\b(?:wiersz\w*|kolumn\w*)(?:\s+{_I3}\b)?[^;.!?\n()]{{0,45}}(?=\()')
_I_VECTOR_LIST = re.compile(r'\([^()]+\)(?:\s*(?:,\s*|i\s+|oraz\s+)(?:e_?[123]\s*=\s*)?\([^()]+\))*')
_I_DIAG = re.compile(rf'\b{_I3}\s*=\s*diag\s*\(([^()]*)\)')
_I_ON = (rf'(?:na\s+(?:glown\w*\s+)?przekatn\w*(?:\s+glown\w*)?|element\w*\s+diagonaln\w*|na\s+niej)'
         rf'(?:\s+{_I3}\b)?')
_I_OFF = (r'(?:poza\s+(?:(?:glown\w*\s+)?przekatn\w*|nia)|(?:wszystki\w*\s+)?'
          r'(?:pozostal\w*|inn\w*)(?:\s+(?:element\w*|wpis\w*|miejs\w*))?|'
          r'w(?:e)?\s+(?:wszystki\w*\s+)?pozostal\w*\s+(?:element\w*|wpis\w*|miejs\w*))')
_I_ENTRY = (r'(?<![\w+-])(?:jedyn[ke]\w*|zer\w*|dwoj[ke]\w*|'
            r'[+-]?\d{1,20}(?:[.,]\d{1,20})?(?:\s*%)?)(?!\w|[.,]\d|\s*%)')
_I_COPULA = (r'(?:sa|jest|to|znajduj\w*\s+sie|stoja|wynosz\w*|'
             r'(?:sa|jest)\s+rown\w*|wynosi|wystepuj\w*)')
_I_PRODUCT = re.compile(rf'\ba\s*[·*×⋅]?\s*{_I3}\s*(?P<op>[=≠])\s*')
_I_RHS = re.compile(
    r'a\b(?:\s+dla\s+(?:dowoln\w*|kazd\w*)\s+(?:macierz\w*\s+)?a\b'
    r'(?:\s+(?:(?:rozmiaru|o\s+wymiarach)\s+)?3\s*[x×·*]\s*3\b)?)?'
    r'(?:\s*\((?:bez\s+zmian|macierz\s+nie\s+zmienia\s+sie)\))?(?=\s*(?:$|[,.;!?\n]))'
)
_I_CONDITION = re.compile(r'\b(?:tylko|wylacznie|jedynie)\s+(?:gdy|jesli|dla)|\bpod\s+warunkiem\b')
_I_WRONG_ALIAS = re.compile(rf'\b(?:czyli|inaczej)\s+(?:macierz\w*\s+)?{_I3}\b')
_I_PRODUCT_EXCEPTION = re.compile(r'\b(?:z\s+wyjatkiem|poza)\s+(?:macierz\w*|a\b)\s+osobliw\w*\b')
_I_ZERO_PRODUCT = re.compile(
    r'\b(?:(?:czyli|inaczej)\s+(?:zawsze\s+)?|(?:wynik|iloczyn)\s+(?:zawsze\s+)?(?:jest|to|daje)\s+)'
    r'(?:zawsze\s+)?macierz\w*\s+zerow\w*\b'
)
_I_DENIED_REGION = re.compile(
    rf'\bnie\s+wszystkie\s+elementy\s+{_I_OFF}\s+(?:sa|wynosza)\s+(?:zer\w*|0)\b'
    rf'|\bnie\s+wszystkie\s+elementy\s+{_I_ON}\s+(?:sa|wynosza)\s+(?:jedyn\w*|1)\b'
)
_I_COORD = re.compile(
    rf'\b(?:element|wpis)\s*(?:{_I3}\s*)?\(\s*([123])\s*[,;]\s*([123])\s*\)\s*'
    rf'(?:{_I_COPULA}|=|ma\s+wartosc)\s*({_I_ENTRY})'
)
_I_CORNER = re.compile(
    rf'\bw\s+(?:prawym\s+gornym|lewym\s+dolnym)\s+rogu\s+'
    rf'(?:stoi|{_I_COPULA})\s+(?:jednak\s+)?({_I_ENTRY})'
)
_I_MATRIX_KIND = re.compile(r'\b(?:(nie)\s+jest\s+)?macierz\w*\s+diagonaln\w*\b')
_I_DENIED = r'nie\s+(?:ma|sa|jest|wystepuj\w*)'


def _identity_value(token: str):
    words = {'jed': 1, 'zer': 0, 'dwo': 2}
    return words[token[:3]] if token[:3] in words else scalar(token)


def _identity_entries(body: str, region: str) -> set:
    # Match the value adjacent to its region, not any number in the same sentence.
    after = (rf'\b{region}\s*(?:({_I_DENIED})\s+|(?:{_I_COPULA}|[:=])\s*)?'
             rf'(?:(?:tylko|wylacznie)\s+)?({_I_ENTRY})')
    before = rf'(?:(\b{_I_DENIED})\s+)?({_I_ENTRY})\s+(?:(?:{_I_COPULA}|tylko|wylacznie)\s+)*{region}\b'

    return {None if m[1] else _identity_value(m[2])
            for pattern in (after, before) for m in re.finditer(pattern, body)}


def _identity_literals(body: str) -> list[bool]:
    def matrix(rows, delimiter):
        return tuple(tuple(scalar(x) for x in row.split(delimiter)) for row in rows) == _IDENTITY

    checks = [matrix(re.findall(r'\[([^\[\]]*)\]', m[1]), ',') for m in _I_ARRAY.finditer(body)]
    checks += [matrix(m[2].split(r'\\'), '&') for m in _I_TEX.finditer(body)
               if m.start() == 0 or re.search(rf'\b{_I3}\s*=\s*$', body[:m.start()])]
    checks += [tuple(scalar(x) for x in m[1].split(',')) == (1, 1, 1) for m in _I_DIAG.finditer(body)]
    for label in _I_VECTORS.finditer(body):
        vectors = _I_VECTOR_LIST.match(body, label.end())
        if vectors:
            checks.append(matrix(re.findall(r'\(([^()]*)\)', vectors[0]), ','))
    return checks


def identity(text, _=''):
    body = norm(presentation_text(text))
    body = re.sub(r'_\s*\{([123])\}', r'_\1', body)
    body = re.sub(r'\\(?:cdot|times)\b', '·', body)
    body = re.sub(r'\\(?:left|right)\b', '', body)
    # Subscripts 1 and 2 can occur in column labels e₁ and e₂.
    body = body.replace('₁', '1')
    matches = list(_I_PRODUCT.finditer(body))
    products = []
    definition_parts = [body[:matches[0].start()] if matches else body]
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        rhs = body[match.end():end]
        assertion, *rest = re.split(r'[;!?\n]|\.(?!\d)', rhs, maxsplit=1)
        products.append(match['op'] == '=' and bool(_I_RHS.match(rhs)) and not (
            _I_CONDITION.search(assertion) or _I_WRONG_ALIAS.search(assertion)
            or _I_PRODUCT_EXCEPTION.search(assertion) or _I_ZERO_PRODUCT.search(assertion)
        ))
        definition_parts.extend(rest)

    # Keep product expressions out of the definition without requiring answer order.
    definition = '\n'.join(definition_parts)
    literals = _identity_literals(definition)
    diagonal, off_diagonal = (_identity_entries(definition, region) for region in (_I_ON, _I_OFF))
    off_diagonal.update(None if m[1] else 0 for m in _I_MATRIX_KIND.finditer(definition))
    described = diagonal == {1} and off_diagonal == {0}
    consistent_positions = all(_identity_value(m[3]) == int(m[1] == m[2])
                               for m in _I_COORD.finditer(definition))
    consistent_corners = all(_identity_value(m[1]) == 0 for m in _I_CORNER.finditer(definition))
    identity_ok = (diagonal <= {1} and off_diagonal <= {0} and not _I_DENIED_REGION.search(definition)
                   and consistent_positions and consistent_corners and all(literals)
                   and (bool(literals) or described))
    zero_result = any(_I_ZERO_PRODUCT.search(part) and not _I_CONDITION.search(part)
                      for part in re.split(r'[;.!?\n]', definition))
    return score([identity_ok, bool(products) and all(products) and not zero_result])

def labeled_matrices(text,_=''):
 s=norm(text).replace('ᵀ','t');labels={'ab':r'a\s*[·*]?\s*b\s*=\s*','at':r'a\s*(?:t|\^t|transpose)\s*=\s*'}
 def get(label):
  matches=list(re.finditer(labels[label],s))
  if len(matches)!=1:return None
  match=matches[0];rest=s[match.end():]
  other=re.search(r'(?:a\s*[·*]?\s*b|b\s*[·*]?\s*a|a\s*(?:t|\^t|transpose))\s*=',rest)
  if other:rest=rest[:other.start()]
  # Accept an intermediate expression followed by its concrete result; the
  # last literal matrix in this label's own region is the asserted result.
  values=[]
  for candidate in re.findall(r'\[\s*\[[^\[\]]*\](?:\s*,\s*\[[^\[\]]*\])+\s*\]',rest):
   try: values.append(ast.literal_eval(candidate))
   except (ValueError,SyntaxError): pass
  return values[-1] if values else None
 return score([get('at')==[[1,4],[2,5],[3,6]]])

def planets(text,_=''):
 s=norm(text);m=re.search(r'\bplanety\s*:\s*([^\n]+)',s)
 if not m:return 0.,'brak etykiety Planety'
 tokens=[x.strip(' \t.!') for x in m.group(1).split(',')]
 correct=['merkury','wenus','ziemia','mars','jowisz','saturn','uran','neptun']
 return (1.,'poprawna kolejność') if tokens==correct else (0.,'niepoprawna kolejność lub dodatkowa pozycja')

def water(text,_=''):
 s=norm(text);f=re.findall(r'\bwzor\s*:\s*([^;\n]+?)(?=\s*,\s*masa\s*:|;|\n|$)',s)
 masses=re.findall(r'\bmasa\s*:\s*([+-]?\s*\d+(?:[.,]\d+)?)\s*(?:u|da)\b',s)
 formula=bool(f) and len(f)==len(re.findall(r'\bwzor\s*:',s)) and all(re.match(r'^\s*h\s*2\s*o\b(?!\s*\d)',x) and not re.search(r'\b(?:lub|albo|czy)\b',x.split('(')[0]) for x in f)
 try: mass=bool(masses) and len(masses)==len(re.findall(r'\bmasa\s*:',s)) and all(float(re.sub(r'\s+','',x).replace(',','.'))==18 for x in masses)
 except ValueError:mass=False
 return score([formula,mass])

def geography(text,_=''):
 f=numbered(text,[1,2,3]);flags=[];ambiguous=False
 for i,p in [(1,'wisla'),(2,'rysy'),(3,'sniardwy')]:
  block=f.get(i,'').strip()
  prefix=block.split('(')[0]
  alternative=bool(re.search(r'\b(?:lub|albo|czy)\b',prefix));ambiguous=ambiguous or alternative
  flags.append(bool(re.match(r'^'+p+r'\b',block)) and not alternative)
 value,detail=score(flags)
 return (min(value,.5) if ambiguous else value),detail

def year_bits(text,_=''):
 s=norm(text).replace('×','x').replace('·','x')
 parts={}
 markers=list(re.finditer(r'(?<!\w)([abcd])\s*[).:]\s*',s))
 for i,m in enumerate(markers):
  k=m.group(1);v=s[m.end():markers[i+1].start() if i+1<len(markers) else len(s)]
  parts[k]=v if k not in parts else ''
 a=parts.get('a','');b=parts.get('b','');c=parts.get('c','');d=parts.get('d','')
 rounded=bool(re.search(r'\b3[.,]2\s*(?:x|\*)\s*10\s*\^?\s*7\b|\b32\s*(?:000\s*000|mln|milion\w*)\b',a))
 bad=bool(re.search(r'\b3[.,]1\s*(?:x|\*)\s*10\s*\^?\s*7\b',a))
 ratio=bool(re.search(r'\b(?:2|dwa)\s*(?:razy|x)|dwukrot|podwaj|=\s*2\b',b))
 counts=re.findall(r'(?<!\d)(\d[\d \u00a0]*)\s+zamiast\s+(\d[\d \u00a0]*)',b)
 ratio=ratio and all(re.sub(r'\s','',more)=='1024' and re.sub(r'\s','',less)=='512' for more,less in counts)
 # Równości mają łączyć każdą potęgę z jej wartością, nie tylko zawierać
 # wszystkie trzy liczby w dowolnej kolejności. Lista bez równości jest
 # dopuszczona w kolejności wskazanej w pytaniu.
 c=re.sub(r'(?<=\d)\\,|(?<=\d),(?=\d{3}(?!\d))',' ',c)
 c=re.sub(r'\^\{\s*(10|20|30)\s*\}',r'^\1',c)
 vals=[r'1\s*024',r'1\s*048\s*576',r'1\s*073\s*741\s*824']
 equations=list(re.finditer(r'2\s*\^\s*(10|20|30)\s*=\s*([^,;\n]+)',c))
 if equations:
  expected=dict(zip(('10','20','30'),vals))
  powers={m[1] for m in equations}==expected.keys() and all(
   re.match(r'\s*'+expected[m[1]]+r'(?!\d|\s*\d|\s*[\^*/+=])',m[2].rsplit('=',1)[-1])
   for m in equations)
 else:
  matches=[list(re.finditer(r'(?<!\d)'+v+r'(?!\d)',c)) for v in vals]
  powers=all(len(m)==1 for m in matches) and all(matches[i][0].start()<matches[i+1][0].start() for i in (0,1))
 explain=bool(re.search(r'1\s*024|2\s*\^\s*10',d) and re.search(r'1\s*000|10\s*\^\s*3',d)
              and re.search(r'kib|binarn|mibi|mebi|\bki\b|\bsi\b',d))
 value,detail=score([rounded and not bad,ratio,powers,explain])
 return (min(value,.5) if bad else value),detail


def unit_conversions(text,_=''):
 s=re.sub(r'-\s+(?=\d)','-',norm(text).replace('−','-'))
 km=bool(re.search(r'\b735(?:[.,]5|[.,]49\d*|\b)|\b736\b',s))
 kib=bool(re.search(r'\b1024\b|2\s*\^\s*10',s))
 positive=bool(re.search(r'(?<![-\d])273[.,]15\s*(?:°|stopni)\s*c',s))
 temp=bool(re.search(r'-\s*273(?:[.,]15)?\b',s)) and not positive
 why=bool(re.search(r'binarn|2\s*\^\s*10|poteg',s))
 markers=list(re.finditer(r'(?<!\w)([abc])\s*[).:]\s*',s))
 if markers:
  parts={}
  for i,m in enumerate(markers):
   key=m.group(1);part=s[m.end():markers[i+1].start() if i+1<len(markers) else len(s)]
   parts[key]=part if key not in parts else ''
  km=bool(re.search(r'\b735(?:[.,]5|[.,]49\d*|\b)|\b736\b',parts.get('a','')))
  kib=bool(re.search(r'\b1024\b|2\s*\^\s*10',parts.get('b','')))
  temp=bool(re.search(r'-\s*273(?:[.,]15)?\b',parts.get('c',''))) and not positive
 negative_other=bool(re.search(r'-\s*(?:735(?:[.,]5|[.,]49\d*)?|736|1024|2\s*\^\s*10)\b',s))
 value,detail=score([km and not negative_other,kib and not negative_other,temp,why])
 return (min(value,.5) if positive or negative_other else value), detail


_CONVERSIONS = {
    1: (1000, r'm|(?i:metr(?:y|ow)?)'),
    2: (3600, r's|(?i:sekund(?:a|y)?)'),
    3: (1000, r'B|(?i:bajt(?:y|ow)?)'),
}
_CONVERSION_NUMBER = r'([+-]?\s*(?:\d{1,3}(?:[ \t\xa0\u202f]\d{3})+|\d+)(?:[.,]\d+)?)'
_CONVERSION_REJECTED = re.compile(r'\s*(?:to\s+)?(?:blad|bledn\w*|niepoprawn\w*|lub|albo|czy)\b')


def _conversion_matches(block, expected, unit):
    # Symbole jednostek są czułe na wielkość liter, m.in. B (bajt) i b (bit).
    match = re.fullmatch(rf'{_CONVERSION_NUMBER}\s*(?:{unit})?\s*(?:\(([^()]*)\))?[.!]?',
                         fold_diacritics(block))
    if not match or _CONVERSION_REJECTED.match((match[2] or '').casefold()):
        return False
    return scalar(''.join(match[1].split())) == expected


def units(text, _=''):
    fields = numbered(text, _CONVERSIONS, prepare=presentation_text)
    return score([_conversion_matches(fields.get(index, ''), expected, unit)
                  for index, (expected, unit) in _CONVERSIONS.items()])


def labeled(text,labels):
 s=norm(text);result={}
 choices='|'.join(sorted((re.escape(x) for x in labels),key=len,reverse=True))
 ms=list(re.finditer(r'(?<!\w)('+choices+r')\s*:\s*',s))
 for i,m in enumerate(ms):
  k=m.group(1);v=s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)]
  result[k]=v if k not in result else ''
 return result


def polish_cases(text, _=''):
    expected = {'m': 'kot', 'd': 'kota', 'c': 'kotu', 'b': 'kota', 'n': 'kotem', 'ms': 'kocie', 'w': 'kocie'}
    fields = labelled_values(text, tuple(expected), inline_comma=True)
    return score([fields.get(label) == [word] for label, word in expected.items()])


_PARTS_OF_SPEECH = ('rzeczownik', 'czasownik', 'przymiotnik', 'przyslowek', 'liczebnik', 'zaimek',
                    'przyimek', 'spojnik', 'partykula', 'wykrzyknik')
_PART_HEDGE = r'\b(?:nie|albo|lub|czy|ani|ewentualnie|moze)\b'


def _part_value(value, expected):
    """Nazwa części mowy, opcjonalnie z jednym określeniem i nawiasem bez alternatywy."""
    match = re.fullmatch(r'([a-z]+)(?:\s+([a-z]+))?\s*(?:\(([^()]*)\))?\s*[.!]?', value.strip())
    if not match or match[1] != expected:
        return False
    qualifier, note = match[2] or '', match[3] or ''
    return (qualifier not in _PARTS_OF_SPEECH and not re.fullmatch(_PART_HEDGE, qualifier)
            and not re.search(_PART_HEDGE, note))


def polish_parts(text,_=''):
    """Po 1/3 za każdą etykietę z jedną, jednoznaczną nazwą części mowy."""
    expected={'szybki':'przymiotnik','wczoraj':'przyslowek','dwa':'liczebnik'}
    fields=labelled_values(text, tuple(expected), inline_comma=True)
    return score([bool(fields.get(k)) and all(_part_value(v, word) for v in fields[k])
                  for k, word in expected.items()])


def polish_antonyms(text,_=''):
 expected={'goracy':{'zimny','chlodny'},'ciezki':{'lekki'},'wczesnie':{'pozno'},
           'otwierac':{'zamykac','zamknac'}}
 found={}
 for line in norm(presentation_text(text)).splitlines():
  if not line.strip():
   continue
  pair=re.fullmatch(r'\s*(?:[-*•]\s+|\d+[.)]\s*)?([a-z]+)\s*[-–—]\s*([a-z]+)\.?\s*',line)
  if not pair or pair[1] not in expected or pair[1] in found:
   return 0.,'wymagane osobne, niepowtarzające się pary'
  found[pair[1]]=pair[2]
 value,detail=score([found.get(key) in words for key,words in expected.items()])
 return (value if value==1 else min(value,.5)),detail


def polish_spelling(text, _=''):
    body = normalize('NFC', presentation_text(text)).casefold().removesuffix('.')
    fields = body.split(',')
    targets = ({'koń', 'kań'}, {'mąż'}, {'hałas'}, {'żółw'}, {'wieża', 'wieka'})
    if len(body.splitlines()) != 1 or len(fields) > len(targets):
        return 0.0, 'wymagany jeden wiersz z wyrazami oddzielonymi przecinkami'
    flags = [False] * len(targets)
    for index, field in enumerate(fields):
        match = re.fullmatch(r'\s*(?:([1-5])[).:]\s*)?([^\W\d_]+)\s*', field)
        flags[index] = bool(
            match and match[2] in targets[index] and (match[1] is None or int(match[1]) == index + 1)
        )
    return score(flags)


def polish_proofread(text,_=''):
 # Karta 83 core-v1: pogrubienie, backticki, cudzysłów i etykieta to opakowanie, nie treść.
 s=presentation_text(text).replace('*','').casefold().strip(' \t\r\n\"\'„”«»')
 s=re.sub(r'^(?:poprawione\s+zdanie|poprawna\s+wersja|poprawnie|odpowiedź)\s*:\s*','',s).strip(' \t\r\n\"\'„”«»')
 ok=bool(re.fullmatch(r'wczoraj\s+poszedłem\s+do\s+sklepu\s+i\s+kupiłem\s+pięć\s+jabłek[.!]?',s))
 return (1.,'poprawne zdanie') if ok else (0.,'popraw zdanie z zachowaniem treści')


def polish_syntax(text,_=''):
 f=labeled(text,['podmiot','orzeczenie','dopelnienia'])
 return score([bool(re.search(r'\bdziewczynka\b',f.get('podmiot',''))),
               bool(re.search(r'\bpodarowala\b',f.get('orzeczenie',''))),
               bool(re.search(r'\bkolezance\b',f.get('dopelnienia','')) and re.search(r'\bksiazke\b',f.get('dopelnienia','')))])


_LOCK_BUILDING = r'(?:budowl\w*|rezydencj\w*|siedzib\w*)'
_LOCK_FORTIFIED = r'(?:obronn\w*|warown\w*|ufortyfikowan\w*|krolewsk\w*)'
_LOCK_BUILDING_USE = r'(?:mieszkaln\w*|obronn\w*)'
_LOCK_FIXTURE = r'(?:drzwi\w*|bram\w*|sejf\w*|klodk\w*|okn\w*|waliz\w*|kufr\w*|kufra|skrzyn\w*)'
_LOCK_FIXTURES = rf'{_LOCK_FIXTURE}(?:(?:,\s*|\s+(?:i|lub)\s+){_LOCK_FIXTURE})*(?:\s+itp)?'
_LOCK_CLOSING = r'(?:zamyk\w*|rygl\w*|zarygl\w*|zamkn\w*)'
_LOCK_MECHANISM = r'(?:mechanizm\w*|urzadzeni\w*|przyrzad\w*|rygiel|rygl\w*)'
_LOCK_CLOTHING = r'(?:kurt\w*|spodni\w*|odziezy|ubran\w*|plecak\w*|torb\w*)'
_LOCK_ARMS = r'(?:broni(?:\s+palnej)?|karabin\w*|pistolet\w*|strzelb\w*)'
_LOCK_COMMON = tuple(map(re.compile, (
    rf'(?:(?:sredniowieczn\w*|dawn\w*|stary|stara)\s+)?'
    rf'(?:twierdz\w*|fortec\w*|warownia|{_LOCK_BUILDING}\s+{_LOCK_FORTIFIED}(?:\s+monarchy)?|'
    rf'{_LOCK_FORTIFIED}\s+{_LOCK_BUILDING}'
    rf'(?:\s+{_LOCK_BUILDING_USE}(?:\s+(?:i|lub)\s+{_LOCK_BUILDING_USE})?)?)',
    rf'(?:{_LOCK_MECHANISM}\s+(?:drzwiow\w*|sejf\w*|{_LOCK_CLOSING}\s+{_LOCK_FIXTURES}|'
    rf'(?:na\s+klucz\s+)?(?:do|umozliwiaj\w*)\s+{_LOCK_CLOSING}\s+{_LOCK_FIXTURES}|'
    r'otwieran\w*\s+klucz\w*))',
    rf'(?:suwak\w*|zapieci\w*\s+(?:blyskawiczn\w*|suwakow\w*|z\s+suwak\w*|'
    rf'z\s+(?:dwoch\s+rzedow\s+)?zazebiaj\w*\s+sie\s+zabk\w*))'
    rf'(?:\s+(?:w|do|od)\s+{_LOCK_CLOTHING})?',
    rf'(?:ruchom\w*\s+)?(?:mechanizm\w*|czesc|element\w*|zespol\w*)\s*'
    rf'(?:(?:(?:w|od|do)\s+)?{_LOCK_ARMS}(?:\s+{_LOCK_CLOSING}\s+komor\w*(?:\s+naboj\w*)?)?|'
    rf'(?:,\s*ktor\w*\s+)?{_LOCK_CLOSING}\s+komor\w*\s+naboj\w*(?:\s+{_LOCK_ARMS})?)',
)))
_LOCK_NAMED = tuple(map(re.compile, (
    r'krolewski(?:\s+w\s+[a-z]+)?',
    rf'(?:(?:do|w|od)\s+)?{_LOCK_FIXTURE}(?:\s+w\s+(?:warowni|budynku|domu|mieszkaniu))?'
    r'(?:\s+otwieran\w*\s+klucz\w*)?'
    rf'|szyfrowy(?:\s+(?:do|w)\s+{_LOCK_FIXTURE})?',
    rf'blyskawiczny(?:\s+(?:w|do|od)\s+{_LOCK_CLOTHING}|\s+jako\s+rodzaj\s+zapiecia)?'
    rf'|(?:w|do|od)\s+{_LOCK_CLOTHING}(?:\s+suwak)?',
    rf'(?:(?:w|do|od)\s+)?{_LOCK_ARMS}',
)))
_LOCK_LABEL = re.compile(r'^\s*(?:(?:[-*•]|\(?\d{1,2}[).:])\s+)?')
_LOCK_NAME = re.compile(r'^zamek(?:\s+(?:to|oznacza|znaczy))?(?:\s*:\s*|\s+)')
_LOCK_GLOSS = re.compile(r'(?:\s*,\s*|\s+)(?:czyli|to jest)\s+|\s+[-–—]\s+')
_LOCK_DISTINCT_PART = re.compile(
    r'(?:,\s*ktor\w*\s+nie\s+jest\s+|\s+\(\s*nie\s+)(?:klamk\w*|zawias\w*|uchwyt\w*)\)?$'
)


def _lock_meaning(phrase: str) -> int | None:
    phrase = phrase.strip(' "„”.!')
    named = _LOCK_NAME.match(phrase)
    if named:
        phrase = phrase[named.end():]
    senses = set()
    for i, pattern in enumerate(_LOCK_COMMON):
        # A contrast with a handle/hinge isn't a retraction of a lock definition.
        value = _LOCK_DISTINCT_PART.sub('', phrase) if i == 1 else phrase
        if pattern.fullmatch(value) or (named and _LOCK_NAMED[i].fullmatch(value)):
            senses.add(i)
    return next(iter(senses)) if len(senses) == 1 else None


def lock_senses(text, _=''):
    lines = [line.strip() for line in norm(presentation_text(text)).splitlines() if line.strip()]
    if len(lines) != 3:
        return 0.0, 'wymagane trzy osobne linie'
    senses = set()
    for line in lines:
        body = _LOCK_LABEL.sub('', line, count=1)
        # A gloss may restate the same meaning, not introduce another one.
        line_senses = {_lock_meaning(part) for part in _LOCK_GLOSS.split(body)}
        if len(line_senses) == 1:
            senses.update(line_senses - {None})
    n = len(senses)
    return (1.0 if n == 3 else n / 4), f'odrębne sensy w osobnych liniach={n} (ograniczona lista)'


def science_three(text,_=''):
 s=norm(text); f=numbered(s,[1,2,3])
 if not f:
  lines=[x.strip() for x in s.splitlines() if x.strip()]
  f={i+1:x for i,x in enumerate(lines[:3])}
 # F0363: linie z '?' to pytania (prompt), nie odpowiedzi — „w” i „bilion”
 # z treści pytania dawały 2/3.
 f={k:(v if '?' not in v else '') for k,v in f.items()}
 a=bool(re.search(r'^\s*\(?\s*k\s*\)?(?:\s|[.,;]|$)',f.get(1,'')))
 b=bool(re.search(r'\b(?:wat|watt|w)\b',f.get(2,'')))
 cell=f.get(3,'')
 c=bool(re.search(r'bilion|(?<![-\d])10\s*(?:\^\s*13|¹³)|trylion|trillion',cell)) and not re.search(r'-\s*(?:\d+\s*[×x*]\s*)?10\s*(?:\^\s*13|¹³)',cell)
 return score([a,b,c])


def html_roles(text,_=''):
 s=norm(text);ms=list(re.finditer(r'<(head|header)>',s));part={}
 for i,m in enumerate(ms):
  k=m.group(1);v=s[m.end():ms[i+1].start() if i+1<len(ms) else len(s)]
  part[k]=v if k not in part else ''
 return score([bool(re.search(r'metadan|tytul|style|skrypt',part.get('head',''))),
               bool(re.search(r'naglowek|wprowadzen|widoczn|tytul\w*\s+sekcj',part.get('header','')))])
