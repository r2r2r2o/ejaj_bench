"""Rubryki kanału B dla kart 738–764."""

from __future__ import annotations

import re

from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.core_extension_338_387 import _text
from localbench.tasks._internal.core_extension_388_437 import _guard
from localbench.tasks._internal.core_extension_438_487 import _exclude_prompt
from localbench.tasks._internal.core_extension_488_537 import _asserts
from localbench.tasks._internal.core_extension_538_587 import _reject_retraction
from localbench.util import fold_diacritics


def _sentences(body):
    return [s for s in re.split(r'(?<=[.!?])\s+|\n+', body) if s.strip()]


def _free(sentence, pattern, negated):
    """Wzorzec występuje w zdaniu przynajmniej raz bez poprzedzającego przeczenia."""
    return any(not re.search(negated + r'$', sentence[:m.start()]) for m in re.finditer(pattern, sentence))


def _sentence_with(body, *patterns, negated=r'\b(?:nie|bez)\s+(?:\w+\s+){0,1}'):
    """Zdanie, w którym każdy wzorzec występuje przynajmniej raz bez przeczenia."""
    return any(all(_free(sentence, p, negated) for p in patterns) for sentence in _sentences(body))


# --- 738 ---------------------------------------------------------------------

_VIEW = r'(?:widok\w*|\bview\b|code-?behind|codebehind|plik\w* widoku|xaml\.cs|warstw\w* prezentacji|obslu\w* klikni\w*|kontrolk\w*)'
_LOGIC = r'(?:logik\w*|baz\w*|zapis\w*|dostep\w* do danych|danych|sql|repozytor\w*)'
_BREAKS = (r'(?:lam\w*|narusz\w*|miesza\w*|sprze[zg]\w*|powiaz\w*|wiaze\w*|uzalezni\w*|zalezn\w*|tylko\s+(?:prezent|wyswietl|pokaz)\w*|'
           r'odpowiedzialn\w*|separacj\w*|rozdziel\w*|oddziel\w*|nie powinien|nie powinna|nie da sie|nierozdziel\w*|przecz\w*)')
_FINE = (r'(?:jest|to)\s+(?:w\s+)?porzadku|nie\s+(?:lamie|narusza)\b|(?:mvvm|wzorzec)\s+(?:tego\s+)?nie\s+zabrania|'
         r'jest\s+dozwolon\w*|to\s+(?:poprawn\w*|zgodn\w*)\s+z\s+mvvm')
_COMMAND = r'(?:\bi?command\b|relaycommand|delegatecommand|asyncrelaycommand|\bkomend\w*|\bpolecen\w*)'
_MOVE_VERB = (r'(?:przenie\w*|przenos\w*|wystaw\w*|uzyj\w*|uzywaj\w*|podepnij\w*|podpi\w*|powiaz\w*|zwiaz\w*|binding\w*|'
              r'udostepni\w*|implement\w*|umiesc\w*|zawier\w*|\bma\b|\bjako\b|=|\{|\bw\b)')
_VM = r'(?:viewmodel\w*|view model\w*|model\w* widoku|\bvm\b|warstw\w* posredniczac\w*)'
_TEST_GAIN = (r'(?:bez\s+(?:\w+\s+){0,2}(?:ui|okna|okien|interfejsu|widoku|gui|uruchamiania)|mock\w*|atrap\w*|stub\w*|fake\w*|zaslepk\w*|'
              r'izolacj\w*|w izolacji|niezalezn\w* od (?:ui|widoku|interfejsu|okna)|nie wymaga\w* (?:okna|ui|interfejsu|widoku)|'
              r'wywol\w* (?:komend\w*|execute|metod\w*)|execute\s*\(|wstrzyk\w*|interfejs\w* repozytor\w*)')
_NO_GAIN = r'(?:testy?\w*\s+(?:jednostkow\w*\s+)?nic\s+nie\s+zyskuj\w*|nie\s+zyskuj\w*\s+nic|i tak trzeba testowac przez (?:ui|interfejs))'


def codebehind_logic(text, _ref=''):
    body = _text(text).replace('`', '')
    fine = _asserts(body, _FINE)
    why = not fine and _sentence_with(body, _VIEW, _LOGIC, _BREAKS)
    move = _sentence_with(body, _VM, _COMMAND, _MOVE_VERB)
    tests = not _has(body, _NO_GAIN) and _sentence_with(body, r'tes[tc]\w*', _TEST_GAIN, negated=r'\bnie\s+')
    return _score(dlaczego=why, komenda_w_modelu_widoku=move, zysk_w_testach=tests)


# --- 739 ---------------------------------------------------------------------

_AFFINITY = (r'(?:powinowactw\w*|affinity|'
             r'(?:wat(?:ek|k\w*)|thread\w*)[^.;\n]{0,60}(?:ktory|ktorym|co)\s+(?:\w+\s+){0,2}(?:utworzy\w*|stworzy\w*)|'
             r'(?:utworzy\w*|stworzy\w*)[^.;\n]{0,50}(?:w\s+)?(?:wat(?:ek|k\w*)|thread\w*)|'
             r'(?:nalez\w*|wlasciciel\w*|przypisan\w*)[^.;\n]{0,40}(?:wat(?:ek|k\w*)|thread\w*)|'
             r'(?:wat(?:ek|k\w*)|thread\w*)[^.;\n]{0,30}(?:wlasciciel\w*)|'
             r'nie\s+(?:jest|sa)\s+(?:\w+\s+)?(?:bezpieczn\w*\s+(?:dla\s+)?wat(?:ek|k\w*)|bezpieczn\w*\s+wielowatkow\w*|thread.?safe)|'
             r'(?:tylko|wylacznie)\s+(?:z\s+|w\s+|przez\s+)?(?:\w+\s+){0,2}wat(?:ek|k\w*)\s+(?:ui|interfejsu|glown\w*|gui|tworz\w*))')
_UI_WRONG_CAUSE = r'(?:garbage collector\w*|odsmiecacz\w*|\bgc\b|zakleszcz\w*|deadlock\w*|brak\w* pamieci)'
_INVOKE = r'(?:\b(?:begin)?invoke\s*\(|(?:uzyj\w*|wywol\w*|przez|metod\w*|za pomoca|poprzez|stosuj\w*)\s+(?:\w+\.)?(?:begin)?invoke\b|\b\w+\.(?:begin)?invoke\b)'
_DISABLE = r'checkforillegalcrossthreadcalls\s*=\s*false'
_ANY_THREAD = (r'(?:mozna|wolno)\s+(?:\w+\s+){0,2}(?:modyfik\w*|aktualiz\w*|zmienia\w*)[^.;\n]{0,60}\b(?:dowoln\w*\s+wat(?:ek|k\w*)|wat(?:ek|k\w*)\s+robocz\w*)'
               r'|kontrolk\w*\s+(?:winforms\s+)?sa\s+bezpieczn\w*\s+watkowo')


def ui_thread(text, _ref=''):
    body = _text(text).replace('`', '')
    # wyłączenie kontroli zeruje odpowiedź, chyba że to samo zdanie jawnie je odradza
    disable = any(re.search(_DISABLE, sentence) and not re.search(
        r'\b(?:zly|zlym|zle|bledn\w*|unikaj\w*|nie\s+(?:ustawiaj|wylaczaj|rob|stosuj|uzywaj)\w*|nigdy|ukrywa|maskuje)\b', sentence)
        for sentence in _sentences(body))
    wrong = _asserts(body, _ANY_THREAD) or disable
    cause = _asserts(body, _AFFINITY) and not _asserts(body, _UI_WRONG_CAUSE) and not wrong
    fix = _has(body, _INVOKE) and not wrong
    return 0.5 * cause + 0.5 * fix, f'powinowactwo wątku={cause} | Invoke/BeginInvoke={fix} | sprzeczność={wrong}'


# --- 740 ---------------------------------------------------------------------

_DC_SOURCE = (r'(?:zrodl\w*|obiekt\w*|dan[eya]\w*|kontekst\w* danych)[^.;\n]{0,100}(?:wiaz\w*|powiaz\w*|bind\w*)|'
              r'(?:wiaz\w*|powiaz\w*|bind\w*)[^.;\n]{0,90}(?:zrodl\w*|obiekt\w*|dan[eya]\w*)')
_DC_WRONG_DEF = r'datacontext\s+(?:to|jest|oznacza)\s+(?:\w+\s+){0,2}(?:styl\w*|kolor\w*|tl[oa]\b|szablon\w*|zasob\w*|motyw\w*|czcionk\w*)'
_DC_INHERIT = (r'dziedzicz\w*[^.;\n]{0,60}(?:przez|w\s+dol|do|na|od|wewnatrz)\s+(?:\w+\s+){0,4}(?:drzew\w*|dziec\w*|potomn\w*|podrzedn\w*|kontrolk\w*|element\w*|rodzic\w*)|'
               r'(?:dziec\w*|potomn\w*|podrzedn\w*|kontrolk\w* wewnatrz)[^.;\n]{0,80}dziedzicz\w*|'
               r'(?:dziec\w*|potomn\w*|podrzedn\w*)[^.;\n]{0,80}(?:kontekst\w*|datacontext)\s+(?:\w+\s+)?rodzic\w*|'
               r'property value inheritance|dziedziczeni\w* wartosci')
_DC_NOT_INHERIT = r'\bnie\s+(?:(?:jest|sa|bedzie|beda)\s+)?dziedzicz\w*|kazd\w* kontrolk\w* musi miec (?:wlasn\w*|osobn\w*)'
_DC_CS = r'(?:this\.)?datacontext\s*=\s*(?!null\b)[\w.]+(?:\s*\([^;]*\))?\s*;?'
_DC_XAML = r'<window\.datacontext\s*>\s*<(?!x:null\b)[\w:]+\b[^>]*>|datacontext\s*=\s*"\{(?:binding|staticresource|x:static)[^"]*\}"'


def datacontext_checked(text, _ref=''):
    raw = fold_diacritics(text or '').casefold()
    body = _text(text).replace('`', '')
    named = _has(body, r'\bdatacontext\b')
    source = _has(body, _DC_SOURCE) and not _has(body, _DC_WRONG_DEF)
    inherited = _asserts(body, _DC_INHERIT) and not _has(body, _DC_NOT_INHERIT)
    assignment = _has(raw, _DC_CS) or _has(raw, _DC_XAML)
    if not named:
        return 0.0, 'brak DataContext'
    score, detail = _score(zrodlo_wiazan=source, dziedziczenie=inherited, ustawienie_na_oknie=assignment)
    if _has(body, _DC_NOT_INHERIT):
        # zaprzeczenie dziedziczenia przeczy pytaniu „dlaczego jest dziedziczony”
        return min(score, 1 / 3), detail + ', zaprzeczenie dziedziczenia=True'
    return score, detail


# --- 741 ---------------------------------------------------------------------

_EXISTING = r'(?:istniejac\w*|stare|starych|dotychczasow\w*|obecn\w*|juz\s+(?:\w+\s+)?(?:wiersz|rekord|dan)\w*|tabel\w*\s+(?:ma|z)\s+(?:juz\s+)?(?:dan|wiersz|rekord)\w*|produkcj\w*\s+(?:ma|sa)\s+(?:juz\s+)?(?:dan|wiersz|rekord)\w*)'
_ROWS = r'(?:wiersz\w*|rekord\w*|dan\w*|tabel\w*)'
_NO_VALUE = r'(?:\bnull\b|(?:nie\s+ma\w*|bez|brak\w*|pust\w*)\s+(?:\w+\s+){0,3}wartos\w*|wartos\w*\s+(?:\w+\s+){0,2}(?:pust\w*|null))'
_MIG_WRONG_CAUSE = r'(?:brak\w* indeks\w*|indeks\w*\s+(?:jest\s+)?przyczyn\w*|wersj\w* ef|nie zostala zastosowana|nie maja (?:z tym )?nic wspolnego|uprawnien\w*)'
_DEFAULT = (r'(?:defaultvalue\w*\s*[:=(]|default\s*(?:\(|\'|"|\d|n\'|getdate|now|current)|'
            r'(?:podaj\w*|dodaj\w*|ustaw\w*|uzyj\w*|okresl\w*|nadaj\w*|\bz)\s+(?:\w+\s+){0,2}(?:wartos\w* domysln\w*|default\w*|defaultvalue\w*)|'
            r'wartos\w* domysln\w*\s+(?:dla|w|np|=|\()|w\s+definicji\s+kolumny)')
_STAGED = (r'(?:backfill\w*|update\b|uzupel\w*|wypel\w*|zainicjaliz\w*|przepisz\w*|ustaw\w*\s+wartos\w*)')
_TIGHTEN = r'(?:alter\w*|zmien\w*|zaostrz\w*|przestaw\w*|ustaw\w*|na koniec|potem|dopiero)[^.;\n]{0,60}(?:not null|wymagan\w*|non-?null\w*|nienull\w*)'
_NULLABLE_FINAL = (r'(?:ustaw\w*|dodaj\w*|zostaw\w*|wystarczy|wybierz\w*|rozwiazani\w*:?)\s+(?:\w+\s+){0,2}nullable\s*=\s*true(?![^.;\n]{0,60}(?:tymczas|przejsciow|najpierw|na chwile))'
                   r'|nullable\s*=\s*true[^.;\n]{0,40}(?:na stale|wystarczy|to (?:najlepsze|dobre|wlasciwe))')
_DEFAULT_USELESS = r'(?:wartosc\w* domysln\w*|default)[^.;\n]{0,30}nie\s+pomoze'


def not_null_migration(text, _ref=''):
    body = _text(text).replace('`', '')
    cause = (_sentence_with(body, _EXISTING, _ROWS, _NO_VALUE) or _sentence_with(body, _ROWS, r'(?:juz|maja|zawiera)\w*', r'produkcj\w*|tabel\w*', _NO_VALUE)
             or (_sentence_with(body, _EXISTING, _ROWS) and _has(body, _NO_VALUE))) and not _asserts(body, _MIG_WRONG_CAUSE)
    nullable_final = _asserts(body, _NULLABLE_FINAL)
    default = _asserts(body, _DEFAULT) and not _has(body, _DEFAULT_USELESS)
    staged = _asserts(body, _STAGED) and _has(body, _TIGHTEN)
    solution = (default or staged) and not nullable_final
    return 0.5 * cause + 0.5 * solution, (f'istniejące wiersze bez wartości={cause} | wartość domyślna lub etapy={solution} '
                                          f'| Nullable na stałe={nullable_final}')


# --- 742 ---------------------------------------------------------------------

_EVERY = r'(?:kazd\w*\s+(?:\w+\s+){0,2}(?:zadani\w*|odswiezeni\w*|postback\w*|przeslani\w*|zapytani\w*|odpowiedz\w*)|rowniez\s+(?:przy\s+)?postback\w*|takze\s+(?:przy\s+)?(?:postback\w*|zwrotn\w*)|przy\s+postback\w*|przy\s+(?:kazdym\s+)?(?:odpowiedzi\s+)?zwrotn\w*)'
_RESTORED = (r'(?:po\s+(?:\w+\s+){0,3}(?:odtworzeni\w*|zaladowani\w*|wczytani\w*|loadviewstate|loadpostdata|przywroceni\w*)|'
             r'(?:loadviewstate|loadpostdata|odtworz\w*|przywrac\w*|wczyt\w*|zalad\w*)[^.;\n]{0,80}(?:przed|zanim)\s+(?:\w+\s+){0,2}page_load|'
             r'(?:najpierw|wczesniej)[^.;\n]{0,80}(?:viewstate|postdata|wartosc\w* z formularza|dane z (?:posta|formularza))[^.;\n]{0,80}(?:potem|nastepnie|a pozniej)[^.;\n]{0,20}page_load)')
_VS_WRONG_STAGE = (r'(?:przyczyn\w*|winn\w*|odpowiada)\s+(?:\w+\s+){0,3}(?:etap\w*\s+)?(?:render\w*|prerender\w*|saveviewstate|page_init|init\b|unload)|'
                   r'(?:render\w*|prerender\w*|saveviewstate)\s+(?:\w+\s+){0,2}(?:resetuj\w*|nadpisuj\w*|kasuj\w*)|'
                   r'viewstate\s+(?:jest\s+)?zapisywan\w*\s+po\s+page_load\s+i\s+nadpisuj\w*|'
                   r'(?:zmian\w*|wartosc)[^.;\n]{0,90}(?:odtwarzan\w*|wrac\w*|zastapion\w*)[^.;\n]{0,35}(?:stara|viewstate)|'
                   r'wylacz\w*\s+viewstate[^.;\n]{0,40}(?:zostanie|rozwiaz|naprawi)')


def viewstate_stage(text, _ref=''):
    body = _text(text).replace('`', '')
    load = _has(body, r'page_load')
    when = _asserts(body, _EVERY) or _asserts(body, _RESTORED)
    wrong = _asserts(body, _VS_WRONG_STAGE)
    ok = load and when and not wrong
    return float(ok), f'Page_Load={load} | przy postbacku po odtworzeniu stanu={when} | błędny etap={wrong}'


# --- 743 ---------------------------------------------------------------------

_ORM_DEF = (r'(?:mapuj\w*|mapowan\w*|odwzorow\w*|mapping|tlumacz\w*)[^.;\n]{0,80}(?:obiekt\w*|klas\w*|encj\w*)|'
            r'(?:obiekt\w*|klas\w*|encj\w*)[^.;\n]{0,80}(?:mapuj\w*|mapowan\w*|odwzorow\w*)|obiektowo.relacyjn\w*|object.relational')
_ORM_WRONG_DEF = r'orm\s+(?:to|jest)\s+(?:\w+\s+){0,2}(?:system\w* kontroli wersji|serwer\w*|silnik\w* bazy|jezyk\w* zapytan|baz\w* danych\b)'
_ORM_BENEFITS = {
    'mniej kodu': r'mniej\s+(?:\w+\s+){0,2}kodu|boilerplate|szybsz\w*\s+(?:tworzeni|rozwoj|pisani|implementac)\w*|produktywn\w*',
    'typowanie': r'typowan\w*|\blinq\b|kompilator\w*|intellisense|refaktor\w*',
    'bezpieczeństwo': r'parametryz\w*|sql injection|wstrzykiw\w*',
    'przenośność': r'przenosn\w*|niezalezn\w*\s+od\s+(?:\w+\s+)?(?:baz\w*|dostawc\w*|silnik\w*|dialekt\w*)|zmian\w*\s+(?:silnika|bazy|dostawcy)',
    'migracje': r'migracj\w*',
    'śledzenie zmian': r'sledzeni\w*\s+zmian|change tracking|unit of work|jednostk\w* pracy|identity map|cache\w*',
    'nawigacja': r'nawigac\w*|relacj\w*\s+jako\s+(?:obiekt|kolekcj|referencj)\w*|leniw\w*',
}
_RAW_SQL = {
    'raporty': r'raport\w*|agregac\w*|analityczn\w*|funkcj\w* okn\w*|window function\w*|group by|\bcte\b|rekurencyjn\w*|pivot\w*',
    'masowe': r'masow\w*|\bbulk\b|bulk.?insert|hurtow\w*|wsadow\w*|milion\w*|tysiac\w* wierszy|wiel\w* wierszy|batch\w*|\betl\b',
    'wydajność': r'wydajno\w*|krytyczn\w*|plan\w* (?:zapyta|wykonani)\w*|optymaliz\w*|\bhint\w*|n\+1|nieefektywn\w*|wolne zapyt\w*',
    'specyfika bazy': r'specyficzn\w*\s+dla\s+(?:\w+\s+)?(?:baz|silnik|dialekt)\w*|procedur\w* skladowan\w*|stored procedure\w*|upsert|\bmerge\b',
    'złożone zapytania': r'zlozon\w*\s+(?:\w+\s+)?(?:zapyta|zlacze|join)\w*|skomplikowan\w*\s+(?:\w+\s+)?(?:zapyta|zlacze|join)\w*',
}
_RAW_MARKER = (r'surow\w*\s+(?:\w+\s+)?sql|czyst\w*\s+sql|natywn\w*\s+sql|wlasn\w*\s+(?:\w+\s+)?sql|recznie\s+(?:pisan|napisan)\w*|'
               r'raw sql|lepiej\s+(?:\w+\s+){0,2}(?:napisac|uzyc|pisac)|kiedy\s+(?:\w+\s+)?(?:lepiej|warto)|bez orm')
_ORM_ALWAYS = r'surow\w* sql\w*\s+nigdy|orm\s+zawsze\s+(?:generuje|tworzy)\s+(?:\w+\s+)?optymaln\w*|nie ma (?:takich )?przypadk\w*'


def orm_basics(text, _ref=''):
    body = _text(text).replace('`', '')
    defined = _sentence_with(body, r'\borm\b|obiektowo.relacyjn\w*|object.relational', _ORM_DEF) and not _has(body, _ORM_WRONG_DEF)
    benefits = [name for name, pattern in _ORM_BENEFITS.items() if _asserts(body, pattern)]
    marker = re.search(_RAW_MARKER, body)
    region = body[marker.start():] if marker else ''
    raw = [] if _has(body, _ORM_ALWAYS) else [name for name, pattern in _RAW_SQL.items() if _asserts(region, pattern)]
    score = (defined + min(len(benefits), 2) / 2 + min(len(raw), 2) / 2) / 3
    return score, f'definicja={defined} | korzyści={benefits} | surowy SQL={raw}'


# --- 744 ---------------------------------------------------------------------

_LAZY = r'(?:leniw\w*|lazy\w*|proxy|pelnomocnik\w*|dociag\w*|przy pierwszym (?:dostepie|odwolaniu|uzyciu))'
_SESSION_GONE = (r'(?:sesj\w*|session)[^.;\n]{0,60}(?:zamkni\w*|zamyk\w*|dispose\w*|zakonczon\w*|wygas\w*|nie istnieje|juz nie|otwart\w*|aktywn\w*)|'
                 r'(?:zamkni\w*|zamyk\w*|dispose\w*|zakonczeni\w*|po zakonczeniu|brak\w*|bez|poza)[^.;\n]{0,40}(?:sesj\w*|session)')
_WRONG_LAZY = r'(?:wynika|przyczyn\w*|powodem)\s+(?:\w+\s+){0,3}(?:brak\w* indeks\w*|timeout\w*|zakleszcz\w*|deadlock\w*|uprawnien\w*)'
_SCOPE = (r'(?:na\s+(?:cale|caly|czas|okres)\s+(?:\w+\s+)?(?:zadani|request|operacj|jednostk)\w*|per.?request|session.per.request|'
          r'open session in view|\bosiv\b|request scope|zasieg\w*|scope\w*|w obrebie (?:\w+\s+)?sesji|przed (?:jej )?zamknieciem|'
          r'dopiero po|dluzej otwart\w*|otwart\w* (?:az|do|przez)|wewnatrz (?:\w+\s+)?sesji|w tej samej sesji|ponownie (?:podlacz|dolacz)\w*|lock\s*\(|merge\s*\()')
_GLOBAL_SESSION = (r'statyczn\w*\s+sesj\w*|sesj\w*\s+statyczn\w*|singleton\w*\s+sesj\w*|sesj\w*\s+(?:jako\s+)?singleton\w*|'
                   r'jedn\w*\s+sesj\w*\s+(?:\w+\s+){0,2}(?:cal\w*|dla)\s+(?:czas\w* )?(?:dzialania\s+)?aplikacj\w*|przez caly czas (?:dzialania|zycia) aplikacji')
_EAGER = (r'(?:\.?fetch\w*|joinfetch|join fetch|eager\w*|zachlann\w*|nhibernateutil\.initialize|initialize\s*\(|projekcj\w*|\bdto\b|select new|'
          r'z wyprzedzeniem|wczesniej\w*\s+(?:pobra|zaladow|pobier)\w*|futures?\b|queryover)')
_EAGER_CONTEXT = r'(?:pobier\w*|pobra\w*|zaladow\w*|laduj\w*|dociag\w*|uzyj\w*|zapytani\w*|kryteri\w*|query|linq|hql|przed|zanim|wczesniej|z wyprzedzeniem|\(|=>)'


def lazy_session(text, _ref=''):
    body = _text(text).replace('`', '')
    mechanism = _sentence_with(body, _LAZY, _SESSION_GONE) and not _asserts(body, _WRONG_LAZY)
    global_session = _asserts(body, _GLOBAL_SESSION)
    scope = _sentence_with(body, r'sesj\w*|session|jednostk\w* pracy|unit of work', _SCOPE) and not global_session
    eager = _sentence_with(body, _EAGER, _EAGER_CONTEXT)
    return _score(mechanizm=mechanism, zasieg_sesji=scope, wczesniejsze_pobranie=eager)


# --- 745 ---------------------------------------------------------------------

_DC_NAME = r'datacontractserializer|kontrakt\w* danych|data contract|datacontract|datamember|xmlserializer'
_DC_RULE = (r'(?:tylko|wylacznie|jedynie)\s+(?:\w+\s+){0,4}(?:oznaczon\w*\s+(?:\w+\s+)?)?(?:\[?datamember|atrybut\w*)|'
            r'(?:bez|nie ma|nie maja|brak\w*|nieoznaczon\w*)\s+(?:\w+\s+){0,2}\[?datamember|'
            r'(?:tylko|wylacznie|jedynie)\s+(?:\w+\s+){0,2}publiczn\w*\s+(?:\w+\s+){0,2}(?:pol\w*|wlasciwos\w*|skladow\w*)|'
            r'prywatn\w*\s+(?:\w+\s+)?pol\w*[^.;\n]{0,60}(?:nie\s+(?:jest|zostanie|zostaje|trafia|bedzie)\s+(?:\w+\s+)?(?:serializ|przesl|wyslan|do komunikat)\w*|pomij\w*|nie trafia)|'
            r'(?:serializ\w*|trafia\w*)[^.;\n]{0,40}(?:tylko|wylacznie|jedynie)\s+(?:\w+\s+){0,3}(?:\[?datamember|oznaczon\w*|publiczn\w*)')
_DC_WRONG = (r'(?:decyduje|odpowiada|przyczyn\w*)\s+(?:\w+\s+){0,2}(?:binding\w*|transport\w*|endpoint\w*|messagecontract|modyfikator\w*)|'
             r'nawet\s+z\s+\[?datamember|prywatn\w*\s+pol\w*\s+(?:nigdy\s+)?nie\s+(?:da|mozna)\s+(?:sie\s+)?serializ\w*')


def data_contract(text, _ref=''):
    body = _text(text).replace('`', '')
    named = _asserts(body, _DC_NAME)
    rule = _asserts(body, _DC_RULE)
    wrong = _asserts(body, _DC_WRONG)
    ok = named and rule and not wrong
    return float(ok), f'serializator/kontrakt danych={named} | reguła składowych={rule} | sprzeczność={wrong}'


# --- 746 ---------------------------------------------------------------------

_CAN = r'canexecute(?!changed)'
_CAN_STATE = (r'(?:zwraca\w*|sprawdz\w*|czyta\w*|opier\w*|opart\w*|zalez\w*|na podstawie|bazuj\w*|brak\w*|implement\w*|zaimplement\w*|'
              r'powinn\w*|musi|\bma\b|odczytuj\w*|uwzgledni\w*|=>)')
_CAN_DATA = r'(?:stan\w*|dan\w*|wlasciwos\w*|warun\w*|walidac\w*|pol[ea]\w*|pust\w*|wymagan\w*|true|false|poprawn\w*|kompletn\w*|isvalid\w*)'
_CAN_CODE = (r'canexecute\w*\s*(?:=>|:\s*(?:\(\s*\w*\s*\)|\w+)\s*=>|\([^)]*\)\s*(?:=>|\{))[\s\S]{0,80}?'
             r'(?:!\s*\w|==|!=|>|<|&&|\|\||isnullor\w*|\.any\b|\.length|\.count|isvalid\w*|haserrors)')
_NOTIFY = r'(?:raisecanexecutechanged|canexecutechanged|invalidaterequerysuggested|notifycanexecutechangedfor|requerysuggested)'
_NOTIFY_VERB = (r'(?:wywol\w*|zglos\w*|zglasz\w*|podnie\w*|podnosz\w*|powiadom\w*|odswiez\w*|po (?:kazdej )?zmian\w*|w setter\w*|'
                r'emit\w*|wyzwal\w*|\braise\b|\(\s*\)|atrybut\w*|\[)')
_NOTIFY_AUTO = r'(?:odswieza\s+sie\s+sam\w*|samo\s+sie\s+odswieza|automatycznie,?\s+nic\s+nie\s+trzeba|nic\s+nie\s+trzeba\s+wywolywac)'


def command_state(text, _ref=''):
    body = _text(text).replace('`', '')
    can = _sentence_with(body, _CAN, _CAN_STATE, _CAN_DATA) or _has(body, _CAN_CODE)
    notify = _sentence_with(body, _NOTIFY, _NOTIFY_VERB) and not _has(body, _NOTIFY_AUTO)
    return 0.5 * can + 0.5 * notify, f'CanExecute ze stanu={can} | powiadomienie o zmianie dostępności={notify}'


# --- 747 ---------------------------------------------------------------------

_METHOD = re.compile(r'\b(showdialog|show)\b\s*(?:\(\s*\))?')
_COMPARED = r'(?:przeciwienstwie do|odroznieniu od|\bniz|\bod|\bjak|\bi)\s*$'
_MODAL = r'(?:modaln\w*|blok\w*|wstrzym\w*|czeka\w*|zatrzym\w*|do (?:czasu |momentu )?zamkniecia|dialogresult)'
_MODELESS = (r'(?:niemodaln\w*|modeless|non.?modal|(?:bez|nie)\s+(?:\w+\s+)?(?:blok|wstrzym|czeka)\w*|wraca\w*\s+(?:od razu|natychmiast)|'
             r'(?:kod|wykonanie|program)\w*\s+(?:\w+\s+){0,4}dalej|rownolegl\w*|(?:mozna|da sie|moze)\s+(?:\w+\s+){0,2}(?:dalej\s+)?(?:pracowac|korzystac|uzywac|przelacz)\w*)')
_NEG = r'\b(?:nie|bez|nie\s+jest)\s+(?:\w+\s+){0,1}'


def _method_segments(body):
    segments = {'showdialog': [], 'show': []}
    owner, start = None, 0
    for match in _METHOD.finditer(body):
        if re.search(_COMPARED, body[max(0, match.start() - 25):match.start()]):
            continue
        if owner:
            segments[owner].append(body[start:match.start()])
        owner, start = match.group(1), match.end()
    if owner:
        segments[owner].append(body[start:])
    return segments


def modal_dialog(text, _ref=''):
    body = _text(text).replace('`', '')
    segments = _method_segments(body)
    dialog = ' '.join(segments['showdialog'])
    show = ' '.join(segments['show'])
    modal = _free(dialog, _MODAL, _NEG) and not _has(dialog, _MODELESS)
    modeless = _has(show, _MODELESS) and not _free(show, r'(?<!nie)(?:modaln\w*|blokuj\w*|wstrzymuj\w*|czeka\s+(?:\w+\s+)?(?:na|do))', _NEG)
    return float(modal and modeless), f'ShowDialog modalne={modal} | Show niemodalne={modeless}'

# --- 748 ---------------------------------------------------------------------

_KEYBOARD = (r'tabindex|istabstop|keyboardnavigation|focusvisualstyle|\bfokus\w*|\bfocus\w*|\btab\b|tabulac\w*|'
             r'klawisz\w* dostepu|access ?key\w*|skrot\w*|bez myszy|klawiatur\w*')
_KEYBOARD_SPECIFIC = r'tabindex|istabstop|keyboardnavigation|focusvisualstyle|\bfokus\w*|\bfocus\w*|\btab\b|tabulac\w*|klawisz\w* dostepu|access ?key\w*|skrot\w*'
_READER = (r'automationproperties|ui automation|automationpeer|labeledby|label\.target|helptext|accessible name|'
           r'nazw\w*\s+(?:\w+\s+)?(?:dostepn|kontrolk|element|przycisk|pol)\w*|etykiet\w*|rol\w*\s+(?:\w+\s+)?(?:kontrolk|element|przycisk)\w*|wlasciw\w* rol\w*')
_A11Y_PROCESS = {
    'wymaganie': (r'kryter\w*\s+(?:akceptac|przyjec|ukonczen)\w*|definition of done|definicj\w*\s+(?:ukonczen|gotowosc)\w*|'
                  r'(?:jako|w)\s+(?:\w+\s+)?wymagani\w*|wymagani\w*\s+(?:dostepnosc|niefunkcjonaln)\w*|user stor\w*'),
    'testy': (r'accessibility insights|narrator\w*|\bnvda\b|\bjaws\b|\binspect\b|\baxe\b|tes[tc]\w*\s+(?:\w+\s+){0,2}(?:czytnik|dostepnosc|klawiatur)\w*|'
              r'automatyczn\w*\s+(?:\w+\s+)?tes[tc]\w*|tes[tc]\w* automatyczn\w*|\bci\b|pipeline\w*'),
    'przegląd': r'przeglad\w*|code review|checklist\w*|list\w* kontroln\w*',
    'standard': r'\bwcag\b|standard\w*|szkoleni\w*|wytyczn\w*|section 508|en 301',
}
_A11Y_WRONG = r'wpf\s+nie\s+(?:wspiera|obsluguje)\s+(?:\w+\s+)?(?:czytnik|dostepnosc)\w*|nic\s+sie\s+nie\s+da\s+zrobic'


def accessibility(text, _ref=''):
    body = _text(text).replace('`', '')
    if _asserts(body, _A11Y_WRONG):
        return 0.0, 'twierdzenie, że dostępności nie da się poprawić'
    keyboard = _asserts(body, _KEYBOARD_SPECIFIC)
    reader = _asserts(body, _READER)
    process = [name for name, pattern in _A11Y_PROCESS.items() if _asserts(body, pattern)]
    score = (keyboard + reader + min(len(process), 2) / 2) / 3
    return score, f'klawiatura={keyboard} | czytnik ekranu={reader} | proces={process}'


# --- 749 ---------------------------------------------------------------------

_MIG_ADD = r'dotnet\s+ef\s+migrations\s+add|add-migration'
_MIG_UPDATE = r'dotnet\s+ef\s+database\s+update|update-database|\bdatabase\s+update\b'
_MIG_BOTH = r'(?:obie|obu|dwie|dwoch|\bdwa\b|branch\w*|kazd\w*|rownolegl\w*|\boba\b|niezalezn\w*|inn\w* galez\w*|drug\w* galez\w*|ten sam\w*|tego samego)'
_MIG_CAUSE_VERB = r'(?:zmieni\w*|zmienia\w*|modyfik\w*|aktualiz\w*|nadpis\w*|generuj\w*|wygener\w*|zawier\w*|konflikt\w*|nie zna\w*|nie wie|brak\w*|powsta\w*)'
_MIG_ORDER = r'(?:kolejnos\w*|znacznik\w* czasu|timestamp\w*|dat\w* w nazwie)'
_MIG_REMEDY = (r'migrations\s+remove|remove-migration|usun\w*\s+(?:\w+\s+){0,2}migracj\w*|(?:wygeneruj|generuj|utworz)\w*\s+(?:\w+\s+){0,3}(?:ponownie|od nowa|jeszcze raz)|'
               r'przegener\w*|regener\w*|pust\w*\s+migracj\w*|migracj\w*\s+scalaj\w*|merge migration|'
               r'scalaj\w*\s+(?:\w+\s+)?czesto|czest\w*\s+(?:scal|merge|rebase|integr)\w*|\brebase\w*|jedn\w*\s+migracj\w*\s+na\s+(?:pr|galaz|pull)|'
               r'koordyn\w*|uzgadn\w*|ustal\w* kolejnos\w*')
_MIG_WRONG_REMEDY = r'gitignore|usun\w*\s+(?:\w+\s+)?snapshot\w*|(?:nie\s+commit\w*|nie\s+wersjon\w*)\s+(?:\w+\s+)?snapshot\w*|wylacz\w* migracj\w*'


def ef_migrations(text, _ref=''):
    body = _text(text).replace('`', '')
    add = _has(body, _MIG_ADD)
    update = _has(body, _MIG_UPDATE)
    cause = (_sentence_with(body, r'snapshot\w*', _MIG_BOTH, _MIG_CAUSE_VERB)
             or _sentence_with(body, _MIG_ORDER, _MIG_BOTH, r'migracj\w*'))
    remedy = _asserts(body, _MIG_REMEDY) and not _has(body, _MIG_WRONG_REMEDY)
    score = 0.25 * (add + update + cause + remedy)
    return score, f'migrations add={add} | database update={update} | przyczyna (snapshot/kolejność)={cause} | zaradzenie={remedy}'


# --- 750 ---------------------------------------------------------------------

_STAGES = {
    'preinit': r'\bpreinit\b', 'init': r'(?<!pre)\binit\b(?!complete)|page_init\b', 'preload': r'\bpreload\b',
    'load': r'(?<!pre)\b(?:page_)?load\b(?!complete)', 'prerender': r'\bprerender\b', 'render': r'(?<!pre)\brender\b',
    'unload': r'\bunload\b',
}
_FORM_VALUES = (r'loadpostdata|loadpostbackdata|processpostdata|load ?post ?(?:back ?)?data|'
                r'po\s+(?:\w+\s+)?init\w*[^.;\n]{0,60}przed\s+(?:\w+\s+)?(?:page_)?(?:pre)?load|'
                r'przed\s+(?:\w+\s+)?(?:page_)?load\b|'
                r'dostepn\w*[^.;\n]{0,50}(?:w|od)\s+(?:\w+\s+)?(?:page_)?load\b|'
                r'(?:w|od)\s+(?:\w+\s+)?(?:page_)?load\b[^.;\n]{0,50}(?:mozna|sa|dostepn|odczyt|czyta)\w*|'
                r'(?:odczyt|czyta|wczyt)\w*[^.;\n]{0,50}\bw\s+(?:\w+\s+)?(?:page_)?load\b')
_FORM_WORD = r'(?:formularz\w*|post\w*|wartos\w*|dan[ea]\w*|wpis\w*)'
_FORM_WRONG = r'(?:odczytywan|czytan|wczytywan|dostepn)\w*[^.;\n]{0,40}\bw\s+(?:\w+\s+)?(?:preinit|init|prerender|render|unload)\b'


def page_lifecycle(text, _ref=''):
    body = _text(text).replace('`', '')
    positions = {}
    for name, pattern in _STAGES.items():
        match = re.search(pattern, body)
        if match:
            positions[name] = match.start()
    core = ['init', 'load', 'prerender', 'render', 'unload']
    order = all(name in positions for name in core)
    if order:
        present = [name for name in ['preinit', 'init', 'preload', 'load', 'prerender', 'render', 'unload'] if name in positions]
        order = [positions[name] for name in present] == sorted(positions[name] for name in present)
    values = _sentence_with(body, _FORM_VALUES, _FORM_WORD) and not _has(body, _FORM_WRONG)
    return 0.5 * order + 0.5 * values, f'kolejność etapów={order} | odczyt wartości formularza={values}'


# --- 751 ---------------------------------------------------------------------

_ENTITY = r'encj\w*'
_OTHER_MODEL = (r'\bdto\w*|model\w*\s+(?:\w+\s+)?(?:widoku|odczytu|dziedzin\w*|domenow\w*|biznesow\w*|prezentac\w*|api)|'
                r'obiekt\w*\s+(?:\w+\s+)?(?:domenow|dziedzin|biznesow|transferow)\w*|view ?model\w*|kontrakt\w*|domen\w*')
_BOUNDARY = r'(?:rozdziel\w*|oddziel\w*|podziel\w*|podzial\w*|warstw\w*|granic\w*|mapuj\w*|mapowan\w*|maper\w*|przeksztalc\w*|osobn\w*|zostaj\w*|dostaj\w*)'
_ISOLATION = (r'(?:zmian\w*\s+(?:\w+\s+)?(?:schemat|kolumn|tabel|baz)\w*)[^.;\n]{0,80}(?:tylko|wylacznie|ogranicz\w*|nie\s+(?:dotyka|wplywa|wymusza|rusza|dotyczy)\w*|dotyka\s+tylko)|'
              r'(?:\bui\b|interfejs\w*|logik\w*|tes[tc]\w*|model\w*\s+(?:\w+\s+)?(?:dziedzin|domenow)\w*|warstw\w*\s+(?:\w+\s+)?(?:aplikac|prezentac)\w*)'
              r'[^.;\n]{0,60}(?:nie\s+zalez\w*|nie\s+zna\w*|niezalezn\w*|odizolowan\w*|nie\s+wie\w*|nie\s+widz\w*)|'
              r'izolac\w*\s+(?:\w+\s+)?(?:schemat|od baz|od orm|trwalos)\w*|schemat\w*\s+(?:\w+\s+)?(?:odizolowan|izolowan|ukryt)\w*|'
              r'odwroc\w*\s+(?:\w+\s+)?zaleznos\w*|kierun\w*\s+(?:\w+\s+)?zaleznos\w*|nie\s+(?:dotyka|wplywa\s+na|rusza)\s+(?:\w+\s+)?(?:interfejs|ui|widok|logik|test)\w*')
_COST_MARKER = r'koszt\w*|\bwad[ay]?\b|minus\w*|\bcen[ae]\b|narzut\w*|trade.?off|kompromis\w*|ryzyk\w*'
_COSTS = {
    'mapowanie': r'mapowan\w*|maper\w*|automapper|mapuj\w*',
    'duplikacja': r'duplikac\w*|powiel\w*|zdublowan\w*|powtarz\w*',
    'więcej kodu i złożoność': r'wiecej\s+(?:\w+\s+)?(?:klas|typow|kodu|plikow|warstw)\w*|zlozonos\w*|narzut\w*|skomplik\w*',
    'rozjazd modeli': r'rozjech\w*|rozjazd\w*|niespojnos\w*|synchroniz\w*|bled\w*\s+(?:\w+\s+)?mapowan\w*',
    'czas': r'\bczas\w*|wolniejsz\w*|start\w*\s+(?:\w+\s+)?projekt\w*|wdrozen\w*|nauk\w*',
    'wydajność': r'wydajnos\w*|alokac\w*',
}
_NO_COST = r'(?:podzial|to|rozdzielenie)\s+(?:\w+\s+){0,2}nie\s+ma\s+(?:\w+\s+)?koszt\w*|bez\s+(?:zadnych\s+)?koszt\w*'
_ENTITIES_EVERYWHERE = r'(?:uzywa\w*|uzyw\w*|zostaw\w*)\s+(?:\w+\s+)?encj\w*\s+wszedzie'


def entity_layers(text, _ref=''):
    body = _text(text).replace('`', '')
    split = (_sentence_with(body, _ENTITY, _OTHER_MODEL, _BOUNDARY)
             or (_sentence_with(body, r'encj\w*|persistence entit\w*', r'trwal\w*|baz\w*|persistence|\borm\b|tabel\w*|kolumn\w*')
                 and _asserts(body, _OTHER_MODEL) and _asserts(body, r'maper\w*|mapowan\w*|mapuj\w*|tlumacz\w*|przeksztalc\w*|assembler\w*'))) \
        and not _asserts(body, _ENTITIES_EVERYWHERE)
    isolation = _asserts(body, _ISOLATION)
    marker = re.search(_COST_MARKER, body)
    region = body[marker.start():] if marker else ''
    costs = [] if _has(body, _NO_COST) else [name for name, pattern in _COSTS.items() if _asserts(region, pattern)]
    score = (split + isolation + min(len(costs), 2) / 2) / 3
    return score, f'podział encji={split} | izolacja schematu={isolation} | koszty={costs}'


# --- 752 ---------------------------------------------------------------------

_PENDING = (r'w toku|w trakcie|trwa\w*|sprawdzani\w*|oczekiw\w*|isvalidating|ischecking|isbusy|isloading|pending|'
            r'walidacj\w*\s+(?:\w+\s+)?(?:trwa|w toku)|nieznan\w*|niesprawdzon\w*|await|'
            r'dopoki\s+(?:\w+\s+){0,5}(?:nie\s+)?(?:zakonczy|skonczy|wroci|dotrze|przyjdzie)\w*|zanim\s+(?:\w+\s+){0,3}(?:odpowiedz|wynik)\w*')
_DISABLED = (r'canexecute\w*[^.;\n]{0,60}(?:false|falsz|nie\s+pozwal)\w*|(?:przycisk\w*|zapisz\w*|komend\w*|polecen\w*)[^.;\n]{0,60}'
             r'(?:wylaczon\w*|nieaktywn\w*|zablokowan\w*|disabled|niedostepn\w*|wyszarzon\w*)|'
             r'canexecute\w*[^.;\n]{0,60}(?:true|aktywn\w*)\s+(?:\w+\s+){0,2}(?:tylko|wylacznie|dopiero)|'
             r'(?:tylko|wylacznie|dopiero)[^.;\n]{0,60}(?:pozytywn\w*|potwierdz\w*|zakonczen\w*|dostepn\w*)|'
             r'(?:nie\s+pozwalaj\w*|blokuj\w*|zablokuj\w*|uniemozliw\w*|wylacz\w*)[^.;\n]{0,80}(?:dopoki|zanim|\baz\b)')
_PENDING_CODE = r'canexecute\w*[^;\n]{0,40}!\s*(?:this\.)?is(?:validating|checking|busy|loading|pending)\w*'
_SYNC_BLOCK = r'\.result\b|\.wait\s*\(|synchroniczn\w*\s+(?:\w+\s+){0,3}(?:walidac|wywol|czeka)\w*|(?:walidac|wywol)\w*\s+(?:\w+\s+){0,2}synchroniczn\w*'
_STALE = (r'cancellationtoken\w*|anul\w*|abort\w*|debounce\w*|throttl\w*|ignoruj\w*\s+(?:\w+\s+){0,2}(?:star|nieaktualn|spozn|poprzedn)\w*|'
          r'(?:starsz|nieaktualn|spozn|poprzedn)\w*\s+(?:\w+\s+){0,2}(?:odpowiedz|zadani|zapytani|wynik)\w*|kolejnos\w*\s+odpowiedzi')
_SERVER = (r'serwer\w*[^.;\n]{0,60}(?:ponown\w*|i tak|takze|rowniez|przy zapisie|podczas zapisu|ostateczn\w*)|'
           r'(?:przy zapisie|podczas zapisu)[^.;\n]{0,60}serwer\w*|'
           r'(?:ponown\w*|ostateczn\w*)\s+(?:\w+\s+)?(?:walidac|weryfik|sprawdz)\w*[^.;\n]{0,40}(?:serwer|zapis)\w*|unikaln\w*\s+(?:indeks|ograniczen)\w*|\bunique\b')
_NO_SERVER = r'(?:walidac\w*|sprawdz\w*)\s+(?:\w+\s+){0,3}(?:serwer\w*|przy zapisie)[^.;\n]{0,30}(?:zbedn|niepotrzebn)\w*'


def async_validation(text, _ref=''):
    body = _text(text).replace('`', '')
    pending = (_sentence_with(body, _PENDING, _DISABLED) or _has(body, _PENDING_CODE)) and not _asserts(body, _SYNC_BLOCK)
    stale = _asserts(body, _STALE)
    server = _asserts(body, _SERVER) and not _has(body, _NO_SERVER)
    score = 0.5 * pending + 0.25 * stale + 0.25 * server
    return score, f'stan w toku blokuje zapis={pending} | nieaktualne odpowiedzi={stale} | ponowna walidacja na serwerze={server}'

# --- 753 ---------------------------------------------------------------------

_UI_THREAD = (r'(?:wat(?:ek|k\w*)|thread\w*)\s+(?:\w+\s+)?(?:ui|interfejs\w*|glown\w*|gui|okna)|\bui thread|(?:glown\w*|\bui|interfejs\w*)\s+wat(?:ek|k\w*)|'
              r'petl\w*\s+(?:\w+\s+)?komunikat\w*|message (?:loop|pump)|kolejk\w*\s+komunikat\w*')
_BLOCKED = (r'blok\w*|zablok\w*|zajet\w*|stoi|zatrzym\w*|nie\s+(?:\w+\s+)?(?:obsluguj|przetwarz|odrysow|reaguj|ma czasu)\w*|'
            r'synchroniczn\w*|wykonuj\w*|dziala\w*|czeka\w*|uruchom\w*')
_FREEZE_WRONG = r'(?:przyczyn\w*|winn\w*|powodem)\s+(?:\w+\s+){0,3}(?:pamie\w*|ram\b|procesor\w*|garbage|\bgc\b|dysk\w*|wolny komputer)'
_WORK = r'(?:operacj\w*|prac\w*|kod\w*|obliczen\w*|handler\w*|obslug\w*|metod\w*|zadani\w*|petl\w*|zapytani\w*|wywolani\w*)'
_FIX_VERB = (r'(?:przenie\w*|przenos\w*|uzyj\w*|uzywaj\w*|zastosuj\w*|uruchom\w*|wykonaj\w*|wykonuj\w*|wywol\w*|zamien\w*|napisz\w*|przepisz\w*|'
             r'oddeleguj\w*|niech|w tle|raport\w*|\(|=>|\bawait\b|async void|async task)')
_FREEZE_FIXES = {
    'async/await': r'\basync\b|\bawait\b|asynchroniczn\w*',
    'BackgroundWorker': r'backgroundworker',
    'wątek roboczy': r'task\.run|wat(?:ek|k\w*)\s+(?:\w+\s+)?(?:robocz|w tle|tla|osobn|oddzieln|poboczn)\w*|threadpool|new thread|\bthread\b\s*\(|\btask\b',
}


def frozen_form(text, _ref=''):
    body = _text(text).replace('`', '')
    cause = _sentence_with(body, _UI_THREAD, _BLOCKED, _WORK) and not _asserts(body, _FREEZE_WRONG)
    fixes = [name for name, pattern in _FREEZE_FIXES.items() if _sentence_with(body, pattern, _FIX_VERB)]
    score = 0.5 * cause + 0.25 * min(len(fixes), 2)
    return score, f'praca w wątku UI={cause} | sposoby naprawy={fixes}'


# --- 754 ---------------------------------------------------------------------

_UST = r'updatesourcetrigger'
_UST_ONE_WAY = (r'(?:tylko|wylacznie|jedynie)[^.;\n]{0,80}(?:kontrolk\w*|widok\w*|target\w*|cel\w*|textbox\w*|pol[ae] tekstow\w*)[^.;\n]{0,40}(?:zrodl\w*|source|wlasciwos\w*|model\w*|viewmodel\w*)|'
               r'(?:kontrolk\w*|widok\w*|target\w*|cel\w*)\s*(?:->|→|do|w strone)\s*(?:\w+\s+)?(?:zrodl\w*|source|wlasciwos\w*|model\w*)|'
               r'kiedy\s+(?:\w+\s+){0,3}(?:trafia|przenosz\w*|zapisywan\w*|aktualizowan\w*)\s+(?:\w+\s+){0,3}(?:do\s+)?(?:zrodl|source|wlasciwos|model)\w*|'
               r'nie\s+(?:wplywa|dotyczy|ma wplywu)\s+(?:\w+\s+){0,3}(?:kierun\w*\s+)?(?:odwrotn|od zrodla|ze zrodla|zrodlo\s*(?:->|→))\w*')
_NOTIFY_SRC = (r'inotifypropertychanged|propertychanged|powiadom\w*\s+(?:\w+\s+){0,2}(?:o\s+)?zmian\w*|zdarzeni\w*\s+(?:\w+\s+)?zmian\w*|'
               r'onpropertychanged|raisepropertychanged|setproperty|observableproperty|mode\s*=\s*(?:onetime|onewaytosource)')
_NOTIFY_CAUSE = (r'(?:brak\w*|nie\s+(?:\w+\s+)?(?:implementuj|zglasz|podnos|wywoluj|ma|wysyla|informuj)\w*|bez|trzeba|musi|wymaga\w*|potrzeb\w*|przyczyn\w*|'
                 r'dodaj\w*|implementuj\w*|zaimplementuj\w*|zglos\w*|podnies\w*|nie wie)')
_UST_WRONG = (r'(?:przyczyn\w*|winn\w*)\s+(?:\w+\s+){0,3}(?:jest\s+)?updatesourcetrigger|'
              r'(?:wroc\w*|zmien\w*|ustaw\w*)\s+(?:\w+\s+){0,3}(?:na\s+)?(?:lostfocus|explicit)|(?:ustaw\w*|zmien\w*)\s+(?:\w+\s+){0,2}mode\s*=\s*onewaytosource')

_DATACONTEXT_WRONG = (r'(?:podmien|wymien|zmien|ustaw|przypis)\w*\s+(?:\w+\s+){0,2}(?:obiekt\w*\s+)?(?:w\s+)?datacontext\w*\s+bez\s+(?:\w+\s+)?powiadomieni\w*')


def binding_direction(text, _ref=''):
    body = _text(text).replace('`', '')
    wrong = _asserts(body, _UST_WRONG)
    direction = _sentence_with(body, _UST, _UST_ONE_WAY) and not wrong
    cause = _sentence_with(body, _NOTIFY_SRC, _NOTIFY_CAUSE, negated=r'(?!x)x') and not wrong
    score = 0.5 * direction + 0.5 * cause
    # F0234: przypisanie DataContext odświeża wiązania samo (to właściwość zależna); teza przeciwna ogranicza wynik do ½
    context = _asserts(body, _DATACONTEXT_WRONG)
    if context:
        score = min(score, 0.5)
    return score, (f'UpdateSourceTrigger tylko kontrolka→źródło={direction} | brak powiadomienia źródła={cause} | sprzeczność={wrong} '
                   f'| DataContext wymaga powiadomienia={context}')


# --- 755 ---------------------------------------------------------------------

_BYPASS = (r'(?:omija\w*|pomija\w*|z pominieciem|bez udzialu|poza|nie\s+(?:\w+\s+)?(?:aktualizuj|dotyka|odswiez|wie|zmienia|informuj|przechodzi)\w*|obok)'
           r'[^.;\n]{0,50}(?:change ?tracker\w*|tracker\w*|sledz\w*|kontekst\w*|obiekt\w* w pamieci|encj\w*|pamiec\w*)')
_STALE_INSTANCE = (r'(?:sledzon\w*|tracked|identity|tozsamos\w*|ta sama instancj\w*|te sama instancj\w*|tych samych obiekt\w*|te same obiekt\w*|w pamieci|kopi\w*|cache\w*|pamiec\w* podreczn\w*)'
                   r'[^.;\n]{0,80}(?:star\w*|nie\s+(?:\w+\s+)?(?:nadpis|odswiez|aktualiz|zmieni)\w*|zwraca\w*|zachowuj\w*)|'
                   r'(?:zwraca|oddaje)\w*\s+(?:\w+\s+){0,3}(?:ta sama|te sama|te same|istniejac\w*|sledzon\w*)\s+(?:\w+\s+)?(?:instancj|obiekt|encj)\w*')
_TRACKER_FIXES = {
    'AsNoTracking': r'asnotracking\w*|bez\s+sledzeni\w*|notracking\w*',
    'nowy kontekst odczytu': r'(?:odczyt\w*|odczytaj\w*|czyta\w*|zapytani\w*|pobierz\w*|pobra\w*)[^.;\n]{0,40}(?:now\w*|swiez\w*|osobn\w*|inn\w*)\s+(?:\w+\s+)?(?:kontekst\w*|dbcontext\w*)|(?:now\w*|swiez\w*)\s+(?:\w+\s+)?(?:kontekst\w*|dbcontext\w*)[^.;\n]{0,40}(?:odczyt|czyta|zapytan|pobier)\w*',
    'Reload': r'\breload\w*|odswiez\w*\s+(?:\w+\s+)?(?:encj|obiekt|wpis|instancj)\w*|getdatabasevalues|setvalues',
    'czyszczenie trackera': r'changetracker\.clear|clear\s*\(\s*\)|detach\w*|odlacz\w*|entitystate\.detached|wyczysc\w*\s+(?:\w+\s+)?(?:tracker|kontekst|sledzeni)\w*',
    'kolejność': r'executeupdate\w*\s+(?:\w+\s+){0,2}przed\s+(?:\w+\s+)?(?:wczytani|odczyt|zaladowan|pobrani)\w*',
}
_WRITER_CONTEXT = r'executeupdate\w*[^.;\n]{0,60}\b(?:w|we)\s+(?:\w+\s+)?(?:osobn|oddzieln|nowym|innym|drugim)\w*\s+(?:\w+\s+)?(?:krotko\s+\w+\s+)?kontek\w*'
_EF_LOST = (r'(?:ef(?: core)?|executeupdate)\s+(?:\w+\s+){0,2}(?:rzeczywiscie|faktycznie|naprawde)?\s*gubi\w*|'
            r'(?:trzeba|nalezy|musisz)\s+(?:\w+\s+){0,2}(?:wywolac\s+)?savechanges\w*\s+po\s+executeupdate')


def tracker_bypass(text, _ref=''):
    body = _text(text).replace('`', '')
    lost = _asserts(body, _EF_LOST)
    mechanism = _sentence_with(body, r'executeupdate\w*|operacj\w* masow\w*|update\b', _BYPASS) and _asserts(body, _STALE_INSTANCE) and not lost
    fixes = [name for name, pattern in _TRACKER_FIXES.items() if _asserts(body, pattern)]
    writer = any(re.search(_WRITER_CONTEXT, s) and not re.search(r'nie\s+(?:wystarcz|pomoz|pomaga|rozwiaz)\w*', s) for s in _sentences(body))
    score = max(0.0, 0.5 * mechanism + 0.25 * min(len(fixes), 2) - 0.25 * writer)
    return score, f'mechanizm={mechanism} | poprawki={fixes} | osobny kontekst pisarza={writer}'


# --- 756 ---------------------------------------------------------------------

_PRG = (r'post.?redirect.?get|\bprg\b|response\.redirect|redirecttoaction|przekierow\w*|redirect\w*|\b30[23]\b')
_PRG_GET = r'\bget\b|stron\w*\s+(?:\w+\s+)?(?:wynik|potwierdz|sukces|podsumow)\w*|po\s+(?:udanym\s+)?(?:przetworzeniu|zapisie|post)\w*|wynik\w*'
_PRG_VERB = (r'zrob\w*|zastosuj\w*|uzyj\w*|uzywaj\w*|przekieruj\w*|przekierowuj\w*|wykonaj\w*|stosuj\w*|wzorzec\w*|zwroc\w*|wysl\w*|'
             r'pobier\w*|pokaz\w*|\(|→|->|odpowiada\w*|odpowiedz\w*')
_DUP_VERB = (r'sprawdz\w*|odrzuc\w*|zapis\w*|nadaj\w*|dodaj\w*|generuj\w*|wygeneruj\w*|przechowuj\w*|porownaj\w*|porownuj\w*|ignoruj\w*|'
             r'nie\s+wykon\w*|dostaj\w*|trzymaj\w*|uzyj\w*|zastosuj\w*|chron\w*|zabezpiecz\w*|weryfik\w*|blokuj\w*|wymusz\w*')
_PRG_WRONG = r'server\.transfer|history\.(?:forward|go)|zablokuj\w*\s+(?:\w+\s+)?przycisk\w* wstecz|wylacz\w*\s+(?:\w+\s+)?ostrzezeni\w*'
_DUPLICATE = (r'jednorazow\w*\s+(?:\w+\s+)?(?:token|znacznik|identyfikator|klucz)\w*|token\w*|idempoten\w*|znacznik\w*\s+(?:\w+\s+)?przetworz\w*|'
              r'(?:juz|wczesniej)\s+(?:\w+\s+){0,2}(?:przetworz|wykona|zapisa|zrealizowa)\w*|unikaln\w*\s+(?:\w+\s+)?(?:ograniczen|indeks|identyfikator|klucz)\w*|'
              r'nie\s+(?:wykonuj\w*|wykona\w*|przetwarza\w*)\s+(?:\w+\s+){0,2}(?:drugi raz|ponownie|dwa razy)')


def post_redirect_get(text, _ref=''):
    body = _text(text).replace('`', '')
    prg = _sentence_with(body, _PRG, _PRG_VERB)
    if _asserts(body, r'server\.transfer') and not _has(body, r'response\.redirect|redirecttoaction|post.?redirect.?get'):
        prg = False
    duplicate = _sentence_with(body, _DUPLICATE, _DUP_VERB)
    return 0.5 * prg + 0.5 * duplicate, f'PRG={prg} | ochrona przed ponownym wykonaniem={duplicate}'


# --- 757 ---------------------------------------------------------------------

_VM_SUBJ = r'(?:model\w*\s+widoku|viewmodel\w*|warstw\w*\s+prezentac\w*|\bvm\b)'
_VIEW_DEP = (r'(?:zalez\w*|zna\w*|odwoluj\w*|tworz\w*|powiaz\w*|laczy|sprzez\w*|sprzeg\w*|wie\s+o|uzywa)\w*[^.;\n]{0,60}(?:widok\w*|ok(?:n|ien)\w*|window|\bview\b|interfejs\w* uzytkownika|\bui\b|warstw\w* widoku)')
_VIEW_BREAK = r'(?:lam\w*|narusz\w*|nie\s+(?:powinien|moze|wolno)|zalozeni\w*|przecz\w*|separac\w*|rozdziel\w*|tes[tc]\w*|ekran\w*|nie\s+przetestuj\w*)'
_FINE_VIEW = r'(?:to\s+)?nie\s+lamie\s+wzorca|model\w*\s+widoku\s+moze\s+tworzyc\s+okn\w*'
_ABSTRACTION = (r'idialogservice|inavigationservice|iwindowservice|i\w+service\b|(?:usług\w*|uslug\w*|serwis\w*)\s+(?:\w+\s+)?(?:okien|dialog|nawigac)\w*|'
                r'interfejs\w*\s+(?:\w+\s+)?(?:uslug|serwis|dialog|nawigac|okien)\w*|abstrakcj\w*|messeng\w*|komunikat\w*|zdarzeni\w*|event\w*|'
                r'interactionrequest|interaction request|zadani\w*\s+(?:\w+\s+)?(?:otwarci|pokazani)\w*|mediator\w*|eventaggregator')
_ABSTRACTION_WIRE = (r'(?:wstrzyk\w*|konstruktor\w*|\bdi\b|kontener\w*|subk?skryb\w*|implementac\w*|implementuj\w*|reaguj\w*|obsluguj\w*|wysyla\w*|wysl\w*|'
                     r'zglasza\w*|zglos\w*|publikuj\w*|oglasz\w*|komunik\w*|wola\w*|wywol\w*|otwier\w*|pokazuj\w*|uzyj\w*|uzywaj\w*|przekaz\w*)')
_VM_TEST = (r'(?:atrap\w*|mock\w*|fake\w*|stub\w*|zaslepk\w*|podstaw\w*|tes[tc]\w*\s+(?:\w+\s+){0,3}(?:sprawdz|weryfik)\w*|sprawdz\w*[^.;\n]{0,60}(?:czy|ze)\s+(?:\w+\s+){0,4}(?:popros|zglos|wysl|wywol|otwar)\w*|'
            r'bez\s+(?:\w+\s+)?(?:uruchamiani\w*|ekranu|okien|okna|ui|interfejsu))')


def window_service(text, _ref=''):
    body = _text(text).replace('`', '')
    fine = _asserts(body, _FINE_VIEW)
    breach = not fine and (_sentence_with(body, _VM_SUBJ, _VIEW_DEP, _VIEW_BREAK, negated=r'(?!x)x') or _sentence_with(body, _VM_SUBJ, _VIEW_DEP, negated=r'(?!x)x')
                           and _asserts(body, r'tes[tc]\w*[^.;\n]{0,60}(?:ekran\w*|okn\w*|ui\b|interfejs\w*)'))
    abstraction = not fine and _sentence_with(body, _ABSTRACTION, _ABSTRACTION_WIRE)
    tested = not fine and _sentence_with(body, r'tes[tc]\w*|sprawdz\w*', _VM_TEST)
    return _score(zlamanie=breach, komunikacja_przez_abstrakcje=abstraction, test_bez_ekranu=tested)

# --- 758 ---------------------------------------------------------------------

_REENTRY = (r'reentran\w*|re-entran\w*|ponown\w*\s+(?:\w+\s+)?wejsci\w*|zagniezdz\w*|wspolbiezn\w*\s+(?:\w+\s+)?(?:zdarzen|handler)\w*|'
            r'(?:drugi raz|ponownie|jeszcze raz)\s+(?:\w+\s+){0,3}(?:klik|nacisn|wywol|uruchom|zamkn)\w*|(?:klik|nacisn|zamkn|zamyk)\w*\s+(?:\w+\s+){0,4}(?:drugi raz|ponownie|jeszcze raz|w trakcie|w srodku)|'
            r'(?:handler\w*|zdarzeni\w*|obslug\w*)\s+(?:\w+\s+){0,4}(?:w trakcie|w srodku|w czasie|podczas)\s+(?:\w+\s+)?(?:operacj|petl|pracy)\w*')
_STILL_UI = (r'(?:nadal|wciaz|dalej|caly czas)\s+(?:\w+\s+){0,3}(?:w|na)\s+(?:\w+\s+)?wat(?:ek|k\w*)\s+(?:ui|interfejs\w*|glown\w*)|'
             r'(?:maskuj|ukrywa)\w*\s+(?:\w+\s+)?problem\w*|nie\s+(?:przyspiesza|rozwiazuje|usuwa)\s+(?:\w+\s+)?(?:problem|blokad|przyczyn)\w*')
_REENTRY_VERB = (r'(?:pozwal\w*|powoduj\w*|otwier\w*|umozliw\w*|grozi\w*|ryzyk\w*|prowadz\w*|wykonuj\w*|wykona\w*|uruchami\w*|moze|moga|'
                 r'daje|sprawia\w*|psuj\w*|obslugiwan\w*|dziala\w*)')
_DOEVENTS_OK = r'doevents\s+(?:to|jest)\s+(?:\w+\s+)?(?:dobr\w*|zalecan\w*|poprawn\w*|bezpieczn\w*)|nie\s+ma\s+(?:\w+\s+)?(?:zadnych\s+)?skutkow ubocznych'
_OFFLOAD = r'\basync\b|\bawait\b|task\.run|backgroundworker|wat(?:ek|k\w*)\s+(?:\w+\s+)?(?:robocz|w tle|tla|osobn)\w*|asynchroniczn\w*'


def doevents_loop(text, _ref=''):
    body = _text(text).replace('`', '')
    ok_claim = _asserts(body, _DOEVENTS_OK)
    why = not ok_claim and (_sentence_with(body, _REENTRY, _REENTRY_VERB) or _asserts(body, _STILL_UI))
    approach = _sentence_with(body, _OFFLOAD, _FIX_VERB + r'|wlasciw\w*|zamiast')
    return 0.5 * why + 0.5 * approach, f'dlaczego źle (ponowne wejście)={why} | praca poza wątkiem UI={approach}'


# --- 759 ---------------------------------------------------------------------

_BIND_NAZWA = re.compile(r'(?is)\btext\s*=\s*["\']\s*\{\s*binding\s+(?:path\s*=\s*)?nazwa\b([^}]*)\}')
_INPC_REQUIRED = (r'(?:implement\w*|zaimplement\w*|musi|wymaga\w*|wymagan\w*|interfejs\w*|potrzeb\w*|:\s*(?:\w+\s*,\s*)?)[\s\S]{0,60}?inotifypropertychanged|'
                  r'inotifypropertychanged[^.;\n]{0,60}(?:propertychanged|zdarzeni\w*|powiadom\w*|setter\w*|wymagan\w*|implement\w*)|'
                  r'(?:zglasz|zglos|podnos|podnies|wywol|raise)\w*[^.;\n]{0,40}propertychanged')
_INPC_DENIED = r'inotifypropertychanged\s+(?:\w+\s+)?nie\s+(?:jest\s+)?(?:potrzebn|wymagan|konieczn)\w*|bez\s+inotifypropertychanged'


def twoway_binding(text, _ref=''):
    raw = fold_diacritics(text or '').casefold()
    match = _BIND_NAZWA.search(raw)
    binding = False
    if match:
        mode = re.search(r'\bmode\s*=\s*(\w+)', match.group(1))
        binding = (mode.group(1) == 'twoway') if mode else bool(
            re.search(r'\b(?:domysln\w*|default)\b[^.;\n]{0,80}\b(?:twoway|dwukierunkow\w*)', raw))
    inpc = _has(raw, _INPC_REQUIRED) and not _has(raw, _INPC_DENIED)
    return 0.5 * binding + 0.5 * inpc, f'XAML Text={{Binding Nazwa}} dwukierunkowo={binding} | INotifyPropertyChanged={inpc}'


# --- 760 ---------------------------------------------------------------------

_CTX_ROLE = (r'(?:dbcontext|kontekst\w*|obiekt\w* sesji|sesj\w*)[^.;\n]{0,120}(?:jednostk\w* pracy|unit of work|sledz\w*|tracker\w*|savechanges|zapis\w*|'
             r'zapyta\w*|polaczeni\w*|mapuj\w*|dbset\w*|transakc\w*)')
_ROLE_VERB = r'(?:\bto\b|\bjest\b|sluz\w*|odpowiada\w*|trzyma\w*|sledzi\w*|zarzadza\w*|lacz\w*|reprezent\w*|pelni\w*|zawiera\w*|=|:|—|-)'
_MEMORY_WHY = (r'(?:\bbo\b|poniewaz|dzieki|mniej\w*|oszczedz\w*|zuzyci\w*|nie\s+trzyma\w*|nie\s+przechowuj\w*|\bbez\b|koszt\w*|zmniejsz\w*|'
               r'ogranicz\w*|zwieksz\w*|utrzymuj\w*|trzyma\w*|przechowuj\w*|narzut\w*)')
_TRACK_DEFAULT = r'domysln\w*[^.;\n]{0,80}(?:sledz\w*|tracking|tracker\w*|tracked)|(?:sledz\w*|tracking)[^.;\n]{0,40}domysln\w*'
_TRACK_DEFAULT_WRONG = r'domysln\w*\s+(?:\w+\s+){0,2}(?:nie\s+sa\s+sledzon|nie\s+sledz|bez\s+sledzeni)\w*|astracking\s*\(\s*\)[^.;\n]{0,40}oszczedz\w*'
_NO_TRACK_EFFECT = (r'(?:wylacz\w*|bez|brak\w*|notracking|asnotracking)[^.;\n]{0,80}(?:sledz\w*|tracking|tracker\w*|savechanges|zapis\w*|zmian\w*|wpis\w*|migawk\w*|kopi\w*)')
_NO_TRACK_API = (r'\basnotracking(?:withidentityresolution)?\b|querytrackingbehavior\s*\.\s*notracking(?:withidentityresolution)?\b|'
                 r'usequerytrackingbehavior\s*\(\s*(?:querytrackingbehavior\s*\.\s*)?notracking')
_READ_ONLY = r'tylko do odczytu|read.?only|raport\w*|wyswietl\w*|list\w*|eksport\w*|odczyt\w*|podglad\w*'
_MEMORY = r'pamie\w*|alokac\w*|migawk\w*|snapshot\w*|wpis\w*|kopi\w*\s+(?:\w+\s+)?(?:stanu|wartosci)|identity map'


def ef_no_tracking(text, _ref=''):
    body = _text(text).replace('`', '')
    role = _sentence_with(body, _CTX_ROLE, _ROLE_VERB)
    api = _has(body, _NO_TRACK_API)
    default = ((_asserts(body, _TRACK_DEFAULT) or _has(body, r'changetracker|change tracker|sledzeni\w* zmian'))
               and (_asserts(body, _NO_TRACK_EFFECT) or api) and not _asserts(body, _TRACK_DEFAULT_WRONG))
    use = (_asserts(body, _READ_ONLY) and _sentence_with(body, _MEMORY, _MEMORY_WHY)
           and not _asserts(body, _TRACK_DEFAULT_WRONG))
    score, detail = _score(rola_kontekstu=role, domyslne_sledzenie_a_wylaczenie=default, metoda=api, przypadek_i_pamiec=use)
    if not api:
        # polecenie wprost żąda nazwy metody (jak dawny `_ef_no_tracking`)
        score = min(score, 0.5)
    return score, detail


# --- 761 ---------------------------------------------------------------------

_MEASURE = (r'zmierz\w*|pomiar\w*|mierz\w*|profil\w*|\btrace\w*|czas\w*\s+(?:\w+\s+)?(?:odpowiedz|zapyta|ladowani|wykonani|etap|renderow)\w*|'
            r'liczb\w*\s+(?:\w+\s+)?zapyta\w*|policz\w*\s+(?:\w+\s+)?zapyta\w*|plan\w*\s+(?:\w+\s+)?wykonani\w*|miniprofiler|application insights|'
            r'extended events|sql profiler|stopwatch|query store')
_MEASURE_TOOL = (r'profiler\w*|\btrace\w*|miniprofiler|application insights|\bapm\b|\bexplain\b|plan\w*\s+(?:\w+\s+)?wykonani\w*|extended events|'
                 r'stopwatch|query store|czas\w*\s+(?:\w+\s+)?(?:odpowiedz|wykonania zapyta|renderowani)\w*|liczb\w*\s+(?:\w+\s+)?zapytan\w*\s+na')
_MEASURE_VERB = r'(?:zmierz\w*|mierz\w*|wlacz\w*|uzyj\w*|sprawdz\w*|policz\w*|zbadaj\w*|przeanaliz\w*|analiz\w*|uruchom\w*|pokaz\w*|najpierw|profiluj\w*|zobacz\w*|porown\w*)'
_PAGE_FIXES = {
    'stronicowanie': r'stronic\w*|paginac\w*|offset|fetch next|\btop\b|porcj\w*|\blimit\w*',
    'N+1 / jedno zapytanie': r'n\+1|jedn\w*\s+(?:\w+\s+)?zapyta\w*|\bjoin\w*|zbiorcz\w*|zamiast\s+(?:\w+\s+)?petl\w*',
    'projekcja': r'projekc\w*|tylko\s+(?:\w+\s+)?potrzebn\w*\s+(?:\w+\s+)?(?:kolumn|pol|dane)\w*|select \*',
    'bufor': r'bufor\w*|cache\w*|pamie\w*\s+podreczn\w*|outputcache',
    'ładowanie przy potrzebie': r'ispostback|tylko\s+(?:\w+\s+){0,2}(?:gdy|kiedy|przy)\s+(?:\w+\s+){0,3}(?:zmian|filtr|pierwsz)\w*|nie\s+przy\s+kazdym\s+(?:\w+\s+)?(?:postback|odswiez|zadani)\w*',
    'indeksy': r'indeks\w*',
    'ViewState': r'viewstate\w*[^.;\n]{0,40}(?:wylacz|ogranicz|zmniejsz|mniejsz)\w*|(?:wylacz|ogranicz|zmniejsz)\w*\s+(?:\w+\s+){0,2}viewstate',
}
_PAGE_VERB = (r'(?:dodaj\w*|uzyj\w*|wprowadz\w*|stronicuj\w*|buforuj\w*|ogranicz\w*|zamien\w*|laduj\w*|pobier\w*|przenies\w*|zastosuj\w*|wlacz\w*|'
              r'wylacz\w*|zalozy\w*|zaloz\w*|zrob\w*|porzadk\w*|zamiast|tylko|po stronie|eliminuj\w*|usun\w*)')


def page_performance(text, _ref=''):
    body = _text(text).replace('`', '')
    measure = _sentence_with(body, _MEASURE, _MEASURE_VERB) or _asserts(body, _MEASURE_TOOL)
    fixes = [name for name, pattern in _PAGE_FIXES.items() if _sentence_with(body, pattern, _PAGE_VERB)]
    score = 0.5 * measure + 0.25 * min(len(fixes), 2)
    return score, f'pomiar={measure} | uporządkowanie ładowania={fixes}'

# --- 762 ---------------------------------------------------------------------

_LEAVE = r'lostfocus|utrac\w*\s+(?:\w+\s+)?fokus\w*|utrat\w*\s+(?:\w+\s+)?fokus\w*|opuszczeni\w*\s+(?:\w+\s+)?pol\w*|po\s+opuszczeniu|wyjsci\w*\s+z\s+pol\w*|odebrani\w*\s+fokus\w*'
_WHEN_CTX = r'domysln\w*|updatesourcetrigger|moment\w*|dopiero|trigger\w*|kiedy|gdy|wyzwal\w*|przenosi\w*|aktualizuj\w*'
_ALWAYS_NOW = r'(?:zawsze|kazdorazowo)\s+(?:\w+\s+){0,3}(?:natychmiast|od razu|po kazdym znaku)'
_CONTROL = (r'updatesourcetrigger\s*=\s*(?:propertychanged|explicit)|\bpropertychanged\b|\bexplicit\b|updatesource\s*\(|'
            r'wymus\w*\s+(?:\w+\s+){0,2}(?:aktualizac|zatwierdz|przeniesieni|zapis)\w*|zatwierdz\w*\s+(?:\w+\s+){0,2}(?:wartos|zmian|edycj)\w*|'
            r'przenies\w*\s+fokus\w*|movefocus|\.focus\s*\(|commitedit|endedit')
_CONTROL_VERB = r'(?:ustaw\w*|uzyj\w*|wywol\w*|wymus\w*|zmien\w*|przelacz\w*|=|przed\s+zapisem|przy\s+zapisie|zatwierdz\w*|przenies\w*|dodaj\w*|\()'
_ONEWAY_FIX = r'(?:ustaw\w*|zmien\w*|uzyj\w*)\s+(?:\w+\s+){0,2}mode\s*=\s*(?:oneway|onetime)\b'


def update_trigger(text, _ref=''):
    body = _text(text).replace('`', '')
    when = _sentence_with(body, _LEAVE, _WHEN_CTX) and not _asserts(body, _ALWAYS_NOW)
    control = _sentence_with(body, _CONTROL, _CONTROL_VERB) and not _asserts(body, _ONEWAY_FIX)
    return 0.5 * when + 0.5 * control, f'moment przeniesienia (utrata fokusu)={when} | kontrola momentu lub wymuszenie={control}'


# --- 763 ---------------------------------------------------------------------

_DPI_BREAKS = {
    'przycinanie': r'przyci\w*|przytn\w*|obci\w*|nie\s+mies\w*|ucin\w*|uciek\w*',
    'nachodzenie': r'nachodz\w*|nachodzi\w*|zachodz\w*|naklada\w*|nakladaj\w*|zasłan\w*|zaslan\w*|zaslaniaj\w*',
    'zły rozmiar': r'za\s+mal\w*|za\s+duz\w*|drobn\w*|nieczyteln\w*|maleńk\w*|malenk\w*',
    'rozmycie': r'rozmy\w*|bitmap\w*|nieostr\w*',
    'zmiana rozmiaru': r'pust\w*\s+(?:\w+\s+)?(?:miejsc|przestrzen)\w*|nie\s+(?:\w+\s+)?(?:dopasow|rozciag|przesuwa)\w*|zmian\w*\s+(?:\w+\s+)?rozmiaru\s+okna',
}
_BREAK_VERB = r'(?:\bsie\b|bedz\w*|zostan\w*|moze|moga|staj\w*|wyglad\w*|przestaj\w*|\bjest\b|\bsa\b|:|—|-)'
_DPI_DESIGN = {
    'AutoScaleMode': r'autoscalemode\w*\s*(?:=|\.)?\s*(?:dpi|font)|autoscale\w*',
    'Anchor/Dock': r'\banchor\w*|\bdock\w*',
    'kontenery układu': r'tablelayoutpanel|flowlayoutpanel|autosize\w*|kontener\w*\s+(?:\w+\s+)?ukladu',
    'świadomość DPI': r'per.?monitor\w*|dpi.?awar\w*|swiadomos\w*\s+(?:\w+\s+)?dpi|highdpimode|sethighdpimode|app\.manifest|manifest\w*',
    'jednostki względne': r'devicedpi|logicaltodeviceunits|skal\w*\s+(?:\w+\s+){0,2}(?:od|wzgledem|wg)\s+(?:\w+\s+)?dpi|jednost\w*\s+(?:\w+\s+)?(?:skalowan|wzgledn|logiczn)\w*',
}
_DESIGN_VERB = r'(?:ustaw\w*|uzyj\w*|uzywaj\w*|zastosuj\w*|zamiast|wlacz\w*|dodaj\w*|deklar\w*|korzyst\w*|zadeklaruj\w*|oprzyj\w*|=|:|—|-|w\s+manifest\w*)'
_NOTHING_BREAKS = r'nic\s+(?:sie\s+)?nie\s+pek\w*|windows\s+(?:sam\s+)?przeskaluj\w*\s+(?:\w+\s+){0,3}(?:idealnie|wszystko|bez problemu)'


def dpi_layout(text, _ref=''):
    body = _text(text).replace('`', '')
    nothing = _asserts(body, _NOTHING_BREAKS)
    breaks = [] if nothing else [name for name, pattern in _DPI_BREAKS.items() if _sentence_with(body, pattern, _BREAK_VERB)]
    design = [name for name, pattern in _DPI_DESIGN.items() if _sentence_with(body, pattern, _DESIGN_VERB)]
    score = 0.25 * min(len(breaks), 2) + 0.25 * min(len(design), 2)
    return score, f'co pęknie={breaks} | projekt układu={design}'


# --- 764 ---------------------------------------------------------------------

_EP_SET = r'\bseterror\s*\(|idataerrorinfo|inotifydataerrorinfo'
_EP_SHOW = r'ikon\w*|tooltip\w*|podpowied\w*|wykrzyknik\w*'
_EP_SHOW_CTX = r'(?:przy|obok|pokaz\w*|wyswietl\w*|pojawi\w*|najecha\w*|widzi\w*|widac|miga\w*|zobacz\w*)'
_EP_CLEAR_CODE = r'\bseterror\s*\([^,\n]+,\s*(?:""|\'\'|string\.empty|null)\s*\)|\.clear\s*\(\s*\)'
_EP_CLEAR_WORD = r'pust\w*\s+(?:napis|komunikat|tekst|lancuch|string)\w*|string\.empty'
_EP_CLEAR_CTX = r'(?:usun\w*|usuwa\w*|czysc\w*|czysci\w*|kasuj\w*|znik\w*|resetuj\w*|zwraca\w*|po\s+poprawieniu|gdy\s+(?:\w+\s+)?poprawn\w*|przestaj\w*)'


def error_provider(text, _ref=''):
    raw = fold_diacritics(text or '').casefold()
    body = _text(text).replace('`', '')
    provider = _has(raw, r'\berror\s*provider\b')
    binding = _has(raw, r'idataerrorinfo') and _has(raw, r'\b(?:datasource|bindtodataanderrors)\b')
    update = binding or _has(raw, r'\bseterror\s*\(')
    displays = _sentence_with(body, _EP_SHOW, _EP_SHOW_CTX)
    clear = _has(raw, _EP_CLEAR_CODE) or _sentence_with(body, _EP_CLEAR_WORD, _EP_CLEAR_CTX)
    score = 0.25 * sum((provider, update, displays, clear))
    return (score if provider and update else min(score, 0.5)), (
        f'komponent={provider} | ustawienie={update} | wskazanie={displays} | czyszczenie={clear}')


RUBRICS = {
    'mvvm-pulapka-logika-w-codebehind': (codebehind_logic, 'mvvm:view-logic-coupling-command-in-viewmodel-and-ui-free-tests-v1'),
    'winforms-watki-ui': (ui_thread, 'winforms:control-thread-affinity-and-invoke-marshalling-v1'),
    'wpf-datacontext': (datacontext_checked, 'wpf:datacontext-binding-source-inherited-down-tree-and-window-assignment-v1'),
    'ef-h-kolumna-not-null-w-migracji': (not_null_migration, 'efcore:existing-rows-null-and-default-or-staged-not-null-v1'),
    'webforms-h-viewstate-wielokrotnosc': (viewstate_stage, 'webforms:page-load-on-postback-after-state-restore-v1'),
    'orm-podstawy': (orm_basics, 'orm:object-table-mapping-two-benefits-two-raw-sql-cases-v1'),
    'nh-pulapka-session-lifecycle': (lazy_session, 'orm:lazy-proxy-closed-session-scope-and-eager-fetch-fixes-v1'),
    'wcf-h-kontrakt-wiadomosci': (data_contract, 'wcf:datacontract-serializer-datamember-or-public-members-rule-v1'),
    'mvvm-h-komenda-a-stan': (command_state, 'mvvm:canexecute-from-state-and-canexecutechanged-notification-v1'),
    'winforms-modalny': (modal_dialog, 'winforms:showdialog-modal-show-modeless-bound-to-method-v1'),
    'wpf-u-dostepnosc-i-ux': (accessibility, 'accessibility:keyboard-focus-automation-names-and-process-checks-v1'),
    'ef-migracje': (ef_migrations, 'efcore:add-and-update-commands-snapshot-conflict-and-regenerate-v1'),
    'webforms-cykl-zycia': (page_lifecycle, 'webforms:ordered-page-stages-and-postdata-before-load-v1'),
    'orm-u-warstwy-a-model': (entity_layers, 'orm:entity-domain-dto-split-schema-isolation-and-two-costs-v1'),
    'mvvm-u-walidacja-async': (async_validation, 'mvvm:pending-validation-disables-save-notify-and-stale-or-server-check-v1'),
    'winforms-u-forma-blokuje': (frozen_form, 'winforms:work-on-ui-thread-blocks-message-loop-and-two-offload-fixes-v1'),
    'wpf-h-tryb-wiazania': (binding_direction, 'wpf:updatesourcetrigger-target-to-source-only-and-missing-change-notification-v1'),
    'ef-v-executeupdate-i-tracker': (tracker_bypass, 'efcore:executeupdate-bypasses-tracker-stale-instance-and-reader-side-fixes-v1'),
    'webforms-u-sesja-a-postać': (post_redirect_get, 'web:post-redirect-get-and-duplicate-submission-guard-v1'),
    'mvvm-v-komunikacja-okien': (window_service, 'mvvm:viewmodel-view-dependency-injected-dialog-service-and-mock-test-v1'),
    'winforms-u-doevents': (doevents_loop, 'winforms:message-pump-loop-reentrancy-and-async-offload-v1'),
    'wpf-binding': (twoway_binding, 'wpf:text-binding-nazwa-twoway-and-inotifypropertychanged-required-v1'),
    'ef-podstawy': (ef_no_tracking, 'efcore:context-role-default-tracking-asnotracking-and-read-only-memory-case-v1'),
    'webforms-u-wydajnosc-strony': (page_performance, 'web:measure-first-and-two-data-loading-fixes-v1'),
    'mvvm-u-dwukierunkowe-wiazanie': (update_trigger, 'mvvm:lostfocus-update-moment-and-propertychanged-or-explicit-commit-v1'),
    'winforms-u-layout-dpi': (dpi_layout, 'winforms:two-dpi-breakages-and-two-scalable-layout-measures-v1'),
    'winforms-h-errorprovider': (error_provider, 'winforms:errorprovider-seterror-icon-tooltip-and-empty-clear-v1'),
}


def attach(tasks):
    for task in tasks:
        if task.key in RUBRICS:
            evaluator, _ = RUBRICS[task.key]
            if getattr(evaluator, 'wraps_previous', False):
                evaluator = evaluator(task.evaluator)
            task.evaluator = _guard(_exclude_prompt(_reject_retraction(evaluator or task.evaluator), task.prompt), task.evaluator)
