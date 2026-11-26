"""Ograniczone statyczne parsowanie poleceń F0214/F0215, bez wykonania.

Nie jest emulatorem powłoki; nieznane opcje, podstawienia i konstrukcje
składniowe są odrzucane zamiast zgadywania ich znaczenia.
"""
import json
import re
import shlex
from localbench.util import fold_diacritics


def _lines(text):
    result=[]
    for line in (text or '').splitlines():
        line=line.strip()
        if not line or line.startswith('```'):
            continue
        line=re.sub(r'^\d+\)\s*','',line)
        try:
            tokens=shlex.split(line,comments=True,posix=True)
        except ValueError:
            return []
        if tokens:
            if any(any(c in token for c in ('$', '`', '\n', '\r')) or token in (';', '&&', '||', '|', '>', '>>', '<') for token in tokens):
                return []
            result.append(tokens)
    return result


def _cleanpath(value):
    while value.startswith('./'):
        value=value[2:]
    return value.rstrip('/')


def _tar(tokens):
    if not tokens or tokens[0]!='tar':
        return None
    flags=set();archive=None;operands=[];i=1
    while i<len(tokens):
        token=tokens[i]
        if token in ('--create','--extract','--gzip','--verbose'):
            flags.add({'--create':'c','--extract':'x','--gzip':'z','--verbose':'v'}[token]);i+=1;continue
        if token.startswith('--file='):
            if archive is not None:return None
            archive=token.split('=',1)[1];i+=1;continue
        if token in ('--file','-f'):
            if archive is not None or i+1>=len(tokens):return None
            archive=tokens[i+1];i+=2;continue
        if token.startswith('--'):
            return None
        isflags=token.startswith('-') or (i==1 and bool(re.fullmatch(r'[cxzvf]+',token)))
        if isflags:
            chars=token.lstrip('-')
            if not chars or any(c not in 'cxzvf' for c in chars):return None
            for pos,c in enumerate(chars):
                if c=='f':
                    if archive is not None:return None
                    remainder=chars[pos+1:]
                    if remainder:
                        archive=remainder
                    elif i+1<len(tokens):
                        i+=1;archive=tokens[i]
                    else:return None
                    break
                flags.add(c)
            i+=1;continue
        operands.append(_cleanpath(token));i+=1
    if archive is None:return None
    operation='c' if 'c' in flags and 'x' not in flags else 'x' if 'x' in flags and 'c' not in flags else None
    return operation, 'z' in flags, _cleanpath(archive), operands


def tar_evaluate(text, reference=''):
    lines=_lines(text)
    commands=[_tar(x) for x in lines]
    good=(len(commands)==2 and commands[0]==('c',True,'logs.tar.gz',['logs']) and commands[1]==('x',True,'logs.tar.gz',[]))
    return (1.0 if good else 0.0), 'rozpoznano archiwizacje logs i rozpakowanie logs.tar.gz' if good else 'nie rozpoznano obu wymaganych polecen tar'


def curl_evaluate(text, reference=''):
    lines=_lines(text)
    if len(lines)!=1 or not lines[0] or lines[0][0]!='curl':
        return 0.0,'oczekiwano jednego polecenia curl'
    tokens=lines[0]; method=None; headers=[]; data=None; shortcut=False; urls=[];i=1
    while i<len(tokens):
        arg=tokens[i]
        if arg in ('-X','--request','-H','--header','-d','--data','--data-raw','--json','--url'):
            if i+1>=len(tokens):return 0.0,'brak wartosci opcji curl'
            value=tokens[i+1];i+=2
        elif arg.startswith('--') and '=' in arg:
            arg,value=arg.split('=',1);i+=1
        elif arg.startswith('-X') and len(arg)>2:
            arg,value='-X',arg[2:];i+=1
        elif arg.startswith('-H') and len(arg)>2:
            arg,value='-H',arg[2:];i+=1
        elif arg.startswith('-d') and len(arg)>2:
            arg,value='-d',arg[2:];i+=1
        elif not arg.startswith('-'):
            urls.append(arg);i+=1;continue
        else:
            return 0.0,'nierozpoznana opcja curl'
        if arg in ('-X','--request'):
            if method is not None:return 0.0,'wiele jawnych metod'
            method=value.upper()
        elif arg in ('-H','--header'):
            headers.append(value.strip().lower())
        elif arg in ('-d','--data','--data-raw','--json'):
            if data is not None:return 0.0,'wiele wartosci body'
            data=value;shortcut=arg=='--json'
        elif arg=='--url':urls.append(value)
        else:return 0.0,'nierozpoznana opcja curl'
    try:payload=json.loads(data) if data is not None else None
    except (ValueError,TypeError):payload=None
    ctype=[x for x in headers if re.match(r'^content-type\s*:',x)]
    content=(all(re.match(r'^content-type\s*:\s*application/json(?:\s*;.*)?$',h) for h in ctype) and (shortcut or bool(ctype)))
    good=(method in (None,'POST') and data is not None and content and payload=={'name':'Ala'} and urls==['https://api.example.com/users'])
    return (1.0 if good else 0.0), 'poprawne POST, body JSON i adres' if good else 'bledna metoda, JSON, naglowek lub adres'


def docker_guard(base):
    def evaluate(text,reference=''):
        score,detail=base(text,reference)
        body=fold_diacritics(text or '').lower()
        # Wąskie wychwycenie jawnej zamiany; nie ogólny parser zdań.
        swapped=bool(re.search(r'\b80\s+(?:jest\s+)?(?:na\s+hoscie|host\w*)',body) and re.search(r'\b8080\s+(?:jest\s+)?(?:w\s+kontenerze|kontener\w*)',body))
        return (min(score,0.0),'zamienione porty hosta i kontenera | '+detail) if swapped else (score,detail)
    return evaluate


def _kubectl(tokens):
    if not tokens or tokens[0]!='kubectl':return None
    ns=None;args=[];interactive=False;shell=[];i=1
    while i<len(tokens):
        arg=tokens[i]
        if arg=='--':
            shell=tokens[i+1:];break
        if arg in ('-n','--namespace'):
            if ns is not None or i+1>=len(tokens):return None
            ns=tokens[i+1];i+=2;continue
        if arg.startswith('--namespace=') or arg.startswith('-n='):
            if ns is not None:return None
            ns=arg.split('=',1)[1];i+=1;continue
        if arg.startswith('-n') and len(arg)>2 and not arg.startswith('--'):
            if ns is not None:return None
            ns=arg[2:];i+=1;continue
        if arg in ('-i','-it','-ti','--stdin','--stdin=true'):
            interactive=True;i+=1;continue
        if arg in ('-t','--tty','--tty=true'):
            i+=1;continue
        if arg.startswith('-'):return None
        args.append(arg);i+=1
    if args in (['get','pods'],['get','po']):
        return 'get',ns,None,interactive,shell
    if len(args)==2 and args[0] in ('logs','exec'):
        return args[0],ns,args[1],interactive,shell
    return None


def kubectl_evaluate(text,reference=''):
    cmds=[_kubectl(t) for t in _lines(text)]
    good=False
    if len(cmds)==3 and all(c is not None for c in cmds):
        get,logs,exe=cmds
        good=(get[0]=='get' and get[1]=='prod' and not get[4]
              and logs[0]=='logs' and logs[1]=='prod' and logs[2]=='api-1' and not logs[4]
              and exe[0]=='exec' and exe[1] in (None,'prod') and exe[2]=='api-1'
              and exe[3] and exe[4] in (['sh'],['/bin/sh'],['bash'],['/bin/bash']))
    return (1.0 if good else 0.0), ('wymagane cele i polecenia kubectl rozpoznane' if good else 'nie rozpoznano poprawnych celow trzech polecen kubectl')
