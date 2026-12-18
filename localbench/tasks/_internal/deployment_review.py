"""F0225: statyczna kontrola wybranych pól Deployment, bez klastra Kubernetes.

Nie stanowi walidacji pełnego API/OpenAPI ani analizy każdego wariantu YAML.
Obsługiwany selector.matchLabels, nie wszystkie wyrażenia matchExpressions.
"""
import re
import yaml
from localbench.util import fold_diacritics


class _UniqueLoader(yaml.SafeLoader):
    pass


def _mapping(loader, node, deep=False):
    mapping={}
    for key_node, value_node in node.value:
        key=loader.construct_object(key_node, deep=deep)
        if not isinstance(key,(str,int,float,bool)) or key in mapping:
            raise yaml.constructor.ConstructorError(None,None,'duplicate or invalid key',key_node.start_mark)
        mapping[key]=loader.construct_object(value_node, deep=deep)
    return mapping


_UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


def _candidates(text):
    for match in re.finditer(r'```(?:yaml|yml)?\s*\n(.*?)```',text,re.I|re.S):
        yield match.group(1), text[:match.start()]+' '+text[match.end():]
    lines=text.splitlines()
    for i,line in enumerate(lines):
        if not re.match(r'^\s*apiVersion\s*:\s*apps/v1\s*$',line):
            continue
        indentation=len(line)-len(line.lstrip())
        end=i+1
        while end<len(lines):
            cur=lines[end]
            if cur.strip() and len(cur)-len(cur.lstrip())<=indentation and not re.match(r'^\s*(?:apiVersion|kind|metadata|spec)\s*:',cur):
                break
            end+=1
        yield '\n'.join(lines[i:end]), '\n'.join(lines[:i]+lines[end:])


def _quantity(value, memory=False):
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        return False
    match=re.fullmatch(r'([+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)([a-zA-Z]*)', str(value))
    if not match:
        return False
    suffix=match.group(2)
    allowed={'', 'n', 'u', 'm', 'k', 'K', 'M', 'G', 'T', 'P', 'E'}
    if memory:
        allowed |= {'Ki','Mi','Gi','Ti','Pi','Ei'}
    try:
        return suffix in allowed and 0 < float(match.group(1)) < float('inf')
    except (ValueError, OverflowError):
        return False


def _valid(doc):
    if not isinstance(doc,dict) or doc.get('apiVersion')!='apps/v1' or doc.get('kind')!='Deployment':
        return False
    metadata=doc.get('metadata');spec=doc.get('spec')
    if not isinstance(metadata,dict) or not isinstance(metadata.get('name'),str) or not metadata['name'].strip() or not isinstance(spec,dict) or type(spec.get('replicas')) is not int or spec['replicas']!=3:
        return False
    selector=spec.get('selector');template=spec.get('template')
    if not isinstance(selector,dict) or not isinstance(template,dict) or selector.get('matchExpressions'):
        return False
    match=selector.get('matchLabels');tmeta=template.get('metadata');tspec=template.get('spec')
    if not isinstance(match,dict) or not match or not isinstance(tmeta,dict) or not isinstance(tmeta.get('labels'),dict) or not isinstance(tspec,dict):
        return False
    labels=tmeta['labels']
    if not all(isinstance(k,str) and isinstance(v,str) and labels.get(k)==v for k,v in match.items()):
        return False
    containers=tspec.get('containers')
    if not isinstance(containers,list):
        return False
    for c in containers:
        if not isinstance(c,dict) or c.get('image')!='app:1.2' or not isinstance(c.get('name'),str) or not c['name']:
            continue
        resources=c.get('resources');limits=resources.get('limits') if isinstance(resources,dict) else None
        if not isinstance(limits,dict) or not (_quantity(limits.get('cpu')) and _quantity(limits.get('memory'), memory=True)):
            continue
        def probe(kind):
            p=c.get(kind);h=p.get('httpGet') if isinstance(p,dict) else None
            port=h.get('port') if isinstance(h,dict) else None
            return isinstance(h,dict) and h.get('path')=='/health' and ((type(port) is int and 1<=port<=65535) or (isinstance(port,str) and bool(port.strip())))
        if probe('readinessProbe') and probe('livenessProbe'):
            return True
    return False


def _explanation(text):
    body=fold_diacritics(text).lower()
    # Nie łączymy treści całego YAML ze znaczeniem sond; sprawdzamy opis.
    starts=list(re.finditer(r'\b(readiness(?:probe)?|liveness(?:probe)?)\b',body))
    concepts={}
    for i,m in enumerate(starts):
        end=starts[i+1].start() if i+1<len(starts) else len(body)
        section=body[m.end():end][:300]
        key='readiness' if m.group(1).startswith('readiness') else 'liveness'
        concepts.setdefault(key,[]).append(section)
    ready=any(re.search(r'\b(?:ruch\w*|traffic|service|endpoint\w*)\b',s) for s in concepts.get('readiness',[]))
    live=any(re.search(r'\b(?:restart\w*|restartuje|uruchamia\w*\s+(?:\w+\s+)?ponownie|ponown\w+\s+uruchom\w*)\b',s) for s in concepts.get('liveness',[]))
    # Wzmianka o zanegowanym restarcie gotowości nie jest sprzecznością.
    wrong_ready=any(re.search(r'\b(?:powoduje|wywoluje|uruchamia)\s+restart\w*',s) for s in concepts.get('readiness',[]))
    wrong_live=any(re.search(r'\b(?:jedynie|tylko)\s+(?:odcina|wylacza)\s+ruch',s) for s in concepts.get('liveness',[]))
    neg_ready=any(re.search(r'\b(?:nie\s+(?:odcina|wylacza|wstrzymuje)|brak\s+wplywu\s+na)\s+ruch\w*',s) for s in concepts.get('readiness',[]))
    neg_live=any(re.search(r'\b(?:nie|nigdy\s+nie)\s+(?:powoduje\s+)?restart\w*',s) for s in concepts.get('liveness',[]))
    return bool(ready and live and not wrong_ready and not wrong_live and not neg_ready and not neg_live)


def evaluate(text, reference=''):
    body=text or ''
    if len(body)>50000:
        return 0.0,'manifest przekracza limit kontroli statycznej'
    for candidate,explanation in _candidates(body):
        try:
            # Anchory/aliasy oraz duplicate keys nie są obsługiwane.
            tokens=list(yaml.scan(candidate))
            if len(tokens)>10000 or any(isinstance(t,(yaml.tokens.AnchorToken,yaml.tokens.AliasToken)) for t in tokens):
                continue
            doc=yaml.load(candidate,Loader=_UniqueLoader)
            valid=_valid(doc)
        except (yaml.YAMLError,ValueError,TypeError,RecursionError):
            continue
        if valid and _explanation(explanation):
            return 1.0,'rozpoznany Deployment i opis sond (kontrola statyczna wybranych pol)'
    return 0.0,'brak poprawnego rozpoznanego manifestu lub opisu sond'
