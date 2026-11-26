"""Wąskie kontrole dla wybranych odpowiedzi F0213/F0216/F0217."""
import re
from localbench.util import fold_diacritics, extract_code


def wrap(base, case):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower()
        bad = False
        if case == 'pipefail':
            for m in re.finditer(r'\b(?:pierwsz\w*|lewy\w*|najbardziej\s+lewy\w*)\s+(?:niezerow\w*|bledn\w*|nieudan\w*)', body):
                around = body[max(0,m.start()-15):m.end()+20]
                if not re.search(r'\bnie\s+(?:jest\s+)?$', body[max(0,m.start()-15):m.start()]) and not re.search(r'od\s+prawej|z\s+prawej', around):
                    bad = True
            # Również opis słowny bez zbitki „pierwszy niezerowy”.
            for clause in re.split(r'[.;\n]',body):
                wrong_order = re.search(r'\b(?:pierwsz\w*|najbardziej\s+lew\w*)\b[^.;\n]{0,80}\b(?:bled\w*|nieudan\w*|zawiod\w*|niepowod\w*|niezerow\w*)',clause)
                if wrong_order and not re.search(r'\b(?:od|z)\s+prawej\b',clause) and not re.search(r'\bnie\s+(?:jest\s+)?(?:pierwsz\w*|najbardziej\s+lew\w*)',clause):
                    bad = True
        elif case == 'tar':
            bad = bool(re.search(r'usunieci\w*\s+nie\s+propaguj\w*', body) or
                       re.search(r'odtworzeni\w*\s+daje\s+stan\s+nadmiarow\w*', body))
            # Wąsko: zarzut o skasowanych plikach podczas odtwarzania
            # przyrostowego, nie ogólna teza o innych narzędziach i trybach.
            for clause in re.split(r'[.;\n]', body):
                if re.search(r'\b(?:nieprzyrostow\w*|zwykl\w*\s+ekstrakcj\w*|inny\w*\s+narzedzi\w*)',clause):
                    continue
                missing = re.search(r'\b(?:usuniet\w*|skasowan\w*)\s+plik\w*\s+(?:nie\s+sa\s+usuwan\w*|pozostan\w*|pozostaj\w*)',clause)
                if missing and re.search(r'\b(?:przyrost\w*|katalog\w*|odtwarza\w*|przywroc\w*)',clause):
                    bad = True
        elif case == 'docker':
            code = extract_code(text or '', ('dockerfile',)) or (text or '')
            # Statyczna kontrola ostatniego etapu; nie uruchamiamy obrazu.
            lines = [ln.strip() for ln in code.splitlines() if ln.strip() and not ln.lstrip().startswith('#')]
            starts = [i for i,ln in enumerate(lines) if re.match(r'(?i)^FROM\s+', ln)]
            stage = lines[starts[-1]:] if starts else []
            frm = stage[0] if stage else ''
            pinned_slim = bool(re.search(r'(?i)^FROM\s+[^\s:]+:[^\s]*\bslim\b', frm))
            install = any(re.search(r'(?i)^RUN\s+.*\b(?:pip(?:3)?|python(?:3)?\s+-m\s+pip)\s+install\b.*(?:-r\s+|--requirement[=\s]+).*requirements\.txt', ln) for ln in stage)
            users = [re.sub(r'(?i)^USER\s+', '', ln).split(':')[0].strip() for ln in stage if re.match(r'(?i)^USER\s+', ln)]
            user = users[-1] if users else ''
            safe_user = bool(user and user.lower() not in ('root', '0') and '$' not in user)
            cmd = any(re.match(r'(?i)^CMD\s+', ln) for ln in stage)
            bad = not (pinned_slim and install and safe_user and cmd)
        if bad:
            return min(score,.5), 'kontrola F0213/F0216/F0217: ' + detail
        return score, detail
    ev.requires = getattr(base, 'requires', [])
    return ev


def systemd(base):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        code = extract_code(text or '', ('ini', 'systemd')) or (text or '')
        section = ''
        values = {}
        for line in code.splitlines():
            line = line.strip()
            if not line or line.startswith(('#',';')):
                continue
            m = re.fullmatch(r'\[([^]]+)\]', line)
            if m:
                section = m.group(1).lower()
            elif '=' in line:
                k, v = line.split('=', 1)
                values.setdefault((section, k.strip().lower()), []).append(v.strip())
        starts = values.get(('service','execstart'), [])
        # Ostatnia pusta wartość resetuje wcześniejsze ExecStart.
        active = []
        for entry in starts:
            if not entry: active.clear()
            else: active.append(entry)
        command = len(active) == 1 and bool(re.match(r'^[-+!:@]*\/usr\/local\/bin\/api(?:\s|$)', active[0]))
        network = any('network-online.target' in x.split() for x in values.get(('unit','after'), []))
        restart = values.get(('service','restart'), [''])[-1].lower() in ('on-failure','always')
        wanted = any('multi-user.target' in x.split() for x in values.get(('install','wantedby'), []))
        good = command and network and restart and wanted
        return (score if good else min(score,.5)), detail + f' | ExecStart={command} siec={network} restart={restart} enable={wanted}'
    return ev


def proto(base):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        code = extract_code(text or '', ('proto','protobuf')) or (text or '')
        code = re.sub(r'/\*.*?\*/|//[^\n]*', '', code, flags=re.S)
        def block(kind, name):
            matches = list(re.finditer(r'\b'+kind+r'\s+'+name+r'\s*\{([^{}]*)\}', code))
            return matches[0].group(1) if len(matches)==1 else ''
        numbers, result, service = block('message','Liczby'), block('message','Wynik'), block('service','Kalkulator')
        def fields(block_text):
            return re.findall(r'\bint32\s+(\w+)\s*=\s*(\d+)\s*;', block_text)
        def legal(pairs, required):
            names = [name for name,_ in pairs]; tags = [int(n) for _,n in pairs]
            return (all(names.count(n)==1 for n in required) and len(tags)==len(set(tags)) and
                    all(1<=n<=536870911 and not 19000<=n<=19999 for n in tags))
        signature = bool(re.search(r'\brpc\s+Dodaj\s*\(\s*Liczby\s*\)\s*returns\s*\(\s*Wynik\s*\)\s*;',service))
        good = legal(fields(numbers), ('a','b')) and legal(fields(result), ('suma',)) and signature
        return (score if good else min(score,.5)), detail + f' | wymagane pola i RPC={good}'
    return ev
