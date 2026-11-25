"""Wąska kontrola statyczna kolejności CMD; nie jest interpreterem batch."""
import re


def evaluator(text,reference=''):
    s=(text or '').lower()
    s=re.sub(r'(?m)^\s*(?:rem\b|::)[^\n]*','',s)
    s=s.replace('\r','')
    d=re.search(r'(?m)^\s*dir\s+/b\b[^\n]*>\s*[^\n]+',s)
    f=re.search(r'(?m)^\s*for\s+/f\b[^\n]*',s)
    # Status DIR powinien być sprawdzony po bezpośrednim wywołaniu, a przed FOR.
    inter=s[d.end():f.start()] if d and f and d.end()<f.start() else ''
    g=re.search(r'(?m)^\s*if\s+(?:errorlevel\s+1|%errorlevel%\s+(?:neq|ne|gtr)\s+0)\s+(?:goto\s+:?([\w.-]+)|exit\s+/b\s+1\b)',inter)
    # Instrukcja pomiędzy DIR i IF może nadpisać ERRORLEVEL. Przyjmujemy
    # jedynie pusty odstęp; to celowo konserwatywna kontrola, nie interpreter.
    guard=bool(g and not inter[:g.start()].strip())
    if guard and g.group(1):
        label=re.search(r'(?m)^\s*:'+re.escape(g.group(1))+r'\s*$',s)
        block=s[label.end():] if label else ''
        next_label=re.search(r'(?m)^\s*:[\w.-]+\s*$',block)
        if next_label:block=block[:next_label.start()]
        exits=list(re.finditer(r'(?m)^\s*exit\s+/b\s+([01])\b',block))
        before_exit=block[:exits[0].start()] if exits else block
        guard=bool(exits and exits[0].group(1)=='1' and not re.search(r'\bgoto\b',before_exit))
    # Przekierowanie i FOR mają wskazywać to samo jawnie zapisane źródło.
    dest=re.search(r'(?<![\d>])(?:1?>)\s*("[^"]+"|[^\s>&]+)',d.group(0)) if d else None
    source=re.search(r'\bin\s*\(\s*("[^"]+"|[^\s)]+)\s*\)',f.group(0)) if f else None
    same_file=bool(dest and source and dest.group(1).strip('"')==source.group(1).strip('"'))
    first_arg=bool(d and re.search(r'%~?1\b',d.group(0)))
    echo=re.search(r'(?m)^\s*echo\s+pliki=',s)
    post=s[f.end():echo.start()] if f and echo and f.end()<echo.start() else ''
    # Bezwarunkowe wyzerowanie pomiędzy pętlą a echem niszczy wynik.
    no_reset=not re.search(r'(?m)^\s*set\s+"?pliki\s*=\s*"?\s*$',post)
    flags=[bool(d) and first_arg,guard,bool(f) and same_file,
           bool(re.search(r'set\s+"?pliki\s*=.*[|]',s)),
           bool(echo) and no_reset,
           bool(re.search(r'\bdel\b',s)),
           bool(re.search(r'exit\s+/b\s+0',s)),bool(re.search(r'exit\s+/b\s+1',s))]
    value=sum(flags)/len(flags)
    # Samotne słowa nie przesądzają o wykonaniu gałęzi, ale stare sprawdzanie
    # statusu po FOR nie może otrzymać pełnej punktacji.
    return (value if guard and first_arg and same_file and no_reset else min(value,.5)), f'ograniczona kontrola CMD {flags}; nie jest uruchomieniem'
