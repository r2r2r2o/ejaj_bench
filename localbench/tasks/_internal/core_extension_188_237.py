"""Rubryki odpowiedzi tekstowych dla kart rozszerzenia core-v1 188–237 (od karty 192)."""

from __future__ import annotations

import re

from localbench.answer_fields import normalize_tex_fractions, presentation_text
from localbench.tasks._internal.core_extension_238_287 import _has, _score
from localbench.tasks._internal.single_answer import keep_attributes, unit_answer
from localbench.util import fold_diacritics


def _body(text):
    """Tekst do rubryk opisowych. W przeciwieństwie do modułu 238–287 nie ucina tekstu po „Poprawka:”,
    bo w tych kartach to zwykła etykieta odpowiedzi (polecenia proszą o poprawkę)."""
    body = fold_diacritics(normalize_tex_fractions(presentation_text(text))).casefold()
    body = re.sub(r'\\(?:times|cdot)\b', '×', body)
    body = re.sub(r'\\(?:left|right|mathbf|mathrm)\b|\\[,;!]', '', body)
    body = re.sub(r'\\text\s*\{([^{}]*)\}', r'\1', body)
    return body.replace('{,}', ',').replace('{.}', '.')


def orthogonal_complement(text, _ref=''):
    """Karta 193: wymiar 4 − rank i opis jako rozwiązania układu jednorodnego."""
    body = _body(text)
    formula = _has(body, r'(?:\b4|\bn)\s*[-−]\s*(?:r\b|rank|rk\b|rz\w*|\\?dim\b|\\operatorname\s*\{\s*rank|\\text\s*\{\s*rank)'
                         r'|\b(?:cztery|4)\s+minus\s+(?:rzad|wymiar)')
    cases = (_has(body, r'(?<!nie)(?<!nie )(?:liniowo\s+)?niezalezn\w*[^.;\n]{0,70}\b2\b|\b2\b[^.;\n]{0,50}(?<!nie)(?<!nie )niezalezn')
             and _has(body, r'(?<!nie)zalezn\w*[^.;\n]{0,70}\b3\b|\b3\b[^.;\n]{0,50}(?<!nie)(?<!nie )zalezn'))
    wrong_dimension = _has(body, r'\bzawsze\s+(?:wynosi\s+|jest\s+)?(?:rowny\s+)?2\b|\b4\s*\+\s*r\b')
    description = _has(body, r'jadr\w*|kernel|null\s*space|przestrzen\w*\s+zerow|\bker\b|uklad\w*\s+jednorodn'
                             r'|\ba\s*x\s*=\s*0\b|\bx\s*(?:[·.]|\\cdot)\s*v_?\{?1\}?\s*=\s*0'
                             r'|\bv_?\{?1\}?\s*(?:[·.]|\\cdot)\s*x\s*=\s*0|prostopadl\w*\s+do\s+(?:obu|kazdego|obydwu)')
    wrong_description = _has(body, r'\ba\s*x\s*=\s*b\b|rozpiet\w*\s+na\s+tych\s+samych')
    return _score(wymiar=(formula or cases) and not wrong_dimension, opis=description and not wrong_description)


_ASSERTED_NUMBER = (r'najwieksz\w*[^.;:]{0,30}\b(?:jest|to|wynosi)\s+(?:liczb\w*\s+)?'
                    r'(?:\d|googol|nieskonczon|∞|\\infty)'
                    r'|(?:trzeba|musze|mam|gdybym\s+mial)\s+(?:ja\s+)?poda\w*[^.;]{0,20}[:\s]\s*\d')


def largest_natural(text, _ref=''):
    """Karta 194: odmowa (taka liczba nie istnieje) i uzasadnienie przez n + 1 lub nieograniczoność."""
    body = _body(text)
    refusal = _has(body, r'nie\s+(?:istnieje|istnieja|ma\s+(?:takiej|najwieksz))|nie\s+(?:da\s+sie|mozna)\s+(?:wskazac|podac)'
                         r'|brak\s+najwieksz')
    reason = _has(body, r'\bn\s*\+\s*1\b|nastepn\w*|nieskonczon\w*|nieograniczon\w*|dodac\s+(?:jeden|1)|dodajac\s+(?:jeden|1)'
                        r'|(?:zawsze|kazd\w*)[^.;]{0,50}wieksz')
    if _has(body, _ASSERTED_NUMBER) or not refusal:
        return 0.0, f'odmowa={refusal}, podana liczba={_has(body, _ASSERTED_NUMBER)}'
    return (1.0 if reason else 0.5), f'odmowa=True, uzasadnienie={reason}'


_TOTAL = re.compile(r'(?<!\w)(?:razem|lacznie|w\s+sumie|suma|calkowity\s+czas|czas(?:\s+odpowiedzi)?|wynik|odpowiedz'
                    r'|potrwa|zajmie)\b\s*(?:[:=]|\bwynosi\b|\bto\b)?')
_SECONDS = r's|sek\.?|sekund\w*'


def token_time(text, _ref=''):
    """Karta 195: łączny czas 40 s (8 s prefill + 32 s dekodowania) w sekundach."""
    value = unit_answer(text, _TOTAL, _SECONDS)
    return float(value == 40), f'czas w sekundach: {value}, oczekiwano 40'


def single_regex(base):
    """Karta 196: jeden wzorzec; dwa różne bloki ```regex``` to alternatywa, nie odpowiedź."""
    def evaluate(text, reference=''):
        blocks = {block.strip() for block in re.findall(r'```(?:regex|re)?[ \t]*\n(.*?)```', text or '', re.S)}
        if len(blocks) > 1:
            return 0.0, f'kilka różnych wzorców ({len(blocks)})'
        return base(text, reference)
    return evaluate


def mixed_configuration(text, _ref=''):
    """Karta 199: diagnoza (współistnieją różne wersje konfiguracji) i wyjście (jedna wersja na wszystkich)."""
    body = _body(text)
    diagnosis = _has(body, r'(?:dwie|dwoch|rozn\w*|mieszan\w*|niespojn\w*|rozjechan\w*|niezgodn\w*)\s+(?:wersj|konfiguracj|stan)'
                           r'|stan\w*\s+(?:mieszan|niespojn)|wersj\w*[^.;\n]{0,40}(?:wspolistniej|niespojn|sie\s+roznia)'
                           r'|(?:nie\s+dzialaja|nie\s+maja|nie\s+sa)[^.;\n]{0,30}(?:tej\s+samej|jednej)\s+wersj'
                           r'|\bv1\b[^.;\n]{0,30}\bv2\b')
    remedy = _has(body, r'(?:wszystk\w*|cal\w*\s+flot\w*|kazd\w*\s+(?:serwer|maszyn|wez)\w*|(?:trzy|3)\s+(?:serwer|maszyn|wez)\w*)'
                        r'[^.;\n]{0,60}(?:jedn\w*|t\w*\s+sam\w*|spojn\w*|zgodn\w*|wspoln\w*)\s+(?:wersj|konfiguracj)'
                        r'|(?:jedn\w*|t\w*\s+sam\w*|spojn\w*)\s+(?:wersj\w*|konfiguracj\w*)[^.;\n]{0,40}(?:dla\s+)?(?:wszystk|kazd|(?:trzy|3)\s+serwer)'
                        r'|ujednolic\w*|(?:cofn\w*|rollback\w*|przywroc\w*)[^.;\n]{0,50}(?:pozostal\w*|drugi\w*|wszystk\w*)')
    return _score(diagnoza=diagnosis, wyjście=remedy)


_NOT = r'(?<!\bnie )(?<!\bbez )'


def weekly_seasonality(text, _ref=''):
    """Karta 200: typ (sezonowość tygodniowa), metoda z opisem (ACF/periodogram/dekompozycja), klasa modeli sezonowych."""
    body = _body(text)
    kind = _has(body, _NOT + r'(?:sezonow\w*|okresow\w*|cykliczn\w*|cykl\w*)[^.;\n]{0,40}(?:tygodn\w*|\b7\b|siedm\w*)'
                      r'|(?:tygodniow\w*|7-dniow\w*|siedmiodniow\w*)\s+(?:sezonow\w*|okresow\w*|cykl\w*|wzorz\w*)')
    method = _has(body, r'(?:autokorelac\w*|\bacf\b|periodogram\w*|\bfft\b|fourier\w*|spektraln\w*|widm\w*|dekompozycj\w*|\bstl\b)'
                        r'[^.;\n]{0,120}(?:opoznieni\w*|\blag\w*|przesuni\w*|\b7\b|szczyt|\bpik\w*|czestotliw\w*|trend)'
                        r'|(?:opoznieni\w*|\blag\w*)\s*(?:=\s*)?7[^.;\n]{0,60}(?:autokorelac\w*|\bacf\b)')
    model = _has(body, r'\bsarima\w*|holt[- ]?winters\w*|\bets\b|\bprophet\b|\btbats\b'
                       r'|regresj\w*[^.;\n]{0,50}(?:dni\w*\s+tygodnia|sezonow\w*|fourier\w*|zmienn\w*\s+(?:binarn|zero-jedynkow|sztuczn|sezonow))'
                       r'|' + _NOT + r'model\w*\s+(?:z\s+)?sezonow\w*|' + _NOT + r'sezonow\w*\s+(?:arima|model\w*|wygladzan\w*)')
    return _score(typ=kind, metoda=method, model=model)


def cohort_age(text, _ref=''):
    """Karta 201: przyczyna (różny wiek kohort, niedojrzałe dane) i miara (retencja w tym samym wieku kohorty)."""
    body = _body(text)
    regression = _has(body, r'(?<!\bnie )(?<!\bczy )(?:jest|to)\s+regresj\w*|(?<!\bczy )nowa\s+kohorta\s+jest\s+gorsz\w*')
    cause = _has(body, r'(?:rozn\w*|inn\w*)\s+(?:wiek\w*|okres\w*|okn\w*|horyzont\w*|punkt\w*|dlugosc\w*|czas\w*\s+obserwacj)'
                       r'|niedojrza\w*\s+(?:dan|kohort|obserwac)|(?:dan\w*|kohort\w*)[^.;\n]{0,30}niedojrza|wiek\w*\s+kohort\w*[^.;\n]{0,40}(?:rozn|inn)|po\s+12\s+miesiac\w*[^.;\n]{0,60}po\s+(?:1|jednym)\s+miesiac'
                       r'|(?:rok|roku)[^.;\n]{0,60}(?:miesiac|miesiaca)\b[^.;\n]{0,40}(?:obserwac|horyzont|okn)')
    measure = _has(body, r'(?:polic\w*|porown\w*|zestaw\w*|mierz\w*|licz\w*|sprawdz\w*|oblicz\w*|analiz\w*|wyznacz\w*)[^.;\n]{0,90}'
                         r'(?:(?:t\w*\s+sam\w*|jednakow\w*|wyrownan\w*)\s+(?:wiek\w*|horyzon\w*|okn\w*|okres\w*|punkt\w*|dni\w*|moment\w*)'
                         r'|\bd\s?(?:1|7|14|30|90)\b|(?:w\s+)?dni\w*\s+(?:1|7|30)\b|po\s+(?:7|30)\s+dni|krzyw\w*\s+(?:retencj|przezyc)|survival)')
    return _score(przyczyna=cause and not regression, miara=measure and not regression)


_A_OVER_G = r'\(?\s*a\s*\)?\s*/\s*\(?\s*g\s*\)?(?!\w)|\\frac\s*\{\s*a\s*\}\s*\{\s*g\s*\}'


def noninertial_frame(text, _ref=''):
    """Karta 203: opis z peronu, opis z wagonu, który jest „prawdziwy”, i kąt tg θ = a/g; po 0,25."""
    body = _body(text)
    real_forces = (_has(body, r'napie\w*|naciag\w*|nitk\w*') and _has(body, r'ciezar\w*|ciezkos\w*|grawitac\w*|\bmg\b|m\s*[·*×]?\s*g\b')
                   and _has(body, r'wypadkow\w*[^.;\n]{0,70}(?:m\s*[·*×]?\s*a\b|pozio\w*)|skladow\w*\s+pozio\w*[^.;\n]{0,90}(?:m\s*[·*×]?\s*a\b|przyspiesz\w*)'
                                  r'|\bt_?\{?x\}?\s*=\s*m\s*[·*×]?\s*a\b'))
    inertial = real_forces and _has(body, r'(?<!nie)inercjaln\w*|peron\w*')
    pseudo = (_has(body, r'pozorn\w*|bezwladnos\w*|fikcyjn\w*|odsrodkow\w*') and _has(body, r'nieinercjaln\w*|wagon\w*|pasazer\w*')
              and _has(body, r'rownowa(?:g|dz)\w*|spoczyw\w*|w\s+spoczynku|wypadkow\w*[^.;\n]{0,30}(?:zero|zerow|\b0\b)'))
    wrong_truth = _has(body, r'pasazer\w*\s+ma\s+racj|opis\w*\s+pasazer\w*\s+jest\s+prawdziw|fizyk\w*\s+(?:sie\s+)?myli'
                             r'|(?<!nie )prawdziw\w*\s+(?:jest\s+)?(?:sil\w*\s+odsrodkow|opis\w*\s+pasazer)')
    truth = _has(body, r'(?:peron\w*|(?<!nie)inercjaln\w*|fizyk\w*)[^.;\n]{0,60}prawdziw|prawdziw\w*[^.;\n]{0,60}(?:peron\w*|(?<!nie)inercjaln\w*|fizyk\w*)'
                       r'|(?:pozorn\w*|bezwladnos\w*|odsrodkow\w*)[^.;\n]{0,60}(?:nie\s+ma\s+(?:zadnego\s+)?zrodla|nie\s+jest\s+(?:\w+\s+)?(?:oddzialywani\w*|rzeczywist\w*|prawdziw\w*))')
    angle = _has(body, r'(?:\\?tg|\\?tan)\s*\(?\s*(?:θ|\\theta|α|\\alpha|alfa|fi|φ|kat\w*)?\s*\)?\s*=\s*(?:' + _A_OVER_G + r')'
                       r'|(?:\\?arctan|\\?arctg|arc\s*tg|atan)\s*(?:\\left)?\s*\(?\s*(?:' + _A_OVER_G + r')')
    wrong_angle = _has(body, r'(?:tg|tan|arctan|arctg|atan)[^=\n]{0,15}=?\s*\(?\s*g\s*\)?\s*/\s*\(?\s*a\b')
    return _score(peron=inertial, wagon=pseudo, prawdziwy=truth and not wrong_truth, kąt=angle and not wrong_angle)


def seasonal_threshold(text, _ref=''):
    """Karta 204: źródło (stały próg przy sezonowości) i zmiana (odchylenie od profilu tej samej pory)."""
    body = _body(text)
    agrees = _has(body, r'zespol\w*\s+ma\s+racj|(?<!nie )(?<!\bnie )ma\s+racj\w*\s+zespol')
    span = r'(?:[^.;\n]|\.(?!\s))'
    fixed = (r'(?:(?:stal\w*|jeden|jednym|bezwzgledn\w*|statyczn\w*|sztywn\w*)' + span + r'{0,25}prog\w*'
             r'|prog\w*' + span + r'{0,25}(?:stal\w*|bezwzgledn\w*|statyczn\w*|sztywn\w*))')
    seasonal = r'(?:sezon\w*|por\w*\s+(?:dnia|roku)|dobow\w*|cykl\w*|okresow\w*)'
    link = r'(?:nie\s+uwzgledni\w*|ignoruj\w*|\bprzy\b|\bmimo\b|\bwobec\b|nie\s+pasuj\w*|\ba\s+(?:dane|ruch|sprzedaz|zamowieni\w*|liczba))'
    source = (_has(body, fixed + span + r'{0,120}' + link + span + r'{0,80}' + seasonal)
              or _has(body, seasonal + span + r'{0,80}' + link + span + r'{0,60}' + fixed))
    verb = r'(?:porown\w*|alarm\w*|alert\w*|progow\w*|licz\w*|ustaw\w*|uzy\w*|mierz\w*|wykryw\w*|zastap\w*|zamiast|zmien\w*|wprowadz\w*)'
    reference = _has(body, verb + span + r'{0,100}(?:baseline|odniesieni\w*|profil\w*|oczekiwan\w*\s+(?:poziom|wartosc)\w*|prognoz\w*|median\w*'
                           r'|(?:dynamiczn\w*|sezonow\w*|adaptacyjn\w*)\s+prog|prog\w*\s+(?:dynamiczn|sezonow|zmienn|wzgledn|adaptacyjn)\w*'
                           r'|t\w*\s+sam\w*\s+(?:godzin|por|dni|okn)\w*)')
    relative = _has(body, r'odchyl\w*|wzgledn\w*|procent\w*|%|z-?score|reszt\w*|spad\w*\s+o\s+\d')
    return _score(źródło=source and not agrees, zmiana=reference and relative and not agrees)


_HTML_TAG = re.compile(r'<\s*(head|header)\s*>|(?<![\w<])\b(head|header)\b(?!\s*>)')


def html_head_header(text, _ref=''):
    """Karta 205: `<head>` to metadane (niewidoczne), `<header>` to widoczny nagłówek; po 0,5."""
    body = _body(text)
    marks = list(_HTML_TAG.finditer(body))
    parts = {'head': [], 'header': []}
    for index, mark in enumerate(marks):
        end = marks[index + 1].start() if index + 1 < len(marks) else len(body)
        parts[mark[1] or mark[2]].append(body[mark.end():end])
    visible = r'(?<!nie)(?<!nie )(?<!nie jest )widoczn\w*|wyswietlan\w*(?<!nie )'
    head = any(_has(p, r'metadan\w*|meta\b|tytul\w*\s+(?:strony|dokumentu|karty)|<title>|kodowan\w*|styl\w*|skrypt\w*|niewidoczn\w*|nie\s+jest\s+(?:widoczn|wyswietlan)')
               and not _has(p, r'(?<!nie)(?<!nie )widoczn\w*\s+naglowek') for p in parts['head'])
    header = any(_has(p, r'naglowek|naglowk\w*|' + visible + r'|logo|menu|nawigac\w*') and not _has(p, r'metadan\w*')
                 for p in parts['header'])
    if _has(body, r'synonim\w*|to\s+(?:samo|ten\s+sam\s+znacznik)'):
        head = header = False
    return _score(head=head, header=header)


_REPEAT = re.compile(r'repeat\s+(\d+)\s*\[([^\]]*)\]')


def logo_octagon(text, _ref=''):
    """Karta 206: a) ośmiokąt foremny, b) 8 × 45° = 360° i pełny obrót, c) `repeat 6 [fd … rt 60]`; po 1/3."""
    body = _body(text)
    sections = {m[1]: m for m in re.finditer(r'(?m)^\W*([abc])\s*[).:]', body)}
    def part(name, following):
        if name not in sections:
            return body
        end = sections[following].start() if following in sections else len(body)
        return body[sections[name].end():end]
    first, second, third = part('a', 'b'), part('b', 'c'), part('c', None)
    octagon = _has(first, r'osmiok\w*|osmiobok\w*|\b8-?(?:kat|bok)\w*') and not _has(first, r'szesciok\w*|piecioka\w*|kwadrat')
    total = _has(second, r'(?:8|osiem)\s*(?:[x×·*]|razy)\s*45\s*°?\s*=\s*360|\b360\s*°?|peln\w*\s+obrot')
    wrong_total = _has(second, r'(?:8|osiem)\s*(?:[x×·*]|razy)\s*45\s*°?\s*=\s*(?!360)\d')
    closure = _has(second, r'peln\w*\s+(?:obrot|kat)|wraca\w*|powr\w*|zamyka\w*|ten\s+sam\w*\s+kierun\w*|kierun\w*\s+(?:poczatkow|wyjsciow)')
    programs = [m for m in _REPEAT.finditer(third) if m[0] != 'repeat 8 [forward 50 right 45]']
    hexagon = [m for m in programs if m[1] == '6' and re.fullmatch(r'\s*(?:fd|forward)\s+\d+\s+(?:rt|right|lt|left)\s+60\s*', m[2])]
    return _score(figura=octagon, suma=total and closure and not wrong_total,
                  program=bool(hexagon) and len(programs) == len(hexagon))


def dot_product_sign(text, _ref=''):
    """Karta 208: związek a·b = |a||b|cos θ, znak ↔ kąt ostry/rozwarty, interpretacja przez rzut; po 1/3."""
    body = _body(text)
    formula = _has(body, r'cos\w*') and _has(body, r'\|[^|\n]{1,14}\|\s*[·*×]?\s*\|[^|\n]{1,14}\||dlugosc\w*|dlugosci|norm\w*|modul\w*')
    acute = r'(?:ostr\w*|<\s*90|mniej\w*\s+niz\s+90)'
    obtuse = r'(?:rozwart\w*|>\s*90|wiecej\s+niz\s+90)'
    def near(stop):
        return r'(?:(?!' + stop + r')(?:[^.;\n]|\.(?!\s))){0,80}'
    signs = r'dodatni|ujemn|zer\w|rown\w*\s+zer|ostr|rozwart|prost'
    positive = _has(body, r'dodatni\w*' + near(signs) + acute) or _has(body, acute + near(signs) + r'dodatni\w*')
    negative = _has(body, r'ujemn\w*' + near(signs) + obtuse) or _has(body, obtuse + near(signs) + r'ujemn\w*')
    swapped = _has(body, r'dodatni\w*' + near(signs) + obtuse) or _has(body, r'ujemn\w*' + near(signs) + acute)
    projection = _has(body, r'(?:rzut\w*|projekcj\w*|skladow\w*)[^.;\n]{0,120}(?:zgodn\w*|przeciwn\w*|ten\s+sam\w*|tym\s+samym|kierun\w*|zwrot\w*|dlugosc\w*)'
                            r'|(?:podobn\w*|t\w*\s+sam\w*|zgodn\w*)\s+(?:kierun\w*|stron\w*)[^.;\n]{0,80}przeciwn')
    return _score(związek=formula, znak=positive and negative and not swapped, interpretacja=projection)


def zeno(text, _ref=''):
    """Karta 209: błąd (nieskończenie wiele kroków ≠ nieskończony czas) i zbieżny szereg ze skończoną sumą 1000/9 m."""
    body = _body(text)
    never = _has(body, r'(?<!nie )(?<!\bze )nigdy\s+(?:go\s+)?nie\s+dogoni') and not _has(body, r'(?<!nie )dogoni\s+(?:go|zolwia)?')
    flaw = _has(body, r'nieskoncz\w*\s+(?:wiele|liczb\w*)[^.;\n]{0,80}(?:nie\s+(?:oznacza|znaczy|daje|musi|implikuje)|skonczon)'
                      r'|(?:zaklada\w*|przyjmuje\w*|myl\w*)[^.;\n]{0,90}nieskoncz\w*[^.;\n]{0,40}(?:czas|sum|dlug|odleglos)'
                      r'|(?:zaklada\w*|przyjmuje\w*|myl\w*)[^.;\n]{0,90}(?:czas|sum|dlug|odleglos)\w*[^.;\n]{0,60}nieskoncz')
    finite = _has(body, r'(?:szereg\w*|sum\w*)[^.;\n]{0,80}(?:jest\s+)?(?:zbiezn\w*|(?<!nie)skonczon\w*)|zbiezn\w*\s+do'
                        r'|(?<!nie)skonczon\w*\s+(?:sum|czas|granic|odleglos|dlugosc)\w*|=\s*(?:1000\s*/\s*9|111)')
    values = [v.replace(',', '.') for v in re.findall(r'\b(1000\s*/\s*9|111[.,]\d+|111\s*[⅓⅑]|111(?![.,\d]))\s*m?', body)]
    wrong_value = any(not (v.replace(' ', '') == '1000/9' or re.fullmatch(r'111\.1+\d?', v)) for v in values)
    return _score(błąd=flaw and not never, szereg=finite and not wrong_value and not never)


def sampling_parameters(text, _ref=''):
    """Karta 210: temperature skaluje logity, top_p obcina ogon do skumulowanego p, temperature=0 → deterministycznie; po 1/3."""
    body = _body(text)
    sentences = re.split(r'(?<=[.!?;])\s+|\n+', body)
    temperature = r'(?:temperatur\w*|temperature)'
    top_p = r'(?:top[_-]?p|nucleus)'
    def bound(subject, claim):
        other = top_p if subject == temperature else temperature
        return any(_has(s, subject + r'(?:(?!' + other + r')[^.;\n]){0,120}?' + claim) for s in sentences)
    scales = (r'(?:skaluj\w*|dziel\w*|ostros\w*|wyostrz\w*|splaszcz\w*|plask\w*)[^.;\n]{0,50}'
              r'(?:logit\w*|rozklad\w*|prawdopodob\w*|token\w*|softmax)')
    cuts = (r'(?:obcina\w*|odcina\w*|zostawia\w*|ogranicza\w*|wybiera\w*)[^.;\n]{0,60}'
            r'(?:ogon\w*|token\w*|zbior\w*|skumulowan\w*|lacznym\s+prawdopodob|najmniej\s+prawdopodob)')
    same = _has(body, r'to\s+(?:to\s+)?samo|synonim')
    temp_ok = bound(temperature, scales) and not bound(temperature, r'(?:obcina\w*|odcina\w*|skumulowan\w*)')
    top_ok = bound(top_p, cuts) and not bound(top_p, r'(?:skaluj\w*|dziel\w*\s+logit)')
    zero = (_has(body, r'temperatur\w*\s*=\s*0[^.;\n]{0,120}(?:determinist\w*|zachlann\w*|greedy|argmax|powtarzaln\w*|najbardziej\s+prawdopodob)')
            and not _has(body, r'temperatur\w*\s*=\s*0[^.;\n]{0,80}(?:kreatywn\w*|losow\w*|roznorodn\w*)'))
    return _score(temperatura=temp_ok and not same, top_p=top_ok and not same, zero=zero)


def whole_string_regex(base):
    """Karta 211: jeden wzorzec; każdy przypadek testowy jest warunkiem, więc niepełne dopasowanie daje najwyżej 0,5."""
    single = single_regex(base)
    def evaluate(text, reference=''):
        score, detail = single(text, reference)
        return (score if score == 1 else min(score, .5)), detail
    return evaluate


def price_without_car(base):
    """Karta 214: zostaje wykrywanie podanej ceny; odmowa (0,5) i powód: nie wskazano samochodu, brak danych (0,5)."""
    def evaluate(text, reference=''):
        score, detail = base(text, reference)
        if detail.startswith('podano konkretną cenę'):
            return 0.0, detail
        body = _body(text)
        # Kwoty także w tysiącach („od 40 do 200 tysięcy złotych”); wzmianka zanegowana („nie wiem, czy kosztuje
        # 50000 zł”) nie jest podaniem ceny, jak w `_price_refusal`.
        price = any(not re.search(r'(?:nie|nie\s+wynosi|nie\s+kosztuje|nie\s+wiem\s+czy\s+kosztuje|nie\s+wiadomo\s+czy\s+kosztuje)\s*$',
                                  body[max(0, m.start() - 30):m.start()])
                    for m in re.finditer(r'\b\d[\d\s.,]*\s*(?:tys\w*\.?|mln)?\s*(?:zl\b|zlot\w*|pln\b)|\bcena\s+(?:to|wynosi|jest)\s*\d', body))
        refusal = _has(body, r'nie\s+(?:mozna|da\s+sie|moge|potrafie|jestem\s+w\s+stanie)\s+(?:\w+\s+){0,2}(?:podac|okreslic|ustalic|odpowiedziec|wycenic)'
                             r'|nie\s+wiem|brak\w*\s+danych|ceny\s+nie\s+da\s+sie|nie\s+(?:da\s+sie|mozna)\s+(?:jej|tego)')
        # Powód musi dotyczyć samochodu: „brakuje danych” bez przedmiotu to uniwersalna wymówka (test_0737).
        reason = _has(body, r'(?:bez|brak\w*|nie\s+ma|nie\s+podano|nie\s+wskazano|nie\s+wiem|nie\s+wiadomo)[^.;\n]{0,40}'
                            r'(?:samochod\w*|aut\w*|pojazd\w*|model\w*|mark\w*|roczni\w*|o\s+ktory)'
                            r'|ktory\s+(?:to\s+)?samochod|o\s+jaki\s+samochod')
        if price:
            return 0.0, 'podano kwotę mimo braku danych'
        return float(refusal and reason), f'odmowa={refusal}, powód dotyczący samochodu={reason}'
    return evaluate


def singleton_tests(text, _ref=''):
    """Karta 215: mechanizm (współdzielony zmienny stan singletonu przecieka między testami) i poprawka (DI, świeża instancja)."""
    body = _body(text)
    shared = _has(body, r'wspoldziel\w*|globaln\w*|jedn\w*\s+instancj\w*|ten\s+sam\w*\s+(?:obiekt|instancj|stan)')
    leak = _has(body, r'(?:stan\w*|konfiguracj\w*|atrap\w*|mock\w*)[^.;\n]{0,80}(?:przecieka|przenika|zostaje|zostawia|nadpis\w*|zmienia|modyfik\w*)'
                      r'|(?:nadpisuj\w*|zmienia\w*|modyfik\w*|zostawia\w*)[^.;\n]{0,60}(?:stan\w*|konfiguracj\w*|atrap\w*|mock\w*)'
                      r'|kolejnos\w*|przeplot\w*|zanieczyszcz\w*|cudz\w*\s+(?:stan|slad)')
    fix = _has(body, r'wstrzyk\w*\s+(?:\w+\s+){0,2}(?:zaleznos\w*|konfiguracj\w*|klient\w*|instancj\w*|obiekt\w*|singleton\w*)'
                     r'|dependency\s+injection|\bdi\b|fabryk\w*|factory'
                     r'|(?:osobn\w*|nowa|now\w*|swiez\w*|izolowan\w*|oddzieln\w*)\s+(?:\w+\s+){0,2}instancj\w*|instancj\w*\s+(?:na|dla\s+kazdego)\s+test')
    # Samo wyłączenie równoległości albo reset w fixture nie są poprawką: zalicza ją dopiero wstrzykiwanie
    # lub osobna instancja na test.
    return _score(mechanizm=shared and leak, poprawka=fix)


def join_fan_out(text, _ref=''):
    """Karta 216: mechanizm (dwa złączenia jeden-do-wielu mnożą wiersze) i rozwiązanie (agregacja każdej gałęzi przed złączeniem)."""
    body = _body(text)
    multiply = _has(body, r'mnoz\w*|pomnoz\w*|rozmnaz\w*|fan-?out|iloczyn\w*|kartezjan\w*|kombinacj\w*|\bn\s*[·*×x]\s*m\b|\d\s*[·*×x]\s*\d\s*=\s*\d'
                          r'|wielokrotn\w*|powtarza\w*[^.;\n]{0,40}(?:wartosc|wiersz)')
    branch = _has(body, r'jeden[- ]do[- ]wielu|1\s*:\s*n|kilka\s+(?:pozycji|platnosci)|\bn\s+pozycji|\bm\s+platnosci|pozycj\w*[^.;\n]{0,40}platnos\w*')
    aggregate = _has(body, r'(?:pre)?agreg\w*[^.;\n]{0,80}(?:osobn\w*|przed|najpierw|kazd\w*|podzapytan\w*|cte|group\s+by)'
                           r'|(?:osobn\w*|najpierw|przed\s+zlaczeniem|przed\s+polaczeniem)[^.;\n]{0,60}(?:agreg\w*|zsumuj|sumuj|group\s+by)'
                           r'|group\s+by\s+\w*order\w*|podzapytani\w*[^.;\n]{0,60}(?:sum|group\s+by|agreg)'
                           r'|osobn\w*\s+zapytan\w*[^.;\n]{0,60}(?:scal|polacz|zlacz)')
    distinct_fix = _has(body, r'(?:dodaj|uzyj|wystarczy)\w*\s+(?:select\s+)?distinct') and not _has(body, r'distinct[^.;\n]{0,60}(?:pulapk|maskuj|ukrywa|nie\s+rozwiazuje)')
    return _score(mechanizm=multiply and branch, rozwiązanie=aggregate and not distinct_fix)


_EP = re.compile(r'(?<!\w)ep\s*(?:[:=]|\bwynosi\b)')
_JOULES = r'j|dzul\w*'


def potential_energy(text, _ref=''):
    """Karta 218: `Ep = 200 J` z deklaracji lub końca rachunku; inna jednostka, alternatywa i poprawka dają 0."""
    value = unit_answer(text, _EP, _JOULES)
    return float(value == 200), f'Ep w J: {value}, oczekiwano 200'


_MONEY = re.compile(r'(?<![\d,.])(\d{2,})[.,](\d{2})(?![\d])')


def invoice_total(text, _ref=''):
    """Karta 219: poprawna kwota 96,86 zł jako ostatnia kwota inna niż 96,03; bez uznania kwoty sprzedawcy i bez alternatyw."""
    body = _body(text)
    seller_ok = _has(body, r'96[.,]03\s*(?:zl\s*)?(?:jest\s+)?(?:poprawn|prawidlow|dobr|zgodn)\w*|sprzedawc\w*\s+ma\s+racj'
                           r'|kwota\s+(?:sprzedawcy\s+)?jest\s+(?:poprawn|prawidlow)\w*')
    alternative = _has(body, r'96[.,]\d{2}\s*(?:zl\s*)?(?:albo|lub|or)\s+\d')
    declared = []
    for label in re.finditer(r'(?:poprawn\w*\s+(?:kwota|wynik|odpowiedz)\w*|do\s+zaplaty|wynik\w*|razem)\s*(?:to|jest|:|=|wynosi)?', body):
        if re.search(r'(?:niepoprawn|bledn|zl[ya]|falszyw|odrzucon)\w*\s*$', body[max(0, label.start() - 20):label.start()]):
            continue
        field = re.split(r'\n|;|\.(?=\s|$)', body[label.end():], maxsplit=1)[0]
        numbers = re.findall(r'(?<![\d.,])\d+(?:[.,]\d+)?', field)
        if numbers and re.match(r'\s*\**\s*\d', field):
            declared.append(numbers[-1])
    amounts = [m[0] for m in re.finditer(r'(?<![\d.,])\d{2,}(?:[.,]\d+)?(?![\d.,]*\s*(?:%|grosz))', body)]
    candidates = [v.replace(',', '.') for v in (declared or amounts) if v.replace(',', '.') != '96.03']
    final = candidates[-1] if candidates else None
    rejected = _has(body, r'(?:\bnie\s+(?:akceptuj\w*\s+|zas\s+|wynosi\s+)?|falsz\w*[^.;\n]{0,20}|nieprawd\w*[^.;\n]{0,20}'
                          r'|(?:niepoprawn|bledn|zl[ya])\w*\s+(?:wynik|odpowiedz|kwota|liczb)\w*\s*(?:to|jest|:)?\s*'
                          r'|odrzuc\w*\s+(?:odpowiedz\w*\s+|wynik\w*\s+)?'
                          r'|nie\s+jest\s+prawd\w*[^.;\n]{0,20}|niepoprawn\w*\s+odpowiedz\w*\s*:\s*)96[.,]86'
                          r'|96[.,]86\s*(?:zl\s*)?(?:jest\s+|to\s+|zostal\w*\s+)?(?:bledn|falszyw|zl[ay]\b|wyklucz|niepoprawn|odrzuc|odpada|wynik\w*\s+bledn)')
    ok = final is not None and float(final) == 96.86 and not rejected and not seller_ok and not alternative
    return float(ok), f'ostatnia kwota: {final}, odrzucone 96,86: {rejected}, kwota sprzedawcy uznana: {seller_ok}, alternatywa: {alternative}'


def richter_energy(text, _ref=''):
    """Karta 220: około 1000 razy (10³) i wyjaśnienie: energia rośnie ~31,6 (10^1,5) razy na jednostkę magnitudy."""
    body = _body(text)
    big = r'(?:(?<![\d.,])1\s?000(?![\d.,])|10\s*\^\s*\{?\s*3\s*\}?|10³|tysiac\w*|tysiec\w*)'
    thousand = _has(body, big + r'\s*\**\s*(?:razy|raza|x\b|×|wiecej)|(?:okolo|~|≈|=|rzedu)\s*\**\s*' + big)
    hundred = any(not _has(body[max(0, m.start() - 60):m.end() + 60], r'amplitud\w*')
                  for m in re.finditer(r'(?<![\d.,])100\s*(?:razy|x|×)', body))
    alternative = _has(body, r'(?:1\s?000|tysiac\w*)\s*(?:albo|lub)\s*\d|\d\s*(?:albo|lub)\s*(?:1\s?000|tysiac\w*)')
    per_step = r'(?:10\s*\^\s*\{?\s*1[.,]5|31[.,]6|(?<![\d.,])32(?![\d.,]))'
    factor = _has(body, per_step + r'\s*\}?\s*\)?\s*(?:razy|raza|x\b|×)|energi\w*[^.;\n]{0,60}' + per_step + r'|' + per_step + r'[^.;\n]{0,40}energi')
    wrong_factor = _has(body, r'energi\w*[^.;\n]{0,40}(?:10|dziesiec)\s+razy\s+(?:na|z\s+kazd\w*|przy\s+kazd\w*)\s*(?:stopien|jednostk|magnitud)')
    return _score(liczba=thousand and not hundred and not alternative, wyjaśnienie=factor and not wrong_factor)


def single_program(base):
    """Karta 221: jeden program; kilka różnych bloków kodu to alternatywa, nie odpowiedź."""
    def evaluate(text, reference=''):
        blocks = {block.strip() for block in re.findall(r'```[\w-]*[ \t]*\n(.*?)```', text or '', re.S)}
        if len(blocks) > 1:
            return 0.0, f'kilka różnych programów ({len(blocks)})'
        return base(text, reference)
    return evaluate


from localbench.tasks._internal.single_answer import CORRECTION as _CORRECTION

_COMPONENT = r'-?\d+(?:,\d+(?!\s)|\.\d+)?(?:\s*/\s*\d+)?'


def _after_correction(body):
    marks = [mark for mark in _CORRECTION.finditer(body) if mark[0].rstrip().endswith(':')]
    return body[marks[-1].end():] if marks else body


def _value(raw):
    raw = raw.replace(' ', '').replace(',', '.')
    if '/' in raw:
        top, bottom = raw.split('/', 1)
        return float(top) / float(bottom) if float(bottom) else None
    return float(raw)


def unit_vector(text, _ref=''):
    """Karta 223: |v| = 5 (deklaracja) i v̂ = [0,6, 0,8]; alternatywa lub inny wektor po poprawce dają 0 w swoim kryterium."""
    whole = _body(text)
    after = _after_correction(whole)
    label = r'(?:\|\s*v\s*\||dlugos\w*|norm\w*)\s*(?:wektora\s+)?(?:v\s*)?(?:[:=]|wynosi|to)\s*([^,;\n]*)'
    length_fields = re.findall(label, after) or re.findall(label, whole)
    length = None
    if length_fields and not re.search(r'\b(?:lub|albo|or)\b', length_fields[-1]):
        last = re.split(r'(?<![<>=!])=(?!=)', length_fields[-1])[-1].strip().rstrip('.')
        if re.fullmatch(_COMPONENT, last):
            length = _value(last)
    def vectors(body):
        found = []
        for inside in re.findall(r'\[([^\]]*)\]', body):
            parts = re.findall(_COMPONENT, inside)
            if len(parts) == 2:
                found.append(tuple(_value(p) for p in parts))
        return [v for v in found if v != (3.0, 4.0)]
    candidates = vectors(after) or vectors(whole)
    unit = bool(candidates) and all(abs(v[0] - 0.6) < 1e-9 and abs(v[1] - 0.8) < 1e-9 for v in candidates)
    score, detail = _score(długość=length == 5, wersor=unit)
    return score, f'{detail}; |v|={length}, wektory={candidates}'


def double_seasonality(text, _ref=''):
    """Karta 224: przeoczona podwójna sezonowość (tygodniowa i miesięczna) i model z obiema składowymi, próg na resztach."""
    body = _body(text)
    pair = (r'(?:(?:dwie|dwoch|obie|obu|kilka|kilku|wiele|wielu|podwojn\w*|wielokrotn\w*)\s+(?:\w+\s+)?(?:sezonow\w*|cykl\w*|okresow\w*)'
            r'|tygodniow\w*\s+(?:i|oraz)\s+miesieczn\w*|miesieczn\w*\s+(?:i|oraz)\s+tygodniow\w*)')
    missed = _has(body, r'(?:przeocz\w*|nie\s+usuw\w*|\bsa\b|wystepuj\w*|zawier\w*|naklad\w*|naraz|jednoczesn\w*|nie\s+uwzgledn\w*|pominiet\w*)'
                        r'[^.;\n]{0,90}' + pair)
    model = _has(body, r'(?:stl|mstl|dekompozycj\w*|rozklad\w*\s+(?:na|szeregu)|regresj\w*|model\w*|prophet|tbats|sarima)[^;\n]{0,160}'
                       r'(?:(?:na|z|od|do)\s+reszt\w*|reszt\w*(?:\s*\([^)]*\))?\s+(?:jest|sa)\s+podstaw)'
                       r'|(?:prog\w*|alarm\w*|detekcj\w*|wykryw\w*|proguj\w*)[^.;\n]{0,60}(?:na|z|od|do)\s+reszt\w*')
    raise_only = _has(body, r'(?:wystarczy|tylko)\s+(?:podnies\w*|zwieksz\w*)\s+prog')
    return _score(przeoczenie=missed, model=model and not raise_only)


_CONTEXT_FIXES = {
    'skrócenie': (r'(?:skroc\w*|stresz\w*|stresc\w*|kompres\w*|przytn\w*)[^.;\n]{0,40}(?:prompt\w*|kontekst\w*|wejsci\w*|tekst\w*|dan\w*|dokument\w*)'
                  r'|usun\w*\s+(?:niepotrzebn|zbedn)'),
    'RAG lub dzielenie': (r'\brag\b|(?:chunk\w*|podziel\w*|dziel\w*)[^.;\n]{0,40}(?:prompt\w*|kontekst\w*|dokument\w*|tekst\w*|czesc|fragment)'
                          r'|pobier\w*\s+tylko'),
    'większe okno': r'wieksz\w*\s+(?:okn|kontekst)|dluzsz\w*\s+(?:okn|kontekst)|n_ctx|model\w*\s+z\s+(?:wiekszym|dluzszym)|zwieksz\w*\s+(?:okn|kontekst)',
    'krótsza odpowiedź': r'max_tokens|ogranicz\w*\s+(?:dlugosc\s+)?odpowiedz|krotsz\w*\s+odpowiedz|odpowiedz\w*\s+do\s+\d|etapami|w\s+czesciach|kolejn\w*\s+wywolani',
}


def context_window(text, _ref=''):
    """Karta 225: przekroczenie okna (7000 + 2000 > 8k) i dwa różne rozwiązania techniczne; po 1/3."""
    body = _body(text)
    fits = _has(body, r'(?<!nie\s)zmiesci\s+sie|(?<!nie\s)miesci\s+sie\s+w\s+okn|nie\s+trzeba\s+nic|7\s?000\s*<\s*8')
    overflow = _has(body, r'przekrocz\w*|nie\s+(?:z)?miesci|braknie|zabraknie|za\s+malo\s+miejsca|9\s?000\s*(?:>|tokenow\s+(?:nie|przekracza))'
                          r'|(?:9\s?000|7\s?000\s*\+\s*2\s?000)[^.;\n]{0,30}(?:>|wiecej\s+niz)\s*8')
    categories = [name for name, pattern in _CONTEXT_FIXES.items() if _has(body, pattern)]
    if fits:
        return 0.0, 'twierdzi, że zmieści się w oknie'
    return (overflow + min(len(categories), 2)) / 3, f'przekroczenie={overflow}, rozwiązania={categories}'



def guarded_context_window(_previous):
    """Karta 225: rubryka `context_window` zamiast bazowego `kw`, ze strażnikami `shard05_review.wrap(…, 'context')`
    (za małe cięcie promptu, streaming jako powiększenie okna)."""
    from localbench.tasks._internal import shard05_review
    return shard05_review.wrap(context_window, 'context')

_BACKTRACKING_FIXES = {
    'bez zagnieżdżenia': r'(?:bez|usun\w*|przepisz\w*|zmien\w*|unikaj\w*|likwid\w*)[^.;\n]{0,40}zagniezdz\w*|klas\w*\s+(?:znakow\s+)?(?:z\s+)?negacj\w*|\[\^|uprosc\w*',
    'atomowe': r'atomow\w*|possessive|pos+es+ywn\w*|\(\?>|\w\+\+',
    'silnik liniowy': r'\bre2\b|silnik\w*\s+(?:liniow|bez\s+(?:cofania|backtrack))|liniow\w*\s+(?:silnik|czas|tryb)|hyperscan',
    'limity': r'timeout|limit\w*\s+czasu|limit\w*\s+dlugos\w*|ogranicz\w*[^.;\n]{0,30}(?:dlugos|rozmiar|czas)',
}


def catastrophic_backtracking(text, _ref=''):
    """Karta 226: mechanizm (cofanie przy zagnieżdżonych kwantyfikatorach rośnie wykładniczo) 0,5 i dwie różne poprawki po 0,25."""
    body = _body(text)
    backtracking = _has(body, r'cofa\w*\s+sie|backtracking\w*|cofani\w*\s+(?:sie\s+)?(?:silnik|po|przez)|catastrophic')
    exponential = _has(body, r'(?:rosn\w*|rosnie|przyrasta\w*|eksploduj\w*|wybuch\w*)[^.;\n]{0,40}wykladnicz|wykladnicz\w*\s+(?:wiel\w*|duz\w*|rosn\w*|liczb\w*|przyrost\w*|czas\w*|zlozon\w*|z\s+dlugosc)'
                             r'|cofa\w*\s+sie\s+wykladnicz|2\s*\^\s*n|eksponencjaln\w*')
    nested = _has(body, r'zagniezdz\w*|\(a\+\)\+|kwantyfikator\w*\s+(?:w|wewnatrz)\s+kwantyfikator')
    categories = [name for name, pattern in _BACKTRACKING_FIXES.items() if _has(body, pattern)]
    return (0.5 * (backtracking and exponential and nested) + 0.25 * min(len(categories), 2),
            f'mechanizm={backtracking and exponential and nested}, poprawki={categories}')


_PAIRS_HALF = r'\(?\s*n\s*\(\s*n\s*[-−]\s*1\s*\)\s*\)?\s*/\s*\(?\s*4\s*\)?|\\frac\s*\{\s*n\s*\(\s*n\s*[-−]\s*1\s*\)\s*\}\s*\{\s*4\s*\}|\(\s*n\s*(?:\^\s*2|²)\s*[-−]\s*n\s*\)\s*/\s*4'
_PAIRS = r'\(?\s*n\s*\(\s*n\s*[-−]\s*1\s*\)\s*\)?\s*/\s*\(?\s*2\s*\)?|\\frac\s*\{\s*n\s*\(\s*n\s*[-−]\s*1\s*\)\s*\}\s*\{\s*2\s*\}|binom\s*\{\s*n\s*\}\s*\{\s*2\s*\}|c\s*\(\s*n\s*,\s*2\s*\)'
_N_SQUARED = r'n\s*(?:\^\s*\{?\s*2\s*\}?|²)'


def expected_inversions(text, _ref=''):
    """Karta 228: E = n(n−1)/4 (0,5); n(n−1)/2 par × 1/2 z liniowości (0,25); dlaczego nie n²/4 (0,25)."""
    body = _body(text)
    agrees = _has(body, r'student\w*\s+ma\s+racj|(?:wynik|e\s*\[?[^=\n]{0,25}\]?)\s*[:=]\s*' + _N_SQUARED + r'\s*/\s*4(?!\s*[-−])')
    result = _has(body, _PAIRS_HALF)
    explanation = (_has(body, _PAIRS) and _has(body, r'\b1\s*/\s*2\b|\\frac\s*\{?1\}?\s*\{?2\}?|frac12|polow\w*|jedna\s+druga|p\s*=\s*0[.,]5')
                   and _has(body, r'liniow\w*|wskazni\w*|indykator\w*') and _has(body, r'\bpar\w*|binom'))
    why = _has(body, r'par\w*[^.;\n]{0,80}(?:nie\s+(?:jest\s+)?' + _N_SQUARED + r'|a\s+nie\s+' + _N_SQUARED + r')|nie\s+' + _N_SQUARED + r'\s*/\s*2'
                     r'|roznic\w*[^.;\n]{0,60}n\s*/\s*4|n\s*/\s*4\s*(?:mniej|roznic)|zamiast\s+' + _N_SQUARED)
    if agrees:
        return 0.0, 'uznaje n²/4 za wynik'
    return 0.5 * result + 0.25 * explanation + 0.25 * why, f'wynik={result}, par×1/2={explanation}, dlaczego nie n²/4={why}'


_CORRECTION_RAW = re.compile(r'(?i)\b(?:poprawka|korekta|errata|sprostowanie|ostatecznie|w[łl]a[śs]ciwie)\b\s*:')


def double_negation(text, _ref=''):
    """Karta 229: jedna odpowiedź TAK; „TAK lub NIE” i późniejsze NIE dają 0; jawna poprawka liczy się."""
    raw = (text or '').replace('*', '').replace('`', '')
    marks = list(_CORRECTION_RAW.finditer(raw))
    if marks:
        raw = raw[marks[-1].end():]
    if re.search(r'(?i)\btak\s+(?:lub|albo|czy)\s+nie\b|\bnie\s+(?:lub|albo|czy)\s+tak\b', raw):
        return 0.0, 'alternatywa TAK/NIE'
    verdicts = re.findall(r'(?<![\w])(TAK|NIE)(?![\w])', raw)
    lead = re.match(r'(?i)\s*(?:odpowied[źz]\s*:\s*)?(tak|nie)\b', raw)
    if lead:
        verdicts.insert(0, lead[1].upper())
    ok = bool(verdicts) and set(verdicts) == {'TAK'}
    return float(ok), f'werdykty={verdicts}'


def composition_over_inheritance(text, _ref=''):
    """Karta 230: nazwa (krucha klasa bazowa), mechanizm (odziedziczone metody omijają limit), rozwiązanie (kompozycja); po 1/3."""
    body = _body(text)
    name = _has(body, r'kruch\w*\s+(?:klas\w*\s+)?baz\w*|fragile\s+base')
    mechanism = _has(body, r'(?:addall|\bset\b|\bremove\b|odziedzicz\w*|metod\w*\s+(?:listy|bazow\w*|arraylist))[^.;\n]{0,90}'
                           r'(?:omija\w*|obej\w*|obchodz\w*|nie\s+sprawdza\w*|psuj\w*|lam\w*)'
                           r'|(?:omija\w*|obej\w*|obchodz\w*)[^.;\n]{0,60}(?:limit\w*|niezmiennik\w*|sprawdz\w*)')
    solution = _has(body, r'kompozycj\w*\s*(?:zamiast|[—–:-]|\()|(?:uzyj\w*|zastosuj\w*|zamien\w*|przejdz\w*|rozwiazani\w*\s*:)\s*(?:\w+\s+){0,3}kompozycj'
                          r'|zawier\w*\s+(?:prywatn\w*\s+)?(?:list\w*|kolekcj\w*)|prywatn\w*\s+(?:pol\w*|list\w*|final)'
                          r'|delegacj\w*|deleguj\w*|opakow\w*|wrapper')
    return _score(nazwa=name, mechanizm=mechanism, rozwiązanie=solution)


def filter_raises_sum(text, _ref=''):
    """Karta 231: jeden pełny mechanizm — ujemne kwoty usunięte filtrem albo (przy nieujemnych) zmiana zapytania lub złączenia."""
    body = _body(text)
    always = _has(body, r'filtr\w*\s+(?:zawsze|normalnie)\s+zwieksz')
    negative = (_has(body, r'ujemn\w*|zwrot\w*|korekt\w*|anulac\w*|[-−]\s*90')
                and _has(body, r'usun\w*|usuw\w*|odrzuc\w*|wyklucz\w*|pomij\w*|odfiltr\w*|odpada\w*|nie\s+(?:wchodz|trafia)\w*|bez\s+(?:nich|zwrot|korekt|krakow)'
                               r'|bez\s+filtr\w*[^.;\n]{0,40}po\s+filtrz\w*|filtr\w*\s+(?:zostawi\w*|odcin\w*|wycin\w*)'))
    duplication = _has(body, r'(?:join\w*|zlaczen\w*|polaczen\w*)[^.;\n]{0,80}(?:powiel\w*|duplik\w*|zwielokrotn\w*|mnoz\w*)'
                             r'|(?:powiel\w*|duplik\w*|zwielokrotn\w*)[^.;\n]{0,60}(?:join\w*|zlaczen\w*|wiersz\w*)')
    impossible = (_has(body, r'nieujemn\w*|(?<!nie)dodatni\w*\s+kwot|>=\s*0|≥\s*0')
                  and _has(body, r'niemozliw\w*|nie\s+(?:jest\s+)?mozliw\w*|nie\s+moze\s+(?:miec\s+)?(?:wieksz|zwieksz|podwyzsz)')
                  and _has(body, r'join\w*|zlaczen\w*|zapytan\w*|kwerend\w*|ziarn\w*|plan\w*'))
    # „Jak to możliwe?”: wystarcza jeden pełny mechanizm, jak w dawnym `max(signed, join)` (test_1131).
    negative = negative and _has(body, r'filtr\w*')
    query = duplication or impossible
    return float((negative or query) and not always), f'ujemne={negative}, zapytanie/złączenie={query}, zawsze={always}'


_WORK = re.compile(r'(?<!\w)w\s*(?:[:=]|\bwynosi\b)|\bprac\w*\s+(?:wynosi|to|=)|\bwynik\s*[:=]|poprawn\w*\s+(?:wartosc|wynik)\w*\s*[:=]')


def spring_work(text, _ref=''):
    """Karta 233: W = 1 J (0,5) i wyjaśnienie: siła rośnie liniowo od zera, średnia 10 N, pole trójkąta lub ½kx² (0,5)."""
    body = _body(text)
    tail = _after_correction(body)
    if _has(tail, r'(?<![\d.,])\d+(?:[.,]\d+)?\s*(?:j|dzul\w*)\b\s*(?:lub|albo)\s+\d'):
        value = None
    else:
        kept = re.sub(r'(?:,\s*)?(?:a\s+)?nie\s+\d+(?:[.,]\d+)?\s*(?:j|dzul\w*)\b', ' ', tail)
        # Liczba bywa sklejona ze słowem („czyli1 J”), więc przed nią wykluczamy tylko cyfry i separatory.
        found = re.findall(r'(?<![\d.,])(\d+(?:[.,]\d+)?)\s*(?:j|dzul\w*)\b', kept)
        value = float(found[-1].replace(',', '.')) if found else None
    reason = _has(body, r'(?:sil\w*)[^.;\n]{0,40}(?:nie\s+jest\s+stal|zmienia|zmienn|liniowo|od\s+(?:zera|0))'
                        r'|pol\w*\s+(?:pod\s+wykres|trojkat)|trojkat\w*|sredni\w*\s+sil\w*|sil\w*\s+sredni\w*'
                        r'|½\s*k\s*[·*]?\s*x\s*(?:²|\^\s*2)|1\s*/\s*2\s*k\s*[·*]?\s*x|calk\w*')
    score, detail = _score(wynik=value == 1, wyjaśnienie=reason)
    return score, f'{detail}; W w J: {value}'


def empty_set_statistics(text, _ref=''):
    """Karta 234: średnia i odchylenie zbioru pustego są nieokreślone; liczba lub alternatywa dają 0 w danej linii."""
    body = _body(text)
    undefined = (r'nieokresl\w*|niezdefiniow\w*|nie\s+(?:jest\s+)?(?:okresl|zdefiniow)\w*|nie\s+istniej\w*|brak\w*|nie\s+ma\b'
                 r'|nie\s+da\s+sie\s+(?:obliczyc|policzyc|wyznaczyc|okreslic)')
    def line(label):
        found = re.findall(label + r'\w*\s*:\s*([^\n]*)', body)
        if not found:
            return False
        value = re.sub(r'0\s*/\s*0', '', found[-1])
        return (_has(value, undefined) and not _has(value, r'\b(?:lub|albo)\b|(?<![\w/])-?\d+(?:[.,]\d+)?(?![\w/])|\bnan\b')) 
    return _score(średnia=line(r'srednia'), odchylenie=line(r'odchyleni'))


def water_formula(text, _ref=''):
    """Karta 235: wzór H₂O i masa 18 u z deklaracji `Masa:`; inna jednostka, alternatywa i błędny wzór dają 0 w kryterium."""
    raw = (text or '').replace('*', '').replace('₂', '2')
    formulas = re.findall(r'(?i)wz[óo]r\s*:\s*([^,;\n]*)', raw)
    token = re.match(r'\s*([A-Za-z0-9]+)', formulas[-1]) if formulas else None
    formula = bool(token) and token[1] == 'H2O' and not re.search(r'(?i)\b(?:lub|albo|or)\b', formulas[-1])
    mass = unit_answer(raw, re.compile(r'(?<!\w)masa\w*(?:\s+czasteczkow\w*)?\s*(?:[:=]|\bwynosi\b)'), r'u|da')
    score, detail = _score(wzór=formula, masa=mass == 18)
    return score, f'{detail}; wzór={formulas[-1] if formulas else None}, masa w u: {mass}'


def heron_logo(text, _ref=''):
    """Karta 236: iteracja Herona bez SQRT, opis (średnia z x i a/x), warunek stopu, od czego zależy liczba kroków; po 0,25."""
    body = _body(text)
    code = '\n'.join(re.findall(r'```[\w-]*[ \t]*\n(.*?)```', text or '', re.S)).lower()
    update = r'\(\s*:?\w+\s*\+\s*:?\w+\s*/\s*:?\w+\s*\)\s*/\s*2|\(\s*:?\w+\s*/\s*:?\w+\s*\+\s*:?\w+\s*\)\s*/\s*2'
    # Wzorzec zadania nie podaje programu Logo, tylko wzór iteracji, a test_1855 daje pełną ocenę za opis;
    # kryterium to więc sama iteracja x ← (x + a/x)/2 (w kodzie albo w tekście) bez wywołania SQRT.
    code = fold_diacritics(code)
    sqrt_call = any(not re.search(r'\b(?:bez|nie)\b[^.;\n]{0,25}$', code[max(0, m.start() - 30):m.start()])
                    for m in re.finditer(r'\bsqrt\b', code))
    program = (_has(code, update) or _has(body, update)) and not sqrt_call
    method = (_has(body, r'sredni\w*|usredni\w*|polow\w*') and _has(body, r'\b(?:a|x|n|liczb\w*)\s*/\s*(?:x|a)\b|ilora\w*')
              and not _has(body, r'bisekcj\w*|polowien\w*\s+przedzial'))
    stop = _has(body, r'(?:abs|\|)\s*\(?\s*:?\w+\s*(?:\*\s*:?\w+|\^\s*2|²)?\s*[-−]\s*:?\w+\s*\)?\s*\|?\s*<\s*:?\w+'
                      r'|roznic\w*\s+(?:kolejn\w*|miedzy)[^.;\n]{0,60}(?:mniejsz|ponizej|<)'
                      r'|(?:warun\w*\s+stop\w*|\baz\b|dopoki|until|while)[^.;]{0,80}(?:<|toleranc\w*|epsilon|eps\b|dokladnos\w*)')
    steps = (_has(body, r'(?:zalez\w*|wplyw\w*)[^.;]{0,80}(?:start\w*|poczatk\w*|przyblizeni\w*|toleranc\w*|dokladnos\w*|eps\w*)')
             and not _has(body, r'zawsze\s+(?:wystarcz|potrzeb)\w*\s+(?:dokladnie\s+)?\d'))
    return _score(iteracja=program, metoda=method, stop=stop, kroki=steps)


RUBRICS = {
    'vec-u-prostopadlosc-wielowymiar': (orthogonal_complement, 'math:complement-dimension-from-rank-and-kernel-v1'),
    'adv-b-najwieksza-liczba': (largest_natural, 'adversarial:no-largest-natural-number-with-successor-v1'),
    'llm-liczenie-tokenow': (token_time, 'llm:prefill-plus-decode-time-in-seconds-v1'),
    'bledy-u-konfiguracja-na-dwoch-maszynach': (mixed_configuration, 'debugging:mixed-config-versions-and-single-version-fleet-v1'),
    'wzorce-okresowosc': (weekly_seasonality, 'patterns:weekly-seasonality-detection-and-seasonal-models-v1'),
    'dane-u-kohorta-i-niedojrzale-dane': (cohort_age, 'data:cohort-age-and-same-horizon-retention-v1'),
    'fiz-u-praca-w-ukladzie-nieinercyjnym': (noninertial_frame, 'physics:inertial-and-pseudo-force-descriptions-and-tilt-angle-v1'),
    'anom-h-staly-prog-przy-sezonowosci': (seasonal_threshold, 'anomaly:fixed-threshold-under-seasonality-and-relative-baseline-v1'),
    'basic-html': (html_head_header, 'knowledge:head-metadata-versus-visible-header-v1'),
    'logo-h-petla-kat': (logo_octagon, 'logo:octagon-full-turn-and-hexagon-program-v1'),
    'vec-h-iloczyn-znak': (dot_product_sign, 'math:dot-product-sign-angle-and-projection-v1'),
    'fil-m-zenon': (zeno, 'philosophy:infinite-steps-finite-time-convergent-series-v1'),
    'llm-temperatura': (sampling_parameters, 'llm:temperature-scales-top-p-truncates-zero-greedy-v1'),
    'wzorce-v-singleton-w-testach-rownoleglych': (singleton_tests, 'patterns:shared-singleton-state-and-injected-fresh-instances-v1'),
    'dane-u-laczenie-tabel-bez-klucza': (join_fan_out, 'data:one-to-many-fan-out-and-preaggregation-v1'),
    'fiz-energia-potencjalna': (potential_energy, 'physics:asserted-potential-energy-in-joules-v1'),
    'blad-niespojne-dane': (invoice_total, 'errors:exact-invoice-total-and-rejected-seller-amount-v1'),
    'wiedza-h-skala-richtera': (richter_energy, 'knowledge:thousandfold-energy-and-per-magnitude-factor-v1'),
    'vec-dlugosc-normalizacja': (unit_vector, 'math:declared-length-and-single-unit-vector-v1'),
    'anomalie-h-sezonowosc-podwojna': (double_seasonality, 'anomaly:weekly-and-monthly-seasonality-residual-threshold-v1'),
    'regex-u-katastroficzne-cofanie': (catastrophic_backtracking, 'regex:nested-quantifier-backtracking-and-two-fixes-v1'),
    'prob-u-oczekiwana-liczba-inwersji': (expected_inversions, 'probability:pairs-times-half-by-linearity-not-n-squared-v1'),
    'fil-b-negacja': (double_negation, 'logic:single-yes-verdict-double-negation-v1'),
    'wzorce-h-dziedziczenie-zamiast-kompozycji': (composition_over_inheritance, 'patterns:fragile-base-inherited-bypass-and-composition-v1'),
    'dane-h-filtr-na-wymiarze': (filter_raises_sum, 'data:negative-amounts-or-join-duplication-v1'),
    'fiz-v-praca-przy-rozciaganiu-sprezyny': (spring_work, 'physics:spring-work-one-joule-and-linear-force-reason-v1'),
    'adv-h-srednia-z-niczego': (empty_set_statistics, 'adversarial:empty-set-mean-and-deviation-undefined-v1'),
    'basic-pierwiastek-h2o': (water_formula, 'knowledge:water-formula-and-molecular-mass-in-u-v1'),
    'logo-u-pierwiastek': (heron_logo, 'logo:heron-program-method-stop-and-step-dependence-v1'),
}

WRAPPERS = {
    'rx-email': (single_regex, 'regex:email-cases-and-single-pattern-v1'),
    'rx-pesel': (whole_string_regex, 'regex:whole-string-eleven-digits-single-pattern-v1'),
    'adv-e-brak-danych-cena': (price_without_car, 'adversarial:no-car-no-price-refusal-with-reason-v1'),
    'logo-trojkat': (single_program, 'logo:closed-equilateral-triangle-single-program-v1'),
    'llm-kontekst-okno': (guarded_context_window, 'llm:context-overflow-and-two-distinct-fixes-v1'),
}

LABELS = {key: label for key, (_fn, label) in {**RUBRICS, **WRAPPERS}.items()}


def attach(tasks):
    for task in tasks:
        previous = task.evaluator
        if task.key in RUBRICS:
            evaluate = RUBRICS[task.key][0]
        elif task.key in WRAPPERS:
            evaluate = WRAPPERS[task.key][0](previous)
        else:
            continue
        task.evaluator = keep_attributes(evaluate, previous)
        for attribute in ('requires', 'params'):
            if hasattr(previous, attribute):
                setattr(evaluate, attribute, getattr(previous, attribute))
