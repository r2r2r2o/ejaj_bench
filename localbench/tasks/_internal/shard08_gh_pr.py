"""Wąska kontrola statyczna gh pr list/view dla F0323, nie interpreter Bash.

Przyjmuje tylko wybrane formy, więc poprawne alternatywy mogą dostać 0.
Nie stanowi zabezpieczenia przed celowym obchodzeniem rubryki. Żadna komenda
kandydata nie jest uruchamiana i żadne zapytanie GitHub nie jest wykonywane.
"""
import re
import shlex

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body

_SPLIT={';','&&','||','|','&','\n'}
_OPTIONS={
 '--repo':'repo','-R':'repo','--state':'state','-s':'state',
 '--label':'label','-l':'label','--search':'search','-S':'search',
 '--limit':'limit','-L':'limit','--json':'json','--jq':'jq','-q':'jq',
 '--template':'template','-t':'template',
}


_MAX_LEX_CHARS = 100000

def _commands(script):
    # Osłona DoS: shlex buduje długie tokeny kwadratowo (zmierzone 1 MB =
    # 24 s). Prawdziwe odpowiedzi mają limit ~700 tokenów, więc większy
    # skrypt odrzucamy stałym kosztem; wołający zwraca wtedy 0/częściówkę.
    if len(script) > _MAX_LEX_CHARS:
        return []
    # lexer usuwa komentarze i rozumie cytaty; nie interpretuje przepływu Bash.
    lex=shlex.shlex(script.replace('\\\n',' '),posix=True,punctuation_chars=';&|\n')
    lex.whitespace=' \t\r'; lex.whitespace_split=True; lex.commenters='#'
    try: tokens=list(lex)
    except ValueError:return []
    out=[]; cur=[]
    for token in tokens+[';']:
        if token and all(ch in ';&|\n' for ch in token):
            separator=token.strip('\n') or '\n'
            if cur:out.append((cur,separator));cur=[]
        else:cur.append(token)
    return out


def _args(tokens):
    opts={};position=[];unknown=[];i=0
    flags={'--name-only','--patch','--web'}
    while i<len(tokens):
        t=tokens[i];name=None;value=None
        if '=' in t and t.split('=',1)[0] in _OPTIONS:
            key,value=t.split('=',1);name=_OPTIONS[key]
        elif t in _OPTIONS:
            name=_OPTIONS[t]
            if i+1>=len(tokens):unknown.append(t);break
            i+=1;value=tokens[i]
        elif len(t)>2 and t[:2] in _OPTIONS and t[:2].startswith('-') and not t.startswith('--'):
            name=_OPTIONS[t[:2]];value=t[2:]
        elif t in flags:
            opts.setdefault(t,[]).append(True)
        elif t.startswith('-'):unknown.append(t)
        else:position.append(t)
        if name:opts.setdefault(name,[]).append(value)
        i+=1
    return opts,position,unknown


def _one(opts,key,default=None):
    vals=opts.get(key,[])
    return vals[0] if len(vals)==1 else default


def _is_repo(opts):
    return _one(opts,'repo','').lower() in ('django/django','github.com/django/django')


def _search_ok(s):
    # Żadne dodatkowe zawężenie nie może pomijać części zbioru.
    parts=s.split()
    allowed={'closed:2025-01-01..2025-12-31','is:pr','type:pr','is:closed','state:closed'}
    return bool(parts and 'closed:2025-01-01..2025-12-31' in parts and all(x.lower() in allowed for x in parts))


def _listing(args):
    o,pos,unknown=_args(args)
    repo=_is_repo(o)
    label=o.get('label')==['async']
    # gh 2.46 listRun usuwa domyślny/explicit open, jeśli --search ma
    # closed:... (QueryHasStateClause). Potwierdzono żądaniem GraphQL offline.
    state=_one(o,'state','open').lower() in ('all','closed','open')
    search=_search_ok(_one(o,'search',''))
    try:limit=int(_one(o,'limit','0'))>=1000
    except ValueError:limit=False
    fields=_one(o,'json',None)
    output=True if fields is None else {'number','title'}<=set(fields.split(','))
    jq=_one(o,'jq',None); template=_one(o,'template',None)
    if jq is not None:
        output=output and fields is not None and bool(re.search(r'\.number\b',jq)) and bool(re.search(r'\.title\b',jq))
        output=output and not re.search(r'\b(?:select|empty|first|last|limit)\b|\[\s*\d+\s*\]',jq)
    if template is not None:
        output=output and fields is not None and bool(re.search(r'\bnumber\b',template,re.I)) and bool(re.search(r'\btitle\b',template,re.I))
    no_extra=(not pos and not unknown and '--web' not in o and
              all(len(v)==1 for v in o.values()) and not (jq is not None and template is not None) and
              '--name-only' not in o and '--patch' not in o)
    checks={'repo_list':repo,'label':label,'state':state,'date':search,'limit':limit,'fields':output,'no_extra_filters':no_extra}
    return checks


def _view(args,kind):
    o,pos,unknown=_args(args)
    pr=pos==['12345'];repo=_is_repo(o)
    if kind=='view':
        fields=_one(o,'json',None)
        files=fields is not None and 'files' in fields.split(',')
        jq=_one(o,'jq',None);template=_one(o,'template',None)
        if jq is not None:files=files and '.files' in jq and not re.search(r'\b(?:select|empty|first|last|limit)\b|\[\s*\d+\s*\]',jq)
        if template is not None:files=files and bool(re.search(r'\bfiles\b',template,re.I))
    else:files=True
    valid_options=(all(len(v)==1 for v in o.values()) and '--web' not in o and
                   not ('jq' in o and 'template' in o))
    if kind=='view':valid_options=valid_options and '--name-only' not in o and '--patch' not in o
    else:valid_options=valid_options and not any(k in o for k in ('json','jq','template','state','label','search','limit'))
    return {'repo_view':repo,'pr_number':pr,'files':files,'view_no_extra':not unknown and valid_options}


def evaluator(text,reference=''):
    script=_extract_script(text)
    commands=_commands(script)
    # Nie interpretuje sterowania przepływem; poniżej tylko najprostsze martwe gałęzie.
    dead=bool(re.search(r'(?m)^\s*(?:if\s+false\b|while\s+false\b|exit\s+[1-9])',script))
    lists=[];views=[]
    for c,separator in commands:
        if len(c)>=3 and c[:3] in (['gh','pr','list'],['gh','pr','ls']):
            result=_listing(c[3:]);result['unfiltered_stdout']=separator!='|';lists.append(result)
        if len(c)>=3 and c[:3] in (['gh','pr','view'],['gh','pr','diff']):
            result=_view(c[3:],c[2]);result['unfiltered_files']=separator!='|';views.append(result)
    best_list=max(lists,key=lambda x:sum(x.values()),default={})
    best_view=max(views,key=lambda x:sum(x.values()),default={})
    s=(text or '').lower()
    limit_note=bool(re.search(r'(?:podziel|podzia[łl]|dziel|mniejsz\w*\s+(?:przedzia|zakres)|split)',s) and re.search(r'(?:limit|1000|tysi|wynik)',s))
    file_note=bool(re.search(r'(?:plik|files)',s) and re.search(r'(?:stronic|pagin|paginate)',s)
                   and re.search(r'(?:100|limit|więcej|wiecej|większ|wieksz)',s))
    # Invariant: sama dyrektywa/proza bez żadnego polecenia gh nie punktuje
    # (wcześniej samo 'live' dawało 0.2).
    if not lists and not views:
        return 0.0, 'ograniczona kontrola gh PR: brak poleceń gh'
    checks={'list_present':bool(lists),**best_list,'view_present':bool(views),**best_view,
            'limit_note':limit_note,'file_limit_note':file_note,'live':not dead}
    full=all(checks.values())
    return (1. if full else min(.5,sum(checks.values())/len(checks))), 'ograniczona kontrola gh PR: '+str(checks)
