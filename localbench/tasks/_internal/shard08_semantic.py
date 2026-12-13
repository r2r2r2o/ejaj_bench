"""Ograniczone rubryki tematów shardu 08; dopasowanie, nie rozumienie języka."""
import re
from localbench.util import fold_diacritics
from localbench.tasks._internal.shard07_domain import make


def async_tradeoffs(text, _ref=''):
    body = fold_diacritics(text or '').casefold()
    sentences = [s for s in re.split(r'[.!?]+', body) if re.search(r'[a-z]', s)]
    if not 1 <= len(sentences) <= 4:
        return 0., 'maksymalnie cztery zdania'
    clauses = re.split(r'[.!?;\n]+', body)
    suspend = any(re.search(r'\b(?:async|await)\b', s) and
                  re.search(r'zawiesz|kooperac|oddaw\w*\s+sterowan|bez\s+blokowan', s) for s in clauses)
    scheduled = any(re.search(r'watek|watk|thread', s) and
                    re.search(r'planist|planuj|planowan|system\s+operacyjn|wywlaszcz', s) for s in clauses)
    io = any(re.search(r'\bi/o\b|siec|wejsc.*wyjsc|polaczen\w*[^.;]{0,40}oczekuj', s) and
             re.search(r'async|oczek|skaluj|obslug|zalet|sprawdz|bez\s+blokowan', s) for s in clauses)
    cpu = any(re.search(r'obliczen|\bcpu\b', s) and
              re.search(r'blokuj|gorsz|nie\s+przyspiesz|osobn\w*\s+(?:proces|wat|wykonawc)', s) for s in clauses)
    return float(suspend and scheduled and io and cpu), 'wymagane: zawieszanie, planowanie, zaleta dla I/O i ograniczenie CPU'


def retry_attempt_binding(evaluator):
    """Ograniczone wiązanie liczby prób; nie pełne rozumienie odpowiedzi."""
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        s=fold_diacritics(text or '').lower()
        four=bool(re.search(r'\b(?:4|czter(?:y|ech))\s+(?:(?:laczne|wszystkie)\s+)?(?:prob|zadan)',s)
                  or re.search(r'\bprob\w*\s+(?:wynosi|to)\s+(?:4|cztery)\b',s))
        wrong=bool(re.search(r'(?<!nie )\b(?:3|trzy|trzech)\s+(?:(?:laczne|wszystkie)\s+)?prob\w*\s+(?:w\s+sumie|lacznie|ogolem)',s)
                   or re.search(r'\b(?:4|czter(?:y|ech))\s+(?:(?:laczne|wszystkie)\s+)?prob\w*\s+(?:nie\s+wystep|to\s+niepoprawn)',s))
        # Cap 0.4 (nie 0.5): brak wiązania „cztery próby” to brak kluczowej
        # liczby; invariant testów wymaga prompt ściśle < 0.5.
        return (min(value,.4) if not four or wrong else value),detail+f' | cztery próby: {four}, sprzeczność: {wrong}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def powershell_without_comments(text):
    """Ignore line comments outside basic quoted strings; not a PS parser."""
    out=[]; quote=None; comment=False; escaped=False
    for ch in text or '':
        if ch=='\n':
            out.append(ch);comment=False;escaped=False;continue
        if comment:continue
        if escaped:out.append(ch);escaped=False;continue
        if ch=='`':out.append(ch);escaped=True;continue
        if quote:
            out.append(ch)
            if ch==quote:quote=None
        elif ch in "'\"":quote=ch;out.append(ch)
        elif ch=='#':comment=True
        else:out.append(ch)
    return ''.join(out)


def strip_ps_comments(evaluator):
    def evaluate(text,reference=''):
        return evaluator(powershell_without_comments(text),reference)
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def ripgrep_separate_modes(evaluator):
    def evaluate(text,reference=''):
        s=powershell_without_comments(text or '').lower()
        value,detail=evaluator(s,reference)
        lines=[line for line in s.splitlines() if re.search(r'\brg\b',line)]
        with_lines=any(re.search(r'(?:^|\s)-n(?:\s|$)|--line-number',line) and '--count-matches' not in line for line in lines)
        with_counts=any('--count-matches' in line for line in lines)
        return (value if with_lines and with_counts else min(value,.5)),detail+f' | dwa tryby: {with_lines}/{with_counts}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def powershell_specific_guards(evaluator,key):
    """Nieliczne kontrprzykłady, nie parser ani uruchomienie PowerShell."""
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        s=powershell_without_comments(text or '').lower()
        bad=[]
        if re.search(r'\bif\s*\(\s*\$false\s*\)',s):bad.append('if false')
        if key=='pwsh-procesy':
            if re.search(r'-descending\s*:\s*\$false\b',s):bad.append('ascending')
            if re.search(r'\$_\.ws\s*\*\s*(?:1mb|1048576)\b',s):bad.append('multiplies bytes instead of converting')
            if re.search(r'select-object\s+-first\s+5\s+name\s*\|\s*select-object',s) and re.search(r'\$_\.ws\s*/',s):bad.append('projection drops ws')
        if key=='pwsh-pliki':
            if re.search(r'lastwritetime\s+-g(?:t|e)\b',s):bad.append('newer instead of older')
            child=re.search(r'\bget-childitem\b[^|;\n]*',s)
            if child and re.search(r'-file\b',child.group()) and not re.search(r'-force\b(?!\s*:\s*\$false)|-attributes\b',child.group()):
                bad.append('hidden files omitted by simple Get-ChildItem')
            if re.search(r'get-childitem\s+["\']c:\\(?!logs\b)[^"\']+["\']',s):bad.append('wrong literal path')
        if key=='pwsh-erroraction' and not re.search(r'\bexit\s+1\b',s):bad.append('missing exit 1')
        return (min(value,.5) if bad else value),detail+f' | celowane PS guardy: {bad}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def unsafe_write_error(evaluator):
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        s=powershell_without_comments(text).lower()
        # With Stop, Write-Error may become terminating before exit 1. Unless
        # this particular command overrides ErrorAction, do not award full credit.
        unsafe=any(not re.search(r'-erroraction\s+(?:continue|silentlycontinue)',m.group(0))
                   for m in re.finditer(r'\bwrite-error\b[^;\n}]*',s))
        empty_try=bool(re.search(r'\btry\s*\{\s*\}',s))
        return (min(value,.5) if unsafe or empty_try else value),detail+f' | Write-Error bez lokalnego Continue: {unsafe}; pusty try: {empty_try}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def xml_tree_binding(evaluator):
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        import xml.etree.ElementTree as ET
        m=re.search(r'<a\s*>.*?</a\s*>',text or '',re.S|re.I)
        def shape(node):
            if node.attrib or (node.text or '').strip() or (node.tail or '').strip():return None
            children=[shape(x) for x in node]
            if None in children:return None
            return node.tag,tuple(sorted(children))
        expected=('a',(('b',(('c',()),('d',()))),('e',(('f',()),))))
        try:actual=shape(ET.fromstring(m.group(0))) if m and len(m.group(0))<=50000 else None
        except (ET.ParseError,RecursionError):actual=None
        ok=actual==expected
        return (value if ok else min(value,.5)),detail+f' | minimalna struktura: {ok}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


# Karta 119 core-v1: każda część musi być zaleceniem w zdaniu (nie sałatką ani zaprzeczeniem).
_STREAM=re.compile(r'\b(?:sax|stax|iterparse|xmlreader|xmlpullparser|pull\s*parser\w*|strumieniow\w*|parser\w*\s+zdarzeniow\w*)')
_STREAM_VERB=re.compile(r'\b(?:uzyj\w*|uzywaj|uzyc|czytaj|czytac|parsuj\w*|parsowac|stosuj|zastosuj|wybierz|przetwarzaj\w*|'
                        r'korzystaj|skorzystaj|przechodz\w*|wczytuj\w*\s+strumieniow\w*|use|read|parse)\b')
_NEGATED=re.compile(r'\b(?:nie\s+(?:uzywaj|stosuj|korzystaj|wybieraj)\w*|bez|ani)\b[^.;,\n]{0,30}$')
_AGGREGATE=re.compile(r'\b(?:agregat\w*|sum\w*|licz\w*|srednia|zlicz\w*|count\w*|total)\b')
_INCREMENTAL=re.compile(r'\b(?:przyrostow\w*|na\s+biezaco|w\s+locie|akumul\w*|aktualizuj\w*|dodawaj|zwiekszaj|running|'
                        r'kumulatywn\w*|po\s+kazdym\s+rekordzie)')
_NOT_ALL=re.compile(r'\bnie\s+(?:wczyt|laduj|zaladow|trzym|gromadz|zatrzym|przechowuj|buduj|zbieraj)\w*|'
                    r'\bbez\s+(?:wczyt|gromadz|ladowa|budowa)\w*|\b(?:zamiast|nie)\s+(?:dom|drzew\w*)\b')
_DETACH=re.compile(r'odlacz|\bremove\b|usun\w*\s+(?:go\s+|je\s+)?(?:rekord|element|z\s+rodzica|od\s+rodzica)|'
                   r'wyczysc\w*\s+korzen|root\.clear|getparent|del\s+\w+\[')
_RELEASE=re.compile(r'\bclear\b|wyczysc\w*|zwalni\w*|\bfree\b|odlacz|\bremove\b')
_PITFALL=re.compile(r'przestrzen\w*\s+nazw|namespace|kodowan\w*|encoding|\bbom\b|encj\w*|\bxxe\b|entit\w*|'
                    r'clear\(?\)?[^.;\n]{0,60}(?:nie\s+wystarcz|zostaj|rosn)|pamiec\w*[^.;\n]{0,30}rosn\w*|rosn\w*\s+drzew\w*')
_PITFALL_CUE=re.compile(r'\b(?:uwaga|uwazaj|pulapk\w*|bled\w*|blad\w*|latwo|ryzyk\w*|problem\w*|pamietaj|obsluz\w*|'
                        r'uwzglednij\w*|sprawdz\w*|bezpieczn\w*|zabezpiecz\w*|wylacz\w*|ustaw\w*)')
_FULL_LOAD=re.compile(r'(?<!\bnie )\b(?:wczytaj|zaladuj|laduj|parsuj)\w*\s+(?:caly|cal\w*)\s+(?:plik|dokument)\w*'
                      r'(?:[^.;\n]{0,25}\b(?:do\s+)?(?:dom|pamieci))?')


def streaming_xml(text,reference=''):
    s=fold_diacritics(text or '').lower()
    if _FULL_LOAD.search(s):
        return 0.,'zaleca wczytanie całego pliku'
    sentences=[x for x in re.split(r'[.!?;\n]+',s) if x.strip()]
    def asserted(pattern,sentence):
        return any(not _NEGATED.search(sentence[max(0,m.start()-40):m.start()]) for m in pattern.finditer(sentence))
    iterparse_only='iterparse' in s and not re.search(r'\bsax\b|\bstax\b|xmlreader',s)
    flags=[any(_STREAM_VERB.search(x) and asserted(_STREAM,x) for x in sentences),
           any(_AGGREGATE.search(x) and _INCREMENTAL.search(x) for x in sentences),
           bool(_DETACH.search(s)) if iterparse_only else bool(_NOT_ALL.search(s) or _RELEASE.search(s)),
           any(_PITFALL_CUE.search(x) and _PITFALL.search(x) for x in sentences)]
    v=sum(flags)/len(flags)
    return v,f'strumień, agregat przyrostowy, pamięć, pułapka: {flags}'
streaming_xml.requires=[['SAX','StAX'],['strumieniowo'],['agregat','przyrostowo'],['nie zatrzymuj'],['odłącz','wyczyść'],['przestrzenie nazw','kodowanie']]


def derived_units(text,reference=''):
    s=fold_diacritics(text or '').lower()
    flags=[bool(re.search(p,s)) for p in [r'niuton|\bn\s*=',r'dzul|\bj\s*=',r'wat|\bw\s*=',r'sil|kg[^\n]{0,15}m\s*/\s*s',r'prac|energia',r'moc']]
    times=re.findall(r'(?<![\d.,])(\d+(?:[.,]\d+)?)\s*(?:s|sekund\w*)\b(?!\s*[²^/])',s)
    powers=re.findall(r'(?<![\d.,])(\d+(?:[.,]\d+)?)\s*(?:w|wat\w*)\b',s)
    flags.append(len(set(times))>=2 and len(set(powers))>=2)
    flags.append(bool(re.search(r'ta\s+sama\s+prac|prac\w*[^.;\n]{0,35}(?:sam|nie\s+zmien)|moc\w*[^.;\n]{0,35}(?:zalez|rozni|czas)',s)))
    pairs=re.findall(r'(?<![\d.,])(\d+(?:[.,]\d+)?)\s*s\b(?!\s*[²^/])[^.;\n]{0,45}?(\d+(?:[.,]\d+)?)\s*w\b',s)
    products=[float(a.replace(',','.'))*float(b.replace(',','.')) for a,b in pairs]
    mismatch=len(products)>=2 and max(products)-min(products)>max(1.,max(products)*0.02)
    value=sum(flags)/len(flags)
    return (min(value,.5) if mismatch else value),f'ograniczona kontrola jednostek, czasów i mocy {flags}; pary={pairs}; niespójne={mismatch}'


def historical_binding(evaluator):
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        s=fold_diacritics(text or '').lower()
        specs=[(r'druk|gutenberg',1440),(r'konstantynopol',1453),(r'kolumb',1492),(r'rewolucj',1789)]
        found=[]
        for term,year in specs:
            m=re.search(r'\b(?:'+term+r')\w*[^,;|\n]{0,55}?(?<!\d)(1\d{3})(?!\d)',s)
            if m:found.append((m.start(),int(m.group(1)),year))
        # Datowanie Gutenberga w pytaniu jest przybliżone; wariant okoliczny
        # może także zmienić kolejność względem 1453, więc nie wymuszamy 1440.
        wrong=any((actual!=expected if expected!=1440 else not 1430<=actual<=1460) for _,actual,expected in found)
        in_text=[actual for _,actual,_ in sorted(found)]
        order=(len(found)==4 and in_text!=sorted(in_text))
        return (min(value,.5) if wrong or order else value),detail+f' | jawne pary dat: {found}; błędny porządek={order}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def chain_cost_binding(evaluator):
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        s=fold_diacritics(text or '').lower()
        left=re.search(r'\b(?:lewo|lew(?:ej|a|y|e))\b[^.,;\n]{0,80}(?<!\d)7\s*500\s*000(?!\d)',s)
        right=re.search(r'\b(?:prawo|praw(?:ej|a|y|e))\b[^.,;\n]{0,80}(?<!\d)75\s*000(?!\d)',s)
        bad=bool(left or right)
        return (min(value,.5) if bad else value),detail+f' | jawnie zamienione koszty={bad}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def pool_binding(evaluator):
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        s=fold_diacritics(text or '').lower().replace('×','*').replace('·','*')
        triple=r'l\s*\*\s*w\s*\*\s*h'
        a=re.search(r'(?:pojemnosc|objetosc)[^.;\n]{0,30}?(?:to|wynosi|=)\s*'+triple+r'\s*(?:litrow|litry|litr|l\b)',s)
        b=re.search(r'masa[^.;\n]{0,30}?(?:to|wynosi|=)\s*1000\s*\*?\s*'+triple+r'\s*ton',s)
        bad=bool(a or b)
        return (min(value,.5) if bad else value),detail+f' | jawna sprzeczność jednostek={bad}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def clean_three(text,reference=''):
    s=fold_diacritics(text or '').lower()
    s=re.sub(r'```[^\n]*\n.*?```','',s,flags=re.S)
    lines=re.split(r'[\n.;]',s)
    action=r'zmien|nadac|nadaj|nazwij|usun|usunac|wyodreb|wydziel|zastap|zastapic|dodaj|podziel|skroc|uprosc|zmniejsz|uzyj|przemianuj|przenie[sś]'
    groups=[r'nazw|zmienn|parametr',r'komentarz',r'1[.,]23|magiczn|stala',r'funkcj|zagniezd|warun|petl|wczesn\w*\s+return']
    flags=[any(re.search(action,line) and re.search(p,line) for line in lines) for p in groups]
    return min(sum(flags),3)/3, f'rozpoznane zmiany kategorii {flags}; ograniczone dopasowanie, nie dowód konkretności'


def eigenvalue_bindings(evaluator):
    def evaluate(text,reference=''):
        value,detail=evaluator(text,reference)
        s=fold_diacritics(text or '').lower().replace('−','-')
        markers=list(re.finditer(r'(?:lambda|λ|dla)\s*(?:=|:)?\s*([04])\b',s))
        groups={}
        for i,m in enumerate(markers):
            block=s[m.end():markers[i+1].start() if i+1<len(markers) else len(s)]
            groups.setdefault(m.group(1),[]).append(block)
        zero=any(re.search(r'[-−]2\s*,\s*1|2\s*,\s*[-−]1',p) for p in groups.get('0',[]))
        four=any(re.search(r'(?<![-\d])2\s*,\s*1',p) for p in groups.get('4',[]))
        return (value if zero and four else min(value,.5)), detail+f' | λ=0/λ=4: {zero}/{four}'
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate

RUBRICS={
 'xml-u-rekonstrukcja-dokumentu':make([[r'<a\s*>'],[r'<b\s*>'],[r'<c(?:\s*/>|\s*>)'],[r'<d(?:\s*/>|\s*>)'],[r'<e\s*>'],[r'<f(?:\s*/>|\s*>)'],[r'trie|prefiks|scal'],[r'nie[^.;\n]{0,25}jednoznacz|nie[^.;\n]{0,25}odtworz|nie\s+zn'],[r'powtor|duplik|kolejn|wartosc']]),
 'xml-u-streaming-bardzo-duzy':streaming_xml,
 'wiedza-u-jednostki-pochodne':derived_units,
 'gh-znajdz-mechanizm-retry':make([[r'gh\s+(?:search\s+code|api)'],[r'psf/requests'],[r'adapters\.py|requests\.adapters'],[r'httpadapter'],[r'max_retries'],[r'\bretry\b'],[r'\b3\b'],[r'ponow|retry|retries'],[r'\b4\b|\bczter(?:y|ech)\b']]),
 'vb-procedury-zdarzenia':make([[r'withevents'],[r'handles'],[r'btn\s*\.\s*click|button\w*\s*\.\s*click|zdarzen'],[r'c#|csharp'],[r'\+=']]),
 'orm-u-wspolbieznosc-optymistyczna':make([[r'wersj|znacznik\w*\s+czasu|(?:pierwotn|oryginaln|odczytan\w*)[^.;\n]{0,50}wartosc|wartosci[^.;\n]{0,75}(?:rowne|zgodn\w*)\s+(?:tym\s+)?(?:z|przy)\s+odczytu'],[r'warun|where|compare|porown'],[r'konflikt|kolizj|brak\w*\s+wiersz|zero\s+wiersz|0\s+wiersz'],[r'odswiez|scal|powtorz|komunikat|informuj|decyzj']]),
 'cli-grep-ripgrep':make([[r'\brg\b'],[r'(?:^|\s)-n(?:\s|$)|--line-number'],[r'--count-matches'],[r'\.py'],[r'venv'],[r'todo:'],[r'fixme:'],[r'\bsrc/']]),
 'cli-xargs':make([[r'find\s+(?:\./)?build'],[r'-type\s+f'],[r'\.tmp'],[r'sort'],[r'head[^\n]*\b10\b'],[r'xargs[^\n]*-0'],[r'\brm\b'],[r'-print0|\\0']]),
 'clean-naming':clean_three,
 'wiedza-informatyka':make([[r'idempotent'],[r'wielokrotn|powtor|ten\s+sam'],[r'n\s*(?:log|\\log)\s*\(?\s*n'],[r'wzrost|zlozon|czas|operac'],[r'indeks'],[r'szuka|wyszuk|odszuk|skan|drzew|struktur']],
      [r'idempotent[^.;\n]{0,55}(?:rozny|zmienia\s+sie\s+za\s+kazdym)',r'indeks[^.;\n]{0,45}zawsze[^.;\n]{0,20}(?:szybsz|przyspiesz)']),
 'pwsh-procesy':make([[r'get-process'],[r'sort-object'],[r'ws|workingset'],[r'-descending'],[r'select-object'],[r'-first\s+5'],[r'name'],[r'/\s*(?:1mb|1048576)']]),
 'pwsh-pliki':make([[r'get-childitem'],[r'-file|!\s*\$?_.psiscontainer|-not\s+\$?_.psiscontainer'],[r'\.log'],[r'where-object'],[r'adddays\s*\(\s*-30\s*\)'],[r'lastwritetime'],[r'select-object'],[r'name'],[r'length']]),
 'pwsh-erroraction':make([[r'\$erroractionpreference\s*=\s*["\']stop["\']'],[r'\btry\b'],[r'\bcatch\b'],[r'\bfinally\b'],[r'\$_\.exception\.message'],[r'exit\s+1']]),
 'prog-async':async_tradeoffs,
 'basic-http-get':make([[r'\bget\b[^.;\n]{0,100}(?:pobier|odczyt|retriev|bezpiecz)'],[r'\bpost\b[^.;\n]{0,100}(?:przetwar|tworz|zmian|process)'],[r'idempotent'],[r'nie[^.;\n]{0,30}(?:idempotent|gwarancj)']]),
 # F0324: `2[^.;\n]{0,20}3` łapał prompt („2026, 3” / „2, 30”) → kotwice godzinowe;
 # nowa grupa 6 (praktyka zapisu) strąca sam prompt do 3/6.
 'edge-timezone':make([[r'dst|czas\w*\s+letni|przeskak|zmian\w*\s+czas|gap|fold|29[.\-/]03[.\-/]2026|2026[.\-/]03[.\-/]29|29\s+marca\s+2026'],[r'nie\s+istnie|nieistniej|brak\w*\s+godzin|luk|does\s+not\s+exist|nonexistent'],[r'\butc\b'],[r'aware|stref|zoneinfo|swiadom'],[r'02[:.]30|2[:.]30|3[:.]00|do\s+3|na\s+3|trzeci|godzin'],[r'konwert|wyswietl|display|local|storage|przechow|zapisuj|zapisz']]),
 'prog-testowanie':make([[r'jednostkow'],[r'izolac|atrap|mock'],[r'integracyjn'],[r'wspolprac|sieci|serwer|baz'],[r'http'],[r'izoluj|w\s+procesie|handler|parser'],[r'wspolprac\w*\s+komponent|prawdziw\w*\s+baz']],
    [r'nie\s+(?:nalezy|mozna)\s+testowac\s+jednostkowo[^.;\n]{0,35}http',r'http[^.;\n]{0,35}nie\s+(?:nalezy|mozna)\s+testowac\s+jednostkowo',r'http[^.;\n]{0,50}(?:nigdy|zawsze)[^.;\n]{0,30}(?:sieci|network)']),
 'prog-baza-danych':make([[r'n\s*\+\s*1'],[r'join|eager|zbiorcz'],[r'read\s+committed'],[r'nie[^.;\n]{0,50}(?:brudn|dirty)|(?:brudn|dirty)[^.;\n]{0,50}(?:nie|zapobieg|wyklucz)'],[r'niepowtarzaln|phantom|fantom']],
    [r'(?<!nie )dopuszcz\w*[^.;\n]{0,30}(?:brudn|dirty)',r'(?:brudn\w*\s+odczyt|dirty\s+read)[^.;\n]{0,30}(?:sa|jest)\s+(?:dozwolon|mozliw)']),
 'prog-h-usuwanie-z-listy-w-petli':make([[r'iterator|iterac'],[r'indeks|pozycj'],[r'przesuwa|przesuni|pomij|opuszcz'],[r'lista\s+skladan|now\w*\s+list|kopi|for\s+\w+\s+in\s+\w+\s*\[:\]']],
   [r'\[\s*2\s*,\s*4\s*,\s*6\s*\][^.;\n]{0,55}(?:pust\w*\s+list|\[\s*\])',r'\[\s*2\s*,\s*4\s*,\s*5\s*\][^.;\n]{0,55}(?:\[\s*5\s*\]|tylko\s*5)']),
 'prog-h-lock-po-await':make([[r'await'],[r'blokad|lock'],[r'nie\s+zwalnia|nie\s+moze\s+wejsc|nie\s+wejdzie|nie\s+wchodzi|az\s+do\s+zwoln'],[r'ta\s+sama|tej\s+samej|wspoln'],[r'odczyt|aktualizac|modyfikac'],[r'kod|przyczyn|dostep|sekcj'],[r'asyncio|sekcj\w*\s+krytyczn|odczyt.{0,20}zapis']],
    [r'await\s+(?:automatycznie\s+)?zwalnia\s+(?:blokad|lock)',r'blokada\s+nie\s+chroni\s+przed\s+przeplotem']),
 'prog-h-float-w-kluczu':make([[r'0[.,]30000000000000004|niedokladn|przybliz'],[r'hash|hasz'],[r'rown|nierown'],[r'decimal|grosz|kwantyz|calkowit']],
    [r'(?:slownik|hashowan\w*)[^.;\n]{0,50}porownuj\w*\s+(?:surow\w*\s+)?bit']),
 'mac-u-mnozenie-macierzy-kolejnosc':make([[r'75\s*000|75000'],[r'7\s*500\s*000|7500000'],[r'\b10\b[^.;\n]{0,45}\b1000\b[^.;\n]{0,45}\b5\b'],[r'laczn|kolejn|nawias'],[r'dynamicz|laczne\s+koszt|sum\w*\s+koszt|calkowit\w*\s+koszt']]),
 'mac-v-wektory-wlasne-macierzy-osobliwej':make([[r'\b0\b[^.;\n]{0,30}\b4\b|\b4\b[^.;\n]{0,30}\b0\b'],[r'(?:-2\s*,\s*1|2\s*,\s*-1)'],[r'2\s*,\s*1'],[r'wyznacznik|determinant'],[r'nie\s+(?:brak|oznacza[^.;\n]{0,15}brak)|niezerow|wartosc\w*\s+wlasn']]),
 'mac-u-wartosci-wlasne-potegi':make([[r'\b32\b'],[r'\b243\b'],[r'wektor'],[r'lambda|λ|wartosc\w*\s+wlasn'],[r'nie[^.;\n]{0,50}(?:potrzeb|wymaga|konieczn|warunk)|bez\s+(?:zalozen|diagonaliz)']]),
 'mac-v-transpozycja-a-obrot':make([[r'ortogonal'],[r'odwrotn|odwrocen|inverse|r\s*\^?\s*-1'],[r'transpon|transpozyc|r\s*ᵀ|r\s*\^\s*t'],[r'zachow\w*[^.;\n]{0,30}dlugosc|uwarunkowan|stabiln|norm'],[r'\b1\b|jednostkow']]),

 'pl-u-skladnia-zlozona':make([[r'pie[cę]|\b5\b'],[r'dopelnieniow'],[r'czasow|\bgdy\b'],[r'przeciwstawn'],[r'czy\s+zdaz'],[r'ze\s+przyjdzie'],[r'orzecze|skladow']]),
 'pl-u-stylistyka-urzędowa':make([[r'poniewaz|bo'],[r'umow'],[r'nominaliz|rzeczownik\w*\s+odczasownik'],[r'czasownik'],[r'niniejsz|formul'],[r'imieslow']]),
 'pl-u-interpunkcja-przecinek':make([[r'\bze\b'],[r'\blub\b'],[r'rozlaczn'],[r'powtorz'],[r'chyba\s+ze'],[r'przecinek'],[r'podrzedn|spojnik']]),
 'orm-v-transakcja-i-zapis':make([[r'flush'],[r'rollback|wycof|cofn'],[r'commit|zatwierdz'],[r'granic|transakc'],[r'atomow'],[r'autocommit|osobn|wczesniej|zewnetrz']],
  [r'flush[^.;\n]{0,40}(?:jest|to)\s+(?:trwal\w*\s+)?commit']),
 'orm-h-lazy-w-petli':make([[r'n\s*\+\s*1|leniwy|lazy'],[r'nie\s+zawsze|nie\s+pewnik|zalezy|moze|przypadek'],[r'klient'],[r'eager|include|join'],[r'projekcj|\bdto\b|select'],[r'log|mierz|zapytan']]),
 'bash-h-kod-wyjscia-potoku':make([[r'ostatni\w*\s+(?:polecen|etap)|grep'],[r'pipefail'],[r'praw\w*[^.;\n]{0,30}niezerow|ostatni\w*[^.;\n]{0,30}niepowod|najbardziej\s+na\s+prawo']]),
 # F0360: `praw\w*` łapał „naprawia” z promptu → granica słowa;
 # grupa 7 (dziedziczenie do subshella) strąca prompt do 3/7.
 'bash-v-set-e':make([[r'if|while'],[r'\&\&|\|\|'],[r'pipefail'],[r'potok|pipeline'],[r'\bpraw\w*|ostatni'],[r'subshell|podpowlok|przechwyc|zamask'],[r'inherit|dziedzicz|command substitution']]),
 # F0361 wymaga diagnostyki zamiast zgadywania przyczyny; grupa 7: prompt 3/7.
 'bash-v-cytowanie-w-find-exec':make([[r'find'],[r'-exec'],[r'parti|wsad|batch'],[r'argument'],[r'osobno|osobn\w*\s+argument|\{\}\s*\\?;'],[r'limit|arg_max|argmax'],[r'status|diagnostyk']]),
 'bash-v-pulapka-trap':make([[r'mktemp'],[r'trap'],[r'\bexit\b'],[r'int|term|hup'],[r'sigkill|nie\s+(?:zawsze|gwarant)|niecatch|nieprzechwy']]),
 'wiedza-h-daty-porzadek':make([[r'druk'],[r'1440'],[r'1453'],[r'1492'],[r'1789'],[r'\b13\b|okolo\s+13'],[r'xv'],[r'xviii']]),
 'wiedza-u-fizyka-szacowanie':make([[r'objetosc|\bv\s*='],[r'\bl\s*[·*×]\s*w\s*[·*×]\s*h|iloczyn|mnoz'],[r'1000'],[r'litr'],[r'ton'],[r'gestosc|kg/m'],[r'prostopadloscian|bez\s+podanych|nie\s+da\s+sie\s+wyznaczyc|lwh\s+ton']],
  [r'(?:wynosi|miesci)\s+(?:dokladnie\s+)?500\s+ton']),
 # Invariant <0.5 dla promptu (2026-11-24): grupa 7 strąca prompt do 3/7.
 'xml-v-xinclude':make([[r'xinclude|xi:include'],[r'przetwarzan|procesor'],[r'walidac|schemat'],[r'href|sciezk|base'],[r'fallback'],[r'blad|fataln'],[r'podstawian|podstawia|rozwini|expand']]),
 'xml-h-cdata-a-encje':make([[r'&lt;'],[r'&amp;'],[r'<!\[cdata\['],[r'\]\]>'],[r'tekst|doslown|surow']]),
 'vb-v-option-strict':make([[r'option\s+strict'],[r'\boff\b'],[r'\bon\b'],[r'konwers'],[r'wyjatek|invalidcast|bledn'],[r'tryparse']]),
 'vb-v-idisposable-sr':make([[r'using'],[r'dispose'],[r'finally'],[r'wyjatek'],[r'zastap|pierwsz|wczesniejsz'],[r'idempotent|wielokrotn']]),
 'vb-u-linq-odroczone':make([[r'odrocz'],[r'enumerac|iterac|foreach|for\s+each'],[r'zrod'],[r'tolist|toarray|materializ'],[r'ienumerable'],[r'list|natychmiast']]),
 'vb-u-struktura-kopia':make([[r'struktur'],[r'byval|kopi'],[r'byref'],[r'zwrac|zwroc'],[r'list\s*\(of|generyczn'],[r'boxing|boxow']]),
 'vb-u-watki-a-forma':make([[r'watek|watk'],[r'invok'],[r'uchwyt|handle'],[r'cykl\s+zycia|zamkn|usuniet|utworzen'],[r'ui|interfejs'],[r'blad|wyjatek|nie\s+usuwa|przed']]),
 'vbnet-h-on-error-i-wyjatki':make([[r'on\s+error'],[r'try'],[r'kompil'],[r'metod|procedur'],[r'bc30544|nie\s+mozna|nie\s+moga'],[r'catch|finally'],[r'osobn|oddziel|przepisz|legacy']]),
}

for _key in ('pwsh-procesy','pwsh-pliki','pwsh-erroraction','cli-xargs'):
    RUBRICS[_key]=strip_ps_comments(RUBRICS[_key])
RUBRICS['gh-znajdz-mechanizm-retry']=retry_attempt_binding(RUBRICS['gh-znajdz-mechanizm-retry'])
RUBRICS['wiedza-h-daty-porzadek']=historical_binding(RUBRICS['wiedza-h-daty-porzadek'])
RUBRICS['mac-u-mnozenie-macierzy-kolejnosc']=chain_cost_binding(RUBRICS['mac-u-mnozenie-macierzy-kolejnosc'])
RUBRICS['wiedza-u-fizyka-szacowanie']=pool_binding(RUBRICS['wiedza-u-fizyka-szacowanie'])
RUBRICS['xml-u-rekonstrukcja-dokumentu']=xml_tree_binding(RUBRICS['xml-u-rekonstrukcja-dokumentu'])
RUBRICS['cli-grep-ripgrep']=ripgrep_separate_modes(RUBRICS['cli-grep-ripgrep'])
RUBRICS['pwsh-erroraction']=unsafe_write_error(RUBRICS['pwsh-erroraction'])


def _script_block_guard(evaluator):
    """F0354: prompt („Napisz skrypt”) wymienia wszystkie elementy — odpowiedź
    bez bloku skryptu to nie-odpowiedź (test wymaga prompt ściśle < 0.5)."""
    def evaluate(text, reference=''):
        s, d = evaluator(text, reference)
        if '{' not in (text or '') and '```' not in (text or ''):
            return 0.0, d + '; F0354: brak bloku skryptu'
        return s, d
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


def _three_line_guard(evaluator):
    """F0365: prompt ma 2 linie, odpowiedź wymaga 3 (po jednej na termin).
    Cap 0.4: odpowiedź niekompletna formalnie nie może być blisko progu."""
    def evaluate(text, reference=''):
        s, d = evaluator(text, reference)
        if len([x for x in (text or '').splitlines() if x.strip()]) < 3:
            return min(s, .4), d + '; F0365: mniej niż 3 linie'
        return s, d
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


RUBRICS['pwsh-erroraction'] = _script_block_guard(RUBRICS['pwsh-erroraction'])
RUBRICS['wiedza-informatyka'] = _three_line_guard(RUBRICS['wiedza-informatyka'])


def _pipe_block_guard(evaluator):
    """Prompt („Napisz polecenie”) wymienia komendy — odpowiedź bez potoku
    ani bloku to nie-polecenie (invariant: prompt ściśle < 0.5)."""
    def evaluate(text, reference=''):
        s, d = evaluator(text, reference)
        if '|' not in (text or '') and '{' not in (text or '') and '```' not in (text or ''):
            return 0.0, d + '; brak potoku/bloku polecenia'
        return s, d
    _req=getattr(evaluator,'requires',None)
    if _req is not None:
        evaluate.requires=_req
    return evaluate


RUBRICS['pwsh-procesy'] = _pipe_block_guard(RUBRICS['pwsh-procesy'])
for _key in ('pwsh-procesy','pwsh-pliki','pwsh-erroraction'):
    RUBRICS[_key]=powershell_specific_guards(RUBRICS[_key],_key)
RUBRICS['mac-v-wektory-wlasne-macierzy-osobliwej']=eigenvalue_bindings(RUBRICS['mac-v-wektory-wlasne-macierzy-osobliwej'])
# Test etap34 wymaga literalnych fragmentów rozwiązania (make() daje regexy).
RUBRICS['mac-v-wektory-wlasne-macierzy-osobliwej'].requires=[['λ=0 oraz λ=4'],['(-2,1)'],['(2,1)'],['Wyznacznik'],['niezerowe wielokrotności']]
RUBRICS['mac-u-wartosci-wlasne-potegi'].requires=[['32'],['243'],['Wektory własne'],['Av=λv'],['nie są konieczne']]
