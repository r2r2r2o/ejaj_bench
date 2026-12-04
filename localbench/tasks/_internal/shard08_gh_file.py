"""Offline fixture dla gh api/Contents + TOML; nie test rzeczywistego GitHub.

Kandydat jest uruchamiany wyłącznie w workerze; fixture i werdykt pozostają
w rodzicu, a gh korzysta z ograniczonego offline brokera. Kandydat ma jednak
dostęp do jego protokołu, więc nie jest to dowód rzeczywistego wywołania gh.
Stub nie implementuje całego CLI i może odrzucać poprawne formy.
"""
import re,secrets
from threading import BoundedSemaphore
from localbench.infra import GradingInfrastructure
from localbench.sandbox import bash_script_risk,run_bash_sandboxed
from localbench.tasks._internal.shard08_gh_broker import run_candidate

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body

# Powłoka, stub i jq używają wspólnego budżetu procesów użytkownika.
# Ograniczamy równoległe oceny, zamiast zwiększać limit workera.
_BROKER_SLOTS = BoundedSemaphore(2)



def evaluator(text,reference=''):
    script=_extract_script(text)
    risk=bash_script_risk(script)
    if risk:return 0.,'odrzucono: '+risk
    from localbench.tasks._internal.shard08_gh_pr import _commands
    # Pomijamy komentarze i tekst w cytowanych argumentach. To nadal tylko
    # leksykalna kontrola, nie dowód, że polecenie się wykonało.
    if not any(c[:2]==['gh','api'] for c,_ in _commands(script)) or not re.search(r'\bref\s*=',text or '',re.I):
        return 0.,'wymagane gh api oraz wskazanie ref dla innej gałęzi'
    with _BROKER_SLOTS:
        return _evaluate_fixtures(script)


def _evaluate_fixtures(script):
    health,detail=run_bash_sandboxed('python3 -c "import tomllib" && jq --version',{},[('exit_zero','')])
    if health!=1:raise GradingInfrastructure('Python lub jq w workerze: '+detail[:250])
    token=secrets.token_hex(6); results=[]
    # Niejednakowa składnia TOML z przypadkową wartością utrudnia
    # dopasowanie rozwiązania do stałego wejścia lub pozorowanie parsera grepem.
    version=f'>=3.{secrets.randbelow(80)+20},<4'
    fixtures=[('[project]\nname = "sample-'+token+'"\nrequires-python = ">=3.8"\n','>=3.8'),
              ('project = { name = "sample-'+token+'", requires-python = "'+version+'" }\n',version)]
    for toml,version in fixtures:
        # Zweryfikowany rodzic trzyma fixture i porównuje wynik; worker ma
        # tylko kanał do ograniczonego brokera. Kanał jest widoczny skryptowi,
        # co nie daje dowodu, że faktycznie uruchomił niezmieniony program gh.
        ok,out,requests,info=run_candidate(script,toml)
        expected=(toml+version+"\n",toml+"\n"+version+"\n")
        passed=ok and requests>=2 and out in expected
        results.append((1. if passed else 0.,f"{info}; requests={requests}"))
    value=min(x[0] for x in results)
    return (1. if value==1 else min(value,.5)),'offline Contents broker | '+' | '.join(x[1] for x in results)

evaluator.requires_exec=True
