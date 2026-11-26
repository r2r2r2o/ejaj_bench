"""Wykonawcza, skończona kontrola dwóch trybów ripgrep w workerze.

Wymaga rg w workerze. Narzędzie nie jest instalowane przez evaluator, a brak
infrastruktury nie jest uznawany za błędną odpowiedź modelu.
"""
import re,secrets
from localbench.sandbox import bash_script_risk,run_bash_sandboxed
from localbench.client import LLMError

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body


def evaluator(text,reference=''):
    health,reason=run_bash_sandboxed('rg --version',{},[('exit_zero','')])
    if health!=1:raise LLMError('INFRASTRUKTURA: rg niedostępne w workerze: '+reason[:250])
    script=_extract_script(text)
    # Usuwamy ze skanowanej kopii tylko DOSŁOWNY, cytowany glob wykluczający;
    # skaner myli '/venv' wewnątrz tego globu ze ścieżką absolutną. Oryginał
    # pozostaje bez zmian i działa wyłącznie w izolowanym workerze.
    inspected=re.sub(r"(['\"])!\*\*/venv/\*\*\1", "'excluded_glob'",script)
    risk=bash_script_risk(inspected)
    if risk:return 0.,'odrzucono: '+risk
    if len(re.findall(r'(?:^|[;\n]|&&)\s*(?:command\s+)?rg\b',script))<2:
        return 0.,'wymagane dwa polecenia rg'
    token=secrets.token_hex(8)
    fixtures=[]
    def add(path,content,lines,count,extras):
        data={'candidate.sh':script,path:content,**extras}
        alternatives=[]
        for prefix in ('','./'):
            p=prefix+path
            alternatives.append(''.join(f'{p}:{num}:{line}\n' for num,line in lines)+f'{p}:{count}\n')
        fixtures.append((data,alternatives))
    add(f'src/{token}.py','TODO: a FIXME: b\nignore\nTODO: c\n',
        [(1,'TODO: a FIXME: b'),(3,'TODO: c')],3,
        {'src/venv/excluded.py':'TODO: excluded\n','src/nested/venv/no.py':'FIXME: excluded\n','src/no.txt':'TODO: excluded\n'})
    add(f'src/.hidden-{token}.py','FIXME: one\n',[(1,'FIXME: one')],1,
        {'src/other.py':'nothing\n','src/venv/no.py':'TODO: excluded\n'})
    add(f'src/ignored-{token}.py','TODO: ignored by gitignore\n',[(1,'TODO: ignored by gitignore')],1,
        {'src/.ignore':f'ignored-{token}.py\n','src/other.py':'nothing\n'})
    results=[]
    for data,alternatives in fixtures:
        trials=[]
        for expected in alternatives:
            score,detail=run_bash_sandboxed('bash candidate.sh',data,[('exit_zero',''),('stdout_exact',expected)])
            if 'POMINIĘTO: INFRASTRUKTURA' in detail:raise LLMError('INFRASTRUKTURA: '+detail)
            trials.append((score,detail))
        results.append(max(trials,key=lambda x:x[0]))
    value=min(x[0] for x in results)
    return (1. if value==1 else min(value,.5)),' | '.join(x[1] for x in results)

evaluator.requires_exec=True
