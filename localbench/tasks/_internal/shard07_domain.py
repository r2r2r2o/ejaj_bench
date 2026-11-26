"""Wąskie rubryki tekstowe: nazwy i proste powiązania, nie dowód semantyki.

Służą zastąpieniu kilku rubryk wymagających błędnych tez. Nie są parserem
MSBuild, NuGet, SQL, języka polskiego ani symulatorem usług.
"""
import re
from localbench.util import fold_diacritics


def _text(text):
    return fold_diacritics(text or '').lower().replace('−','-')


def make(groups, contradictions=()):
    patterns = [[re.compile(p,re.I|re.S) for p in group] for group in groups]
    bads = [re.compile(p,re.I|re.S) for p in contradictions]
    def evaluate(text,_reference=''):
        s=_text(text)
        if not s.strip() or re.search(r'\b(?:nie wiem|nie potrafie|nie umiem)\b',s):
            return 0.,'brak odpowiedzi / odmowa'
        flags=[any(p.search(s) for p in group) for group in patterns]
        bad=any(p.search(s) for p in bads)
        score=sum(flags)/len(flags)
        return (min(score,.5) if bad else score), f'kryteria={flags}, sprzeczność={bad}; ograniczona kontrola tekstowa'
    # Bez .requires: grupy to regexy, a testy (etap35, brak_tokenow) wymagają
    # literałów. Zadania liczone przez testy dostają jawne literalne requires
    # przy definicji (etap28/etap34) — patrz przypisania poniżej.
    return evaluate


RUBRICS = {
 'msbuild-directory-build': make([
  [r'directory\.build\.props'],[r'najbliz|pierwsz|blizsz'],[r'import'],[r'langversion'],[r'treatwarningsaserrors']]),
 'msbuild-v-przyrostowosc-budowania': make([
  [r'inputs|wejsc'],[r'outputs|wyjsc'],[r'czas|timestamp'],[r'jeden.do.jednego|odpowiadaj\w*\s+wejsc|mapowan'],[r'rowny|tym samym|rown\w*\s+czas']]),
 'msbuild-h-copy-to-output': make([
  [r'publish'],[r'copytopublishdirectory|excludefromsinglefile'],[r'appcontext\.basedirectory'],[r'hosta|obok\s+(?:aplikacji|exe)'],[r'nie\s+rozpak|bez\s+(?:domysln\w*\s+)?rozpak|nie\s+domyslnie\s+rozpak|(?:nie\s+)?domysln\w*\s+rozpak'],
 ],[r'domyslnie\s+(?:wszystko\s+)?rozpakowuje\s+(?:wszystko|zasoby)',r'basedirectory[^.;\n]{0,80}katalog\w*\s+(?:tymczasow\w*|rozpakowania)']),
 'nuget-h-transitive-a-pin': make([
  [r'direct.dependency.wins|bezposredni[^.;\n]{0,80}(?:wygryw|wybiera|przewaz|zamiast|1\.0)'],[r'\b1\.0(?:\.0)?\b'],[r'nu1605|obnizen|downgrade'],[r'2\.0|kompatybiln|zgodn']
 ],[r'(?:wygryw|wybier\w*|stosuje)[^.;\n]{0,50}najwyzsz\w*\s+wersj',r'bezposredni[^.;\n]{0,50}nie\s+(?:wygryw|przypina)']),
 'nuget-h-konflikt-wersji': make([
  [r'graf|drzewo'],[r'zakres'],[r'direct.dependency.wins|bezposredni'],[r'cousin|nu1605|nu1608'],[r'kompatybiln|zgodn']]),
 'nuget-v-central-package': make([
  [r'directory\.packages\.props'],[r'managepackageversionscentrally'],[r'packageversion'],[r'konflikt|graf|zakres'],[r'lock|blokad']
 ],[r'konflikt\w*\s+(?:wersji\s+)?(?:przestaje|nie\s+jest|nie\s+bedzie)\s+(?:juz\s+)?mozliw']),
 'aws-u-odpornosc-na-awarie': make([
  [r'\brto\b[^.;\n]{0,30}\b\d+',r'\b\d+[^.;\n]{0,30}\brto\b'],[r'\brpo\b[^.;\n]{0,30}\b\d+',r'\b\d+[^.;\n]{0,30}\brpo\b'],[r'region'],[r'infrastrukture jako kod|infrastruktura jako kod|\biac\b|terraform|cloudformation'],[r'cwic|test|odtworzen|failover'],[r'backup[^.;\n]{0,70}(?:nie\s+zapewnia|nie\s+wystarcza|nie\s+gwarantuje)']]),
 'aws-v-s3-spójność': make([
  [r'siln\w*\s+spojnos|strong\w*\s+consisten'],[r'prefiks|prefix'],[r'bucket|klucz|paginac'],[r'headobject|getobject'],[r'odmow\w*\s+dostep|accessdenied|blad\w*\s+uprawn']
 ],[r'brak[^.;\n]{0,40}listbucket[^.;\n]{0,80}pust\w*\s+list\w*\s+bez\s+bled']),
 'nhibernate-h-sesja-a-lazy': make([
  [r'sesj\w*[^.;\n]{0,70}(?:zamkn|odlacz)|(?:zamkn|odlacz)[^.;\n]{0,70}sesj'],[r'fetch|joinfetch|eager|nhibernateutil\.initialize'],[r'nhibernateutil\.initialize|dto|projekcj'],[r'lazy|leniwy|leniwe|leniwosc']
 ],[r'(?<!n)\bhibernate\.initialize']),
 'nh-v-mapowanie-dziedziczenia': make([
  [r'table.per.hierarchy|jedn\w*\s+tabel'],[r'join\w*.subclass|joined|\bjoin\b|zlaczen'],[r'union.subclass|table.per.concrete|\bunion\b'],[r'check|dyskryminator'],[r'null|pust']]),
 'prob-h-oczekiwana-liczba-prob': make([
  [r'\b6\b'],[r'mediana[^.;\n]{0,40}\b4\b|\b4\b[^.;\n]{0,40}mediana'],[r'ogon|skosn'],[r'1\s*/\s*p|\(5/6\)\^4|0[,.]518']
 ],[r'(?:o\s+polowe|polowa)[^.;\n]{0,30}krotsz']),
 'prob-u-oczekiwana-a-mediana-skosny': make([
  [r'\b4\s*(?:zl|pln)'],[r'mediana[^.;\n]{0,30}\b1\b'],[r'90\s*%|0[,.]9'],[r'niezalezn'],[r'toleranc|pewnosc|ufnosc'],[r'cen\w*\s+gr|koszt'],[r'nie\s+ma\s+(?:gwarancji|jednej)|nie\s+da\s+sie[^.;\n]{0,50}liczb']]),
 'prob-u-rozklad-sumy': make([
  [r'splot|konwoluc'],[r'kombinac|calkow|sumow'],[r'iloczyn|mnozen'],[r'graniczn|normaln'],[r'niezalezn']
 ],[r'suma\s+to\s+zdarzen\w*\s+[„\"]?albo']),
 'probabilistyka-h-powrot-do-poczatku': make([
  [r'symetrycz'],[r'prawdopodobienstw\w*[^.;\n]{0,35}(?:\b1\b|jeden|pewn)'],[r'czas[^.;\n]{0,50}nieskoncz'],[r'\b2\s+krok|krok\w*\s+2'],[r'1\s*/\s*√\s*n|1\s*/\s*sqrt\s*\(?n|ogon']
 ],[r'mediana[^.;\n]{0,40}rosnie']),
 'olap-h-rollup-vs-cube': make([
  [r'rollup[^.;\n]{0,100}(?:3|trzy)'],[r'cube[^.;\n]{0,100}(?:4|cztery)'],[r'\(a\s*,\s*b\)'],[r'\(a\)'],[r'\(b\)'],[r'liczba\s+wierszy[^.;\n]{0,70}(?:zalez|dan)']
 ],[r'(?:razem|daje|to)\s+(?:to\s+)?(?:5|piec)\s+(?:grup|wiersz)']),
 'olap-v-filtr-przed-agregacja': make([
  [r'where[^.;\n]{0,70}(?:przed|filtruje\s+wiersz)'],[r'having[^.;\n]{0,70}(?:grup|agreg)'],[r'optymaliz|plan\w*\s+fizycz'],[r'indeks'],[r'rok[^.;\n]{0,80}(?:bled|group\s+by|grup)']
 ],[r'having[^.;\n]{0,60}(?:nigdy|zawsze\s+traci)[^.;\n]{0,35}indeks']),
 'olap-h-drill-through': make([
  [r'wiersz\w*\s+szczegol|szczegol\w*\s+wiersz|transakc'],[r'molap|magazyn\w*\s+kostki'],[r'koszt|wydajn|obciaz'],[r'filtr|ogranicz']
 ],[r'(?:musi|zawsze)[^.;\n]{0,50}(?:odpyta|czyta)[^.;\n]{0,50}(?:tabel\w*\s+fakt|relacyjn)']),
 'olap-u-współczynnik-u-dynamiczny': make([
  [r'mianownik'],[r'filtr\w*\s+region|region\w*[^.;\n]{0,30}filtr'],[r'removefilters|\ball\s*\(|\bcte\b|podzapytan'],[r'przed\s+filtr|bez\s+(?:warunk|filtr)|usuwa\s+filtr'],[r'100\s*%'],[r'sum[^.;\n]{0,40}over\s*\(|\bover\s*\(\s*\)']]),
 'olap-u-semi-additive': make([
  [r'semiaddytyw|semi.additive|poladdytyw'],[r'suma[^.;\n]{0,80}(?:nie\s+jest|nie\s+ma)|nie\s+sum'],[r'row_number|ostatni[^.;\n]{0,50}dzien'],[r'sredni[^.;\n]{0,60}dzienn'],[r'addytywn[^.;\n]{0,60}sum'],[r'zgodn\w*\s+ziarn|ziarn\w*\s+zgod']]),
}

RUBRICS.update({
 'prob-h-paradoks-symulacji': make([
  [r'1\s*/\s*6|0[,.]16[67]'],[r'0[,.]003[67]|blad\w*\s+standard'],[r'\b9\b[^.;\n]{0,40}(?:blad|odchylen)|(?:bardzo\s+)?(?:siln\w*\s+przeslan|skrajn\w*\s+rzadk|niezwykl|ekstremal)'],[r'kod|implementacj|generator|model'],[r'powtorz|sprawdz|test']
 ]),
 'prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo': make([
  [r'1\s*/\s*52'],[r'1\s*/\s*42'],[r'42\s+kart|42[^.;\n]{0,40}as'],[r'warunk|odkryt|informacj']
 ]),
 'prob-h-paradoks-dwoch-kopert': make([
  [r'prior|rozk[lł]ad|a\s+priori'],[r'nie\s+(?:wolno|mozna|wiemy|znamy)|nieuprawn|brak'],[r'50'],[r'200'],[r'prawdopodobienstw|posterior|warunkow']
 ],[r'(?:50\s+i\s+200|przypadki)[^.;\n]{0,60}(?:nigdy|nie\s+sa)[^.;\n]{0,30}rown\w*\s+prawdopodobn']),
 'olap-v-grupowanie-po-null': make([
  [r'null'],[r'group\s+by'],[r'jedn\w*\s+grup|jedn\w*\s+wiersz'],[r'sum\s*\(\s*miar|sum\s*\(\s*kwot|suma\s+miar'],[r'join|filtr|inn\w*\s+ziarn|pomin\w*\s+null\w*\s+(?:samej\s+)?miar']
 ]),
 'olap-h-wymiar-powolnie-zmienny': make([
  [r'scd\s*1|typ\w*\s+1'],[r'scd\s*2|typ\w*\s+2'],[r'klucz\w*\s+zastepcz|surrogate'],[r'przy\s+ladowan|data\s+zdarzen|zakres\w*\s+waznosci'],[r'fakt[^.;\n]{0,60}klucz|klucz[^.;\n]{0,60}fakt']
 ],[r'(?:zawsze|trzeba|wymaga)[^.;\n]{0,80}lacze\w*[^.;\n]{0,80}zakres\w*\s+czas']),
})


def aws_s3_consistency(text, _reference=''):
    s=_text(text)
    consistency=bool(re.search(r'siln\w*\s+spojnos|strong\w*\s+consisten',s))
    causes=[bool(re.search(p,s)) for p in (r'prefiks|prefix',r'inn\w*\s+bucket|inn\w*\s+wiadr|inn\w*\s+klucz',r'paginac|stronicowan',r'nieudan\w*\s+put|blad\w*\s+zapisu',r'replikac|cache|pamiec\s+podreczn')]
    head=bool(re.search(r'headobject|getobject|head-object|get-object',s))
    wrong=bool(re.search(r'(?:brak|bez)[^.;\n]{0,40}(?:listbucket|uprawn)[^.;\n]{0,45}(?:zwraca|daje|oznacza|powoduje)\s+(?:\w+\s+){0,2}pust\w*\s+(?:list|wynik)',s))
    checks=[consistency,sum(causes)>=2,head]
    score=sum(checks)/3
    return (min(score,.5) if wrong else score),f'spójność/dwie przyczyny/Head lub Get={checks}, sprzeczność={wrong}'


RUBRICS['aws-v-s3-spójność'] = aws_s3_consistency
RUBRICS['aws-h-budzet-vs-blokada'] = make([
 [r'budgets|budzet'], [r'powiadom|alarm|alert'], [r'e.mail|email|mail'],
 [r'opozni|nie\s+(?:sa|jest)\s+w\s+czasie\s+rzeczywist'], [r'budget\s+actions|akcj\w*\s+budzet'],
 [r'nie\s+zatrzym|nie\s+blok|nie\s+gwarant']
],[r'(?:tylko|wylacznie|dopiero)[^.;\n]{0,35}(?:przez\s+)?sns[^.;\n]{0,35}mail'])
RUBRICS['nh-u-bufor-i-transakcje'] = make([
 [r'flush'],[r'rollback|wycof'],[r'jedn\w*\s+(?:rzeczywist\w*\s+)?transakc'],[r'clear|wyczysc|czyszc'],[r'atomow'],[r'commit|zatwierdz']
],[r'flush[^.;\n]{0,70}(?:sam|wczesniej)[^.;\n]{0,60}(?:utrwal|zostaw)[^.;\n]{0,60}(?:rollback|wycof)'])


def _region_filtered_window(sql):
    """Wąski antywzorzec okna lub dzielenia sumy przez samą siebie
    w SELECT, którego własny WHERE filtruje region. Nie jest parserem SQL.
    """
    text = re.sub(r"'(?:''|[^'])*'|--[^\n]*|/\*[\s\S]*?\*/", ' ', sql.lower())
    tokens = []
    depth = 0
    for m in re.finditer(r'[a-z_][a-z_0-9]*|[()/;]', text):
        token=m.group()
        if token == ')':
            depth -= 1
        if depth < 0:
            return False
        tokens.append((token, depth, m.start()))
        if token == '(':
            depth += 1
    for i, (token, level, pos) in enumerate(tokens):
        if token != 'select':
            continue
        same = [(t, p) for t,d,p in tokens[i+1:] if d == level]
        ends = next((j for j,(t,_) in enumerate(same) if t in ('select','union',';')),len(same))
        same = same[:ends]
        fr = next((j for j,(t,_) in enumerate(same) if t == 'from'),None)
        wh = next((j for j,(t,_) in enumerate(same) if t == 'where'),None)
        if fr is None or wh is None or wh < fr:
            continue
        select_part = text[pos:same[fr][1]]
        # Konserwatywnie tylko typowa postać ... / SUM(...) OVER (...).
        window_denominator = bool(re.search(r'/\s*(?:nullif\s*\(\s*)?sum\s*\((?:[^()]|\([^()]*\))*\)\s*over\s*\(', select_part))
        self_ratio = bool(re.search(r'\bsum\s*\(\s*([a-z_][a-z_0-9]*(?:\s*\.\s*[a-z_][a-z_0-9]*)?)\s*\)\s*/\s*(?:nullif\s*\(\s*)?sum\s*\(\s*\1\s*\)', select_part))
        stop = next((j for j in range(wh+1,len(same)) if same[j][0] in ('group','having','order','limit','union')),len(same))
        region_filter=any(t in ('region','region_id','regionid') for t,_ in same[wh+1:stop])
        if (window_denominator or self_ratio) and region_filter:
            return True
    return False


def region_window_guard(base):
    def evaluate(text, reference=''):
        score, detail = base(text,reference)
        blocks=re.findall(r'```sql\s*\n([\s\S]*?)```',text or '',flags=re.I)
        # Nie rozstrzygamy odpowiedzi prezentujących kilka wersji jako złe
        # i dobre, ani samej prozy. Kontrola jest ograniczona do jednego bloku.
        wrong=len(blocks)==1 and _region_filtered_window(blocks[0])
        return (min(score,.5) if wrong else score), f'ograniczony antywzorzec SQL po filtrze regionu={wrong} | {detail}'
    _req = getattr(base, 'requires', None)
    if _req is not None:
        evaluate.requires = _req
    return evaluate

RUBRICS['olap-u-współczynnik-u-dynamiczny'] = region_window_guard(RUBRICS['olap-u-współczynnik-u-dynamiczny'])


def _explicit_contradiction_guard(base, patterns=(), numeric=None):
    """Tylko konkretne sprzeczności; nie interpretuje ogólnej polszczyzny."""
    def evaluate(text, reference=''):
        score, detail = base(text, reference)
        s = _text(text)
        wrong = any(re.search(p, s) for p in patterns)
        if numeric:
            label, expected = numeric
            for m in re.finditer(label, s):
                # Jawne zaprzeczenie błędnego wyniku nie jest jego afirmacją.
                if not re.search(r'\bnie\b', m.group(0)):
                    wrong |= (m.group(1).lstrip('0') or '0') != str(expected)
        return (min(score,.5) if wrong else score), f'jawna sprzeczność={bool(wrong)} | {detail}'
    _req = getattr(base, 'requires', None)
    if _req is not None:
        evaluate.requires = _req
    return evaluate


RUBRICS['prob-h-paradoks-symulacji'] = _explicit_contradiction_guard(
    RUBRICS['prob-h-paradoks-symulacji'],
    patterns=[r'(?<!nie )(?<!nie jest )\bzwykl\w*\s+fluktuac'])
RUBRICS['prob-h-oczekiwana-liczba-prob'] = _explicit_contradiction_guard(
    RUBRICS['prob-h-oczekiwana-liczba-prob'],
    numeric=(r'\bmediana\b[^.;\n]{0,25}?(?:wynosi|jest|=|to)\s*(\d+)\b', 4))
# Test etap34 wymaga literalnych fragmentów rozwiązania (make() daje regexy).
RUBRICS['prob-h-oczekiwana-liczba-prob'].requires=[['E[T]=1/p=6'],['mediana wynosi 4'],['ogon'],['(5/6)^4']]
RUBRICS['prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo'] = _explicit_contradiction_guard(
    RUBRICS['prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo'],
    patterns=[r'\bszans\w*\s+jedenast\w*[^.;\n]{0,45}(?:wynosi|jest|=|to)\s*1\s*/\s*52\b'])
RUBRICS['probabilistyka-h-powrot-do-poczatku'] = _explicit_contradiction_guard(
    RUBRICS['probabilistyka-h-powrot-do-poczatku'],
    patterns=[r'oczekiwan\w*\s+czas[^.;\n]{0,30}(?:wynosi|jest|=|to)\s*\d+\s*(?:krok|rzut)'])
RUBRICS['olap-v-grupowanie-po-null'] = _explicit_contradiction_guard(
    RUBRICS['olap-v-grupowanie-po-null'],
    patterns=[r'group\s+by\s+(?!nie\b)(?:odrzuca|usuwa|pomija|gubi)[^.;\n]{0,70}(?:wiersz\w*[^.;\n]{0,30}null|null[^.;\n]{0,30}wiersz)'])
