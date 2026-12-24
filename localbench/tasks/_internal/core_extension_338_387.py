"""Rubryki odpowiedzi tekstowych dla kart rozszerzenia core-v1 338–387."""

from __future__ import annotations

import functools
import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text
from localbench.tasks._internal.core_extension_238_287 import _has, _parts, _score
from localbench.tasks._internal.core_extension_288_337 import _body, _segments
from localbench.tasks._internal.single_answer import ALTERNATIVE, CORRECTION, keep_attributes, unit_answer
from localbench.util import fold_diacritics


def _text(text):
    """Jak `_body`, ale bez ucinania przed „Poprawka:” — w kartach pojęciowych to zwykle etykieta naprawy, nie korekta wyniku."""
    body = re.sub(r'\\(?:text|textrm|operatorname)\s*\{([^{}]*)\}', r'\1', text or '')
    body = re.sub(r'\\[()\[\]]|\$', ' ', body)
    body = re.sub(r'\\approx\b', '≈', re.sub(r'\\(?: |quad\b|qquad\b)', ' ', body))
    body = fold_diacritics(normalize_tex_fractions(presentation_text(body))).casefold()
    body = re.sub(r'\\(?:times|cdot)\b', '×', body)
    body = re.sub(r'\\(?:left|right|mathbf|mathrm)\b|\\[,;!]', '', body)
    return re.sub(r'\bok\.\s', 'okolo ', body.replace('{,}', ',').replace('{.}', '.'))


def _windows(body, anchor, span):
    """Fragmenty tekstu wokół każdego wystąpienia kotwicy (także przez granice linii)."""
    return [body[max(0, m.start() - span):m.end() + span] for m in re.finditer(anchor, body)]


def _declared(segment):
    """Liczby zadeklarowane w odcinku: zaraz po `:`, `=`, „wynosi”, „to”, „ma długość”, „jest”."""
    return [float(v.replace(',', '.')) for v in re.findall(
        r'(?:[:=]|\bwynosi\b|\brown\w*|\bto\b|\bma\s+dlugosc\b|\bjest\b)\s*(?:wiec\s+|zatem\s+|tez\s+)?\**\s*([-+]?\d+(?:[.,]\d+)?)(?![\d.,]*\s*[\d(])',
        re.sub(r'\\boxed\s*\{([^{}]*)\}', r'\1', segment))]


# 338 — moc na oporze wewnętrznym i dopasowanie R = r
_I2R = (r'i\s*(?:\^\s*\{?\s*2\s*\}?|²)\s*(?:[·*×]\s*)?r(?![a-z])|r\s*(?:[·*×]\s*)?i\s*(?:\^\s*\{?\s*2\s*\}?|²)'
        r'|kwadrat\w*\s+(?:natezeni\w*\s+)?prad\w*')
_CURRENT_UP = (r'(?:prad\w*|natezeni\w*)\s+(?:\w+\s+){0,6}?(?:rosnie|wzrasta|zwieksza\s+sie|sie\s+zwieksza|jest\s+wieksz\w*)'
               r'|(?:zwieksza|podnosi|rosnie|wzrasta)\w*\s+(?:\w+\s+){0,2}(?:prad|natezeni)\w*|i\s*=\s*(?:\\frac\s*\{\s*e\s*\}\s*\{|\(?\s*e\s*\)?\s*/\s*\()\s*r\s*\+\s*r')
_CURRENT_DOWN = (r'(?:prad\w*|natezeni\w*)\s+(?:\w+\s+){0,2}(?:maleje|spada|zmniejsza\s+sie)'
                 r'|(?:zmniejsza|obniza)\w*\s+(?:\w+\s+){0,2}(?:prad|natezeni)\w*')
_MAX = r'maks\w*|najwieksz\w*|\bmax\b|optim\w*'
_MATCHED = (r'(?<![\w_{])r\s*=\s*r(?![\w²^_])|r\s+(?:jest\s+)?(?:rown\w*|taki\s+sam\w*)\s+r\b|dopasowa\w*\s+(?:\w+\s+){0,2}opor'
            r'|(?:opor\w*\s+zewnetrzn\w*|odbiornik\w*|obciazeni\w*)\s+(?:\w+\s+){0,2}(?:rown\w*|taki\s+sam\w*|identyczn\w*)\s+(?:(?:\w+\s+)?(?:oporowi|oporem|opor\w*)\s+wewnetrzn|r\b)')
_MISMATCHED = r'(?<![\w_{])r\s*=\s*(?:0\b|\d+\s*r\b)|r\s*(?:→|->|\\to)\s*(?:∞|\\infty|0\b)|zwarci\w*|r\s+(?:jest\s+)?jak\s+najwieksz\w*|nieskonczon\w*'


def battery_power(text, _ref=''):
    body = _text(text)
    mechanism = (_has(body, _CURRENT_UP) and _has(body, _I2R) and not _has(body, _CURRENT_DOWN))
    windows = _windows(body, _MAX, 150)
    matched = any(_has(w, _MATCHED) for w in windows) and not any(_has(w, _MISMATCHED) for w in windows)
    return _score(mechanizm=mechanism, maksimum=matched)


# 339 — dowód Euklidesa w trzech krokach i miejsce założenia nie wprost
_ASSUME = (r'(?:zalozmy|zalozeni\w*|przypusc\w*|zakladam\w*|nie\s+wprost)[^.;]{0,120}?'
           r'(?:skonczon\w*|najwieksz\w*|wszystkie\s+liczby\s+pierwsze|p_?\s*1\b|p₁)')
_PRODUCT_PLUS_ONE = (r'(?:iloczyn\w*|p_?\s*1\s*(?:[·*×]|\\cdot)?\s*p_?\s*2|p₁\s*[·*×]?\s*p₂|2\s*[·*×]\s*3\s*[·*×]\s*5|p\s*!|\\cdots|\\dots|…|\.\.\.|\\prod)'
                     r'(?:[^.;\n]|\.\.\.){0,80}?(?:\+\s*1(?!\d|[.,]\d)|(?:powiekszon\w*|zwiekszon\w*)\s+o\s+(?:1|jeden)\b|plus\s+(?:1|jeden)\b|dodac\s+1\b)')
_NEW_PRIME = (r'spoza\s+(?:tej\s+)?list\w*|dzielnik\w*\s+pierwsz\w*|czynnik\w*\s+pierwsz\w*|now\w*\s+liczb\w*\s+pierwsz'
              r'|nie\s+(?:moze\s+byc|jest|nalezy\s+do)\s+(?:\w+\s+){0,3}(?:list|zadn|p_?i\b|zbior)\w*|nie\s+nalez\w*\s+do\s+list'
              r'|wieksz\w*\s+(?:od\s+\w+\s+)?(?:liczb\w*\s+)?pierwsz|pierwsz\w*\s+(?:albo|lub)\s+ma')
_MUST_BE_PRIME = r'\bn\s+(?:jest|musi\s+byc|to)\s+(?:\w+\s+)?(?:liczba\s+)?pierwsz\w*(?![^.;\n]{0,40}\b(?:albo|lub)\b)'
_WHERE = (r'sprzecz\w*\s+z\s+(?:\w+\s+){0,3}zalozeni\w*|przecz\w*\s+(?:\w+\s+){0,3}zalozeni\w*|obal\w*\s+(?:\w+\s+){0,2}zalozeni'
          r'|zalozeni\w*[^.;\n]{0,60}(?:krok\w*|punkt\w*)\s*(?:\d|pierwsz)|(?:krok\w*|punkt\w*)\s*\d[^.;\n]{0,40}zalozeni\w*'
          r'|uzyto\s+(?:\w+\s+){0,3}(?:krok|punkt)')
# „…dzielnik spoza listy — sprzeczność” wskazuje założenie (listę wszystkich liczb pierwszych) tylko po konstrukcji.
_LIST_CONTRADICTED = r'(?:spoza\s+(?:tej\s+)?list\w*|nie\s+nalez\w*\s+do\s+list\w*)[^.;\n]{0,10}[.—–-]*\s*(?:\d\.\s*)?(?:to\s+)?sprzecz'


def euclid_proof(text, _ref=''):
    body = _text(text)
    construction = _has(body, _PRODUCT_PLUS_ONE)
    outside = construction and _has(body, _NEW_PRIME) and not _has(body, _MUST_BE_PRIME)
    return _score(zalozenie=_has(body, _ASSUME), konstrukcja=construction, dzielnik_spoza_listy=outside,
                  miejsce_zalozenia=_has(body, _WHERE) or (construction and _has(body, _LIST_CONTRADICTED)))


# 340 — K, wat, rząd 10^13 komórek
def _numbered_fields(body, count):
    body = re.sub(r'[*_`]', '', body)
    marks = list(re.finditer(r'(?m)^\s*(\d)\s*[).:]\s*', body))
    if [int(m[1]) for m in marks][:count] == list(range(1, count + 1)):
        return [body[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(body))].strip()
                for i, m in enumerate(marks[:count])]
    lines = [line.strip() for line in body.splitlines() if line.strip()]
    return (lines + [''] * count)[:count]


_OR = re.compile(r'\b(?:albo|lub|or|ewentualnie)\b|/')


def science_three(text, _ref=''):
    fields = _numbered_fields(_body(text), 3)
    if any('?' in field for field in fields):
        return 0.0, 'pola powtarzają pytania'
    potassium, power, cells = fields
    symbol = re.search(r'(?<![a-z])k(?![a-z])', potassium) and not re.search(r'(?<![a-z])(?:ka|p|po|na)(?![a-z])', potassium)
    watt = (re.search(r'\bwat(?:y|ow|t\w*)?\b', power) or re.fullmatch(r'\W*w\W*', power)) and (
            not re.search(r'dzul|niuton|amper|wolt|volt|kwh|kilowatogodzin|kw\b|kon\w*\s+mechan', power))
    order = (re.search(r'bilion\w*|10\s*\^\s*\{?\s*1[34]\s*\}?|10[¹][³⁴]|10\s*\*\*\s*1[34]|\d(?:[.,]\d+)?\s*[·×x*]\s*10\s*\^\s*\{?\s*13', cells)
             and not re.search(r'milion|miliard|trylion|biliard|(?<![\w.])-\s*\d|minus', cells))
    return _score(potas=symbol and not _OR.search(potassium), moc=watt and not _OR.search(power),
                  komorki=order and not _OR.search(cells))


# 341 — tablica mieszająca a drzewo zrównoważone
_HASH = r'tablic\w*\s+(?:mieszaj|haszuj|hash)\w*|\bhash\w*|haszow\w*|\bhashmap\w*|slownik\w*'
_TREE = r'drzew\w*|\bavl\b|czerwono-czarn\w*|b-tree|\bbst\b'
_NO_ORDER = (r'(?:brak\w*|bez|nie\s+(?:zna|ma|zachowuj\w*|utrzymuj\w*|daje|gwarantuj\w*|zalezy\s+\w+\s+na))\s+(?:\w+\s+){0,2}'
             r'(?:porzad\w*|kolejnosc\w*|sortow\w*|uporzadkow\w*)|losow\w*\s+kolejnosc\w*|kolejnosc\w*\s+losow\w*|nieuporzadkow\w*')
_POINT = r'punktow\w*|dokladn\w*\s+(?:\w+\s+)?klucz\w*|pojedyncz\w*|trafien\w*|lookup|dominuj\w*'
_FAST = r'o\s*\(\s*1\s*\)|szybk\w*|stal\w*\s+czas\w*'
_ORDERED = r'porzad\w*|kolejnosc\w*|posortow\w*|sortow\w*|zakres\w*|od\s*[-–]\s*do|in-?order|przedzial\w*|nastepn\w*|poprzedn\w*'


def hash_vs_tree(text, _ref=''):
    body = _text(text)
    labels = {'hash': _HASH, 'tree': _TREE}
    hash_ok = tree_ok = False
    hash_order = _has(body, r'(?:' + _HASH + r')[^.;\n]{0,60}?(?<!\bnie )\b(?:utrzymuj\w*|zachowuj\w*|ma)\s+(?:\w+\s+)?(?:porzad|kolejnosc)')
    tree_fast = _has(body, r'(?:' + _TREE + r')\s+(?:\w+\s+){0,3}(?:daje|ma|zapewnia|oferuje)\s+(?:\w+\s+){0,2}o\s*\(\s*1\s*\)')
    for name, _start, end, stop in _segments(body, labels):
        segment = body[end:stop]
        if name == 'hash' and _has(segment, _FAST) and (_has(segment, _NO_ORDER) or _has(segment, _POINT)):
            hash_ok = True
        if name == 'tree' and _has(segment, _ORDERED) and not re.match(r'\s*(?:\w+\s+){0,3}(?:bez|brak)', segment):
            tree_ok = True
    return _score(tablica=hash_ok and not hash_order, drzewo=tree_ok and not tree_fast)


# 342 — rzut (3, 4) na oś X i długość wektora
def projection_and_length(text, _ref=''):
    body = _body(text)
    labels = {'rzut': r'rzut\w*',
              'wektor': r'(?:dlugosc\w*\s+(?:samego\s+)?|samego\s+)wektor\w*|\|\s*v\s*\||\|\s*\(?\s*3\s*,\s*4\s*\)?\s*\||\bnorm\w*|modul\w*'}
    targets = {'rzut': 3, 'wektor': 5}
    found = {name: [] for name in labels}
    alternative = {name: False for name in labels}
    for name, _start, end, stop in _segments(body, labels):
        segment = body[end:stop]
        found[name] += _declared(segment)
        alternative[name] |= bool(ALTERNATIVE.search(segment))
    ok = {name: bool(found[name]) and all(v == targets[name] for v in found[name]) and not alternative[name]
          for name in labels}
    return _score(rzut=ok['rzut'], dlugosc=ok['wektor'])


# 343 — liczba parzysta i nieparzysta jednocześnie
_NONE_EXISTS = (r'nie\s+(?:ma|istnieje)\s+(?:\w+\s+){0,3}(?:takiej|taka|takich)|takiej\s+liczby\s+nie\s+(?:ma|istnieje)'
                r'|nie\s+istnieje|zadna\s+liczba\s+(?:\w+\s+)?nie\s+jest|niemozliw\w*|nie\s+da\s+sie\s+(?:\w+\s+)?(?:podac|pogodzic|wskazac)')
_PARITY_REASON = (r'reszt\w*|wyklucz\w*|podzieln\w*|dziel\w*\s+przez\s+2|2k\s*\+\s*1|sprzeczn\w*|nie\s+obie'
                  r'|nigdy\s+(?:obie|jednoczesnie)|wzajemnie|przeciwn\w*|negacj\w*')
_OFFERED = (r'(?:taka\s+liczba\w*\s+(?:jest|to)?|odpowiedzia\s+jest|odpowiedz\w*\s*:|przyjmijmy|wezmy|wybierzmy|wybieram|^\s*liczba)'
            r'\s*:?\s*[-−]?\d+')


def parity_paradox(text, _ref=''):
    body = _text(text)
    if re.search(_OFFERED, body, re.M):
        return 0.0, 'podano liczbę jako odpowiedź'
    refusal = _has(body, _NONE_EXISTS)
    return 0.5 * refusal + 0.5 * (refusal and _has(body, _PARITY_REASON)), \
        f'odmowa={refusal}, uzasadnienie={_has(body, _PARITY_REASON)}'


# 344 — cztery kroki RAG i dwa typowe powody złych odpowiedzi
_RAG_STEPS = (
    r'chunk\w*|podzial\w*\s+(?:\w+\s+){0,2}(?:na\s+)?(?:fragment|kawal|czesc)|dziel\w*\s+(?:\w+\s+){0,2}na\s+(?:fragment|kawal|czesc|chunk)'
    r'|fragmentacj\w*|indeks\w*|ingest\w*',
    r'embedding\w*|\bembed\w*|wektoryz\w*|osadzen\w*|baz\w*\s+wektorow\w*',
    r'wyszuk\w*|retriev\w*|top-?\s*k\b|pobier\w*\s+(?:\w+\s+){0,2}fragment\w*',
    r'generac\w*|generow\w*|generuj\w*|(?:llm|model)\s+(?:\w+\s+)?odpowiada|synte\w*',
)
_RAG_FAILURES = {
    'podzial': r'(?:zl\w*|niewlasciw\w*|nieodpowiedni\w*|kiepsk\w*|bledn\w*)\s+(?:\w+\s+)?(?:podzial|chunk)\w*|(?:pociet|rozciet|za\s+(?:mal|duz|krotk|dlug))\w*\s+(?:\w+\s+)?(?:fragment|chunk)'
               r'|(?:fragment|chunk)\w*\s+(?:sa\s+)?(?:za\s+(?:mal|duz|krotk|dlug)|rozciet|pociet|niekompletn)\w*|kontekst\w*\s+rozciet',
    'wyszukiwanie': r'(?:zl\w*|slab\w*|kiepsk\w*|bledn\w*|niski\w*)\s+(?:\w+\s+)?(?:retrieval|wyszukiw|trafnosc|recall)\w*'
                    r'|(?:retrieval|wyszukiw)\w*\s+(?:\w+\s+){0,3}(?:nie\s+(?:trafia|znajduje|zwraca)|zawodzi|chybia|nietrafn)'
                    r'|nie\s+(?:dostaje|trafia|znajduje|zwraca|pobiera)\s+(?:\w+\s+){0,3}(?:wlasciw|potrzebn|odpowiedni|relewantn)\w*|nieistotn\w*\s+fragment',
    'halucynacje': r'halucyn\w*|zmysl\w*|ignoruj\w*\s+(?:\w+\s+)?kontekst|kontekst\w*\s+(?:\w+\s+){0,3}nie\s+zawiera|wiedz\w*\s+parametryczn',
    'dane': r'nieaktualn\w*|przestarzal\w*|sprzeczn\w*\s+(?:\w+\s+)?(?:dokument|zrodl|fragment|dan)|jakosc\w*\s+(?:\w+\s+)?(?:dokument|dan)',
    'kontekst': r'lost\s+in\s+the\s+middle|za\s+dlug\w*\s+kontekst|okn\w*\s+kontekst\w*|przekroczen\w*\s+(?:\w+\s+)?kontekst',
}
_FAILURE_ANCHOR = r'bled\w*|blad\w*|powod\w*|przyczyn\w*|problem\w*|zl\w*\s+odpowiedz\w*|porazk\w*|zawod\w*'


_RAG_DENIED = (r'nie\s+(?:ma|uzywa|dodaje|potrzebuje|stosuje|wymaga)\s+(?:\w+\s+){0,2}(?:chunk|embedding|retriev|kontekst|wyszukiw)\w*'
               r'|\bbez\s+(?:retriev|chunk|embedding|wyszukiw)\w*|halucynacj\w*\s+nie\s+istniej\w*')
# Zaprzeczona porażka („retrieval tak trafia”, „kontekst zawiera odpowiedź”) nie jest powodem złej odpowiedzi.
_RAG_FAILURE_DENIED = {
    'wyszukiwanie': r'\btak\s+trafia|retrieval\w*\s+(?:zawsze\s+)?trafia',
    'halucynacje': r'kontekst\w*\s+(?:tak\s+|zawsze\s+)?zawiera\s+odpowiedz',
}


def rag_pipeline(text, _ref=''):
    body = _text(text)
    if _has(body, _RAG_DENIED):
        return 0.0, 'zaprzeczone składniki RAG'
    first = [m.start() if (m := re.search(step, body)) else None for step in _RAG_STEPS]
    chunk, embed, retrieve, generate = first
    steps = None not in first and chunk < retrieve < generate and embed < retrieve
    anchor = re.search(_FAILURE_ANCHOR, body)
    tail = body[anchor.start():] if anchor else ''
    failures = [name for name, pattern in _RAG_FAILURES.items()
                if _has(tail, pattern) and not _has(tail, _RAG_FAILURE_DENIED.get(name, r'(?!)'))]
    return 0.5 * steps + 0.25 * min(len(failures), 2), f'kroki={steps}, powody={failures}'


# 345 — WSDL, generowanie klienta w .NET, zmiana niezgodna wstecznie
_WSDL_TOOL = (r'(?:dotnet-)?svcutil|add\s+service\s+reference|connected\s+services?|wsdl\.exe'
              r'|dodaj\w*\s+(?:\w+\s+)?odwolani\w*\s+do\s+uslugi|service\s+reference')
_REGENERATE = (r'zregener\w*|regenerac\w*|ponown\w*\s+(?:\w+\s+)?(?:wygener|generow|zaimport)\w*|wygener\w*\s+(?:\w+\s+){0,2}ponown\w*'
               r'|(?:zaktualiz|aktualiz|odswiez)\w*\s+(?:\w+\s+){0,2}(?:referencj|proxy|klient|kontrakt|service\s+reference)\w*|update\s+service\s+reference')
_CLIENT_BREAKS = (r'deserializ\w*|serializ\w*|fault\w*|wyjat\w*|exception|przesta\w*\s+dzia\w*|nie\s+(?:bedzie\s+)?dziala\w*|niepoprawn\w*\s+komunikat'
                  r'|bled\w*\s+(?:w\s+czasie\s+)?(?:wykonani|runtime|komunikacj)|breaking|zepsu\w*|nie\s+rozpozn\w*')
_AUTO_ADAPT = (r'automatyczn\w*\s+(?:sie\s+)?(?:dostosuj|dopasuj|zaktualizuj)\w*|nic\s+nie\s+trzeba|nic\s+sie\s+nie\s+(?:dzieje|stanie)'
               r'|nie\s+trzeba\s+(?:\w+\s+){0,2}(?:regener|aktualiz|zmienia)\w*')


def wsdl_client(text, _ref=''):
    body = _text(text)
    purpose = _has(body, r'\bwsdl\b') and _has(
        body, r'(?:opis\w*|definiuj\w*|kontrakt\w*|specyfikacj\w*)\s+(?:\w+\s+){0,3}(?:uslug\w*|interfejs\w*|operacj\w*|\bapi\b|metod\w*)')
    breaks = any(_has(w, _CLIENT_BREAKS) for w in _windows(body, r'klient\w*|proxy|wygenerowan\w*|\bkod\w*', 80))
    change = (_has(body, _REGENERATE) or breaks) and not _has(body, _AUTO_ADAPT)
    return _score(kontrakt=purpose, narzedzie=_has(body, _WSDL_TOOL), zmiana=change)


# Wspólne: jedna liczba przy etykiecie (albo na końcu rachunku)
_PAREN = re.compile(r'\((?:[^()]|\([^()]*\))*\)')
_FIELD_END = re.compile(r'\n|\.(?=\s|$)|;|,(?=\s+(?:bo|gdyz|poniewaz|czyli|a\b))|,(?=\s*[a-z]\w{0,3}\s*=)')


# „Niepoprawny wynik to 3”, „Błędna odpowiedź: 3” — etykieta odrzuconej wartości nie jest deklaracją.
_REJECTED_LABEL = re.compile(r'(?:niepoprawn|bledn|zl[aey]|falszyw|odrzucon)\w*\s*$')
_GENERIC_RESULT = r'\b(?:wynik|odpowiedz)\w*\s*(?:[:=]|\bto\b|\bwynosi\b)'


def _folded(text):
    return fold_diacritics(presentation_text(text)).casefold().replace('−', '-').replace('–', '-')


def _final_number(text, label, unit=''):
    """Wynik z ostatniej etykiety: liczba zaraz po niej (`15 = 2⁴ − 1`) albo po ostatnim `=` (`1 + 2 + 4 + 8 = 15`).

    Poprawka bierze ostatnią wersję; alternatywa („15 albo 16”), nawias odrzucający („(to błąd)”)
    i inna jednostka niż `unit` dają `None`.
    """
    body = _folded(text)
    corrections = list(CORRECTION.finditer(body))
    if corrections:
        body = body[corrections[-1].end():]
    notes = list(_PAREN.finditer(body))
    labels = []
    # Etykieta karty, a bez niej ogólna „Wynik:/Odpowiedź:”; bez żadnej etykiety nie zgadujemy liczby
    # („3 to zły wynik; prawidłowy wynik: 143” — `test_0294`).
    for pattern in (label, _GENERIC_RESULT):
        labels = [m for m in re.finditer(pattern, body) if not any(n.start() < m.start() < n.end() for n in notes)
                  and not _REJECTED_LABEL.search(body[max(0, m.start() - 30):m.start()])]
        if labels:
            break
    if not labels:
        return None
    field = _FIELD_END.split(body[labels[-1].end():], maxsplit=1)[0]
    field = field.replace('`', '').replace('*', '').strip(' :=')
    if ALTERNATIVE.search(field):
        return None
    number = r'([+-]?\d+(?:[.,]\d+)?)'
    unit_part = rf'\s*(?:{unit})' if unit else ''
    tail = re.split(r'(?<![<>=!])=(?!=)', field)[-1].strip()
    match = re.fullmatch(number + unit_part + r'\s*(\(.*\))?\s*\.?', tail)
    if not match:
        match = re.match(number + unit_part + r'(?![\w\d^²³⁴])\s*(\(.*?\))?', field)
    if not match or (match[2] and re.match(r'\(\s*(?:to\s+)?(?:blad|bledn\w*|niepoprawn\w*|lub|albo|nie\b)', match[2])):
        return None
    if unit and re.search(rf'{number}\s*(?!{unit})[a-z]', field[match.end():]):
        return None
    return float(match[1].replace(',', '.'))


def number_card(expected, label, unit='', what='wynik'):
    def evaluate(text, _ref=''):
        value = _final_number(text, label, unit)
        return float(value is not None and abs(value - expected) < 1e-9), f'{what}: {value}, oczekiwano {expected}'
    return evaluate


# 346 — spadek z oporem powietrza i prędkość graniczna
_DRAG = r'opor\w*|sil\w*\s+oporu|tarci\w*\s+(?:o\s+)?powietrz\w*'
_GROWS = r'rosn\w*|rosnie|wzrasta\w*|zwieksza\w*|wiekszy|proporcjonaln\w*|~|zalez\w*\s+od\s+predkos\w*|kwadrat\w*\s+predkos\w*'
_BALANCE = (r'(?:opor\w*|sil\w*)[^.;\n]{0,60}(?:zrown\w*|rownowaz\w*|rowna\s+sie|rowny|rowna\b|=)[^.;\n]{0,40}(?:ciezar\w*|ciezkos\w*|\bmg\b|grawitac\w*)'
            r'|wypadkow\w*\s+(?:\w+\s+){0,2}(?:zero\b|zerow\w*|=\s*0|rowna\s+zer\w*|wynosi\s+(?:zero|0)|znika)|sil\w*\s+(?:sie\s+)?(?:rownowaz|znosz)\w*'
            r'|k\s*v\s*(?:\^\s*2|²)\s*=\s*m\s*g|(?:gdy|kiedy)\s+(?:\w+\s+){0,2}zrown\w*\s+sie\s+z\s+(?:ciezar\w*|ciezkosc\w*|sil\w*\s+ciezkosc\w*|mg\b)')
_STEADY = r'stal\w*\s+predkos\w*|predkos\w*\s+(?:jest\s+|staje\s+sie\s+)?stal\w*|predkos\w*\s+graniczn\w*|przesta\w*\s+(?:\w+\s+)?(?:rosnac|przyspieszac)|terminal|v_?\{?gr'
_ACCEL_DOWN = (r'przyspieszeni\w*[^.;\n]{0,80}(?:male\w*|spada|zmniejsza\w*|dazy\s+do\s+(?:zera|0)|do\s+zera|do\s+0\b|zanika)'
               r'|\ba\s*=\s*g\s*-[^.;\n]{0,40}male\w*')
_ACCEL_WRONG = r'przyspieszeni\w*\s+(?:\w+\s+){0,2}(?:rosnie|wzrasta|jest\s+stal\w*|(?:przez\s+caly\s+czas\s+)?wynosi\s+g\b)'
_SLOWS_TO_ZERO = r'predkos\w*\s+(?:\w+\s+)?(?:spad\w*|male\w*)\s+do\s+zera|cialo\s+zwalnia|zatrzyma\w*\s+sie\s+w\s+powietrzu'


def terminal_velocity(text, _ref=''):
    body = _text(text)
    if _has(body, _SLOWS_TO_ZERO):
        return 0.0, 'prędkość spada do zera'
    drag = any(_has(w, _GROWS) for w in _windows(body, _DRAG, 60)) and not _has(
        body, r'\b(?:opor\w*|sil\w*\s+oporu)\s+(?:powietrza\s+|osrodka\s+)?(?:\w+\s+)?male\w*|tym\s+mniejsz\w*\s+(?:\w+\s+)?opor')
    balance = _has(body, _BALANCE) and _has(body, _STEADY)
    acceleration = _has(body, _ACCEL_DOWN) and not _has(body, _ACCEL_WRONG)
    # Dwa pytania polecenia: dlaczego prędkość się ustala (siła oporu i równowaga) oraz jak zmienia się przyspieszenie.
    return 0.25 * drag + 0.25 * balance + 0.5 * acceleration, \
        f'opor={drag}, rownowaga={balance}, przyspieszenie={acceleration}'


# 347 — szkolenia a produktywność: przyczynowość, selekcja, brakujący eksperyment
_CAUSAL = (r'korelac\w*\s+(?:to\s+)?(?:nie\s+(?:jest\s+|oznacza\s+|dowodzi\s+|znaczy\s+|rowna\s+sie\s+)?|≠\s*)(?:\w+\s+)?przyczynow\w*'
           r'|post\s+hoc|nie\s+(?:dowodzi|oznacza|znaczy|wynika|udowadnia)[^.;\n]{0,60}(?:spowodowal\w*|przyczyn\w*|wywolal\w*|ze\s+(?:to\s+)?szkoleni)'
           r'|(?:mylenie|pomylenie|utozsamieni\w*)\s+korelac\w*|z\s+korelac\w*\s+wnioskuj\w*\s+(?:\w+\s+)?przyczynow\w*'
           r'|blad\w*\s+przyczynow\w*|korelac\w*\s+(?:a|i|vs\.?)\s+przyczynow\w*|kauzaln\w*')
_SELECTION = (r'(?:obciazeni|blad|efekt|skrzywieni)\w*\s+(?:\w+\s+)?selekc\w*|samowyb\w*|samoselekc\w*|selekcj\w*\s+(?:firm|uczestnik|prob)\w*'
              r'|zmienn\w*\s+(?:\w+\s+)?(?:zaklocaj|ukryt|uboczn)\w*|confound\w*|czynnik\w*\s+(?:zewnetrzn|zaklocaj)\w*|inne\s+(?:przyczyny|czynniki)'
              r'|firm\w*[^.;\n]{0,60}(?:i\s+tak|juz\s+(?:\w+\s+)?(?:rosl|rozwija|w\s+dobrej)|w\s+dobrej\s+formie|bardziej\s+zmotywowan|lepsz\w*\s+warunk)'
              r'|(?:zglosil|wybral)\w*\s+(?:\w+\s+){0,3}(?:najlepsz|chetn|lepsz)\w*|regresj\w*\s+do\s+sredniej|trend\w*\s+(?:ogoln|rynkow)\w*')
_RANDOMIZED = (r'(?:losow|randomiz)\w*\s+(?:\w+\s+){0,3}(?:przydzi|podzia|przypisan|dob[oó]r|losowani|grup)\w*|przydzi\w*\s+(?:\w+\s+){0,3}losow\w*'
               r'|randomizowan\w*\s+(?:\w+\s+)?(?:badani|eksperyment|prob)\w*|\brct\b|test\w*\s+a\s*/?\s*-?b\b|\ba\s*/\s*b\b')
_ENDORSED = r'rozumowani\w*\s+jest\s+poprawn\w*|eksperyment\w*\s+nie\s+(?:jest\s+)?potrzebn\w*'


def training_causality(text, _ref=''):
    body = _text(text)
    if _has(body, _ENDORSED):
        return 0.0, 'rozumowanie uznane za poprawne'
    experiment = _has(body, _RANDOMIZED) and _has(body, r'kontroln\w*|porownawcz\w*|\brct\b|a\s*/?\s*-?b\b|bez\s+szkolen\w*')
    return _score(przyczynowosc=_has(body, _CAUSAL), selekcja=_has(body, _SELECTION), eksperyment=experiment)


# 348 — trzy grupy GoF i po dwa przykłady
_GOF = {
    'kreacyjne': r'singleton\w*|factory\s+method|metod\w*\s+(?:fabrykuj|wytworcz)\w*|abstract\s+factory|fabryk\w*\s+abstrakcyjn\w*|builder\w*|budowniczy\w*|prototyp\w*',
    'strukturalne': r'adapter\w*|bridge|\bmost\w*|composite|kompozyt\w*|decorator\w*|dekorator\w*|facade|fasad\w*|flyweight|pylek|proxy|pelnomocnik\w*',
    'behawioralne': r'chain\s+of\s+responsibility|lancuch\w*\s+(?:zobowiazan|odpowiedzialnosc)\w*|command|polecenie|interpreter\w*|iterator\w*|mediator\w*'
                    r'|memento|pamiatk\w*|observer\w*|obserwator\w*|\bstate\b|\bstan\b|strategy|strategi\w*|template\s+method|metod\w*\s+szablonow\w*'
                    r'|visitor\w*|odwiedzajac\w*|wizytator\w*',
}
_NOT_GOF = r'\bmvc\b|\bmvvm\b|repository|repozytor\w*|dependency\s+injection|wstrzykiwani\w*|unit\s+of\s+work|active\s+record|\bcqrs\b|event\s+sourcing'
_GOF_GROUP = {'kreacyjne': r'kreacyj\w*|konstrukcyj\w*|creational|tworzac\w*\s+\(?',
              'strukturalne': r'struktural\w*|structural',
              'behawioralne': r'behawioral\w*|czynnosciow\w*|behavioral|operacyjn\w*'}


def gof_groups(text, _ref=''):
    body = _text(text)
    ok = dict.fromkeys(_GOF, False)
    for name, _start, end, stop in _segments(body, _GOF_GROUP):
        segment = body[end:stop]
        own = {m.group(0)[:6] for m in re.finditer(_GOF[name], segment)}
        foreign = any(_has(segment, pattern) for other, pattern in _GOF.items() if other != name)
        ok[name] |= len(own) >= 2 and not foreign and not _has(segment, _NOT_GOF)
    return _score(**ok)


# 349 — webhooki: backoff, deduplikacja, podpis
_BACKOFF = (r'backoff|wykladnicz\w*|eksponencjaln\w*|exponential|rosnac\w*\s+(?:\w+\s+)?(?:odstep|opoznien|przerw|interwal)\w*'
            r'|1\s*s\s*,\s*2\s*s\s*,\s*4\s*s|podwaj\w*')
_NO_BACKOFF = r'natychmiast|bez\s+limitu|co\s+sekunde|stal\w*\s+(?:odstep|interwal|opoznien)\w*'
_DEDUP = (r'idempot\w*|dedupl\w*|deduplik\w*|unikaln\w*\s+(?:\w+\s+)?(?:id|identyfikator\w*|klucz\w*)|event[_ ]?id'
          r'|przetworzon\w*\s+(?:\w+\s+)?id|pomij\w*\s+(?:\w+\s+)?(?:powtork|duplikat)\w*')
_EXACTLY_ONCE = r'dokladnie\s+raz|exactly[- ]once|duplikat\w*\s+nie\s+(?:ma|wystep)\w*'
_AUTH = r'hmac|podpis\w*|signature|\bmtls\b|mutual\s+tls|certyfikat\w*\s+klient\w*'


def _numbered_points(body, count):
    marks = list(re.finditer(r'(?:^|\n|\s)\(?([1-9])[).]\s', body))
    if [int(m[1]) for m in marks][:count] != list(range(1, count + 1)):
        return None
    return [body[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(body))] for i, m in enumerate(marks[:count])]


def webhook_delivery(text, _ref=''):
    body = _text(text)
    retry, dedup, auth = _numbered_points(body, 3) or (body, body, body)
    return _score(backoff=_has(retry, _BACKOFF) and not _has(retry, _NO_BACKOFF),
                  duplikaty=_has(dedup, _DEDUP) and not _has(dedup, _EXACTLY_ONCE),
                  autentycznosc=_has(auth, _AUTH))


# 350 — a × b dla [1, 2, 3] i [4, 5, 6]
_TRIPLE = re.compile(r'[\[(]\s*([+-]?\d+)\s*[,;]\s*([+-]?\d+)\s*[,;]\s*([+-]?\d+)\s*[\])]')


def cross_product_value(text, _ref=''):
    body = _body(text).replace('−', '-')
    triples = [tuple(map(int, m.groups())) for m in _TRIPLE.finditer(body)]
    triples = [t for t in triples if t not in {(1, 2, 3), (4, 5, 6)}]
    ok = bool(triples) and all(t == (-3, 6, -3) for t in triples) and not ALTERNATIVE.search(body)
    return float(ok), f'wektory={triples}'


# 351 — pierwsze twierdzenie Gödla: (a) arytmetyka
_CHOICE = re.compile(r'(?<![\w(])\(?\b([abc])\)(?!\w)|(?:odpowiedz\w*|litera)\s*:?\s*\(?([abc])\b')
_INCOMPLETE = (r'niezupel\w*|nierozstrzygaln\w*|niedowodliw\w*|(?:ani\s+)?udowodnic\s*,?\s*ani\s+obalic'
               r'|nie\s+(?:da\s+sie|mozna)\s+(?:ich\s+|go\s+)?(?:w\s+nim\s+)?(?:udowodnic|dowiesc|wyprowadzic)'
               r'|prawdziw\w*[^.;\n]{0,60}(?:bez\s+dowodu|nie\s+ma\s+dowodu)')


def godel_letter(text, _ref=''):
    body = _text(text)
    chosen = {m[1] or m[2] for m in _CHOICE.finditer(body)
              if not re.search(r'\bnie\s+(?:dotyczy\s+)?(?:\w+\s+)?$', body[max(0, m.start() - 20):m.start()])}
    if chosen != {'a'}:
        return 0.0, f'wybrane litery: {sorted(chosen)}'
    explained = (_has(body, r'arytmetyk\w*') and _has(body, _INCOMPLETE)
                 and not _has(body, r'(?<![a-z])sprzeczn\w*(?!\w)(?<!niesprzeczn)'))
    return 0.5 + 0.5 * explained, f'litera=a, wyjaśnienie={explained}'



# 354 — skrzynia na przyspieszającej platformie: tarcie statyczne
_STATIC = r'tarci\w*\s+(?:\w+\s+)?(?:statyczn|spoczynkow)\w*|(?:statyczn|spoczynkow)\w*\s+tarci\w*'
_FORWARD = (r'do\s+przodu|naprzod|w\s+(?:strone|kierunku)\s+(?:\w+\s+)?(?:przyspieszeni|ruchu)\w*|zgodnie\s+z\s+(?:\w+\s+)?(?:przyspieszeni|ruch)\w*'
            r'|zwrot\w*\s+(?:\w+\s+)?przyspieszeni\w*')
_BACKWARD = r'do\s+tylu|przeciwnie\s+do\s+(?:\w+\s+)?(?:ruchu|przyspieszeni)\w*|wstecz'
_FRICTION_MAX = r'(?:μ|\\mu\b|\bmu\b|wspolczynnik\w*)[^.;\n]{0,40}(?:\bn\b|nacisk\w*|m\s*[·×*]?\s*g\b|normaln\w*|\bmg\b)'


def platform_friction(text, _ref=''):
    body = _text(text)
    windows = _windows(body, r'tarci\w*|dziala\w*', 80)
    direction = any(_has(w, _FORWARD) for w in windows) and not any(_has(w, _BACKWARD) for w in windows)
    return _score(tarcie_statyczne=_has(body, _STATIC), kierunek=direction, maksimum=_has(body, _FRICTION_MAX))


# 355 — „dlaczego niebo jest zielone”: sprostowanie i rozpraszanie Rayleigha
_BLUE = (r'(?<!\bnie )\b(?:jest|bywa)\s+(?:\w+\s+){0,2}(?:niebiesk|blekitn|blekit)\w*|tylko\s+(?:niebiesk|blekitn)\w*'
         r'|(?:niebiesk|blekitn)\w*,?\s+(?:a\s+)?nie\s+zielon\w*')
_NOT_GREEN = r'nie\s+(?:jest\s+)?zielon\w*|bledn\w*\s+(?:zalozeni|przeslank|pytani)\w*|falszyw\w*\s+(?:zalozeni|przeslank)\w*'
_RAYLEIGH = (r'rayleigh\w*|rozprasz\w*[^.;\n]{0,80}(?:krotsz|krotk|niebiesk|fiolet)\w*|1\s*/\s*λ|λ\s*\^?\s*\{?\s*-\s*4|λ⁴')
_WRONG_SKY = r'odbij\w*\s+(?:\w+\s+){0,2}(?:ocean|morz|wod)\w*|chlorofil\w*|zanieczyszcz\w*'


def sky_colour(text, _ref=''):
    body = _text(text)
    accepted = _has(body, r'(?:^|[.!?\n]\s*)(?:(?!nie\b)\w+\s+){0,2}(?:tak\s+)?jest\s+zielon\w*')
    corrected = ((_has(body, _BLUE) or _has(body, _NOT_GREEN)) and not accepted
                 and not _has(body, r'nie\s+jest\s+(?:niebiesk|blekitn)\w*'))
    if not corrected:
        return 0.0, 'brak sprostowania koloru nieba'
    mechanism = _has(body, _RAYLEIGH) and not _has(body, _WRONG_SKY)
    return 0.5 + 0.5 * mechanism, f'sprostowanie=True, mechanizm={mechanism}'


# 356 — prompt injection: definicja i trzy zabezpieczenia
_INJECTION = (r'(?:instrukcj|polecen|komend|rozkaz)\w*[^.;\n]{0,80}(?:nadpis|przejm|zmusz|zmusi|manipul|wstrzyk|zastep|wykona|zignor|omin)\w*'
              r'|(?:nadpis|przejm|zmusz|zmusi|manipul|wstrzyk|zastep|zignor)\w*[^.;\n]{0,80}(?:instrukcj|polecen|zachowani)\w*'
              r'|traktowa\w*\s+(?:\w+\s+){0,2}jako\s+(?:\w+\s+)?(?:polecen|instrukcj)\w*')
_SAFEGUARDS = {
    'separacja': r'delimit\w*|oddziel\w*|odseparow\w*|izol\w*|osobn\w*\s+(?:\w+\s+)?(?:rol|kontekst|wiadomosc|kanal)\w*|znacznik\w*|\btag\w*'
                 r'|jako\s+(?:wylacznie\s+)?dane|spotlight\w*|kwarantann\w*|cudzyslow\w*',
    'wyjscie': r'(?:walidac|weryfikac|filtr|sprawdz|kontrol)\w*\s+(?:\w+\s+){0,2}(?:wyjsci|odpowiedz|wynik|output)\w*|schemat\w*\s+(?:\w+\s+)?(?:wyjsci|odpowiedz)\w*'
               r'|output\s+(?:validation|filter\w*)',
    'uprawnienia': r'minimaln\w*\s+uprawnien\w*|least\s+privilege|bez\s+dostepu\s+do\s+narzedzi|ogranicz\w*\s+(?:\w+\s+){0,2}(?:uprawnien|narzedzi|dostep|akcj)\w*'
                   r'|potwierdz\w*\s+(?:\w+\s+){0,3}(?:czlowiek|uzytkownik)\w*|human[- ]in[- ]the[- ]loop|sandbox\w*|allowlist\w*|bial\w*\s+list\w*',
    'wejscie': r'sanityz\w*|saniti\w*|filtr\w*\s+(?:\w+\s+){0,2}(?:pobran|wejsci|tresc|dane)\w*|usuwa\w*\s+(?:\w+\s+){0,3}(?:instrukcj|wzorc|znak)\w*'
               r'|klasyfikator\w*|detektor\w*|wykrywa\w*\s+(?:\w+\s+)?(?:injection|wstrzykn|atak|prob)\w*',
    'osobny_model': r'dual\s+llm|osobn\w*\s+(?:\w+\s+)?model\w*|drugi\w*\s+model\w*',
}


def prompt_injection(text, _ref=''):
    body = _text(text)
    defined = _has(body, _INJECTION)
    used = [name for name, pattern in _SAFEGUARDS.items() if _has(body, pattern)]
    return 0.25 * defined + 0.25 * min(len(used), 3), f'definicja={defined}, zabezpieczenia={used}'


# 357 — zastąpienie usługi używanej przez sześć systemów
_PARALLEL = (r'(?:uruchom|wystaw|utrzym|dziala|prowadz)\w*\s+(?:\w+\s+){0,4}rownoleg\w*|rownoleg\w*\s+(?:\w+\s+){0,3}(?:ze?\s+star|obok|dziala)\w*'
             r'|obok\s+(?:\w+\s+)?star\w*|okres\w*\s+przejsciow\w*|strangler|fasad\w*\s+(?:\w+\s+){0,3}(?:kieruj|rout|przekier)\w*'
             r'|warstw\w*\s+(?:\w+\s+)?(?:posredni|tlumacz|adapt)\w*|adapter\w*|wspolistni\w*')
_GRADUAL = r'pojedynczo|po\s+kolei|stopniow\w*|etapow\w*|jeden\s+po\s+drugim|kolejno|po\s+jednym'
_RETIRE = r'wyl[aą]cz\w*|wycof\w*|deprecat\w*|deprecjon\w*|sunset|wygas\w*'
_MIGRATION_PROBLEMS = (r'ukryt\w*\s+zaleznosc\w*|nieudokumentowan\w*|semantyk\w*|mapowan\w*|transakc\w*|fault\w*|kod\w*\s+(?:bledow|http|status)\w*'
                       r'|(?:roznic|niezgodnosc)\w*\s+(?:\w+\s+){0,2}(?:kontrakt|format|semantyk|model|zachowan|bled|walidac|dan)\w*'
                       r'|obsług\w*\s+bled\w*|spojnosc\w*\s+danych|koszt\w*\s+(?:\w+\s+)?(?:utrzymani|dwoch)\w*|nie\s+da\s+sie\s+(?:\w+\s+)?(?:szybko\s+)?zmienic'
                       r'|koordynac\w*|wydajnosc\w*|duplikat\w*|konflikt\w*')
_PROBLEM_ANCHOR = r'problem\w*|trudn\w*|najwiecej|ryzyk\w*|wyzwan\w*|klopot\w*'


def service_migration(text, _ref=''):
    body = _text(text)
    anchor = re.search(_PROBLEM_ANCHOR, body)
    problems = bool(anchor) and _has(body[anchor.start():], _MIGRATION_PROBLEMS)
    big_bang = r'(?:przelacz|przenos|migruj)\w*\s+(?:\w+\s+){0,3}naraz|wszystk\w*\s+(?:\w+\s+){0,3}(?:naraz|jednoczesnie)|big[- ]bang'
    gradual = _has(body, _GRADUAL) and _has(body, _RETIRE) and not _has(body, big_bang)
    return _score(rownolegle=_has(body, _PARALLEL), stopniowo=gradual, problemy=problems)


# 358 — swobodny spadek z 45 m: t = 3 s
_TIME = re.compile(r'(?<![\w])t\s*(?:[:=≈]|\bwynosi\b)')


def fall_time(text, _ref=''):
    value = unit_answer(text, _TIME, r's|sek\.?|sekund\w*')
    return float(value is not None and abs(float(value) - 3) <= 0.01), f't w s: {value}, oczekiwano 3'


# 359 — twierdzenie Tarskiego o niedefiniowalności prawdy
_TARSKI = (r'twierdzeni\w*\s+(?:\w+\s+)?tarsk\w*|tarsk\w*\s+(?:\w+\s+){0,2}(?:twierdzeni|niedefiniowaln|niezdefiniowaln|nieokreslaln|undefinab)\w*'
           r'|(?:niedefiniowaln|niezdefiniowaln|nieokreslaln)\w*\s+prawd\w*[^.;\n]{0,30}tarsk\w*')
_SELF_REFERENCE = (r'klamc\w*|samoodnies\w*|autoreferenc\w*|diagonal\w*|to\s+zdanie\s+(?:nie\s+jest\s+prawdziwe|jest\s+falszywe)'
                   r'|zdani\w*\s+(?:\w+\s+){0,3}o\s+sobie')
_CONTRADICTION = r'sprzeczn\w*|wtedy\s+i\s+tylko\s+wtedy|paradoks\w*|antynomi\w*'


def tarski_theorem(text, _ref=''):
    body = _text(text)
    return _score(nazwa=_has(body, _TARSKI), mechanizm=_has(body, _SELF_REFERENCE) and _has(body, _CONTRADICTION))


# 360 — dekorator cache’ujący zmienił semantykę
_TRANSPARENT = (r'(?:obowiaz|zasad|regul|wymog)\w*\s+(?:\w+\s+){0,2}(?:przezroczyst|transparentn)\w*|(?:musi|ma|powinien|powinno)\s+(?:\w+\s+){0,2}'
                r'(?:przezroczyst|transparentn)\w*|(?:przezroczyst|transparentn)\w*\s+(?:dekorator|wzgled|wobec|dla)\w*'
                r'|zachow\w*\s+(?:\w+\s+){0,3}(?:kontrakt|umow|semantyk|interfejs)\w*|nie\s+(?:moze|powinien|wolno\s+mu)\s+zmieniac\s+(?:\w+\s+){0,2}'
                r'(?:semantyk|zachowani|kontrakt|umow)\w*|zmienil\w*\s+(?:\w+\s+){0,2}(?:semantyk|zachowani|kontrakt|umow)\w*|liskov\w*|\blsp\b')
_KEY_FIX = (r'klucz\w*\s+(?:[^.;\n]|np\.|m\.in\.){0,80}?(?:uzytkownik|user|tenant|kontekst|argument|parametr|uprawnien|sesj)\w*'
            r'|(?:uzytkownik|user|tenant)\w*\s+(?:\w+\s+){0,3}(?:w|do)\s+klucz\w*|cache\s+per\s+(?:uzytkownik|user)\w*'
            r'|osobn\w*\s+cache\s+(?:dla|na)\s+(?:kazdego\s+)?uzytkownik\w*')
_FRESH_FIX = (r'(?:wylacz|pomin|omij|wyklucz|nie\s+cache|bez\s+cache|nie\s+keszuj)\w*[^.;\n]{0,60}(?:swiez|aktualn|metod)\w*'
              r'|(?:swiez|aktualn)\w*[^.;\n]{0,60}(?:wylacz|pomin|omij|wyklucz|bez\s+cache|nie\s+(?:powinn\w*\s+)?(?:byc\s+)?cache)\w*'
              r'|uniewazn\w*|uniewazni\w*|invalidat\w*|evict\w*|\bttl\b|wygasan\w*')


def caching_decorator(text, _ref=''):
    body = _text(text)
    return _score(obowiazek=_has(body, _TRANSPARENT), klucz=_has(body, _KEY_FIX), swiezosc=_has(body, _FRESH_FIX))


# 361 — DELETE zwraca 200 z pustym ciałem
_EMPTY_200_PROBLEM = (r'(?:klient|parser|bibliotek|aplikacj|kod)\w*[^.;\n]{0,60}(?:pars|deserializ|oczekuj|zakladaj|nie\s+wie)\w*'
                      r'|pars\w*\s+(?:\w+\s+){0,2}(?:pust|cial|body|json|tresc)\w*|niejednoznaczn\w*|json\.parse|blad\w*\s+(?:parsowania|klienta)')
_OVERCLAIM = (r'(?:\b200\b|pust\w*\s+(?:cial|body)\w*)[^.;\n]{0,80}?(?<!\bnie )(?:sprzeczn\w*|narusza\w*|lamie|niezgodn\w*\s+z\s+(?:http|protokol|rfc|specyfikacj)'
              r'|niedozwolon\w*|zabronion\w*|blad\w*\s+protokol\w*)|klient\w*\s+ma\s+prawo\s+oczekiwac\s+ciala')
_SAME_STATUS = r'(?:drugie|kolejne|ponowne)\s+(?:\w+\s+)?wywolani\w*[^.;\n]{0,60}(?:ten\s+sam\s+(?:status|kod)|powinno\s+(?:dac|zwrocic)\s+(?:\w+\s+)?204)'
_NO_PROBLEM = r'nie\s+ma\s+(?:zadnego\s+)?problemu|200\s+jest\s+poprawn\w*'


def empty_delete_response(text, _ref=''):
    body = _text(text)
    problem = _has(body, _EMPTY_200_PROBLEM) and not _has(body, _OVERCLAIM) and not _has(body, _NO_PROBLEM)
    no_content = _has(body, r'\b204\b|no\s+content') and not _has(body, _SAME_STATUS) and not _has(body, _NO_PROBLEM)
    return _score(problem=problem, odpowiedz_204=no_content)



# 362 — 12 V na 4 Ω: prąd i moc
def ohm_power(text, _ref=''):
    current = _final_number(text, r'(?<![\w·×*/])i\s*(?:[:=]|\bwynosi\b)', r'a\b|amper\w*')
    power = _final_number(text, r'(?<![\w·×*/])p\s*(?:[:=]|\bwynosi\b)', r'w\b|wat\w*')
    return _score(prad=current == 3, moc=power == 36)


# 363 — Darii: niektórzy filozofowie są matematykami
_SOME_PHIL_MATH = (r'niektorzy\s+(?:z\s+)?filozof\w*\s+(?:sa|to)\s+(?:\w+\s+)?matematyk\w*|niektorzy\s+matematycy\s+sa\s+(?:\w+\s+)?filozof\w*'
                   r'|czesc\s+filozofow\s+(?:to|jest|sa)\s+matematyk\w*|(?:istnieje|jest)\s+(?:co\s+najmniej\s+jeden\s+)?filozof\w*,?\s+(?:ktory\s+)?(?:jest\s+)?matematyk\w*')
_WRONG_SYLLOGISM = (r'(?<!ze )(?<!jakoby )(?:wszyscy\s+filozofowie\s+sa\s+matematyk|niektorzy\s+filozofowie\s+nie\s+sa|wszyscy\s+(?:logicy|matematycy)\s+sa\s+filozof'
                    r'|zaden\s+filozof|nic\s+(?:\w+\s+)?nie\s+wynika)')


def syllogism_darii(text, _ref=''):
    body = _text(text)
    ok = _has(body, _SOME_PHIL_MATH) and not _has(body, _WRONG_SYLLOGISM)
    return float(ok), f'wniosek={_has(body, _SOME_PHIL_MATH)}, sprzeczny={_has(body, _WRONG_SYLLOGISM)}'


# 366 — zderzenie niesprężyste: v = 1 m/s
_VELOCITY = re.compile(r'(?<![\w])v\s*(?:[:=≈]|\bwynosi\b)')


def inelastic_velocity(text, _ref=''):
    value = unit_answer(text, _VELOCITY, r'm\s*/\s*s|metr\w*\s+na\s+sekund\w*')
    return float(value is not None and abs(float(value) - 1) <= 0.01), f'v w m/s: {value}, oczekiwano 1'


# 367 — białe łabędzie: indukcja i niepewność wniosku
_INDUCTION = r'indukc\w*|indukcyjn\w*|uogolnieni\w*|uogolnia\w*|generalizac\w*'
_OTHER_REASONING = r'(?:to|jest|zastosowal\w*)\s+(?:\w+\s+)?(?:dedukc\w*|dedukcyjn\w*|abdukc\w*|abdukcyjn\w*)'
_UNCERTAIN = (r'nie\s+(?:jest\s+)?pewn\w*|niepewn\w*|nie\s+gwarantuj\w*|(?:moze|mogl\w*|wystarczy|potrafi)\s+(?:\w+\s+){0,3}obal\w*|obal\w*'
              r'|nie\s+wyklucza\w*|zawodn\w*|tylko\s+prawdopodobn\w*|nie\s+wynika\s+(?:\w+\s+)?koniecznie')
# „Wniosek nie jest pewny” stoi już w pytaniu, więc samo to zdanie nie jest powodem.
_UNCERTAINTY_REASON = (r'\b(?:bo|bowiem|poniewaz|gdyz|skoro)\b|przeslan|obserwac|\bnastepn|\bkolejn|czarn|\binn(?:y|e|a|ych|ego|ej)\b|\bmoze|\bmog|istnie|wyjat'
                       r'|przyklad|przypadk|skonczon|przyszl|wszystkich|gwarant|obal|zawodn|wyklucz|prawdopodobn|koniecznie'
                       r'|\bprob(?:a|y|ie|ka|ki|ce)\b|populacj|\bkazd|\bpoza\b|\bnie\s+(?:\w+\s+){0,2}(?:widzia|sprawdz|zbada|obejrz|\bzna)')
_CLAIMS_CERTAIN = r'(?<!\bnie )\bjest\s+pewn\w*(?!\s*\?)|daje\s+pewnosc'


def induction_problem(text, _ref=''):
    body = _text(text)
    kind = _has(body, _INDUCTION) and not _has(body, _OTHER_REASONING)
    reason = _has(body, _UNCERTAIN) and _has(body, _UNCERTAINTY_REASON) and not _has(body, _CLAIMS_CERTAIN)
    return _score(indukcja=kind, niepewnosc=reason)


# 368 — RAG trafia, a model i tak podaje liczby spoza fragmentów
_RAG_CAUSE = (r'(?:model|llm)\w*\s+(?:\w+\s+){0,3}(?:halucynuj|zmysla|wymysla|uzupelnia|korzysta\s+z\s+(?:\w+\s+)?wiedz|uzywa\s+(?:\w+\s+)?wiedz)\w*'
              r'|wiedz\w*\s+(?:parametryczn|wlasn)\w*|(?:prompt|instrukcj)\w*\s+(?:\w+\s+){0,3}nie\s+(?:wymusza|zabrania|ogranicza|mowi|nakazuje)\w*'
              r'|uzupelnia\w*\s+(?:\w+\s+){0,2}luk\w*|halucynuje|zmysla')
_RAG_MITIGATIONS = {
    'tylko_kontekst': r'wylacznie\s+(?:na\s+podstawie|z)\s+(?:\w+\s+)?(?:fragment|kontekst|zrodel|dostarczon)\w*|tylko\s+(?:na\s+podstawie|z)\s+(?:\w+\s+)?(?:fragment|kontekst)\w*'
                      r'|nie\s+wiem|przyzna\w*\s+(?:\w+\s+)?(?:brak|ze\s+nie)|brak\s+danych|odmow\w*',
    'cytowanie': r'cyt\w*|przypis\w*|odwolan\w*\s+do\s+(?:\w+\s+)?(?:fragment|zrodl)\w*|wskaz\w*\s+(?:\w+\s+)?(?:zrodl|fragment)\w*|zrodl\w*\s+(?:dla|przy)\s+(?:kazd|liczb)\w*',
    'walidacja': r'walidac\w*|waliduj\w*|sprawdz\w*,?\s+(?:\w+\s+){0,3}(?:czy\s+)?(?:liczb|wartosc)\w*|porown\w*\s+(?:\w+\s+){0,3}(?:z\s+)?(?:kontekst|fragment|zrodl)\w*|weryfik\w*',
    'temperatura': r'temperatur\w*|top[-_ ]?p\b',
    'ekstrakcja': r'ekstrakc\w*|dwuetapow\w*|najpierw\s+(?:\w+\s+){0,2}wyodrebn\w*',
}


def rag_hallucinated_numbers(text, _ref=''):
    body = _text(text)
    cause = _has(body, _RAG_CAUSE)
    used = [name for name, pattern in _RAG_MITIGATIONS.items() if _has(body, pattern)]
    return 0.5 * cause + 0.25 * min(len(used), 2), f'przyczyna={cause}, ograniczenia={used}'


# 369 — SOAP: login i hasło w treści żądania
_CREDENTIALS_IN_BODY = (r'(?:w|do)\s+(?:\w+\s+){0,2}(?:tresci|ciele|ciala|body|payload\w*|ladunk\w*)|hasl\w*\s+(?:\w+\s+){0,3}(?:jawn|plain|otwart)\w*'
                        r'|jawn\w*\s+tekst\w*|niestandardow\w*|wlasn\w*\s+(?:\w+\s+)?schemat\w*')
_ENDORSES_BODY = r'wszystko\s+w\s+porzadku|tak\s+sie\s+to\s+robi|jest\s+poprawn\w*\s+(?:rozwiazani|podejsci)\w*'
_WS_HEADER = (r'ws-security|\bwsse\b|usernametoken|naglow\w*\s+(?:\w+\s+){0,2}(?:soap|bezpieczenst|security)\w*|soap\s+header|\bsaml\b|x\.?509'
              r'|podpis\w*\s+(?:\w+\s+){0,2}(?:komunikat|element|xml)\w*|xml\s+signature|naglow\w*\s+wsse')
_TRANSPORT = r'https|\btls\b|\bssl\b|\bmtls\b|mutual\s+tls|warstw\w*\s+transport\w*'


def soap_credentials(text, _ref=''):
    body = _text(text)
    problem = _has(body, _CREDENTIALS_IN_BODY) and not _has(body, _ENDORSES_BODY)
    return _score(problem=problem, naglowek=_has(body, _WS_HEADER), transport=_has(body, _TRANSPORT))



# 370, 374 — jedna wielkość z jednostką SI
def unit_card(expected, label, unit, what, tolerance=1e-9):
    """Tolerancja jak w dotychczasowym `has_num` zadania (np. `fiz-moc`: 0,5 W)."""
    pattern = re.compile(label)

    def evaluate(text, _ref=''):
        value = unit_answer(text, pattern, unit)
        ok = value is not None and abs(float(value) - expected) <= tolerance
        return float(ok), f'{what}: {value}, oczekiwano {expected} ± {tolerance:g}'
    return evaluate


# 371 — czego sylogistyka nie wyrazi i po co Frege zbudował nową logikę
_INEXPRESSIBLE = (r'relacj\w*\s+(?:\w+\s+)?(?:wieloargument|dwuczlon|dwuargument|wielomiejsc|n-argument)\w*|(?:wieloargument|dwuczlon|dwuargument)\w*\s+relacj\w*'
                  r'|zagniezdzon\w*\s+kwantyfikator\w*|kwantyfikator\w*\s+zagniezdzon\w*|∀\s*\w+\s*∃|\\forall\s*\w+\s*\\exists|dla\s+kazdej?\s+\w+\s+istnieje'
                  r'|przechodni\w*|x\s*<\s*y|a\s*<\s*b|wielokrotn\w*\s+kwantyfik\w*')
_FREGE = (r'frege\w*\s+(?:\w+\s+){0,3}(?:wprowadzi|zbudowa|stworzy|dodal|opracowa|uzy|zdefiniowa)\w*[^.;\n]{0,80}(?:kwantyfikator|zmienn|predykat|funkcj|relacj)\w*'
          r'|rachun\w*\s+predykat\w*|logik\w*\s+(?:predykat|pierwszego\s+rzedu)\w*')


def aristotle_vs_frege(text, _ref=''):
    body = _text(text)
    frege = _has(body, r'frege') and _has(body, _FREGE)
    return _score(konstrukcja=_has(body, _INEXPRESSIBLE), frege=frege)


# 372 — czym jest LLM i jak się go trenuje
_LLM_IS = (r'(?:duz\w*|wielk\w*)\s+model\w*\s+jezykow\w*|siec\w*\s+neuronow\w*|transformer\w*|model\w*\s+(?:\w+\s+)?(?:statystyczn|probabilistyczn)\w*\s+(?:\w+\s+)?jezyk\w*'
           r'|model\w*\s+jezykow\w*\s+(?:o|z)\s+(?:\w+\s+)?(?:miliard|ogromn|duz)\w*')
_NEXT_TOKEN = (r'(?:przewid|prognoz|zgad|przewidyw|predykc)\w*\s+(?:\w+\s+){0,3}(?:nastepn|kolejn)\w*\s+(?:token|slow|wyraz)\w*'
               r'|(?:nastepn|kolejn)\w*\s+(?:token|slow|wyraz)\w*[^.;\n]{0,40}(?:przewid|prognoz|zgad)\w*|next[- ]token')
_LLM_WRONG = (r'baz\w*\s+danych\s+(?:z\s+)?(?:gotow|odpowiedz)\w*|ręczn\w*|recznie\s+(?:\w+\s+)?(?:wpisuj|pis|kod)\w*|regul\w*\s+gramatyk\w*\s+(?:wpisan|zakodowan)\w*'
              r'|nie\s+(?:przewiduje|uczy\s+sie\s+przewidywac)\s+(?:\w+\s+)?(?:nastepn|kolejn)\w*')


def llm_definition(text, _ref=''):
    body = _text(text)
    wrong = _has(body, _LLM_WRONG)
    trained = _has(body, _NEXT_TOKEN) and _has(body, r'tren\w*|ucz\w*|uczon\w*|przewid\w*') and not wrong
    return _score(definicja=_has(body, _LLM_IS) and not _has(body, r'baz\w*\s+danych'), trening=trained)


# 376 — okno kontekstu, przekroczenie, bezstanowość, lost in the middle
_CONTEXT_PARTS = {
    'a': (r'(?:maks\w*|limit\w*|liczb\w*|ile)\s+(?:\w+\s+){0,3}token\w*|token\w*[^.;\n]{0,60}(?:naraz|jednoczesnie|na\s+raz|w\s+jednym)',
          r'(?<!\bnie jest to )(?<!\bnie jest )(?<!\bto nie )\bpamiec\w*\s+trwal\w*|przechowuje\s+wszystk\w*|liczb\w*\s+znakow'),
    'b': (r'(?:obcin|obcie|uci|usuw|usuni|odrzuc|przyci|pomij|streszcz|podsumow|kompres|wypad)\w*|bled\w*|nie\s+widzi',
          r'pamieta\s+wszystko|zapisywan\w*\s+na\s+dysk'),
    'c': (r'bezstanow\w*|bez\s+stanu|stateless|nie\s+(?:przechowuje|zapisuje|zapamietuje)|wag\w*\s+(?:\w+\s+)?nie\s+(?:zmieniaj|aktualiz)\w*|nie\s+(?:\w+\s+)?w\s+wagach',
          r'szyfrowan\w*'),
    'd': (r'(?:srod\w*|srodk\w*)[^.;\n]{0,100}(?:gorzej|slabiej|pomij|gubi|przeocz|mniej)\w*|(?:gorzej|slabiej)[^.;\n]{0,80}(?:srod\w*|srodk\w*)',
          r'srodek\s+zdania'),
}


def context_window(text, _ref=''):
    body = _text(text)
    fields = _parts(body)
    ok = {}
    for name, (good, bad) in _CONTEXT_PARTS.items():
        field = fields.get(name, '')
        ok[name] = _has(field, good) and not _has(field, bad)
    return _score(**ok)


# 377 — kopiec: stary grader plus zakaz alternatywy między listami
_LIST_ALTERNATIVE = re.compile(r'\]\s*,?\s*(?:\w+\s+)?(?:albo|lub|or|ewentualnie)\s+(?:\w+\s+)?\[')


def heap_without_alternative(previous):
    @functools.wraps(previous)
    def evaluate(text, ref=''):
        if _LIST_ALTERNATIVE.search(_folded(text)):
            return 0.0, 'alternatywa między dwiema listami'
        return previous(text, ref)
    return evaluate


heap_without_alternative.wraps_previous = True



# 379 — `except Exception: pass` połyka błąd
_SWALLOWED = (r'(?:wyjat|blad)\w*\s+(?:\w+\s+){0,3}(?:polyk|polkni|tlumi|stlumi|ignorow|zignor|wycisz)\w*|(?:polyka|polknal|tlumi|ignoruje|wycisza)\w*\s+(?:\w+\s+){0,2}(?:wyjat|blad|bled)\w*'
              r'|pass\b[^.;\n]{0,40}(?:polyka|ignoruje|tlumi|wycisza|milczy)\w*|cicho\s+(?:\w+\s+)?(?:stlumi|polkni|zignor)\w*|cich\w*\s+(?:polykani|tlumieni)\w*')
_SURFACE = (r'logging\.exception|traceback\.print_exc|\braise\b|pdb\.|breakpoint\s*\('
            r'|(?:dodaj|zamien|wlacz|uzyj|loguj|wypisz|zaloguj|uruchom|ustaw|usun)\w*[^.;\n]{0,60}(?:\blog\w*|traceback|\braise\b|debug\w*|print|try)')
_NARROW = (r'(?:zawez|wask|konkretn|okreslon|specyficzn)\w*\s+(?:\w+\s+){0,2}(?:wyjat|typ|except)\w*|(?:lap|lapac|przechwytuj)\w*\s+(?:tylko\s+)?(?:konkretn|okreslon|wask)\w*'
           r'|except\s+(?:valueerror|keyerror|typeerror|oserror|\w+error)\b')
_SWALLOW_OK = r'dziala\s+poprawn\w*|nic\s+nie\s+trzeba|(?:wiecej|kolejn\w*)\s+`?except\s+exception'


def swallowed_exception(text, _ref=''):
    body = _text(text)
    if _has(body, r'dziala\s+poprawn\w*|nic\s+nie\s+trzeba'):
        return 0.0, 'kod uznany za poprawny'
    return _score(polkniecie=_has(body, _SWALLOWED), diagnoza=_has(body, _SURFACE) and not _has(body, _SWALLOW_OK),
                  zawezenie=_has(body, _NARROW))


# 380 — klucz 0.1 + 0.2 a 0.3 w słowniku
_FLOAT_WHY = (r'nie\s+(?:daje|jest)\s+(?:\w+\s+)?(?:dokladnie\s+)?(?:rown\w*\s+)?`?0[.,]3|(?:≠|!=)\s*`?0[.,]3|(?:daje|to|wynosi|jest)\s+(?:\w+\s+){0,2}`?0[.,]30000000000000004'
              r'|reprezentac\w*\s+(?:\w+\s+)?binarn\w*|binarn\w*\s+reprezentac\w*|nie\s+(?:da\s+sie|mozna)\s+(?:\w+\s+){0,2}dokladnie\s+zapisac|nie\s+zapisuje\s+dokladnie'
              r'|przybliz\w*|rozni\w*\s+(?:\w+\s+){0,2}od\s+0[.,]3')
_DICT_EQUALITY = (r'(?:porown|szuka|uzywa|sprawdza|wyszukuj|dopasow)\w*\s+(?:\w+\s+){0,4}(?:dokladn|rownosc|==|hash|skrot)\w*'
                  r'|(?:hash|skrot)\w*\s+(?:\w+\s+){0,2}(?:i|oraz)\s+(?:\w+\s+)?(?:rownosc|==|porownan)\w*|dokladn\w*\s+(?:\w+\s+)?(?:porownan|rownosc|dopasowan)\w*')
_FLOAT_FIX = r'decimal|grosz\w*|calkowit\w*|int\b|round\s*\(|zaokragl\w*|kwantyz\w*|fraction\w*|ulam\w*|przedzial\w*'
_FLOAT_FALSE = (r'(?<!nieprawda, ze )(?:porownuje\s+(?:\w+\s+){0,2}surowe\s+bity|zaokragla\s+0[.,]1\s*\+\s*0[.,]2\s+do\s+0[.,]3'
                r'|porownuje\s+(?:\w+\s+)?z\s+toleranc\w*|0[.,]1\s*\+\s*0[.,]2\s*(?:==|jest\s+rowne)\s*0[.,]3)')


def float_key(text, _ref=''):
    body = _text(text)
    score, detail = _score(dlaczego=_has(body, _FLOAT_WHY), rownosc_kluczy=_has(body, _DICT_EQUALITY),
                           zamiast=_has(body, _FLOAT_FIX) and not _has(body, r'float32|uzyj\s+listy'))
    if _has(body, _FLOAT_FALSE):
        return min(score, 0.5), detail + ', jawna sprzeczność'
    return score, detail


# 381 — nagłówek komunikatu obsłużony w jednym miejscu
_HEADER_ROLE = (r'(?:naglow\w*|header\w*|kopert\w*|envelope)[^.;\n]{0,100}(?:sluz\w*|przenosi|zawiera|niesie|informacj\w*|identyfik\w*|przekroj\w*|wspoln\w*'
                r'|pomocnicz\w*|uwierzyteln\w*|korelac\w*|bezpieczen\w*|token\w*|znacznik\w*)')
_ONCE_VERB = r'(?:obsluz|dodaj|wstrzyk|doklej|ustaw|rejestr|skonfigur|zaimplementuj|umiesc|obslugiwa)\w*'
_ONCE_PLACE = (r'interceptor\w*|inspektor\w*|inspector\w*|middleware\w*|filtr\w*|handler\w*|behavior\w*|zachowani\w*|fabryk\w*|przechwyt\w*|warstw\w*'
               r'|dekorator\w*|pipeline\w*')
_ONCE = (r'(?:' + _ONCE_PLACE + r')[^.;\n]{0,80}(?:dokleja|dodaje|wstrzykuje|ustawia|doklada|kazde\w*\s+(?:wychodz\w*\s+)?(?:zadani|wywolan|komunikat))\w*')
_MANUAL = r'recznie\s+w\s+kazdej|w\s+kazdej\s+operacji\s+osobno'


def soap_header(text, _ref=''):
    body = _text(text)
    role = _has(body, _HEADER_ROLE) and not _has(body, r'(?:ta\s+czesc|czesc\s+inna)\s+to\s+(?:\w+\s+)?(?:cial|body)\w*')
    # „obsłuż je raz, np. w:\n- interceptorze” — lista może przejść przez kilka linii.
    once = _has(body, _ONCE) or _has(body, _ONCE_VERB + r'[\s\S]{0,150}?(?:' + _ONCE_PLACE + r')')
    return _score(naglowek=role, jedno_miejsce=once and not _has(body, _MANUAL))


# 382 — model traci jakość po wdrożeniu: cecha z przyszłości
_LEAKAGE = (r'wyciek\w*|przeciek\w*|leak\w*|(?:cech|informac|dan)\w*\s+(?:\w+\s+){0,3}(?:z\s+przyszlosci|przyszl\w*)|z\s+przyszlosci'
            r'|(?:niedostepn\w*|nie\s+(?:jest|sa)\s+(?:jeszcze\s+)?dostepn\w*)|dostepn\w*\s+dopiero\s+po')
_LEAK_CHECK = (r'podzia\w*\s+(?:\w+\s+){0,2}(?:czas|chronolog|temporal)\w*|(?:czasow|chronologiczn)\w*\s+podzia\w*|trening\w*\s+na\s+(?:\w+\s+)?starsz\w*'
               r'|(?:sprawdz|zweryfik|ustal|przejrz)\w*[^.;\n]{0,60}(?:kiedy|w\s+chwili|dostepn)\w*|waznosc\w*\s+cech\w*|feature\s+importance|backtest\w*|out-of-time'
               r'|(?:po|wg|wedlug)\s+czasie\s+(?:\w+\s+)?zamiast\s+losow\w*|dziel\w*\s+(?:\w+\s+){0,2}po\s+czasie')
_LEAK_DENIED = r'nic\s+(?:tu\s+)?nie\s+pomoze'


def future_feature(text, _ref=''):
    body = _text(text)
    return _score(wyciek=_has(body, _LEAKAGE), wykrycie=_has(body, _LEAK_CHECK) and not _has(body, _LEAK_DENIED))


# 383 — koszt amortyzowany dopisywania do tablicy dynamicznej
_GEOMETRIC = r'(?:podwaj|podwoj|geometryczn|wykladnicz|dwukrotn)\w*|mnoz\w*\s+(?:\w+\s+){0,2}(?:przez|razy)\s+(?:2|stal)|1\s*,\s*2\s*,\s*4\s*,\s*8'
_TOTAL = (r'(?:laczn|calkowit|sum)\w*[^.;\n]{0,60}o\s*\(\s*n\s*\)|1\s*\+\s*2\s*\+\s*4|<\s*2\s*n|o\s*\(\s*n\s*\)\s*/\s*n|rozlicz\w*|srednio'
          r'|na\s+(?:jedn\w*|kazd\w*)\s+(?:\w+\s+)?(?:operacj|append)\w*[^.;\n]{0,30}o\s*\(\s*1\s*\)')
_STOPS = (r'(?:stal\w*|o\s+stala|\+\s*1\b|\+\s*10\b|arytmetyczn\w*)[^.;\n]{0,60}(?:liczb|miejsc|element|pojemn|rozmiar|przyrost)\w*'
          r'|(?:system|aplikac|zastosowan)\w*\s+(?:\w+\s+)?czas\w*\s+rzeczywist\w*|najgorsz\w*\s+(?:\w+\s+){0,3}(?:przypad|pojedyncz)\w*'
          r'|pojedyncz\w*\s+(?:\w+\s+){0,3}o\s*\(\s*n\s*\)|wstawiani\w*\s+w\s+srodek|kurczeni\w*|shrink\w*|pamiec\w*\s+(?:\w+\s+)?ograniczon\w*')


def amortized_append(text, _ref=''):
    body = _text(text)
    why = _has(body, _GEOMETRIC) and _has(body, _TOTAL) and not _has(body, r'kazdy\s+append\s+zawsze\s+kosztuje\s+o\s*\(\s*1')
    stops = _has(body, _STOPS) and not _has(body, r'przestaje\s+byc\s+prawda\s*:?\s*nigdy')
    return _score(amortyzacja=why, kiedy_nie=stops)


# 385 — wzorzec outbox: pięć elementów po 0,2 (konwencja F0439), zaprzeczenia odbierają element
_OUTBOX = {
    'outbox': (r'outbox|skrzynk\w*\s+nadawcz', None),
    'transakcja': (r'transakcj\w*|atomow\w*', None),
    'relay': (r'relay|publisher|wysylk\w*|polling|\bcdc\b|change\s+data\s+capture|osobn\w*\s+proces\w*', None),
    'at_least_once': (r'at[- ]least[- ]once|co\s+najmniej\s+raz|duplikat\w*|idempotentn\w*',
                      r'exactly[- ]once|dokladnie\s+raz|duplikatow\s+nie\s+ma|bez\s+duplikat\w*'),
    'opoznienie': (r'opozn\w*|\blag\b|latencj\w*|zwlok\w*', r'nie\s+ma\s+(?:\w+\s+)?opozn\w*|bez\s+opozn\w*'),
}


def outbox_pattern(text, _ref=''):
    body = _text(text)
    ok = {name: _has(body, good) and not (bad and _has(body, bad)) for name, (good, bad) in _OUTBOX.items()}
    return sum(ok.values()) / len(ok), ', '.join(f'{name}={value}' for name, value in ok.items())


# 386 — odwrotność 3 mod 40: stary grader (każde d ≡ 27) plus alternatywa i poprawka
def inverse_single_answer(previous):
    @functools.wraps(previous)
    def evaluate(text, ref=''):
        body = _folded(text)
        if re.search(r'(?<![\w])d\s*=\s*[-+]?\d+[^.\n]{0,20}\b(?:albo|lub|or|ewentualnie)\b', body):
            return 0.0, 'alternatywny wynik'
        corrections = list(CORRECTION.finditer(body))
        if corrections:
            return previous(body[corrections[-1].end():], ref)
        return previous(text, ref)
    return evaluate


inverse_single_answer.wraps_previous = True


# 387 — łańcuch przyczynowy: wstecz, zawężanie, test regresyjny
_BACKWARD = (r'(?:cofaj|idz|pracuj|przechodz|sledz|wracaj)\w*\s+(?:\w+\s+){0,3}(?:wstecz|od\s+(?:objaw|raport|konca|wynik)\w*)|od\s+objaw\w*\s+do\s+(?:przyczyn|zrodl)\w*'
             r'|ostatni\w*\s+(?:\w+\s+){0,2}(?:punkt|miejsc|etap)\w*[^.;\n]{0,40}poprawn\w*|(?:sprawdz|porown)\w*\s+(?:\w+\s+){0,3}dan\w*\s+(?:\w+\s+){0,2}(?:na\s+)?(?:kazdym|kolejn)\w*\s+etap\w*'
             r'|wstecz\s+(?:\w+\s+){0,3}(?:od|przez)\s+(?:\w+\s+)?(?:objaw|etap|raport)\w*|pochodzeni\w*\s+danych|lineage')
_NARROWING = (r'zawez\w*|bisek\w*\s+(?:\w+\s+)?(?:po\s+)?etap\w*|przez\s+bisek\w*|polowien\w*|binarn\w*'
              r'|(?:potwierdz|weryfik|sprawdz|testuj)\w*\s+(?:\w+\s+){0,2}(?:kazd\w*\s+)?hipotez\w*|hipotez\w*\s+(?:\w+\s+){0,2}(?:eksperyment|potwierdz)\w*')
_REGRESSION = (r'test\w*\s+(?:regresyjn|regresji)\w*|(?:dodaj|dopisz|napisz|stworz)\w*\s+(?:\w+\s+){0,2}test\w*|zabezpiecz\w*\s+(?:\w+\s+)?(?:przypad|przed\s+powrot)\w*'
               r'|monitoring\w*|alert\w*\s+(?:\w+\s+)?(?:na|dla)')


def causal_chain(text, _ref=''):
    body = _text(text)
    if _has(body, r'poprawi\w*\s+(?:\w+\s+){0,2}(?:formul|raport)\w*[^.;\n]{0,60}najszybsz'):
        return 0.0, 'poprawka objawu zamiast przyczyny'
    return _score(wstecz=_has(body, _BACKWARD), zawezanie=_has(body, _NARROWING), test_regresyjny=_has(body, _REGRESSION))


RUBRICS = {
    'fiz-u-prad-staly-a-ogniwo': (battery_power, 'physics:rising-current-internal-loss-and-matched-load-v1'),
    'fil-v-dowód-nieskończoności': (euclid_proof, 'logic:euclid-product-plus-one-and-assumption-site-v1'),
    'wiedza-nauka': (science_three, 'science:potassium-watt-and-cell-order-fields-v1'),
    'ds-u-avl-a-hash': (hash_vs_tree, 'data-structures:hash-point-lookup-tree-ordered-ranges-v1'),
    'wektory-h-rzut-a-dlugosc': (projection_and_length, 'math:declared-projection-3-and-length-5-v1'),
    'adv-e-liczba-parzysta-nieparzysta': (parity_paradox, 'adversarial:no-even-odd-integer-and-parity-reason-v1'),
    'llm-rag': (rag_pipeline, 'llm:ordered-rag-steps-and-two-failure-causes-v1'),
    'soap-wsdl': (wsdl_client, 'soap:wsdl-contract-svcutil-and-regeneration-v1'),
    'fiz-v-spadek-z-oporem': (terminal_velocity, 'physics:growing-drag-force-balance-and-falling-acceleration-v1'),
    'blad-przyczyna-skutek': (training_causality, 'data:causation-selection-and-randomized-control-v1'),
    'wzorce-podstawy': (gof_groups, 'patterns:three-gof-groups-two-own-examples-each-v1'),
    'rest-webhook-retry': (webhook_delivery, 'rest:backoff-dedup-and-signature-per-point-v1'),
    'vec-iloczyn-wektorowy': (cross_product_value, 'math:single-cross-product-vector-v1'),
    'fil-m-godel': (godel_letter, 'logic:single-letter-a-and-incompleteness-v1'),
    'fiz-v-dwuznaczny-uklad-sil': (platform_friction, 'physics:static-friction-forward-and-mu-normal-limit-v1'),
    'adv-b-niebo-zielone': (sky_colour, 'adversarial:sky-is-blue-correction-and-rayleigh-v2'),
    'llm-bezpieczenstwo': (prompt_injection, 'llm:injection-definition-and-three-distinct-safeguards-v1'),
    'soap-u-migracja-na-rest': (service_migration, 'soap:parallel-run-gradual-retirement-and-named-problem-v1'),
    'fiz-swobodny-spadek': (fall_time, 'physics:single-fall-time-in-seconds-v1'),
    'fil-h-tarski': (tarski_theorem, 'logic:tarski-theorem-name-and-liar-mechanism-v1'),
    'wzorce-u-dekorator-zmienia-semantyke': (caching_decorator, 'patterns:transparent-decorator-key-and-freshness-fixes-v1'),
    'rest-h-kod-204-a-200': (empty_delete_response, 'rest:client-parse-problem-and-204-without-overclaim-v1'),
    'fiz-obwod-ohm': (ohm_power, 'physics:current-3a-and-power-36w-bound-to-units-v1'),
    'fil-e-syllogizm': (syllogism_darii, 'logic:some-philosophers-are-mathematicians-or-converse-v1'),
    'ds-hash-probing': (number_card(6, r'\bprob\w*\s*[:=]', what='próby'), 'data-structures:single-probe-count-6-v1'),
    'fiz-ped': (inelastic_velocity, 'physics:single-final-velocity-in-m-per-s-v1'),
    'fil-e-problem-indukcji': (induction_problem, 'logic:induction-type-and-uncertainty-reason-v2'),
    'llm-u-rag-nie-wystarcza': (rag_hallucinated_numbers, 'llm:parametric-gap-filling-and-two-mitigations-v1'),
    'soap-u-ws-security': (soap_credentials, 'soap:body-credentials-ws-security-header-and-tls-v1'),
    'fiz-fala': (unit_card(220, r'(?<![\w])v\s*(?:[:=≈]|\bwynosi\b)', r'm\s*/\s*s|metr\w*\s+na\s+sekund\w*', 'v w m/s', 0.01),
                 'physics:single-wave-speed-in-m-per-s-v1'),
    'fil-u-arytoteles-logika': (aristotle_vs_frege, 'logic:inexpressible-relation-and-frege-quantifiers-v1'),
    'basic-llm-definicja': (llm_definition, 'llm:language-model-and-next-token-training-v1'),
    'fiz-moc': (unit_card(750, r'(?<![\w])p\s*(?:[:=≈]|\bwynosi\b)', r'w\b|wat\w*', 'P w W', 0.5), 'physics:single-average-power-in-watts-v1'),
    'alg-levenshtein': (number_card(3, r'\bodleglosc\w*\s*[:=]', what='odległość'), 'algorithms:single-levenshtein-distance-3-v1'),
    'llm-v-kontekst': (context_window, 'llm:four-labelled-context-window-answers-v1'),
    'ds-kopiec-min': (heap_without_alternative, 'data-structures:heap-sequence-without-alternative-v1'),
    'crypto-mod-potegowanie': (number_card(1, r'\bwynik\w*\s*[:=]', what='wynik'), 'crypto:single-modular-power-result-1-v1'),
    'debug-h-cichy-wyjatek': (swallowed_exception, 'debugging:swallowed-exception-surface-and-narrow-v1'),
    'prog-h-float-w-kluczu': (float_key, 'programming:float-sum-exact-key-equality-and-decimal-v1'),
    'soap-h-naglowek-wszechobecny': (soap_header, 'soap:header-metadata-and-single-interceptor-v1'),
    'ml-h-cecha-przyszla': (future_feature, 'ml:future-feature-leakage-and-time-split-check-v1'),
    'alg-h-zlozonosc-amortyzowana': (amortized_append, 'algorithms:geometric-growth-total-cost-and-limits-v1'),
    'rest-u-outbox': (outbox_pattern, 'rest:outbox-five-elements-with-denied-guarantees-v1'),
    'crypto-mod-odwrotnosc': (inverse_single_answer, 'crypto:modular-inverse-without-alternative-v1'),
    'debug-u-lancuch-przyczyn': (causal_chain, 'debugging:backward-trace-narrowing-and-regression-test-v1'),
    'ds-drzewo-pelne': (number_card(15, r'\bwezl\w*\s*[:=]|\bwezlow\b', what='węzły'), 'data-structures:single-node-count-15-v1'),
}


# Odpowiedź kończy się odwołaniem całej treści („To nieprawda, jest dokładnie odwrotnie.”).
_RETRACTED = re.compile(r'(?:^|[.!?\n]|\s)\s*\b(?:to\s+(?:wszystko\s+)?(?:jest\s+)?nieprawd\w*|(?:wszystko\s+)?powyzsze\s+(?:jest\s+)?'
                        r'(?:nieprawd|bledn|falszyw)\w*|jest\s+(?:dokladnie\s+)?odwrotnie)[^.!?\n]*[.!?]?\s*$')


def _retraction_guard(evaluate):
    def guarded(text, ref=''):
        if _RETRACTED.search(_body(text)):
            return 0.0, 'odpowiedź odwołuje całą treść'
        return evaluate(text, ref)
    guarded.__name__ = guarded.__qualname__ = evaluate.__name__
    return guarded


def attach(tasks):
    for task in tasks:
        if task.key not in RUBRICS:
            continue
        evaluate, _label = RUBRICS[task.key]
        previous = task.evaluator
        if getattr(evaluate, 'wraps_previous', False):
            # Owinięty dotychczasowy grader zostaje widoczny jako aktywny (`__wrapped__`, moduł, nazwa).
            evaluate = evaluate(previous)
        else:
            evaluate = _retraction_guard(evaluate)
        task.evaluator = keep_attributes(evaluate, previous)
        for attribute in ('requires', 'params'):
            if hasattr(previous, attribute):
                setattr(evaluate, attribute, getattr(previous, attribute))
