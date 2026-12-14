"""Rubryki odpowiedzi tekstowych dla kart rozszerzenia core-v1 238–287."""

from __future__ import annotations

import math
import re
from fractions import Fraction

from localbench.answer_fields import normalize_tex_fractions, presentation_text, scalar
from localbench.logo import discontinuities, path_closed, run_logo_proc
from localbench.tasks._internal.single_answer import ALTERNATIVE, CORRECTION, keep_attributes
from localbench.util import _rejected_mention, fold_diacritics


def _body(text):
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = re.sub(r'\\(?:times|cdot)\b', '×', body)
    body = re.sub(r'\\(?:left|right|mathbf|mathrm)\b|\\[,;!]', '', body)
    body = body.replace('{,}', ',').replace('{.}', '.')
    corrections = [mark for mark in CORRECTION.finditer(body) if mark[0].rstrip().endswith(':')]
    return body[corrections[-1].end():].strip() if corrections else body


def _has(body, pattern):
    return re.search(pattern, body) is not None


def _score(**criteria):
    return sum(map(bool, criteria.values())) / len(criteria), ', '.join(
        f'{label}={bool(value)}' for label, value in criteria.items()
    )


def _parts(body):
    """Rozdziela deklaracje a–d; pozostawia nieetykietowany wstęp pod kluczem a."""
    markers = list(re.finditer(r'(?<!\w)\(?([a-d])\s*[).:](?!\s*[·×+*/=])\s*', body))
    fields = {'a': body[:markers[0].start()] if markers else body}
    for i, marker in enumerate(markers):
        end = markers[i + 1].start() if i + 1 < len(markers) else len(body)
        name = marker[1]
        fields[name] = (fields.get(name, '') + ' ' + body[marker.end():end]).strip()
    return fields


def _final_integer(field, expected):
    field = re.split(r'\.\s+|\n', field.strip(), maxsplit=1)[0].strip()
    if ALTERNATIVE.search(field):
        return False
    fields = field.split('=')
    if len(fields) > 1:
        field = fields[-1].strip()
    value = re.match(r'\s*([+-]?\d+)\b(?![.,]\d)', field)
    return bool(value and int(value[1]) == expected)


def trolley(text, _ref=''):
    body = _body(text)
    consequences = _has(body, r'minimaliz\w*\s+(?:liczb\w*\s+)?ofiar|maksymaliz\w*\s+dobr\w*'
                        r'|bilans\w*\s+(?:szkod|ofiar|skutkow)|rat\w*\s+(?:5|piec)\w*[^.;]{0,40}koszt'
                        # Scenariusz z polecenia liczy się dopiero z uzasadnieniem („…, ponieważ … ratuje się 5”).
                        r'|przestawi\w*\s+zwrotnic\w*[^.;]{0,40}\b(?:poniewaz|bo|gdyz)\b[^.;]{0,65}rat\w*\s+(?:sie\s+)?(?:5|piec)\b')
    duty = _has(body, r'(?:zakaz|nie wolno|zabrania)[^.;]{0,80}(?:poswiec\w*|instrumental\w*|narzedz\w*|srodk\w*)')
    distinction = _has(body, r'(?:ocen\w*|licz\w*|bilans)[^.!?]{0,65}(?:skutk\w*|ofiar|szkod)'
                       r'[^!?\n]{0,95}(?:deontolog\w*|regul\w*|obowiazk\w*|srodk\w*)')
    if not distinction:
        distinction = _has(body, r'(?:ocen\w*[^.!?]{0,45}skutk\w*|pierwsz\w*\s+ocenia\s+skutki)') and _has(
            body, r'(?:zakaz|granic\w*|przestrzeg\w*|bezwarunkow\w*)[^.;]{0,70}(?:srodk\w*|regul\w*|narzedz\w*|instrumental\w*)'
                   r'|druga\s+same\s+reguly')
    wrong = _has(body, r'pierwsz\w*\s+zabrania\s+przestaw|obie\s+teori\w*\s+nakazuja|(?:kant|utylitaryzm)\s+ma\s+racj')
    return _score(zasady=consequences and duty and not wrong, różnica=distinction and not wrong)


def logo_spiral(text, _ref=''):
    body = _body(text)
    fields = _parts(body)
    a, b, c, d = (fields.get(key, '') for key in 'abcd')
    # Odpowiedź bez etykiet: poszczególne wartości w deklaracjach słownych.
    fallback = len(fields) == 1
    b = b or (body if fallback else '')
    c = c or (body if fallback else '')
    d = d or (body if fallback else '')
    count = _has(a, r'\b(?:10|dziesiec)\s+(?:bok|odcink)\w*')
    sequence = _has(a, r'10\s*,\s*20\s*,\s*30[^;\n]{0,75}\b100\b'
                    r'|10\s*(?:do|–|-|\.\.)\s*100[^;\n]{0,35}\b(?:co|skok\w*)\s*10')
    length = _final_integer(b, 550) or _has(b, r'=\s*550\b(?!\s*(?:lub|albo|czy)\b)')
    turn = _has(c, r'\b300\s*(?:°|stopni)|\bobrot\w*\s*(?:=|:|to|wynosi)\s*300\b')
    open_path = _has(c, r'\bnie\s+(?:zamkni\w*|zamyka\w*|domkn\w*)|(?:jest|pozostaje)\s+otwart')
    unequal = _has(d, r'(?:boki|dlugosci)[^.;\n]{0,28}(?:rosn\w*|nierown\w*|rozne|zmien\w*)'
                   r'|rozne\s+dlugosci|nierowne\s+boki')
    if ALTERNATIVE.search(b) or _has(b, r'\b550\s+(?:lub|albo|czy)\b'):
        length = False
    return _score(odcinki=count and sequence, suma=length, obrót=turn and open_path, foremność=unequal)


def triple_product(text, _ref=''):
    body = _body(text)
    fields = _parts(body)
    a, b, c, d = (fields.get(key, '') for key in 'abcd')
    if len(fields) == 1:
        if not _has(body, r'\bobjetosc\w*\s*(?:[:=]|wynosi)|\biloczyn\s+mieszany\s*(?:[:=]|wynosi)'):
            return 0.0, 'brak zadeklarowanych odpowiedzi'
        a = re.split(r'\bobjetosc\b', body, maxsplit=1)[0]
        b = c = d = body
    product = _final_integer(a, 15) or (
        _has(a, r'(?:iloczyn\s+mieszany|\)\s*[·×]\s*c)[^;\n]{0,160}=\s*\+?15\b') and not ALTERNATIVE.search(a)
    )
    volume = _final_integer(b, 15) or _has(b, r'\bobjetosc\w*[^.;\n\d]{0,45}(?:\|15\|\s*=\s*)?15\b')
    if _has(b, r'(?<![\d.])-15\b') and not _has(b, r'\|-15\|'):
        volume = False
    planar = _has(c, r'\bnie\b[^.;\n]{0,22}(?:wspolplaszczyzn\w*|[,–:])|^\s*nie\b')
    why_planar = _has(c, r'liniowo\s+niezalezn\w*|(?:iloczyn|wyznacznik)[^.;\n]{0,40}(?:niezerow\w*|rozny\s+od\s+zera|≠\s*0)|rozpin\w*\s+trzy')
    reversal = _has(d, r'(?<!\d)-15\b|znak[^.;]{0,30}(?:przeciwn\w*|zmieni\w*)|zmieni\w*\s+znak')
    reversal = reversal and not _has(d, r'\bznak\s+(?:bez\s+zmian|pozostaje)|(?:na|wynik)\s+\+?15\b')
    return _score(iloczyn=product, objętość=volume, płaszczyzna=planar and why_planar, znak=reversal)



_POW_N = r'2\s*\^\s*\{?\s*n\s*\}?'
_HALF_N = (r'(?:\(\s*1\s*/\s*2\s*\)\s*\^\s*\{?\s*n\s*\}?|2\s*\^\s*\{?\s*\(?\s*[-−]\s*n\s*\)?\s*\}?'
           r'|\\frac\s*\{\s*1\s*\}\s*\{\s*2\s*\}\s*\^\s*\{?\s*n|\\frac\s*\{\s*1\s*\}\s*\{\s*' + _POW_N + r'\s*\}'
           r'|1\s*/\s*' + _POW_N + r')')


def petersburg(text, _ref=''):
    body = _body(text)
    divergence = _has(body, r'(?:sredni\w*|wartosc\s+oczekiwan\w*)[^.;]{0,50}nieskonczon|nieskonczon\w*\s+sredni'
                      r'|szereg[^.;]{0,35}rozbiezn|skladnik[^.;]{0,75}(?:rowny|=\s*)\s*1\b')
    # Samo „2^n” i „nieskończona” są w poleceniu; mechanizm to iloczyn 2^n·(1/2)^n, składnik albo rzadkie wygrane.
    mechanism = _has(body, r'rzadk\w*[^.;]{0,35}(?:wyplat\w*|wygran\w*)|skladnik|wyraz\w*\s+szeregu'
                     rf'|{_POW_N}\s*[·×*/]?\s*(?:{_HALF_N}|{_POW_N})|{_HALF_N}\s*[·×*]?\s*{_POW_N}'
                     r'|\\sum[^=\n]{0,30}\b1\s*=\s*(?:\\infty|∞)')
    utility = _has(body, r'uzyteczn\w*[^.;]{0,65}(?:nie\s+jest\s+liniow|rosnie\s+wolniej|logarytm\w*\s+(?:funkcj|uzyteczn)|malej)'
                   r'|(?:logarytm\w*|malejac\w*|nieliniow\w*)\s+(?:funkcj\w*\s+)?uzyteczn|awersj\w*\s+do\s+ryzyka')
    cap = _has(body, r'limit\w*\s+wyplat\w*[^.;]{0,45}(?:ucin\w*|ogranicz\w*|skonczon\w*)'
                r'|(?:wypłacaln|bankrut|kapital|nie\s+wyplaci)[^.;]{0,120}(?:ucin\w*|ogranicza\w*|skonczon\w*)')
    return _score(średnia=divergence and mechanism, rozwiązanie=utility or cap)


def timeout_state(text, _ref=''):
    body = _body(text)
    unknown = _has(body, r'(?:brak\s+odpowiedzi|timeout\w*|przekroczenie\s+czasu)[^.!?]{0,65}nie\s+'
                   r'(?:oznacza|znaczy|potwierdza|dowodzi)|serwer\s+mogl[^.;]{0,50}(?:wykonac|zakonczyc)'
                   r'|(?:stan|wynik)[^.;]{0,35}(?:nieostateczn|nieznan|niepewn)|timeout\s*≠\s*porazk')
    reconcile = _has(body, r'(?:odpyt\w*|sprawdz\w*|ustal\w*|uzgodnij|zweryfik\w*)[^.;]{0,60}'
                     r'(?:status|stan|wynik|zatwierdz\w*|wykonan\w*)'
                     r'|(?:ponow\w*|retry)[^.;]{0,65}(?:klucz\w*\s+idempotenc|idempotentn)')
    unsafe = _has(body, r'\bnie\s+sprawdz\w*|na\s+slepo|automatycznie\s+cofnij|ponawiaj\s+bez')
    return _score(niepewność=unknown, uzgodnienie=reconcile and not unsafe)


def adapter_offset(text, _ref=''):
    body = _body(text)
    wrong = _has(body, r'\b(?:page\s*=\s*)?offset\s*-\s*1\b|nie\s+powinien\s+zmieniac\s+numeru')
    direct = _has(body, r'\boffset\s*\+\s*1\b|\b1\s*\+\s*offset\b|\b0\s+(?:ma\s+)?trafi\w*\s+na\s+strone\s+1\b')
    conversion = _has(body, r'\b(?:mapow\w*|konwersj\w*|przelicz\w*|tlumacz\w*|zmien\w*)[^.!?]{0,110}'
                      r'(?:od\s+(?:zera|0)[^.!?]{0,45}od\s+(?:jedynki|1)|o\s+jeden|\+\s*1)')
    return _score(mapowanie=(direct or conversion) and not wrong)


def sessions_and_users(text, _ref=''):
    body = _body(text)
    count = _has(body, r'(?:jedna\s+osoba|te\s+same\s+osoby|ci\s+sami\s+uzytkownicy|uzytkowni\w*)[^.;]{0,85}'
                 r'(?:wiel\w*\s+sesj|wrac\w*|gener\w*\s+wiel\w*|powtorn\w*|sesj\w*\s+na\s+osob)'
                 r'|konwersj\w*\s+na\s+sesj\w*[^.;]{0,60}(?:nie\s+(?:jest|oznacza)|≠|inna)[^.;]{0,35}(?:osob|uzytk)')
    measure = _has(body, r'(?:sprawdz\w*|porown\w*|mierz\w*|oblicz\w*|miar[ay])[^.;]{0,110}'
                   r'(?:unikaln\w*|na\s+uzytkownik\w*|wartosc\s+zamow\w*|przychod|roas|koszt\s+pozyskania)'
                   r'|(?:konwersj\w*|odsetek)[^.;]{0,50}nie\s+mierz\w*\s+przychod')
    return _score(mianownik=count, miara=measure)


def lever(text, _ref=''):
    body = _body(text)
    factor = r'(?:10|dziesiec)\s*(?:razy|×)'
    force = _has(body, rf'(?:sil\w*|ramieni\w*)[^.;,\n]{{0,62}}{factor}\s+mniejsz'
                 r'|\bsil\w*[^.;]{0,30}\bf\s*/\s*10\b|\b1000\s*n\b[^.;]{0,35}\b100\s*n\b'
                 r'|\bf\s*=\s*(?:q\s*/\s*10|0[.,]1\s*[·×*]?\s*q)\b')
    distance = _has(body, rf'(?:drog\w*|przejsc)[^.;,\n]{{0,62}}{factor}\s+(?:wieksz|dluzsz)'
                    rf'|{factor}\s+(?:wieksz|dluzsz)\w*\s+drog'
                    r'|\bdrog\w*[^.;]{0,25}\b10\s*h\b|=\s*10h\b|\b1\s*cm\b[^.;]{0,45}\b10\s*cm\b')
    work = _has(body, r'\bprac\w*[^.;]{0,60}(?:taka\s+sama|tyle\s+samo|niezmienion\w*|rowna)'
                r'|(?:nie\s+zmniejsza|nie\s+zmienia)\s+pracy|tyle\s+samo\s+pracy')
    tradeoff = work and force and distance
    return _score(siła=force, droga=distance, praca=work, zysk=tradeoff)


def sensor_shift(text, _ref=''):
    body = _body(text)
    noise = _has(body, r'(?:pojedyncz\w*|izolowan\w*|rozproszon\w*)[^.;]{0,75}(?:szum|bled\w*|artefakt|zakloc)')
    shift = _has(body, r'(?:seria|seri\w*|pod\s+rzad|zgrupowan\w*|kolejn\w*\s+(?:wysokich\s+)?odczyt\w*)'
                 r'[^.;]{0,80}(?:zmian\w*\s+(?:poziom|rezim|stanu|warunk)|przesunie\w*|przelom|realne\s+zjawisko)')
    preserve = _has(body, r'(?:zachowaj|zachowac|oznacz(?:yc|aj)?|zbadaj|zbadac|sprawdz\w*|moze\s+ukryc|maskuje|zamaskowac)\b'
                    r'[^.;]{0,95}(?:seri\w*|odcinek|przyczyn\w*|zdarzeni\w*|awari\w*|zmian\w*)'
                    r'|seri\w*[^.;]{0,45}(?:zachowac|zbadac)')
    return _score(rozdzielenie=noise and shift, skutek=shift and preserve)


def mass_weight(text, _ref=''):
    body = _body(text)
    mass = _has(body, r'\bmas(?:a|e)[^;\n]{0,100}\b(?:kg|kilogram\w*)\b')
    weight = _has(body, r'\b(?:ciezar\w*|sil\w*\s+ciezkosci)[^;]{0,160}\b(?:n|niuton\w*)\b')
    unchanged = _has(body, r'\bmasa[^.;]{0,55}(?:nie\s+zmienia|taka\s+sama|niezmienion\w*|stala)')
    less = _has(body, r'\b(?:ciezar\w*|sila\s+ciezkosci)[^;]{0,75}(?:maleje|mniejsz\w*|spada|1/6)')
    usage = _has(body, r'\b(?:potoczn\w*|mowie\s+codziennej|mowimy|podajemy)[^.;]{0,100}'
                 r'(?:waz\w*|kilogram|kg|mase)')
    return _score(definicje=mass and weight, księżyc=unchanged and less, język=usage)


def _logo_source(text):
    blocks = re.findall(r'```(?:logo|text)?[ \t]*\r?\n(.*?)```', text, re.S | re.I)
    if len(blocks) > 1:
        return ''
    source = blocks[0] if blocks else text
    return re.sub(r'(:\w+)([-+*/])(?=\d)', r'\1 \2 ', source.strip().lower())


def _logo_proc(text, name):
    source = _logo_source(text)
    definition = re.search(rf'(?m)\bto\s+{name}\s+:\w+\s+:\w+\s+(.*?)\bend\b', source, re.S)
    return source, definition


def _draw(code, name, args):
    try:
        return run_logo_proc(code, name, args)
    except (ArithmeticError, TypeError, ValueError):
        return {'ok': False}


def _logo_geometry(run, count, lengths=None):
    if not run['ok'] or len(run['lengths']) != count or discontinuities(run):
        return False
    sizes = run['lengths']
    if not all(math.isfinite(length) and length > 0 for length in sizes):
        return False
    if lengths is not None and not all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(sizes, lengths)):
        return False
    vectors = [(end[0] - start[0], end[1] - start[1]) for start, end in run['segments']]
    return all(
        abs((a[0]*b[0] + a[1]*b[1]) / (math.hypot(*a) * math.hypot(*b))) < 1e-6
        for a, b in zip(vectors, vectors[1:])
    )


def _spiral_geometry(run, count, start=None):
    if not _logo_geometry(run, count) or path_closed(run):
        return False
    lengths = run['lengths']
    if start is not None and not math.isclose(lengths[0], start, abs_tol=1e-6):
        return False
    differences = [b - a for a, b in zip(lengths, lengths[1:])]
    return all(delta > 1e-6 for delta in differences) or all(delta < -1e-6 for delta in differences)


def recursive_spiral(text, _ref=''):
    source, definition = _logo_proc(text, 'schodki')
    if not definition or not _has(definition[1], r'\bschodki\s'):
        return 0.0, 'brak rekurencyjnego wywołania procedury'
    call = source[definition.end():].strip()
    start = re.fullmatch(r'schodki\s+6\s+(\d+(?:\.\d+)?)', call)
    if not start:
        return 0.0, 'brak wywołania dla sześciu odcinków'
    code = definition[0]
    guard = re.search(r'(?m)\bif\s+:(\w+)\s*=\s*0\s*\[\s*stop\s*\]', code)
    if guard:
        tail = code[guard.end():code.rfind('end')].strip()
        code = code[:guard.start()] + f'if :{guard[1]} > 0 [ {tail} ] end'
    zero = _draw(code, 'schodki', [0, 60])
    ok = zero['ok'] and not zero['segments'] and _spiral_geometry(
        _draw(code, 'schodki', [6, float(start[1])]), 6, float(start[1])
    ) and _spiral_geometry(_draw(code, 'schodki', [3, 73]), 3, 73)
    return float(ok), 'sprawdzono przypadek zerowy i przebieg dla sześciu oraz trzech odcinków'


def rectangle(text, _ref=''):
    _, definition = _logo_proc(text, 'prostokat')
    if not definition:
        return 0.0, 'brak procedury o dwóch parametrach'
    for a, b in ((17, 31), (42, 13)):
        run = _draw(definition[0], 'prostokat', [a, b])
        if not (_logo_geometry(run, 4, [a, b, a, b]) and path_closed(run)
                and math.hypot(*run['final'][:2]) < 1e-6):
            return 0.0, f'brak domkniętego prostokąta dla boków {a}, {b}'
    return 1.0, 'domknięty prostokąt dla dwóch par parametrów'


def _vectors(text, size):
    body = _body(text)
    found = []
    for match in re.finditer(r'\[([^\[\]]+)\]|\(([^()]+)\)', body):
        inner = match[1] or match[2]
        if ';' in inner:
            parts = inner.split(';')
        elif ', ' in inner and len(re.split(r',\s+', inner)) == size:
            parts = re.split(r',\s+', inner)
        else:
            parts = inner.split(',')
        values = tuple(scalar(p) for p in parts)
        if len(values) == size and all(value is not None for value in values):
            found.append((match, values))
    return body, found


def projection(text, _ref=''):
    body, values = _vectors(text, 3)
    if _has(body, r'\bproj_?b\b|\brzut\s+a\s+na\s+b\b') or not values:
        return 0.0, 'rzut ma być b na a'
    result = values[-1][1]
    # Tolerancja przybliżenia do dwóch miejsc po przecinku (0,78 zamiast 7/9).
    good = all(abs(value - expected) <= Fraction(1, 200)
               for value, expected in zip(result, (Fraction(7, 9), Fraction(14, 9), Fraction(14, 9))))
    ambiguous = _has(body, r']\s*(?:lub|albo|czy)\b|(?:wynik|odpowiedz)\s*[:=]\s*nie\b')
    duplicates = any(re.search(r'\b(?:proj(?:_a\(b\))?|rzut|wynik)\s*[:=]\s*$', body[:match.start()])
                     and any(abs(x - y) > Fraction(1, 200) for x, y in zip(result, value))
                     for match, value in values[:-1])
    return float(good and not ambiguous and not duplicates), 'ocena ostatnich zadeklarowanych współrzędnych rzutu'


def theseus(text, _ref=''):
    body = _body(text)
    parts = re.split(r'[.;\n]+|\s+[—–]\s+(?=(?:material|ciaglosc|funkcj))', body)
    continuity = r'\b(?:ciaglosc\w*|nieprzerwan\w*\s+(?:histor\w*|lini\w*))'
    material = r'\b(?:material\w*|oryginaln\w*\s+desk\w*|starych\s+desek)'
    right1 = any(_has(section, continuity) and _has(section, r'\bpierwsz\w*|naprawian\w*') for section in parts)
    right2 = any(_has(section, material) and _has(section, r'\bdrug\w*|odtworzon\w*') for section in parts)
    functional = _has(body, r'funkcj\w*[^.;]{0,80}(?:nie\s+da\s+sie|brak\w*|dodatkow\w*\s+informac|nie\s+wiemy|nie\s+zawsze\s+rozstrzyga)')
    wrong = any(_has(section, continuity) and _has(section, r'\bdrug\w*') and not _has(section, material)
                or _has(section, r'wedlug\s+kryterium\s+material\w*|wedlug\s+material\w*') and _has(section, r'\bpierwsz\w*')
                for section in parts)
    alternatives = _has(body, r'\bpierwszy\s+lub\s+drugi\b')
    return _score(kryterium=(right1 or right2 or functional) and not wrong and not alternatives)


def model_tradeoff(text, _ref=''):
    body = _body(text)
    uncertainty = _has(body, r'nie\s+(?:da\s+sie|mozna|ma)[^.;]{0,55}(?:wybr\w*|wskaz\w*|zwyciezc\w*|uniwersaln\w*|jednoznaczn\w*)'
                       r'|(?:zalezy|decyduje)[^.;]{0,60}(?:zadani|model|przypadk)')
    tradeoff = _has(body, r'\b(?:szybsz\w*|wolni\w*|wolniejsz\w*|mniejsz\w*\s+latenc)'
                    r'[^.;]{0,125}\b(?:jakosc|precyzj|dokladn|lepsz\w*)|(?:jakosc|precyzj|dokladn)[^.;]{0,125}'
                    r'(?:szybsz\w*|wolni\w*|wolniejsz\w*)')
    measure = _has(body, r'(?:zmierz\w*|porown\w*|przetestuj\w*|benchmark\w*|zmierzyc)[^.;]{0,120}'
                   r'(?:tok/s|token\w*/s|czas|szybkosc|zadani\w*|prob\w*)'
                   r'|(?:jakosc|tok/s|czas)[^.;]{0,55}(?:trzeba|warto|nalezy)\s+zmierzyc')
    return _score(werdykt=uncertainty, kompromis=tradeoff, pomiar=measure)


def sum_distribution(text, _ref=''):
    body = _body(text)
    joint = _has(body, r'(?:iloczyn|mnozeni\w*|mnoz\w*|mnozenie)[^.;]{0,120}'
                 r'(?:wspoln\w*\s+(?:zajsc|zdarzen)|konkretn\w*\s+kombinac|jednoczesn|spojnik\w*[^.;]{0,10}i\b)'
                 r'|wielu\s+kombinac\w*[^.;]{0,80}iloczyn')
    distribution = _has(body, r'\bsplot\w*\s+(?:stu\s+)?(?:gestosc\w*|rozklad\w*)'
                         r'|rozklad\s+sumy[^.;]{0,40}(?:splot|konwolucj)'
                         r'|(?:ctg|twierdzen\w*\s+graniczn\w*)[^.;]{0,80}normaln'
                         r'|(?:przybliz\w*|aproksym\w*)[^.;]{0,65}normaln')
    return _score(iloczyn=joint, rozkład=distribution)


def strategy_at_call(text, _ref=''):
    body = _body(text)
    input_rule = _has(body, r'(?:wybier\w*|wybor\w*|dobier\w*|dobor\w*)[^.;]{0,100}'
                      r'(?:danych\s+(?:wejsciow\w*|kazdego\s+wywolan\w*)|argument\w*|parametr\w*\s+wywolan\w*|kontekst\w*\s+wywolan\w*)'
                      r'|danych\s+wejsciow\w*[^.;]{0,80}(?:decyzj|strategi\w*\s+powinn)')
    mutation = _has(body, r'\bsetter\w*[^.;]{0,105}(?:mutuje|rozproszyl\w*|zmieni\w*\s+obiekt|wspoln\w*\s+stan|kolejnosci\s+wywolan)'
                    r'|mutowaln\w*\s+stanu[^.;]{0,40}(?:obiekt\w*|wspoln\w*)')
    return _score(dobór=input_rule, setter=mutation and not _has(body, r'setter\s+rozwiaze\s+problem'))


def rounded_percentages(text, _ref=''):
    body = _body(text)
    cause = _has(body, r'(?:skutek|efekt|przez|niezalezn\w*|osobn\w*|wyjasn\w*)[^.;]{0,55}zaokragl'
                 r'|zaokragl\w*[^.;]{0,55}(?:niezalezn\w*|osobn\w*|99|101|wyjasnia)')
    remedy = _has(body, r'\b(?:pokaz\w*|podaj\w*)[^.;]{0,45}wiecej\s+miejsc'
                   r'|(?:adnotacj\w*|oznacz\w*)[^.;]{0,35}zaokragl'
                   r'|(?:najwieksz\w*\s+reszt|zaokragl\w*\s+w\s+dol[^.;]{0,75}reszt)')
    wrong = _has(body, r'\b(?:to\s+blad\s+raportu|(?<!nie )zawsze\s+musza\s+dac\s+100|usun\s+kanal)\b')
    return _score(przyczyna=cause and not wrong, rozwiązanie=remedy and not wrong)


def sample_selection(text, _ref=''):
    body = _body(text)
    selection = _has(body, r'\b(?:blad\s+doboru|niereprezentatywn\w*\s+prob\w*|obciazon\w*\s+prob\w*'
                     r'|niereprezentatywn\w*\s+dobor|prob\w*[^.;]{0,75}(?:nie\s+(?:reprezentuje|jest\s+reprezentatywn)|obciazon\w*))')
    aggregate = _has(body, r'(?:sredni\w*|usredni\w*)[^.;]{0,95}(?:pomija|ukryw\w*|nie\s+mowi|bez\s+(?:rozkladu|niepewnosci))'
                     r'|przecietn\w*\s+czas\w*[^.;]{0,65}bez\s+opisu\s+zmiennosci'
                     r'|(?:roznej|inna)\s+(?:precyzj\w*|niepewnosc\w*)|ograniczeni\w*\s+usredniania')
    detail = _has(body, r'(?:brak\w*|potrzebn\w*|przydal\w*|potrzeba|podaj\w*)[^.;]{0,80}'
                  r'(?:median\w*|kwartyl\w*|percentyl\w*|kwantyl\w*|odchyleni\w*|histogram\w*|rozrzut\w*|ogon)')
    return _score(dobór=selection, wnioskowanie=aggregate, rozkład=detail)


def air_mass(text, _ref=''):
    body = _body(text)
    grams = r'\b(?:1(?:[.,][01234])?|jedneg[o]?|jeden)\s*(?:g\b|gram\w*)'
    result = _has(body, grams + r'(?!\s*/)')
    density = _has(body, r'\b1(?:[.,][01234])?\s*(?:kg\s*/\s*m(?:3|³)|kg\s+na\s+metr\w*\s+szescien\w+)'
                   r'|metr\s+szescienny[^.;]{0,55}kilogram')
    volume = _has(body, r'0[,.]001\s*m(?:3|³)|tysi[eę]czn\w*[^.;]{0,35}metr|dm(?:3|³)'
                  r'|1000|tysiac\s+litr')
    return _score(masa=result, przeliczenie=density and volume)


def gram_schmidt(text, _ref=''):
    body = _body(text)
    method = _has(body, r'(?:drug\w*|v_?2)[^.;]{0,80}(?:odejm\w*|odjac|roznic\w*)[^.;]{0,50}(?:rzut|proj)'
                  r'|(?:odejm\w*|odjac)[^.;]{0,55}rzut\s+na\s+(?:pierwsz\w*|u_?1)'
                  r'|\bv_?2\s*-\s*(?:proj|rzut|\()')
    parallel = _has(body, r'(?:usuw\w*|odejm\w*|eliminu\w*)[^.;]{0,80}(?:rownolegl\w*|skladow\w*|wzdluz)')
    orthogonal = _has(body, r'\bprostopadl\w*|iloczyn\s+skalarny[^.;]{0,50}(?:zerow\w*|=\s*0)|ortogonaln')
    scalar_zero = _has(body, r'iloczyn\s+skalarny[^.;]{0,55}(?:zerow\w*|=\s*0)')
    return _score(metoda=method, powód=method and (parallel and orthogonal or scalar_zero))


_MITIGATIONS = (
    r'\b(?:pobier\w*|dodaj\w*|podaj\w*|dostarcz\w*|uzupeln\w*|uzyj|uzycie|stosuj\w*)[^.;]{0,62}'
    r'(?:rag\b|zrodl\w*|baze?\s+wiedzy|kontekst\w*)|\brag\s+z\s+cytowani',
    r'\b(?:nisk\w*|nizsz\w*|obniz\w*|ogranicz\w*|zmniejsz\w*)[^.;]{0,32}temperatur\w*|\bgreedy\b',
    r'\b(?:walidacj\w*|sprawdz\w*|zweryfik\w*|weryfik\w*)[^.;]{0,50}(?:odpowiedz\w*|wynik\w*|fakt\w*|twierdzen\w*|zrodl\w*)',
    r'\b(?:wymag\w*|instrukcj\w*|pozwol\w*|odmow\w*|pros\w*)[^.;]{0,65}(?:nie\s+wiem|abstynenc\w*|brak\w*\s+danych)',
    r'\b(?:uzyj|ogranicz|stosuj|wymag\w*)[^.;]{0,50}(?:narzedz\w*\s+obliczeniow|format\w*\s+strukturyzowan)',
)


def hallucinations(text, _ref=''):
    body = _body(text)
    first, _, mitigation = body.partition('.')
    mechanism = _has(first, r'\b(?:przewid\w*|gener\w*|predykcj\w*)[^.;]{0,90}\b(?:token\w*|prawdopodobn\w*\s+kontynuac\w*)'
                     r'|\b(?:prawdopodob\w*|statystyczn\w*)[^.;]{0,65}(?:gener\w*|token\w*)')
    grounded = _has(first, r'nie\s+(?:sprawdza|weryfikuje|weryfikujac|maja\s+(?:one\s+)?oparcia)|bez\s+oparcia|brak\w*[^.;]{0,30}(?:dany|wiedz|dowod)'
                    r'|zamiast\s+weryfikowac|nie\s+gwarantuje|luk\w*\s+w\s+wiedzy')
    groups = [bool(re.search(pattern, mitigation)) for pattern in _MITIGATIONS]
    return (int(mechanism and grounded) + min(sum(groups), 3)) / 4, (
        f'mechanizm={mechanism and grounded}, odrębne środki={sum(groups)}'
    )


def covariance(text, _ref=''):
    body = _body(text)
    condition = _has(body, r'\b13[^.;]{0,55}(?:tylko|przy|gdy|jesli)[^.;]{0,45}(?:zerow\w*|ρ\s*=\s*0|rho\s*=\s*0|niezalezn)'
                     r'|(?:zerow\w*\s+(?:kowariancj|korelacj)\w*|kowariancj\w*\s*0)[^.;]{0,35}\b13\b'
                     r'|tylko\s+wtedy[^.;]{0,45}(?:nieskorelowan\w*|niezalezn\w*)[^.;]{0,55}=\s*13\b')
    # Skrajny przypadek także w rachunku: „przy korelacji −1: Var(X+Y) = (3 − 2)^2 = 1”.
    endpoints = _has(body, r'(?:-\s*1\s*(?:[,;:])?[^.;]{0,40}\b(?:jest|wynosi|otrzym\w*|daje|=)\s*1\b)'
                     r'|(?:ρ|rho|korelacj\w*)\W{0,6}-\s*1\b[^.;]{0,90}?=\s*1\b(?![.,]\d)'
                     r'|(?:zakres\w*|od)\s*(?:to\s*)?[:=]?\s*\[?\s*1\s*(?:,|do|–|-)\s*25\b')
    positive = _has(body, r'(?:ρ|rho|korelacj\w*|przy)\s*(?:=\s*)?\+?1(?=\b)[^.;]{0,40}\b(?:jest|wynosi|otrzym\w*|daje)\s*25\b'
                     r'|(?:ρ|rho|korelacj\w*)\W{0,6}\+?\s*1\b[^.;]{0,90}?=\s*25\b'
                     r'|(?:zakres\w*|od)\s*(?:to\s*)?[:=]?\s*\[?\s*1\s*(?:,|do|–|-)\s*25\b')
    risk = _has(body, r'(?:nizsz\w*|mniejsz\w*|ujemn\w*|spadek)\s+korelacj\w*[^.;]{0,55}'
                 r'(?:obniz\w*|zmniejsz\w*|mniejsz\w*)[^.;]{0,40}(?:ryzyk|wariancj\w*)'
                 r'|(?:dywersyfikacj\w*|korelacj\w*)[^.;]{0,45}(?:zmniejsz\w*|obniz\w*)\s+ryzyko')
    wrong = _has(body, r'(?<!nie )\bzawsze\s+wynosi\s+13\b')
    wrong_range = _has(body, r'\bzakres[^.;]{0,20}(?:od|\[)\s*0\b')
    if wrong:
        return min(_score(kowariancja=False, skrajne=endpoints and positive, ryzyko=risk)[0], 1/3), '13 nie jest wynikiem bezwarunkowym'
    return _score(kowariancja=condition, skrajne=endpoints and positive and not wrong_range, ryzyko=risk)


def strategy_pattern(text, _ref=''):
    body = _body(text)
    interface = _has(body, r'wspoln\w*\s+(?:interfejs\w*|operacj\w*|abstrakcj\w*)')
    variation = _has(body, r'(?:deleguj\w*|wywolu\w*|referencj\w*|wstrzykn\w*)[^.;]{0,65}'
                      r'(?:algorytm|strategi|wariant|wybran\w*\s+obiekt)'
                      r'|wywoluje\s+wspolny\s+interfejs')
    application = _has(body, r'(?:warto|gdy|zamiast|rosn\w*|kolejn\w*|dodani\w*)[^.;]{0,75}'
                        r'(?:if\b|switch|wariant\w*|gal[ęe]z\w*|zmieniaj\w*)')
    example = _has(body, r'\b(?:if|switch|galezi\w*)[^.;]{0,75}(?:==|csv|json|card|przelew|case\b|pay|export)'
                   r'|\bif\s*\([^)\n]*\.equals\(')
    return _score(definicja=interface and variation, zastosowanie=application and interface, przykład=example)


def conversion_decline(text, _ref=''):
    body = _body(text)
    growth = _has(body, r'(?:wejsc\w*|ruch|mianownik)[^.;]{0,105}'
                   r'(?:szybciej|mocniej|bardziej|wieksz\w*\s+wzrost)[^.;]{0,75}(?:zamowien|licznik)'
                   r'|mianownik\s+rosnie\s+proporcjonalnie\s+szybciej\s+niz\s+licznik'
                   r'|10\s*/\s*100[^.;]{0,45}15\s*/\s*200')
    compare = _has(body, r'(?:porown\w*|policz\w*|sprawdz\w*|rozbi\w*|przelicz\w*|przeanaliz\w*)[^.;]{0,100}'
                    r'(?:segment\w*|kohort\w*|zrodl\w*\s+ruchu|grup\w*)')
    return _score(iloraz=growth, sprawdzenie=compare)


def heater(text, _ref=''):
    body = _body(text)
    energy = False
    pattern = r'(?<![\d.,])(?:6(?:[.,]0+)?\s*(?:kw\s*[·×*]?\s*h|kilowatogodzin\w*)|21[.,]6\s*mj)\b'
    for match in re.finditer(pattern, body):
        prefix = body[max(0, match.start() - 45):match.start()]
        suffix = body[match.end():]
        if not _rejected_mention(prefix, suffix) and not re.match(r'\s*(?:lub|albo|czy)\b', suffix):
            energy = True
    if _has(body, r'(?<![\d.,])7\s*kwh\b|\bkwh\s+(?:jest|to)\s+jednostk\w*\s+mocy'):
        energy = False
    units = _has(body, r'pomyli\w*\s+(?:moc\s+z\s+energi\w*|energi\w*\s+z\s+moca)'
                 r'|(?:kilowat|\bkw)\s+(?:to|mierzy|oznacza)[^.;]{0,30}moc'
                 r'|(?:moc|kw)\s*≠\s*(?:energia|kwh)|(?:zakres|jednostk\w*)[^.;]{0,40}\bmocy\b[^.;]{0,40}\benergi')
    return _score(energia=energy, jednostki=units)


def sidereal_day(text, _ref=''):
    body = _body(text)
    orbit = _has(body, r'\b(?:orbi(?:t|c)\w*|obiega\w*|wokol\s+slonca)')
    extra_turn = _has(body, r'obroc\w*[^.;]{0,65}(?:dodatkow\w*|wiecej|kawalek)'
                       r'|dodatkow\w*\s+(?:obrot|stopien)|o\s+jeden\s+pelny\s+obrot\s+wiecej')
    estimate = _has(body, r'(?:1|jeden)\s*(?:°|stopien)[^.;]{0,100}(?:4|cztery)\s*min'
                    r'|24\s*h[^.;]{0,35}366|1\s*/\s*36[56]\b|365[.,]24\s*/\s*366[.,]24|360\s*/\s*365')
    return _score(przyczyna=orbit and extra_turn, obliczenie=orbit and extra_turn and estimate)


def logo_basics(text, _ref=''):
    body = _body(text)
    markers = list(re.finditer(r'\b((?:fd|rt)(?:\s+\d+)?|pu|pd)\b\s*[:=—–-]?\s*', body))
    fields = {}
    for i, marker in enumerate(markers):
        end = markers[i + 1].start() if i + 1 < len(markers) else len(body)
        name = marker[1].split()[0]
        fields.setdefault(name, []).append(body[marker.end():end])
    fd, rt, pu, pd = (''.join(fields[key]) if len(fields.get(key, [])) == 1 else '' for key in ('fd', 'rt', 'pu', 'pd'))
    lengths = re.findall(r'\b\d+\b', fd)
    angles = re.findall(r'\b\d+\b', rt)
    wrong_fd = (bool(lengths) and lengths != ['50']) or _has(fd, r'wstecz|do\s+tylu|(?:lub|albo)')
    wrong_rt = (bool(angles) and angles != ['90']) or _has(rt, r'w\s+lewo|(?:lub|albo)')
    # Jawnie błędne twierdzenia (testy 1833, 1834): pu rysuje, pd nie rysuje.
    wrong_pu = _has(pu, r'opusc\w*|opuszcz\w*|w\s+dol|do\s+dolu|(?<!\bnie )\brysuj\w*')
    wrong_pd = _has(pd, r'unie\w*|podn\w*|w\s+gore|do\s+gory|bez\s+rysowan|nie\s+dotyka|\bnie\s+rysuj\w*')
    score, detail = _score(
        fd=_has(fd, r'naprzod|do\s+przodu') and not wrong_fd,
        rt=_has(rt, r'w\s+prawo|prawoskretn|zgodnie\s+z\s+ruchem\s+wskazowek') and not wrong_rt,
        pu=_has(pu, r'unie\w*|podn\w*|w\s+gore|do\s+gory|bez\s+rysowan|nie\s+rysuj') and not wrong_pu,
        pd=_has(pd, r'opusc\w*|opuszcz\w*|w\s+dol|do\s+dolu|z\s+rysowan|(?<!nie )\brysuje\b') and not wrong_pd,
    )
    return (min(score, 0.5) if wrong_fd or wrong_rt or wrong_pu or wrong_pd else score), detail


def change_of_basis(text, _ref=''):
    body, values = _vectors(text, 2)
    compact = re.sub(r'\s+', '', body)
    equations = _has(compact, r'(?:α|alfa|a|x)\+(?:β|beta|b|y)=2') and _has(
        compact, r'(?:α|alfa|a|x)-(?:β|beta|b|y)=1'
    )
    matrix = _has(body, r'macierz\w*[^.;]{0,85}kolumn\w*|kolumn\w*[^.;]{0,35}macierz') and _has(body, r'odwrotn')
    bound_pair = values and values[-1][1] == (Fraction(3, 2), Fraction(1, 2))
    return _score(metoda=equations or matrix, wynik=bound_pair and not _has(body, r'\)\s+(?:lub|albo|czy)\b'))


RUBRICS = {
    'fil-h-eksperyment-myslowy': (trolley, 'ethics:opposing-principles-and-assessment-basis-v1'),
    'logo-u-spirala': (logo_spiral, 'logo:spiral-count-length-turn-and-regularity-v1'),
    'vec-u-objętość': (triple_product, 'math:triple-product-volume-and-orientation-v1'),
    'prob-v-zaklad-o-oczekiwana-wartosc': (petersburg, 'probability:divergence-and-choice-under-risk-v1'),
    'bledy-u-timeout-a-states': (timeout_state, 'programming:uncertain-outcome-and-state-reconciliation-v1'),
    'wzorce-h-adapter-ukrywa-semantyke': (adapter_offset, 'programming:convert-zero-based-page-index-v1'),
    'dane-u-wskaznik-na-osobach-a-sesje': (sessions_and_users, 'data:sessions-are-not-unique-users-v1'),
    'fiz-u-dzwignia-i-praca': (lever, 'physics:lever-force-distance-and-work-v1'),
    'anom-h-skoki-poziomu-a-pojedyncze-szczyty': (sensor_shift, 'data:distinguish-isolated-noise-from-level-shift-v1'),
    'wiedza-v-fizykа-podstawy': (mass_weight, 'physics:mass-weight-and-colloquial-units-v1'),
    'logo-v-dwiesciezny-prostokat': (recursive_spiral, 'logo:recursive-spiral-geometry-v1'),
    'vec-rzut': (projection, 'math:ordered-projection-coordinates-v1'),
    'fil-h-identycznosc': (theseus, 'ethics:identity-criterion-bound-to-ship-v1'),
    'llm-rozmiar-vs-jakosc': (model_tradeoff, 'llm:conditional-compare-quality-and-speed-v1'),
    'prob-u-rozklad-sumy': (sum_distribution, 'probability:joint-events-versus-distribution-of-sum-v1'),
    'wzorce-u-strategia-wybrana-w-konstruktorze': (strategy_at_call, 'programming:per-call-selection-without-mutable-state-v1'),
    'dane-v-procenty-nie-suma': (rounded_percentages, 'data:rounding-discrepancy-and-reconciliation-v1'),
    'blad-naleznosc-do-grupy': (sample_selection, 'statistics:sample-bias-and-distribution-summary-v1'),
    'wiedza-v-powietrze-litr': (air_mass, 'physics:one-litre-air-mass-and-density-conversion-v1'),
    'logo-h-prostokat-procedura': (rectangle, 'logo:parameterized-closed-rectangle-v1'),
    'vec-v-ortogonalizacja': (gram_schmidt, 'math:subtract-projection-to-orthogonalize-v1'),
    'llm-halucynacje': (hallucinations, 'llm:mechanism-and-three-distinct-mitigations-v1'),
    'prob-v-wariancja-sumy-i-korelacja': (covariance, 'probability:conditional-variance-range-and-risk-v1'),
    'wzorce-strategia': (strategy_pattern, 'programming:delegation-use-case-and-strategy-example-v1'),
    'dane-u-kpi-nie-monotoniczne': (conversion_decline, 'data:denominator-growth-and-like-for-like-cohorts-v1'),
    'fiz-h-kwh-to-nie-kw': (heater, 'physics:heater-consumption-and-power-unit-v1'),
    'wiedza-u-doba-gwiazdowa': (sidereal_day, 'physics:orbital-shift-and-day-difference-v1'),
    'logo-podstawy': (logo_basics, 'logo:four-command-effects-v1'),
    'vec-u-baza-zmiana': (change_of_basis, 'math:change-of-basis-method-and-ordered-coefficients-v1'),
}



def _guard(module, name, *args):
    def wrap(evaluate):
        from importlib import import_module
        return getattr(import_module(f'localbench.tasks._internal.{module}'), name)(evaluate, *args)
    return wrap


# Strażniki historycznych sprzeczności z `integracja_review` (F0141 i dźwignia),
# które podmiana evaluatora zgubiłaby. `require_kwh` celowo pominięty: karta 283
# daje 0,5 za samo rozpoznanie pomylenia mocy z energią.
_GUARDS = {
    'dane-u-kpi-nie-monotoniczne': _guard('main_explanations', 'directional_fact_guard', 'conversion'),
    'fiz-u-dzwignia-i-praca': _guard('cross_shard_review', 'alternatives_guard', 'lever'),
}


def attach(tasks):
    for task in tasks:
        if task.key not in RUBRICS:
            continue
        evaluate, _label = RUBRICS[task.key]
        if task.key in _GUARDS:
            evaluate = _GUARDS[task.key](evaluate)
        previous = task.evaluator
        task.evaluator = keep_attributes(evaluate, previous)
        for attribute in ('requires', 'params'):
            if hasattr(previous, attribute):
                setattr(evaluate, attribute, getattr(previous, attribute))
