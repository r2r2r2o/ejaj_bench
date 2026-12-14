"""Ograniczone kontrole treści dla F0205 i F0268; nie pełna analiza języka."""
import re
from localbench.answer_fields import presentation_text
from localbench.util import fold_diacritics


def tool_choice(text, reference=''):
    body=fold_diacritics(text or '').lower()
    diagnosis=bool(re.search(r'\b(?:intencj\w*|klasyfikacj\w*|rozpozn\w*|wybor\w*\s+narzedzi\w*|dobor\w*\s+narzedzi\w*)',body) and re.search(r'\b(?:blad\w*|problem\w*|slab\w*|omy\w*|zle|pomy\w*|niewlasciw\w*)',body))
    # Odróżniamy wybrane metody; nie gwarantuje to ogólnego rozpoznawania
    # liczby środków ani zaprzeczeń we wszystkich naturalnych parafrazach.
    signals={
      'router': bool(re.search(r'\b(?:router\w*|rutowan\w*|klasyfikator\w*|routing\w*)',body)),
      'wymuszenie': bool(re.search(r'\b(?:tool_choice|wymus\w*\s+(?:wybor\w*|narzedz\w*))',body)),
      'ewaluacja': bool(re.search(r'\b(?:ewaluacj\w*|test\w*|benchmark\w*|macierz\w*\s+pomy\w*)',body) and re.search(r'\b(?:model\w*|wybor\w*|narzedzi\w*)',body)),
      'przyklady': bool(re.search(r'\b(?:few[- ]shot|przyklad\w*|demonstracj\w*)',body) and re.search(r'\b(?:wybor\w*|narzedzi\w*)',body)),
      'doprecyzowanie': bool(re.search(r'\b(?:dopyt\w*|doprecyz\w*|pytani\w*\s+do\s+uzytkownika)',body)),
      'kalibracja': bool(re.search(r'\b(?:finetun\w*|fine[- ]tun\w*|dotren\w*|dostroj\w*)',body)),
    }
    bad=bool(re.search(r'\b(?:przyczyn\w*|problem\w*)\b[^.;\n]{0,80}\b(?:za\s+duzo\s+narzedzi|niejasn\w*\s+opis\w*)',body))
    ok=diagnosis and sum(signals.values())>=3 and not bad
    return (1.0 if ok else 0.0), f'diagnoza={diagnosis} środki={signals} sprzeczność={bad}'


def quantifiers(text, reference=''):
    body=(text or '').lower()
    phrases=r'(?:a\s+lot\s+of|lots\s+of|plenty\s+of|a\s+few|a\s+little|many|much|several|few|little|some|enough|no)'
    matches=re.findall(r'\b('+phrases+r')\s+(time|friends|calls|money)\b',body)
    values={noun:set() for noun in ('time','friends','calls','money')}
    for q,noun in matches:values[noun].add(re.sub(r'\s+',' ',q))
    shared={'a lot of','lots of','plenty of','some','enough','no'}
    allowed={'time':shared|{'much','little','a little'},'money':shared|{'much','little','a little'},
             'friends':shared|{'many','few','a few','several'},'calls':shared|{'many','few','a few','several'}}
    bound=all(len(values[n])==1 and values[n]<=allowed[n] for n in values)
    rule=bool(re.search(r'\b(?:uncountable|non[- ]count|niepoliczaln\w*)\b',body) and re.search(r'\b(?:countable|policzaln\w*)\b',body))
    wrong=bool(re.search(r'\bfew\s+(?:with|for)\s+uncountable\b|\blittle\s+(?:with|for)\s+(?:plural\s+)?countable\b',body))
    return (1.0 if bound and rule and not wrong else 0.0), f'quantifiers={values} rule={rule} reversed={wrong}'


def llm_definition(text, reference=''):
    body=fold_diacritics(text or '').lower()
    model=bool(re.search(r'\b(?:siec\s+neuronow\w*|model\s+jezykow\w*|transformer\w*)',body))
    training=bool(re.search(r'\b(?:trenuj\w*|trenowan\w*|uczon\w*|ucz\w*\s+sie|uczy\w*)',body))
    prediction=bool(re.search(r'\b(?:przewid\w*|predykcj\w*|prognoz\w*)',body) and re.search(r'\b(?:kolejn\w*|nastepn\w*)\s+token\w*',body))
    contradiction=bool(re.search(r'\bnie\s+(?:jest\s+)?(?:siec\w*\s+neuronow\w*|przewid\w*\s+(?:kolejn\w*|nastepn\w*)\s+token)',body))
    return (1.0 if model and training and prediction and not contradiction else 0.0),f'model={model} trening={training} przewidywanie={prediction} sprzecznosc={contradiction}'


def token_definition(text, reference=''):
    body=fold_diacritics(text or '').lower()
    define=bool(re.search(r'\btoken\w*\b[^.!?\n]{0,100}\b(?:fragment\w*|czesc\w*|jednostk\w*|podciag\w*|kawal\w*)\b[^.!?\n]{0,80}\b(?:tekst\w*|slow\w*|wyraz\w*|znak\w*|reprezentacj\w*)',body))
    example=bool(re.search(r'\b(?:np\.|np\b|na\s+przyklad|przykladowo)',body) and re.search(r'\b(?:znak\w*|slowo\w*|wyraz\w*|podciag\w*|interpunkcj\w*|programowanie)',body))
    count=len([x for x in re.split(r'(?<!\bnp)[.!?]+(?:\s|$)',body) if x.strip()])
    contradiction=bool(re.search(r'\btoken\w*\s+(?:nie\s+jest|nigdy\s+nie\s+jest)\s+(?:fragment\w*|czesc\w*|jednostk\w*)',body))
    return (1.0 if define and example and count==1 and not contradiction else 0.0),f'definicja={define} przyklad={example} zdan={count} sprzecznosc={contradiction}'


_GREEDY_LABEL = re.compile(r'\b(greedy|lazy)\s*:\s*', re.IGNORECASE)
_TAGS = re.compile(r'(?:<[^<>]+>)+')
_LONG_MATCH = re.compile(r'\b(?:najdluzsz\w*|maksymal\w*|jak\s+najwiecej|najwiecej|ostatni\w*\s+>)')
_SHORT_MATCH = re.compile(
    r'\b(?:najkrotsz\w*|minimal\w*|jak\s+najmniej|najmniej|pierwsz\w*\s+'
    r'(?:>|(?:mozliw\w*\s+)?domknie\w*|pasujac\w*\s+>)|pierwszym\s+znaku\s+>)'
)
_QUANTIFIER = re.compile(r'(?<!\.)\.\*(\?)?')


def _greed_description(parts, pattern, opposite):
    return any(pattern.search(part) for part in parts) and not any(opposite.search(part) for part in parts)


def regex_greedy(text, reference=''):
    body = fold_diacritics(presentation_text(text))
    fields = {'greedy': [], 'lazy': []}
    descriptions = {'greedy': [], 'lazy': []}
    labels = list(_GREEDY_LABEL.finditer(body))
    for index, label in enumerate(labels):
        name = label[1].casefold()
        end = labels[index + 1].start() if index + 1 < len(labels) else len(body)
        field = body[label.end():end]
        match = _TAGS.match(field)
        value = None
        if match:
            tail = field[match.end():].lstrip()
            if not re.match(r'<|/|\b(?:albo|lub|czy|ewentualnie)\b', tail, re.IGNORECASE):
                value = match[0]
            note = re.match(r'\(([^()]*)\)', tail)
            if note:
                descriptions[name].append(note[1].casefold())
        fields[name].append(value)

    tail = body.casefold()
    quantifiers = list(_QUANTIFIER.finditer(tail))
    for index, match in enumerate(quantifiers):
        end = quantifiers[index + 1].start() if index + 1 < len(quantifiers) else len(tail)
        description = re.split(r'\n|(?<=\w)[.;](?=\s|$)', tail[match.end():end], maxsplit=1)[0]
        descriptions['lazy' if match[1] else 'greedy'].append(description)

    greedy = fields['greedy'] == ['<a><b>']
    lazy = fields['lazy'] == ['<a>']
    explanation = (
        _greed_description(descriptions['greedy'], _LONG_MATCH, _SHORT_MATCH)
        and _greed_description(descriptions['lazy'], _SHORT_MATCH, _LONG_MATCH)
    )
    return (greedy + lazy + explanation) / 3, f'greedy={greedy}, lazy={lazy}, różnica={explanation}'


def nucleus(text, reference=''):
    body=fold_diacritics(text or '').lower()
    match=re.search(r'\bzbior\s*:\s*([^\n.;—–]+)',body)
    if not match:return 0.0,'brak oznaczonego zbioru'
    values=re.findall(r'(?<![a-z])([abcd])(?![a-z])',match.group(1))
    correct=values==['a','b','c']
    reason=bool(re.search(r'\b(?:0[.,]8(?:0)?|80\s*%)(?![\d])',body) and re.search(r'\b(?:0[.,]85|85\s*%)\b',body) and re.search(r'\b(?:0[.,]95|95\s*%)\b',body))
    return (1.0 if correct and reason else 0.0),f'tokeny={values} uzasadnienie={reason}'


def embeddings(text, reference=''):
    """F0203: wąskie rozpoznanie semantyki, wzór sprawdzany osobnym strażnikiem."""
    body=fold_diacritics(text or '').lower()
    vector=bool(re.search(r'\bwektor\w*\b',body) and re.search(r'\b(?:znaczeni\w*|semantyk\w*|semantyczn\w*)\b',body))
    cosine=bool(re.search(r'\b(?:cosine|cosinus\w*|kosinus\w*|cos\s*\()',body))
    direction=bool(re.search(r'\b(?:kierun\w*|kat\w*)\b',body))
    scale=bool(re.search(r'\b(?:dlugosc\w*|skal\w*|norm\w*|magnitud\w*)\b',body))
    wrong=bool(re.search(r'\b(?:cosine|cosinus\w*|kosinus\w*)\s+(?:jest\s+)?(?:wrazliw\w*\s+na\s+skal\w*|zalez\w*\s+od\s+dlugosc\w*)',body))
    valid=vector and cosine and direction and scale and not wrong
    return (1.0 if valid else 0.0),f'wektor_semantyczny={vector} cos={cosine} kierunek={direction} skala={scale} sprzecznosc={wrong}'


def regex_flags(text,reference=''):
    """F0203: powiąż trzy efekty z nazwami flag; bez wykonywania regexu."""
    body=fold_diacritics(text or '').lower()
    matches=list(re.finditer(r'\b(ignorecase|multiline|dotall)\b',body))
    sections={}
    for i,m in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else len(body)
        sections.setdefault(m.group(1),[]).append(body[m.end():end])
    def ic(s):
        return (bool(re.search(r'\b(?:ignor\w*|pomij\w*|nie\s+rozrozn\w*)\b',s)) and
                bool(re.search(r'\b(?:wielkosc\w*|mal\w*|wielk\w*)\b',s)) and
                bool(re.search(r'\bliter\w*\b',s)) and not re.search(r'\bnie\s+(?:ignor\w*|pomij\w*)',s))
    def ml(s):
        return ('^' in s and '$' in s and bool(re.search(r'\blini\w*\b',s)) and
                bool(re.search(r'\b(?:poczatek|poczatku|zaczyn\w*)\b',s)) and
                bool(re.search(r'\b(?:koniec|konca|koncz\w*)\b',s)) and
                not re.search(r'\bnie\s+(?:dopasow\w*|zaczyn\w*|koncz\w*)',s))
    def dot(s):
        return (bool(re.search(r'\bkrop\w*\b|`\.`',s)) and
                bool(re.search(r'\\n|\b(?:now\w*\s+lini\w*|znak\w*\s+nowej\s+linii)\b',s)) and
                bool(re.search(r'\b(?:obejm\w*|dopasow\w*|pasuj\w*)\b',s)) and
                not re.search(r'\bnie\s+(?:dopasow\w*|obejm\w*|pasuj\w*)',s))
    results={name:any(check(s) for s in sections.get(name,[])) for name,check in [('ignorecase',ic),('multiline',ml),('dotall',dot)]}
    return (1.0 if all(results.values()) else 0.0),'flagi='+str(results)


def ssh_keys(text,reference=''):
    """F0203: 600 to bezpieczny przykład, a nie jedyna dozwolona maska."""
    body=fold_diacritics(text or '').lower()
    sentences=[x.strip() for x in re.split(r'[.!?]+(?:\s+|$)',body) if x.strip()]
    private=bool(re.search(r'\b(?:600|400)\b',body) and re.search(r'\b(?:wlasciciel\w*|owner|innych|wyciek\w*|prywatn\w*)\b',body))
    host=bool(re.search(r'\bknown_hosts\b',body) and re.search(r'\b(?:publiczn\w*|fingerprint\w*|odcisk\w*)\b',body) and re.search(r'\b(?:serwer\w*|host\w*|mitm)\b',body))
    wrong=bool(re.search(r'\bknown_hosts\b[^.!?\n]{0,60}\bprywatn\w*\s+klucz\w*',body) or re.search(r'\btylko\s+600\b',body))
    ok=len(sentences)==2 and private and host and not wrong
    return (1.0 if ok else 0.0),f'zdania={len(sentences)} uprawnienia={private} klucz_serwera={host} sprzecznosc={wrong}'


def fine_tune_rag(text, reference=''):
    """F0203: ograniczona analiza kryteriów FT/RAG i kosztu aktualizacji."""
    body=fold_diacritics(text or '').lower()
    # Identyfikatory w jednym zdaniu porównawczym i zwięzłe parafrazy.
    ft=bool(re.search(r'\b(?:fine[- ]?tun\w*|dostraj\w*|dostroj\w*)',body))
    rag=bool(re.search(r'\brag\b',body))
    style=bool(re.search(r'\b(?:styl\w*|ton\w*|zachowan\w*)',body))
    structure=bool(re.search(r'\b(?:struktur\w*|format\w*)',body))
    current=bool(re.search(r'\b(?:aktualn\w*|zmian\w*\s+(?:fakt\w*|wiedz\w*|danych))',body))
    source=bool(re.search(r'\b(?:weryfikow\w*|dokument\w*|zrod\w*|cytat\w*)',body))
    cheaper=bool(re.search(r'\brag\b[^.;\n]{0,65}\b(?:tansz\w*|oszczed\w*|nisz\w*\s+koszt\w*)',body) or re.search(r'\b(?:tansz\w*|oszczed\w*)\s+(?:jest\s+)?(?:aktualizacj\w*\s+indeks\w*\s+)?rag\b',body))
    # Rozpoznajemy tylko jawną odwrotną konkluzję; nie jest to pełna semantyka.
    wrong=bool(re.search(r'\b(?:fine[- ]?tun\w*|dostraj\w*|dostroj\w*)\b[^.;\n]{0,65}\b(?:tansz\w*|oszczed\w*)',body))
    good=all((ft,rag,style,structure,current,source,cheaper)) and not wrong
    return (1.0 if good else 0.0),f'ft={ft} rag={rag} styl={style} format={structure} aktualne={current} zrodla={source} koszt={cheaper} sprzecznosc={wrong}'


def mixture_experts(text,reference=''):
    """F0203: ograniczona kontrola routingu, pamięci i flagi -ncmoe."""
    body=fold_diacritics(text or '').lower()
    routing=bool(re.search(r'\bekspert\w*\b',body) and re.search(r'\b(?:router\w*|wybier\w*|wybor\w*)\b',body))
    sparse=bool(re.search(r'\b(?:kilk\w*|top[- ]?k|ulamek\w*|podzbior\w*|czesc\w*)\b',body) and re.search(r'\btoken\w*\b',body))
    memory=bool(re.search(r'\b(?:ram|vram|pamiec\w*|wag\w*)\b',body) and re.search(r'\b(?:calosc|wszystk\w*|pozostal\w*|przechowyw\w*|musi\s+byc)\b',body))
    nc=bool(re.search(r'(?<!\w)-ncmoe\b',body) and re.search(r'\b(?:cpu|ram)\b',body) and re.search(r'\b(?:przenos\w*|pozostaw\w*|trzym\w*|umieszcza\w*)\b',body))
    incorrect=bool(re.search(r'\b(?:wszys\w*\s+eksper\w*\s+(?:sa\s+)?aktywn\w*|nie\s+trzeba\s+przechowyw\w*\s+pozostal\w*\s+wag\w*)',body))
    good=all((routing,sparse,memory,nc)) and not incorrect
    return (1.0 if good else 0.0),f'routing={routing} wybor={sparse} pamiec={memory} ncmoe={nc} sprzecznosc={incorrect}'


_ATTENTION_PAIRS = re.compile(
    r'\bwszystk\w*\s+par\w*\s+token\w*'
    r'|\bkazd\w*\s+(?:z\s+n\s+)?(?:token\w*|pozycj\w*|zapytan\w*)[^.;\n]{0,80}\bkazd\w*'
    r'|\bn\s+zapytan\w*[^.;\n]{0,70}\bn\s+klucz\w*'
)
_QUADRATIC = re.compile(r'\bkwadrat\w*|\bn\s*(?:²|\^\s*\{?2\}?|[×*]\s*n)')
_PAIR_ACTION = re.compile(r'\b(?:porown\w*|oblicz\w*|licz\w+|analiz\w*|rozwa\w*|wymaga|uwzgledni\w*)')
_FLASH_TILES = re.compile(r'\b(?:tiling\w*|kaf(?:el|l)\w*|blok\w*)\b')
_FLASH_ACTION = re.compile(r'\b(?:uzyw\w*|stosuj\w*|licz\w+|oblicz\w*|przetwarz\w*|dzieli\w*|wykorzyst\w*)')
_FLASH_MEMORY = re.compile(
    r'\b(?:nie\s+(?:materializ\w*|zapisuj\w*)|(?:bez|unik\w*)\s+(?:jawneg\w*\s+)?(?:zapisyw\w*|materializ\w*|odkladan\w*)'
    r'|ogranicz\w*\s+(?:transfer\w*|zapisy|ruch\w*)|mniej\s+(?:transfer\w*|zapis\w*|odwolan))'
)
_WRONG_PAIRS = re.compile(
    r'\b(?:tylko|wylacznie)\s+(?:z\s+)?(?:sasiad\w*|sam\w*\s+(?:z\s+)?sob\w*)'
    r'|\bnie\s+(?:liczy|porown\w*)\s+wszystk\w*\s+par\w*'
)
_WRONG_FLASH = re.compile(
    r'\b(?:nie\s+(?:uzyw\w*|stosuj\w*)\s+(?:kaf(?:el|l)\w*|blok\w*|tiling\w*)'
    r'|losow\w*\s+podprob\w*|aproksym\w*|czas\w*\s+liniow\w*|pomij\w*\s+(?:pary|wiekszosc))'
)


def self_attention(text, reference=''):
    body = fold_diacritics(presentation_text(text)).casefold()
    sentences = [sentence.strip() for sentence in re.split(r'(?<=[\w)])[.!?](?=\s|$)|\n+', body) if sentence.strip()]
    quadratic = any(_ATTENTION_PAIRS.search(sentence) and _QUADRATIC.search(sentence) and _PAIR_ACTION.search(sentence)
                    for sentence in sentences) and not _WRONG_PAIRS.search(body)
    flash = any('flashattention' in sentence and _FLASH_TILES.search(sentence)
                and _FLASH_ACTION.search(sentence) and _FLASH_MEMORY.search(sentence)
                for sentence in sentences) and not _WRONG_FLASH.search(body)
    score = (quadratic + flash) / 2
    if len(sentences) != 2:
        score = min(score, 0.5)
    return score, f'zdania={len(sentences)}, koszt kwadratowy={quadratic}, FlashAttention={flash}'


def datacontext(text,reference=''):
    """Sprawdza opis źródła, dziedziczenie i przykład C# lub XAML, bez wykonania."""
    body = fold_diacritics(text or '').lower()
    named = bool(re.search(r'\bdatacontext\b', body))
    binding = r'(?:binding\w*|wiazani\w*|powiazani\w*\s+danych)'
    source = bool(re.search(rf'\b(?:zrodl\w*|obiekt\w*|dan[ey]\w*)\b[^.;\n]{{0,120}}\b{binding}\b', body)
                  or re.search(rf'\b{binding}\b[^.;\n]{{0,90}}\b(?:zrodl\w*|obiekt\w*|dan[ey]\w*)\b', body))
    inherited = bool(re.search(r'\bdziedzicz\w*\b', body)
                     and re.search(r'\b(?:rodzic\w*|dziec\w*|drzew\w*|potomn\w*)\b', body))
    csharp = re.search(r'\b(?:this\.)?datacontext\s*=\s*(?:new\s+\w+\s*\([^;]*\)|(?:viewmodel|model|vm))\s*;', body)
    xaml = re.search(r'<window\.datacontext\s*>\s*<(?!x:null\b)[\w:]+\b[^>]*>.*?</window\.datacontext\s*>', body, re.S)
    assignment = bool(csharp or xaml)
    wrong = bool(re.search(r'\bnie\s+(?:(?:jest|sa|bedzie|beda)\s+)?dziedzicz\w*'
                           r'|\bdatacontext\s*=\s*null\s*;', body))
    score = sum((source, inherited, assignment)) / 3 if named else 0.0
    if wrong:
        score = min(score, 1 / 3)
    return score, f'zrodlo={source} dziedziczenie={inherited} przypisanie={assignment} sprzecznosc={wrong}'


def forms_modal(text,reference=''):
    """F0203: dwa wybrane efekty przypisane do różnych wywołań."""
    body=fold_diacritics(text or '').lower()
    calls=list(re.finditer(r'\b(showdialog|show)\s*\([^)]*\)',body))
    sections={}
    for i,m in enumerate(calls):
        end=calls[i+1].start() if i+1<len(calls) else len(body)
        sections.setdefault(m.group(1),[]).append(body[m.end():end])
    nonmodal=any(re.search(r'\b(?:niemodaln\w*|nie\s+blokuj\w*|bez\s+czekania|nie\s+czek\w*|dalej\s+prac\w*)',s) for s in sections.get('show',[]))
    modal=any(re.search(r'\b(?:modaln\w*|blokuj\w*\s+okn\w*|wylacz\w*\s+interakcj\w*|zatrzym\w*\s+wykonan\w*)',s) and not re.search(r'\b(?:nie\s+modaln\w*|niemodaln\w*|nie\s+blokuj\w*)',s) for s in sections.get('showdialog',[]))
    return (1.0 if nonmodal and modal else 0.0),f'show_niemodalne={bool(nonmodal)} dialog_modalny={bool(modal)}'


def forms_ui_thread(text,reference=''):
    """F0203: wąska ocena powinowactwa wątku i Invoke, bez kompilacji."""
    body=fold_diacritics(text or '').lower()
    reason=bool(re.search(r'\b(?:kontrol\w*|formant\w*)\b',body) and re.search(r'\b(?:watk\w*|thread\w*)\b',body) and re.search(r'\b(?:powinowactw\w*|nalezy|wlasciciel\w*|narusz\w*|nielegaln\w*|nie\s+mozn\w*)\b',body))
    invoke=bool(re.search(r'\b(?:begininvoke|invoke)\s*\(',body))
    disable=bool(re.search(r'\bcheckforillegalcrossthreadcalls\s*=\s*false\b',body))
    wrong=bool(re.search(r'\b(?:mozna|wolno)\s+(?:bezposrednio\s+)?(?:modyfik\w*|aktualiz\w*)[^.;\n]{0,60}\b(?:dowoln\w*\s+watk\w*|watk\w*\s+robocz\w*)',body))
    return (1.0 if reason and invoke and not disable and not wrong else 0.0),f'powinowactwo={reason} invoke={invoke} wylaczenie={disable} sprzecznosc={wrong}'


def kv_cache(text,reference=''):
    """F0203: statyczne kryteria roli cache, etapów i flag; nie benchmark."""
    body=fold_diacritics(text or '').lower()
    cache=bool(re.search(r'\b(?:kv\s*cache|cache\s*k\s*/\s*v|cache\s+kv)\b',body) and re.search(r'\bklucz\w*\b',body) and re.search(r'\bwartosc\w*\b',body) and re.search(r'\b(?:zachow\w*|przechow\w*|pamiet\w*|zapisuj\w*)\b',body))
    stage=bool(re.search(r'\bprefill\b',body) and re.search(r'\bdecode\b',body) and re.search(r'\b(?:rownolegl\w*|naraz|batch\w*)\b',body) and re.search(r'\b(?:po\s+jedn\w*|token\s+po\s+tokenie|sekwencyjn\w*|kolejno)\b',body))
    fa=bool(re.search(r'(?<!\w)-fa\b|\bflash\s*attention\b',body) and re.search(r'\b(?:pamiec\w*|memory|kafl\w*|tiling\w*)\b',body))
    batch=bool(re.search(r'(?<!\w)-b\b',body) and re.search(r'(?<!\w)-ub\b',body) and re.search(r'\b(?:batch\w*|wsad\w*|parti\w*)\b',body) and re.search(r'\blogiczn\w*\b',body) and re.search(r'\b(?:fizyczn\w*|mikro.?batch\w*)\b',body))
    wrong=bool(re.search(r'\bdecode\s+(?:wylicza|generuje)\s+wszystkie\s+token\w*\s+rownolegle\b|(?<!\w)-b\s+(?:to|oznacza|jest)\s+(?:fizyczn\w*|mikrobatch\w*)|(?<!\w)-ub\s+(?:to|oznacza|jest)\s+logiczn\w*',body))
    good=all((cache,stage,fa,batch)) and not wrong
    return (1.0 if good else 0.0),f'cache={cache} fazy={stage} flash={fa} batch={batch} sprzecznosc={wrong}'


def grpc_proxy(text,reference=''):
    """F0203: diagnoza i kierunek naprawy; bez walidacji nginx/runtime."""
    body=fold_diacritics(text or '').lower()
    http2=bool(re.search(r'\b(?:http\s*/\s*2|http2|h2c)\b',body))
    proxy=bool(re.search(r'\b(?:proxy|nginx|proxy_pass|grpc_pass|grpc_module)\b',body))
    action=bool(re.search(r'\b(?:grpc_pass|http2\s+on|wlacz\w*|skonfigur\w*|ustaw\w*|obsluguj\w*|sprawdz\w*)\b',body))
    bad=bool(re.search(r'\b(?:nie\s+ma|brak)\s+(?:zadnego\s+)?zwiazku\s+z\s+grpc\b',body) or re.search(r'\bnatywn\w*\s+grpc\s+(?:dziala|wymaga)\s+(?:wylacznie\s+)?(?:http\s*/\s*1|http1)',body) or re.search(r'\bproxy_pass\s+(?:sam\s+)?(?:poprawnie\s+)?obsluguj\w*\s+natywn\w*\s+grpc',body) or re.search(r'\b(?:wlacz\w*|ustaw\w*)\s+(?:tylko\s+)?http\s*/\s*1(?:\.1)?\b',body))
    return (1.0 if http2 and proxy and action and re.search(r'\bgrpc\b|grpc_pass',body) and not bad else 0.0),f'http2={http2} proxy={proxy} dzialanie={action} sprzecznosc={bad}'
