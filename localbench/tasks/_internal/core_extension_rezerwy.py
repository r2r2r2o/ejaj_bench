"""Gradery zadań rezerwowych poprawione po przeglądzie rozbieżności z sędzią LLM.

Dawne listy słów wymagały terminów, o które polecenia nie pytają, a `ts-h-satisfies` przyjmował
deklarację, która nie zachowuje literałów. Rubryki sprawdzają tylko to, o co pyta polecenie.
"""

import re

from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_815_831 import _concepts
from localbench.tasks._internal.core_extension_860_909 import _count
from localbench.tasks._internal.core_extension_932_981 import _sentences
from localbench.tasks._internal.core_extension_982_1031 import _adjacent
from localbench.tasks._internal.core_extension_1120_1194 import _capped
from localbench.util import fold_diacritics


def _source(text):
    """Kod bez komentarzy, z zachowaną wielkością liter."""
    return re.sub(r'/\*.*?\*/|//[^\n]*', '', text or '', flags=re.S)


# ── TypeScript ───────────────────────────────────────────────────────────────

def literal_config(text, _ref=''):
    """`satisfies` z polami `number` i `string` nie zachowuje literałów (sprawdzone `tsc --strict`)."""
    code, body = _source(text), _concepts(text)
    # `Record<string, …>` przyjmuje każdy klucz, więc niczego w kluczach nie sprawdza.
    any_key = r'(?!\s*(?:Readonly<\s*)?Record<\s*string\b)'
    checked = _has(code, r'\bas\s+const\s*\)?\s*satisfies\b' + any_key + r'|<\s*const\s+\w+\s+extends\b' + any_key)
    checked |= _has(code, r"retries:\s*3\s+as\s+const\b[^;]*mode:\s*['\"]fast['\"]\s+as\s+const\b[^;]*\bsatisfies\b" + any_key)
    literal_type = r"\{[^{}]*\bretries\??\s*:\s*\d[^{}]*\bmode\??\s*:\s*\|?\s*['\"][^{}]*\}"
    checked |= _has(code, r'\bsatisfies\s+(?:Readonly<\s*)?' + literal_type)
    for name in re.findall(r'\bsatisfies\s+(?:Readonly<\s*)?(\w+)', code):
        checked |= _has(code, rf'\b(?:type|interface)\s+{name}\b\s*=?\s*' + literal_type)
    widened = _adjacent(body, r'adnotac|annotac|: ?(?:record|config|cfg|typ)\b', r'rozszerz|poszerz|szersz|\btrac|utrac|utrat|\bgubi|zgubi|zapomin|znikn|przepad|nie (?:zachow|pamieta|da|mozna|pozwala|potrafi|umie|zapewni)|\bnumber\b')
    widened &= not _asserts(body, r'adnotacj\w* (?:tez |rowniez |takze )?(?:zachowuje|zachowa|pozostawia) (?:\w+ ){0,2}litera')
    return _score(deklaracja_z_literalami=checked, granica_adnotacji=widened)


def deep_readonly(text, _ref=''):
    """Mapowanie po `keyof T` samo zachowuje krotki; psuje je dopiero płaska gałąź tablicowa."""
    code = _source(text)
    mapped = re.search(r'\breadonly\s*\[\s*(\w+)\s+in\s+keyof\s+(\w+)\s*\]\s*:\s*(\w+)\s*<\s*\2\s*\[\s*\1\s*\]\s*>', code)
    mapped = mapped or re.search(r'\bReadonly\s*<\s*\{\s*\[\s*(\w+)\s+in\s+keyof\s+(\w+)\s*\]\s*:\s*(\w+)\s*<\s*\2\s*\[\s*\1\s*\]\s*>', code)
    declared = re.findall(r'\btype\s+(\w+)\s*<', code)
    if not mapped or mapped[3] in ('Readonly', 'Partial', 'Required') or (declared and mapped[3] not in declared):
        return 0.0, 'brak rekurencyjnego mapowania po keyof'
    flat = _has(code, r'\bextends\s+(?:readonly\s+)?(?:\(\s*infer\s+\w+\s*\)\s*\[\s*\]|(?:Readonly)?Array\s*<|(?:readonly\s+)?(?:any|unknown)\s*\[\s*\])[^?]*\?\s*(?:readonly\b(?!\s*\[\s*\w+\s+in)|(?:Readonly)?Array\s*<)')
    tuples = _has(code, r"\bnumber\s+extends\s+\w+\s*\[\s*['\"]length['\"]\s*\]|\[\s*infer\s+\w+[^\]]*\.\.\.\s*infer|\[\s*\.\.\.\s*infer")
    unions = not _has(code, r'\[\s*' + mapped[2] + r'\s*\]\s*extends\s*\[')
    recursive_tail = _has(code, r'\.\.\.\s*infer') and not _has(code, r'\bextends\s+(?:readonly\s+)?\[\s*\]|\[\s*[\'"]length[\'"]\s*\]')
    if flat and recursive_tail:
        return 0.5, 'pusty ogon krotki trafia do gałęzi tablicowej'
    if flat and not tuples:
        return 0.5, 'płaska gałąź tablicowa gubi krotki'
    if _has(code, r'\?\s*Readonly\s*<\s*' + mapped[2] + r'\s*>'):
        return 0.5, '`Readonly<T>` jest płytkie'
    return (1.0, 'mapowanie zachowuje tablice, krotki i unie') if unions else (0.5, 'warunek w krotce nie rozdziela unii')


# ── Chmura i sieć ────────────────────────────────────────────────────────────

_IDLE_COST = (
    r'\bdysk|snapshot|migawk|magazyn|\bstorage|pamiec\w* masow|\bblob',
    r'\bip\b|adres\w* publiczn|publiczn\w* adres',
    r'\bbram|gateway|load balancer|rownowaz|\bvpn\b|firewall|bastion|\bnat\b',
    r'app service|\bplan(?:u|ie|em|y)?\b',
    r'deallocat|przydzial\w* (?:sprzet|rdzen|zasob)|alokac|stopped',
    r'\bkopi[aeio]|backup|log analytics|retencj|\bbaz\w* dan',
)
_SWITCH_OFF = r'\busu[nw]|skasu|kasow|zwoln(?:ij|ic|ien)|zwalnia[cj]|deallocat|odlacz|przenie|tansz|automatyz|destroy|\bdelete\b|zmniejsz|przeskal|zlikwid|pozby'


def idle_charges(text, _ref=''):
    body = _concepts(text)
    wrong = _asserts(body, r'dysk\w*[^.;\n]{0,40}(?:sa darmow|nic nie kosztuj|nie kosztuj)|(?:zatrzyman\w*|wylaczen\w*)(?:(?!\bnie\b)[^.;\n]){0,40}(?:samo )?(?:usuwa|zwalnia) (?:tez |rowniez )?(?:dysk|adres)|'
                           r'\bip\b[^.;\n]{0,40}(?:sa|jest) (?:zawsze )?(?:darmow|bezplatn)|(?:procesor|vcpu|\bcpu\b|rdzen|\bram\b)[^.;\n]{0,60}(?:zwolnien|deallocat)\w* (?:nadal|wciaz|i tak)|portalu[^.;\n]{0,30}(?:zostawia|nie zwalnia)|shutdown\W{0,3}[;,.]? ?(?:dopiero )?(?:wtedy|to)[^.\n]{0,60}deallocat|(?:wystarczy|starczy) (?:\w+ )?odlacz\w*[^.;\n]{0,30}dysk|dysk\w*[^.;\n]{0,50}nie (?:jest|sa) (?:juz )?(?:rozlicz|platn)|(?:tylko|wylacznie) za dyski (?:podlaczone|przypiete)')
    named = [source for source in _IDLE_COST if _has(body, source)]
    return _score(dwa_mechanizmy=len(named) >= 2 and not wrong,
                  sposob_wylaczenia=sum(_adjacent(body, source, _SWITCH_OFF) for source in named) >= 2 and not wrong)


def rbac_and_sas(text, _ref=''):
    body = _concepts(text)
    wrong = _asserts(body, r'sas (?:przypisuje|nadaje) rol|rbac (?:to|jest) (?:\w+ )?(?:token|podpisan)|sas\w*[^.;\n]{0,40}(?:nigdy nie wygasa|nie wygasa|nie ma (?:terminu|daty)|wymaga (?:zalogowan|logowan|konta))|'
                           r'(?:wyciek|przechwyc)\w*[^.;\n]{0,40}nie (?:jest|stanowi|niesie|grozi)|token\w* sas[^.;\n]{0,30}(?:jest|sa) (?:\w+ )?bezuzyteczn')
    return _score(
        rbac=_has(body, r'\brol[aeiy]|\brol\b') and _has(body, r'tozsamos|entra|azure ad|principal|uzytkownik|\bkont[ao]\b'),
        sas=_has(body, r'token|podpis|\bur[li]\b|\blink') and _has(body, r'\bczas|wygas|termin|okres|waznos|ograniczon'),
        kiedy=not wrong and _has(body, r'zewnetrzn|tymczas|jednoraz|partner|krotko|na chwil|przegladar|klient|bez konta|nie ma (?:\w+ )?konta|kontrahent|na godzin|odbiorc|(?:moze|potrafi) sie zalogowac') and _has(
            body, r'aplikac|pracownik|uslug|wewnetrz|\bstal|zespol|na co dzien|dlugotrwal|zarzadzan|regularn|wlasn|codzien'),
        zagrozenia=not wrong and _has(body, r'wyciek|wycie[ck]|przechwy|ujawn|kradzie|skradz|przekaz\w* dalej|kazd\w*,? kto|posiadacz|w niepowolan|zbyt szerok|za szerok|nadmiarow|skopiowan|intruz|przeje[ct]|na wszelki wypadek|przesl\w* dalej|przeslac dalej|szersz\w* rol|zawodzi poufnosc|trafia do (?:repozytor|log|histori)|(?:kazdemu|przypadkow)'))


def starved_stream(text, _ref=''):
    body = _concepts(text)
    wrong = _asserts(body, r'http/2 (?:nie (?:multipleks|pozwala)|obsluguje tylko jed)|kazdy strumien ma (?:wlasne|osobne) polaczenie|deadline (?:jest )?wspoln|'
                           r'strumienie (?:sa|dzialaja) (?:w pelni |calkowicie |zupelnie )?niezalezn\w*\b(?! (?:tylko|jedynie|pozornie|logicznie))|(?:jeden|tylko jeden) strumien naraz|(?:dopiero|az) (?:po|gdy)[^.;\n]{0,30}strumien\w*[^.;\n]{0,20}(?:zamkn|zakoncz)|deadline[^.;\n]{0,40}(?:wlasnoscia|dotyczy|nalezy do)[^.;\n]{0,10}polaczeni|nie (?:istnieje|ma) (?:zadne(?:go)? )?wspoln\w* okn|(?:kontrol\w* przeplywu|flow control|\bokno)(?:(?!\bnie\b)[^.;\n]){0,30}(?:tylko|wylacznie)[^.;\n]{0,25}strumieni|pakiet\w*[^.;\n]{0,20}dotyczy tylko strumieni')
    shared = _has(body, r'flow control|flow-control|kontrol\w* przeplyw|sterowan\w* przeplyw|\bokn[aoie]\w*|\bokien\b|head[- ]of[- ]line|\bhol\b|przepustow|\bpasm|\bbufor|kolejk|\btcp\b')
    delayed = _has(body, r'\bczek|opozn|blok|zajm|zajet|zuzy|wyczerp|zaglodz|glodz|wstrzym|konkur|nasyc|zapych|zapcha|wypeln|utkn|stoi|nie (?:moze|moga|dostaje|maja|ma) ')
    return _score(wspolny_zasob=shared and not wrong, czekanie=delayed and not wrong)


def stalled_rollout(previous):
    """Dawna rubryka wymagała nazwy strategii; `previous` nadal rozpoznaje sprzeczność o jednej instancji."""
    def evaluate(text, reference=''):
        body = _concepts(text)
        contradiction = previous(text, reference)[1].startswith('rozpoznana wybrana sprzeczność')
        wrong = contradiction or _asserts(
            body, r'(?:kubernetes|deployment|klaster)\w*(?:(?!\bnie\b)[^.;\n]){0,80}\b(?:sam|automatycznie) (?:sie )?(?:wycof|cofn|cofa|wroc|wraca|przywr)|(?:usun|skasuj|skasowac|kubectl delete)\w* (?:caly )?(?:namespace|deployment)|'
                  r'gotowos\w*[^.;\n]{0,30}nie (?:ma|maja) (?:tu )?(?:znaczen|wplyw)|usunac stare pody|(?:usu|skasu)\w* (?:\w+ )?replicaset\w* (?:star|poprzedni)|delete rs <?(?:star|old)|nie wymaga zadnych dzialan|(?:wylacz|usun)\w* (?:readiness|sond|prob)')
        why = _has(body, r'gotow|\bready|readiness|\bsond|crashloop|imagepull|errimage|pending|progressdeadline|nie (?:startuj|uruchami|wstaj|przechodz|podnos|osiag)|brak\w* (?:\w+ )?zasob|limit\w* zasob|\bquota')
        back = _has(body, r'rollout undo|rollback|roll back|wycof|\bcofn|cofa|(?:wroc|powrot|przywr)\w*[^.;\n]{0,40}(?:rewizj|poprzedni)|poprzedni\w* rewizj')
        careful = _has(body, r'rollout (?:status|history|pause)|describe|\blogs?\b|\blog[iaoó]\w*|zdarzen|\bevents?\b|histori|\bsprawd|diagnoz|zweryfik|upewni|przyczyn')
        score, detail = _score(dlaczego_stoi=why, wycofanie=back, sprawdzenie=careful)
        return (min(score, 0.5), detail + '; teza sprzeczna z poprawną odpowiedzią') if wrong else (score, detail)
    return evaluate


def secrets_in_layers(text, _ref=''):
    body = _concepts(text)
    layer = _has(body, r'warstw|\blayer|histori') and not _asserts(
        body, r'(?:\brm\b|usuniecie)[^.;\n]{0,40}(?:usuwa|kasuje|czysci) (?:\w+ ){0,3}(?:ze wszystkich|z poprzedni\w*|z wczesniejsz\w*) warstw|(?:\brm\b|usuniecie)[^.;\n]{0,30}(?:obejmie|obejmuje|usunie)[^.;\n]{0,30}warstw|warstw\w* (?:sa|zostaja) (?:\w+ )?scal')
    build = _has(body, r'mount ?= ?type ?= ?(?:secret|ssh)|buildkit|--secret\b|secret mount|montowan\w* sekret') or (
        _has(body, r'runtime|przy (?:starcie|uruchom)|w czasie (?:dzialania|uruchom)|podczas uruchom|srodowisk\w* uruchom') and _has(body, r'menedzer|manager|vault|sekret|zmienn'))
    contrast = re.sub(r'w (?:odroznieniu od|przeciwienstwie do) (?:\w+ ){0,4}arg\b', '', body)
    build &= not _asserts(contrast, r'(?:uzy[jw]|uzyc|przekaz|podaj|podaw|najlepiej)[^.;\n]{0,50}(?:\barg\b|build-arg)|(?:\barg\b|build-arg)[^.;\n]{0,40}(?:jest bezpieczn|nie zostaj|nie trafi|nie zostawi)')
    return _score(warstwa_zostaje=layer, budowanie_z_sekretem=build)


# ── Dane i logika ────────────────────────────────────────────────────────────

def tilde_dialect(text, _ref=''):
    raw = fold_diacritics(text or '').lower()
    body = _concepts(text)
    if not body:
        return 0.0, 'lista haseł bez wyjaśnienia'
    swapped = _has(raw, r"quotechar\s*=\s*['\"]\||(?:delimiter|sep)\s*=\s*['\"]~") or _asserts(
        body, r'quote_none\b|usun\w* (?:wszystkie |najpierw )?tyld|zamieni\w* (?:wszystkie )?tyld')
    library = _has(raw, r"quotechar\W{1,8}~|quote(?:_char)?\s*[=:]\s*['\"]~|znak\w* cytowania[^.;\n]{0,25}~") and _has(raw, r"(?:delimiter|sep|separator)\W{1,8}\||\bseparator")
    machine = _has(body, r'automat|maszyn\w* stan|stanow|znak po znaku|znak za znakiem|kazdy znak|in_?quote|quoted|flag\w*[^.;\n]{0,30}cyt|wewnatrz (?:cytat|cudz)|poza (?:cytat|cytowan)')
    inside = _has(body, r'\bsplit') and _has(
        body, r'(?:wewnatrz|w srodku|w obrebie|w cytow|w polu|w polach|wartosc|zacytowan|cytowan|cytat|w tresci)\w*[^.;\n]{0,80}(?:\||separator|kresk|dzieli|rozdzie|tnie|potnie|rozetnie)|'
              r'(?:\||separator|kresk|dzieli|tnie|potnie|rozetnie|rozdziel)\w*[^.;\n]{0,80}(?:wewnatrz|w srodku|w obrebie|cytow|cytat|w polu|nalez\w* do|tresc|dan[ey])|nie (?:wie|zna|rozumie|rozroznia|odroznia|uwzglednia|respektuje|bierze pod uwage|patrzy)[^.;\n]{0,60}(?:cyt|tyld|separator|\bpola\b|oslon)') and not _asserts(
        body, r'pomija puste|skleja\w*[^.;\n]{0,25}separator|(?:cytowani|cudzysl)\w*[^.;\n]{0,15}(?:poradzi|radzi) sobie')
    escape = _has(raw, r'doublequote|escapechar|podwo|zdublow|dublow|~~|escap|dwie tyldy|dwoch tyld|ucieczk|poprzedz\w*')
    return _score(wczytanie=(library or machine) and not swapped, dlaczego_nie_split=inside, tylda_w_polu=escape and not swapped)


def json_patches(text, _ref=''):
    body = _concepts(text)
    swapped = _asserts(body, r'merge patch\W{0,3}(?:to |czyli )?\(?(?:rfc )?6902|json patch\W{0,3}(?:to |czyli )?\(?(?:rfc )?73[89]6')
    arrays = _has(body, r'tablic|\barray|\blisty\b|\bcala liste\b|elementy list') and _has(body, r'\bindeks|pozycj|przesu|w calosci|\bcal[aey]\b|calej|nadpis|zastep|zastap|kolejnosc') and not _asserts(
        body, r'merge patch[^.;\n]{0,50}(?:scala|laczy|dopisuje|aktualizuje) (?:\w+ ){0,3}(?:element|tablic)')
    mismatch = _has(body, r'\btest\b|if-match|\betag|niezgodn|konflikt|nie istniej|niejednoznacz|nieoczekiwan|(?:inn|zl|niewlasciw|nieaktualn|zmienion|star)\w* (?:baz|wersj|dokument)|\bhash|skrot\w* (?:wersj|dokument)|blad\w*|odrzuc|nie (?:powiedzie|przejdzie|zadziala)')
    undo = _adjacent(body, r'\bcof|wycof|\bpowrot|rollback|\bodwr|przywr|\bundo\b|wroc|powrot',
                     r'\bstar\w* (?:\w+ )?(?:wartos|wersj|dokument)|(?:poprzedni|pierwotn|oryginaln|dawn|wczesniejsz|usuniet|nadpisan)\w* (?:\w+ )?(?:wersj|wartos|stan|dokument|dan|tresc)|baseline|(?:wersj|dokument|kopi)\w* bazow|\bkopi|(?:odwrotn|odwracajac)\w* (?:lat|patch|operac|zestaw)|(?:lat|patch)\w* odwrotn|historii|snapshot|migawk|\bsprzed\b|archiwaln|(?:lat|patch)\w* (?:powrotn|przeciwn)')
    undo &= not _asserts(body, r'(?:cofni\w*|rollback)[^.;\n]{0,30}wymaga testu|(?:lat|patch|format)\w*(?:(?!\bnie\b)[^.;\n]){0,40}(?:zawiera|przechowuje|zapisuje|pamieta) (?:automatycznie )?(?:star|poprzedni)|(?:^|[.;\n])(?:(?!\bnie\b)[^.;\n])*(?:lat|patch|format|zmian)\w*(?:(?!\bnie\b)[^.;\n]){0,30}(?:jest|sa) (?:\w+ )?odwracaln|'
                               r'wystarczy (?:ponownie |jeszcze raz )?(?:zastosowac|nalozyc|wykonac) (?:te )?(?:sama|ponownie|jeszcze raz)')
    return _score(json_patch=_has(body, r'json patch|rfc ?6902') and not swapped, merge_patch=_has(body, r'merge patch|73[89]6') and not swapped and not _has(body, r'rfc ?(?!6902|6901|73[89]6|5789|7232|9110|8259|7159|7231|6838|6839)\d{4}'),
                  tablice=arrays, niezgodna_baza=mismatch, cofniecie=undo)


def _plain_sets(text):
    """Zapis LaTeX i warunek podany słowami w notacji, którą czyta dotychczasowy sprawdzian."""
    body = re.sub(r'\\[()\[\]]|\$|\*\*|`', ' ', text or '')
    body = re.sub(r'\\(?:mathrm|text)\{([^{}]*)\}', r'\1', body).replace(r'\{', '{').replace(r'\}', '}')
    for source, target in ((r'\\(?:not\s*\\subseteq|nsubseteq|not\s*\\subset)\b', '⊈'), (r'\\subset(?:eq)?\b', '⊆'), (r'⊂', '⊆'), (r'\\cup\b', '∪'), (r'\\(?:emptyset|varnothing)\b', '∅'), (r'\\[,;! ]', ' '),
                           (r'\b([ABC])\s+(?:jest\s+(?:też\s+|również\s+)?podzbiorem|zawiera\s+się\s+w|zawarte\s+w)\s+(?:zbiorze\s+|zbioru\s+)?([ABC])\b', r'\1 ⊆ \2'),
                           (r'\b([ABC])\s*(?:to|jest równe|równa się|:|\|)\s*(?=\{)', r'\1 = '), (r'\b([ABC])\s+i\s+([ABC])\s+(?:mają tyle samo elementów|są równoliczne)', r'\1 = \2'), (r'(?i)\bdoda(?:my|ć|jąc)\s+założeni\w+', 'dodatkowy warunek'), (r'\b([ABC])\s+(?:i|oraz)\s+([ABC])\s+(?:są|będą|byłyby)\s+(?:równe|tym samym)', r'\1 = \2'),
                           (r'\bwystarcza\b|\bwystarczyłoby\b|\bwystarczającym\b', 'wystarczy'), (r'(?i)\A(\W*(?:odpowiedź\W+)?)nie\b(?=\W*[.,:;—–-]|\s*\n)', r'\1Nie wynika')):
        body = re.sub(source, target, body)
    body = re.sub(r'\bA\s*=\s*(B\s*(?:∩|∪|\\cap\b)\s*C)', r'A = (\1)', body)
    # Przy A ⊆ C warunek B∖A ⊆ C znaczy tyle samo co B ⊆ C.
    body = re.sub(r'\bB\s*(?:\\setminus|\\|∖|-|−)\s*A\s*⊆\s*C\b', 'B ⊆ C', body)
    body = re.sub(r'(?i)\b(?:każdy|wszystkie) elemen\w+[^.;\n]{0,30}\bB\b[^.;\n]{0,20}\b(?:nie do|spoza|poza|nie w) A\b[^.;\n]{0,25}\bC\b', 'warunek B ⊆ C', body)
    body = re.sub(r'(?i)(\bwarunek\b[^.;\n]{0,40})\n+\s*[-*•]?\s*', r'\1 ', body)

    def described(match):
        step = 2 if match[2].startswith('parzyst') else max(int(match[3]), 1)
        return f"{match[1]} = {{{', '.join(map(str, range(0, 31, step)))}}}"
    body = re.sub(r'\b([ABC])\s+(?:będzie\s+|to\s+|jest\s+)?zbi[oó]r\w*\s+(?:wszystkich\s+)?liczb\s+(parzystych|podzielnych przez (\d{1,2}))', described, body)
    seen = {}

    def once(match):
        # Powtórzenie albo drugi przykład po kompletnej pierwszej trójce nie zmienia kontrprzykładu.
        definition = re.sub(r'\s+', '', match[0])
        if seen.get(match[1]) == definition or len(seen) == 3:
            return match[1]
        seen[match[1]] = definition
        return match[0]
    return re.sub(r'(?<!\w)([ABC])\s*=\s*(?:\{[^{}]*\}|∅)', once, body)


def subset_counterexample(previous):
    def evaluate(text, reference=''):
        return previous(_plain_sets(text), reference)
    return evaluate


def candles(text, _ref=''):
    body = _concepts(text)
    answers = {int(value) for value in re.findall(r'\brano\s*:\s*(\d+)', body)}
    if answers != {5}:
        return 0.0, f'Rano: {sorted(answers)}'
    burned = _has(body, r'spal|wypal|dopal|stopi|zuzy|nie (?:\w+ )?(?:topi|topni)')
    blown = _has(body, r'zgas|zdmuch|nie pal|podmuch|przeciag|wiatr')
    burning_left = _has(body, r'(?:zostal|zostaj|pal)\w*[^.;\n]{0,25}(?:nadal|wciaz|dalej|plona)|(?:zostal|zostaj)\w* (?:\w+ ){0,2}(?:palac|zapalon)|zdmuchn\w*[^.;\n]{0,30}(?:znik|wypad|usun)')
    # „Zostały te, których wiatr nie zdmuchnął” to odwrócony powód.
    reversed_reason = _has(body, r'zostal\w*(?:(?!, a |spal|zdmuchniete)[^.;\n]){0,50}\bnie (?:zdmuchn|zgas)')
    reason = blown and not reversed_reason and (burned or not burning_left) and (burned or _has(body, r'ocal|przetrwa|(?:zgas|zdmuch)\w*[^.;\n]{0,40}(?:zostal|pozostal|zostaj)|(?:zostal|pozostal|zostaj)\w*[^.;\n]{0,40}(?:zgas|zdmuch)')) and not _has(body, r'10\s*[-−–]\s*(?:5|3)')
    return (1.0, 'liczba i powód') if reason else (0.66, 'dobra liczba bez poprawnego powodu')


# ── C i powłoka ──────────────────────────────────────────────────────────────

def char_as_number(text, _ref=''):
    body = _concepts(text)
    cause = _has(body, r'%\w|specyfikator|\bformat') and _has(
        body, r'%(?:d|i|u|s|p|x|ld|lu|f)\b|niezgod|niepasuj|nie pasuj|nie zgadza|nie odpowiada|zl\w* (?:\w+ )?(?:specyfikator|format)|niewlasciw|nieprawidlow|bledn\w* (?:\w+ )?(?:specyfikator|format)|zamiast')
    cause &= not _asserts(body, r'%c[^.;\n]{0,30}(?:oczekuje|wymaga) (?:wskaznik|lancuch|adres)|przepelnien\w* (?:typu|zmiennej|char)|char (?:zajmuje|ma) (?:4|cztery) bajt|winn\w* jest kodowanie')
    fix = _has(body, r'%c\b|putchar|putc\b') and not _asserts(
        body, r'(?:zamien|zmien|uzyj|uzyc|wpisz|zastap)\w*[^.;\n]{0,30}(?:%c (?:na|przez) %|(?:na|przez) %[dsi]\b)|(?:\buzyj|wpisz|poprawnie:?) %[dsi]\b(?![^.;\n]{0,40}(?:lancuch|napis|tablic|kod|liczb))')
    return _score(niezgodny_specyfikator=cause, naprawa=fix)


def glob_in_variable(text, _ref=''):
    body = _concepts((text or '').replace('$', '§'))  # `_concepts` usuwa `$` jako znacznik TeX-a
    quoted = r'cudzysl|cytow|"§\{?\w+\}?"|\bquot'
    literal = _adjacent(body, quoted, r'doslown|litera|zwykl\w* (?:znak|tekst|gwiazd)|nie (?:jest |zostaje |bedzie |podlega )?(?:\w+ )?(?:rozwi|rozszerz|interpret|dziala)|bez rozwij|chroni|blokuj|wylacz|sam\w* gwiazd')
    expanded = _has(body, r'(?:bez (?:\w+ )?cudzysl|niecytow|nie ?ujet|poza cudz|nie ?zacytow|nieopatrz|niequot|brak\w* cudzysl|pomij\w* cudzysl|(?<!["{])§\{?\w+\}?(?!["\w]))') and _has(
        body, r'glob|rozwi|rozszerz|dopasow|wzorzec|nazw\w* plik|pasuj|list\w* plik|podstaw\w* plik')
    wrong = _asserts(body, r'(?<!bez )(?<!poza )(?<!brak )\b(?:w|wewnatrz) (?:podwojn\w* )?cudzyslow\w*(?:(?!\bnie\b|\bbez\b|\bpoza\b|doslown)[^.;\n]){0,80}(?:rozwija|gwiazdka dziala)|'
                           r'bez cudzyslow\w*(?:(?!rozwi|rozsz|\bw cudz|glob|pasuj)[^.;\n]){0,60}(?:doslown|nie (?:jest |zostaje )?rozwij)|decyduje moment przypisan|sposob uzycia nie ma|od razu rozwija|zalezy (?:tylko |wylacznie )?od (?:wersji|dlugosci|nazwy)')
    force = _has(body, r'wymus|\baby\b|\bzeby\b|\bzawsze\b|chce(?:sz|my)|cytuj|\buzy[jw]|\buzyc|\bpisz\b|set -f|noglob|stosuj|umies|ujmij|\bujac|\bwez\b|zapisz|tablic|compgen|\beval\b|\bdaj\b|\bdodaj')
    return _score(od_czego_zalezy=literal and expanded and not wrong, wymuszenie=force and literal and not wrong)


# ── Język ────────────────────────────────────────────────────────────────────

def theme_and_rheme(text, _ref=''):
    body = _concepts(text)
    parts = _parts(body)

    def part(name):
        return parts.get(name, '') if len(parts) >= 4 else body
    ending = r'na (?:sam\w* )?koncu|na koniec|koncow|ostatni|finaln|\bkoniec\b|po (?:orzeczen|czasown|dopelnien)|zamyka|koncz[ay]'
    swapped = _asserts(body, r'\btemat\w*(?:(?!\brem|znan|\bdan)[^.;,\n]){0,30}\bnow[aey]\w*|\brem(?:at\w*|a)\b(?:(?!\btemat|\bnow)[^.;,\n]){0,30}\b(?:znan|dan[aey])')
    # `_parts` zna tylko etykiety a–d, więc odpowiedź e) szukamy po jej własnej etykiecie.
    last = re.split(r'(?:^|\n)\W*e\s*[).:]|(?<!\w)e\)', body)[-1]
    return _score(
        para_pojec=_has(part('a'), r'\btemat|\btheme') and _has(part('a'), r'\bremat|\brem[aeyo]\b|\brheme') and not swapped,
        nowa_na_koncu=_has(part('b'), ending) and not _asserts(part('b'), r'(?:stoi|jest|znajduje sie|pojawia sie) (?:\w+ )?na poczatku|\bnow\w* (?:informacj\w* )?(?:otwiera|rozpoczyna|zaczyna)|\bznan\w*[^.;,\n]{0,25}na koncu'),
        funkcja_przesuniecia=_has(part('c'), r'akcent|nacisk|emfa|podkresl|kontrast|wyrozni|uwypukl|uwydatn|tematyz|rematyz|zmian\w* (?:tematu|perspektyw)|sygnaliz|wskazuje, co|wazn|punkt\w* ciezkosci|nawiaz|wyeksponow|funkcj\w* komunikacyjn'),
        fleksja=_has(part('d'), r'fleks|przypad|odmian|koncowk|deklinac') and not _asserts(part('d'), r'(?:angielski|w angielskim)[^.;\n]{0,30}(?:bogat\w* fleks|wiecej przypadk)|(?:polski|polszczyzna)\w*(?: \w+){0,2} nie ma (?:\w+ )?(?:przypadk|fleks|odmian|koncow)|angielski(?: \w+){0,2} ma (?:\w+ )?(?:rozbudowan|bogat|wiecej)'),
        podmiot_na_koncu=_has(last, r'podmiot|wykonawc|sprawc|osob|\bkto\b|\bjan\b|\bania\b|\banna\b') and _has(last, ending + r'|miejsce rematu') and not _asserts(last, r'(?:podmiot\w*|wykonawc\w*)[^.;,\n]{0,20}na poczatku[^.;\n]{0,20}(?:najlep|odpowiada)|najlep\w*[^.;\n]{0,25}(?:podmiot|wykonawc)\w*[^.;,\n]{0,20}na (?:poczatku|pierwsz)'))


_OFFICIALESE = r'niniejszym|zaistnie|dokonani|przedmiot\w* umow|stosown\w* czynno|okolicznosc\w* uniemozliw|realizacj'


def plain_polish(text, _ref=''):
    body = _concepts(text)
    rewritten = any(
        _has(sentence, r'\bumow') and not _has(sentence, _OFFICIALESE)
        and _has(sentence, r'\bnie (?:\w+ )?(?:moz|jest|da|uda|zreal|wykon|bedzie|wywiaz)|niemozliw|uniemozliw|przeszk')
        and _has(_next, r'\btrzeba|\bmusi|nalezy|prosi|podj|zrob|dziala|\bkrok|zaja|zalatw|powin|potrzebn|koniecz')
        for sentence, _next in ((part, ' '.join(sentences[index:index + 2])) for sentences in [[part for part in re.split(r'[”“„"»«]|(?<=[.!?;])\s+|\n+', body) if part.strip()]] for index, part in enumerate(sentences)))
    rewritten &= not _asserts(body, r'(?:musimy|trzeba|chcemy|zamierzamy) (?:ja )?(?:rozwiazac|zerwac|wypowiedziec|podpisac|przedluzyc) (?:umow|ja)|(?<!nie )mozemy (?:juz )?(?:wykonac|zrealizowac) umowe|(?:z tego powodu|dlatego|przez co|wskutek czego|wiec) nie (?:mozemy|da sie)')
    removed = _has(body, r'usuw|usun|wyrzuc|skresl|wykresl|zamieni|zastap|zastep|pomij|pomin|zniknel|znikaj|zbedn|zrezygn|rezygn|wycia|wycin') and _count(
        body, r'niniejszym', r'zaistnie', r'dokona', r'stosown', r'przedmiot\w* umow', r'w zwiazku z', r'realizacj', r'okolicznosc', r'koniecznosc', r'nominaliz|rzeczownik', r'imiesl', r'informujemy') >= 2
    return _score(zrozumiale_zdanie=rewritten, co_usunieto=removed)


RUBRICS = {
    'ts-h-satisfies': (literal_config, 'typescript:literal-preserving-satisfies-and-annotation-limit-v2'),
    'ts-u-deep-readonly': (deep_readonly, 'typescript:homomorphic-deep-readonly-without-flat-array-v2'),
    'azure-h-koszt-bezczynny': (idle_charges, 'azure:two-idle-charges-and-removal-v1'),
    'azure-rbac-vs-sas': (rbac_and_sas, 'azure:rbac-sas-use-and-threats-v2'),
    'grpc-h-strumien-blokuje': (starved_stream, 'grpc:shared-connection-resource-and-waiting-v2'),
    'k8s-h-aktualizacja-przerwala': (stalled_rollout, 'kubernetes:unready-pods-rollback-and-checks-v2'),
    'docker-u-sekrety-w-obrazie': (secrets_in_layers, 'docker:older-layer-and-build-secret-v2'),
    'csv-u-dialekt-niestandardowy': (tilde_dialect, 'csv:tilde-quoting-split-and-escape-v2'),
    'json-u-diff-patch': (json_patches, 'json:two-patches-arrays-base-and-undo-v2'),
    'wniosk-u-dowody-rozkladowe': (subset_counterexample, 'logic:subset-counterexample-with-latex-v2'),
    'zagadka-swiece': (candles, 'logic:five-blown-candles-with-reason-v1'),
    'c-v-printf-znak': (char_as_number, 'c:format-specifier-mismatch-and-percent-c-v2'),
    'linux-h-rozwiniecie-cudzyslow': (glob_in_variable, 'linux:quoted-literal-unquoted-glob-v2'),
    'pl-u-szyk': (theme_and_rheme, 'polish:theme-rheme-five-answers-v2'),
    'pl-u-stylistyka-urzędowa': (plain_polish, 'polish:plain-rewrite-and-removed-phrases-v2'),
}
# Tezy sprzeczne z poprawną odpowiedzią; ograniczają ocenę do połowy. Lista obejmuje tylko tezy już znane.
FALSE_CLAIMS = {
    'ts-h-satisfies': r'satisfies(?:(?!\bnie\b)[^.;\n]){0,80}(?:w czasie dzialania|przy starcie|wygenerowanego javascript|wyjatek)|adnotacj\w*[^.;\n]{0,20}nie (?:wykrywa|sprawdza|zglasza)[^.;\n]{0,30}(?:nazw|klucz|literow|pomyl)|satisfies sprawdza tylko, czy wymagane|dodatkow\w* pol\w*[^.\n]{0,80}przejdzie',
    'ts-u-deep-readonly': r'writable|rzuci[^.;\n]{0,15}typeerror|trafia do (?:wynikowego|wygenerowanego) javascript',
    'azure-h-koszt-bezczynny': r'dysk\w*[^.\n]{0,80}faktycznie zapisan|skasowac (?:zbedne )?pliki',
    'azure-rbac-vs-sas': r'najmniejszy\w* zakres\w*[^.\n]{0,70}cale konto|(?<!data )\brol\w* reader\b[^.\n]{0,90}(?:odczyt\w* (?:zawartosci|danych|blob)|czyta)|'
                         r'\brbac\b(?:(?!\bsas\b|\bnie\b|wewnetrz|pracown|aplikac|uslug)[^.;\n]){0,80}(?:anonimow|spoza organizacji|zewnetrzn|jednoraz|tymczas)|'
                         r'\bsas\b(?:(?!\brbac\b|\bnie\b|zewnetrz|tymczas|jednoraz)[^.;\n]){0,60}(?:\bstal\w* (?:mechanizm|dostep)|uslug\w* wewnetrz|pracownik)',
    'grpc-h-strumien-blokuje': r'ramki dowolnego typu|headers\b[^.\n]{0,40}(?:\. )?podlega|kolejnosci rosnac|okna polaczenia nie mozna uzupeln|window_update\W[^.;\n]{0,60}dopiero po|wylacznie czas (?:pracy|wykonania)[^.;\n]{0,30}serwer',
    'k8s-h-aktualizacja-przerwala': r'readiness (?:nie ma wplywu|decyduje (?:jedynie |tylko )?o restart)|liveness: to na jej|maxsurge(?:(?!maxunav|\bnie\b)[^.;\n]){0,40}niedostepn|maxunavailable(?:(?!maxsurge|\bnie\b)[^.;\n]){0,40}(?:\bponad|dodatkow|nadwyz)|rewizj\w*[^.;\n]{0,30}zawiera[^.;\n]{0,30}(?:configmap|secret)',
    'docker-u-sekrety-w-obrazie': r'(?:podmontowan\w*|mount=type=secret)(?:(?!\bnie\b)[^.;\n]){0,40}zapis\w* w (?:\w+ )?warstw|nadpisanie tagu (?:kasuje|usuwa)|nie trzeba (?:go |klucza )?uniewazn|sekret\w*(?:(?!\bnie\b)[^.;\n]){0,50}(?:rowniez|takze|tez|nadal) po uruchomieniu|/run/secrets[^.;\n]{0,30}po (?:zwyklym )?docker run',
    'csv-u-dialekt-niestandardowy': r'nie wymaga\w* podw[ao]j|(?:tylko|dopiero) ostatni\w* tyld|domyslnie (?:uznaje|rozpoznaje|traktuje)[^.;\n]{0,30}znak ucieczki',
    'json-u-diff-patch': r'\btest\w*\b(?:(?!\bnie\b)[^.;\n]){0,90}(?:lat|patch)\w* (?:jest|staje sie|bedzie) (?:\w+ )?odwracaln|(?:cofni\w*|rollback)[^.;\n]{0,30}wymaga testu|'
                         r'null\W{0,3}(?:(?!\bnie\b|usuwa|kasuj)[^.;\n]){0,30}(?:wpisuje|ustawia|zapisuje)[^.;\n]{0,40}\bnull|sciezki (?:odnosza|dotycza)[^.;\n]{0,15}dokumentu wyjsciow|nie trzeba[^.;\n]{0,20}przesuwaniem indeks|\badd\b[^.;\n]{0,80}nadpisuje element|zatwierdzana osobno|zmiany z[^.;\n]{0,30}pozostaja w dokumencie',
    'c-v-printf-znak': r'%c dziala tylko z|%c[^.;\n]{0,20}wypisze liczbe|koniecznie rzutowac|(?:oczekuje|wymaga)[^.;\n]{0,15}%c adres|printf\("%c[^"\n]*", ?&',
    'linux-h-rozwiniecie-cudzyslow': r'set -f(?:(?!\bnie\b|wylacz|set \+f)[^.;\n]){0,20}wlacza|set \+f(?:(?!\bnie\b|wlacz|set -f)[^.;\n]){0,20}wylacza|jak cudzyslow dzialaja klamr|klamry (?:(?!nic|nie\b)\w+ ){0,2}(?:chron|blokuj)|apostrofy (?:tez |rowniez |takze )?podstaw|domyslny\w*(?:(?!\bnie\b)[^.;\n]){0,20} usuwa niedopasowan|domyslnie usuwa niedopasowan',
    'pl-u-stylistyka-urzędowa': r'zamian\w* (?:\w+ )?czasownikow na rzeczownik|(?:zaistnie|dokonani)[^.;\n]{0,40}bezokolicznik|zdanie jest w stronie biernej',
}
# Rubryki, które opakowują dotychczasowy grader zamiast go zastąpić.
_WRAPPERS = {'k8s-h-aktualizacja-przerwala', 'wniosk-u-dowody-rozkladowe'}


def attach(tasks):
    for task in tasks:
        if details := RUBRICS.get(task.key):
            evaluator = details[0](task.evaluator) if task.key in _WRAPPERS else details[0]
            if claims := FALSE_CLAIMS.get(task.key):
                evaluator = _capped(evaluator, claims)
            task.evaluator = _guard(_exclude_prompt(evaluator, task.prompt), task.evaluator)
