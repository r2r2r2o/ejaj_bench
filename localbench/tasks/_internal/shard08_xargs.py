"""Ograniczone testy wykonawcze zadania xargs w izolowanym workerze.

Usuwanie dotyczy wyłącznie jednorazowych fixture'ów. Dokładne sprawdzenie
stdout i plików nie dowodzi poprawności na wszystkich nazwach ani w systemie
produkcyjnym. Dostępność workera jest obowiązkowa.
"""
import re
import secrets
from localbench.sandbox import bash_script_risk,run_bash_sandboxed
from localbench.client import LLMError

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body


def evaluator(text,reference=''):
    script=_extract_script(text)
    risk=bash_script_risk(script)
    # Istniejący skaner traktuje poprawne ./build jako ścieżkę absolutną
    # /build. Usuwamy TYLKO jawny prefiks ./build na potrzeby tej kontroli;
    # oryginalny skrypt wykonuje się bez zmian w workerze.
    if risk=='niedozwolona ścieżka absolutna: /build':
        check=re.sub(r'(?<![\w/.])\./build\b','build',script)
        risk=bash_script_risk(check)
    if risk:return 0.,'odrzucono: '+risk
    if not re.search(r'\bfind\b',script) or not re.search(r'\bxargs\b',script):
        return 0.,'wymagane find i xargs'
    # Status pochodzi z własnego harnessu, a pliki i stdout kontroluje rodzic.
    # Kandydat jest danymi w odrębnym pliku i działa w tym samym workerze;
    # sprawdzamy go wcześniej tą samą polityką ryzyka.
    fixtures=[]
    for sizes in ((12,11,10,9,8,7,6,5,4,3,2,1),(25,13,4,2,1),()):
        data={'candidate.sh':script,'build/nietkniety.txt':'z',
              'build/katalog.tmp/podfolder.txt':'z'}
        # Unikalne nazwy są losowane na każde wywołanie. Ustalony oracle
        # porównuje wielkości plików, więc wpisanie wyników na sztywno nie
        # przechodzi przez kolejną próbę.
        names=[]
        for i,n in enumerate(sizes):
            # Nazwy oprócz spacji obejmują tabulator i apostrof; rekurencja
            # obejmuje pliki w podkatalogach. safe_join normalizuje backslash,
            # dlatego nie jest on reprezentatywnym znakiem fixture w tym API.
            prefixes=('build/item ', 'build/nested/sub item ', "build/nested/quote'", 'build/-leading ', 'build/tab\t')
            name=f'{prefixes[i%len(prefixes)]}{secrets.token_hex(8)}.tmp'
            data[name]='x'*n;names.append(name)
        picked=names[:10];retained=names[10:]
        checks=[('exit_zero',''),('file_exists','build/nietkniety.txt'),
                ('file_exists','build/katalog.tmp/podfolder.txt')]
        checks += [('file_absent',n) for n in picked]
        checks += [('file_exists',n) for n in retained]
        # Dwie równoważne ścieżki względne; fixture nie zawiera newline w nazwie.
        expected=[''.join(prefix+n+'\n' for n in picked) for prefix in ('','./')]
        fixtures.append((data,checks,expected))
    results=[]
    for data,checks,alternatives in fixtures:
        trials=[]
        for expected in alternatives:
            s,d=run_bash_sandboxed('bash candidate.sh',data,checks+[('stdout_exact',expected)])
            if 'POMINIĘTO: INFRASTRUKTURA' in d:raise LLMError('INFRASTRUKTURA: '+d)
            trials.append((s,d))
        results.append(max(trials,key=lambda p:p[0]))
    value=min(x[0] for x in results)
    return (1. if value==1. else min(value,.5)), ' | '.join(d for _,d in results)

evaluator.requires_exec=True
