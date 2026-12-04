"""Późne, jawne podłączenie wybranych napraw shardu 08 po wcześniejszych override'ach."""
from localbench.tasks._internal import (shard08_references as _shard08_references,
                                        shard08_structured as _shard08_structured,
                                        shard08_semantic as _shard08_semantic)
import re

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
BASH_HARNESS = """
cd "$WORKDIR"
if [ -f solution.sh ]; then
  bash solution.sh > out.txt 2> err.txt
  echo "EXIT=$?"
  echo '--- OUT ---'
  cat out.txt
  echo '--- ERR ---'
  head -5 err.txt
else
  echo "EXIT=127"
  echo "brak pliku solution.sh"
fi
"""

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _extract_script(text: str) -> str:
    """Wyciaga skrypt z odpowiedzi: dowolne ogrodzenie kodu (bash/sh/shell/zsh, ale tez brak jezyka)."""
    body = text or ""
    match = re.search(r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```", body, flags=re.S)
    return match.group(1) if match else body

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _run_bash(script: str, data_files: dict[str, str], checks: list[tuple[str, str]],
              timeout_s: int = 30) -> tuple[float, str]:
    """Uruchamia skrypt bash w piaskownicy (allowlista poleceń, tmpdir, bez sieci)."""
    from localbench.sandbox import run_bash_sandboxed

    return run_bash_sandboxed(script, data_files, checks, timeout_s=timeout_s)

# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)
def _bash_evaluator(data_files: dict[str, str], checks: list[tuple[str, str]]):
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        script = _extract_script(text)
        if not script.strip():
            return 0.0, "brak skryptu bash w odpowiedzi"
        # Warunki typu „nie używa ls|wc" są PRAWDZIWE o dowolnym tekście, więc samo
        # „42" zbierało 0,17–0,20 punktu. Odpowiedź musi wyglądać na polecenie:
        # musi zawierać choć jedno słowo-polecenie powłoki.
        if not re.search(r"\b(set|if|then|for|while|do|done|fi|echo|exit|cd|printf|"
                         r"cat|grep|sed|awk|find|xargs|sort|head|tail|mv|cp|rm|mkdir|"
                         r"ls|wc|local|trap|function)\b", script):
            return 0.0, f"to nie jest skrypt bash: {script.strip()[:60]!r}"
        return _run_bash(script, data_files, checks)

    _ev.requires_exec = True  # type: ignore[attr-defined]   # (#90) jedna polityka
    return _ev

STRUCTURED={
 'prog-http':_shard08_structured.http_codes,
 'prog-big-o':_shard08_structured.complexity,
 'mat-rzad':_shard08_structured.rank,
 'mat-macierz-jednostkowa':_shard08_structured.identity,
 'mat-mnozenie-nieprzemienne':_shard08_structured.labeled_matrices,
 'mat-mnozenie':lambda a,r='':_shard08_structured.labeled_matrices(a,r,'mul'),
 'mat-transpozycja':lambda a,r='':_shard08_structured.labeled_matrices(a,r,'transpose'),
 'basic-planety':_shard08_structured.planets,
 'basic-pierwiastek-h2o':_shard08_structured.water,
 'wiedza-geografia':_shard08_structured.geography,
 'basic-jednostki':_shard08_structured.units,
 'wiedza-h-przeliczniki':_shard08_structured.unit_conversions,
 'wiedza-u-pierwiastek':_shard08_structured.year_bits,
 'pl-gramatyka-przypadki':_shard08_structured.polish_cases,
 'pl-czesci-mowy':_shard08_structured.polish_parts,
 'pl-antonimy':_shard08_structured.polish_antonyms,
 'pl-poprawnosc':_shard08_structured.polish_proofread,
 'pl-ortografia':_shard08_structured.polish_spelling,
 'pl-skladnia':_shard08_structured.polish_syntax,
 'pl-homonimy':_shard08_structured.lock_senses,
 'wiedza-nauka':_shard08_structured.science_three,
 'basic-html':_shard08_structured.html_roles,
}

def attach(registry):
    by_key={task.key:task for task in registry}
    for key,prompt in _shard08_references.PROMPTS.items():
        by_key[key].prompt=prompt
    for key,solution in _shard08_references.REFERENCES.items():
        by_key[key].solution=solution
        by_key[key].expect=solution
    from localbench.tasks._internal.shard08_python_cases import EXTRA as extra_python_tests
    for key,tests in extra_python_tests.items():
        by_key[key].test_code=(by_key[key].test_code or '')+'\n'+tests
    config_task=by_key['clean-bledy']
    config_task.data_files={**(config_task.data_files or {}),'shard08-valid-config.txt':'zażółć się\n'}
    for key,evaluator in {**_shard08_semantic.RUBRICS, **STRUCTURED}.items():
        by_key[key].evaluator=evaluator
    from localbench.tasks._internal.shard08_contradictions import PATTERNS,wrap
    for key,patterns in PATTERNS.items():
        by_key[key].evaluator=wrap(by_key[key].evaluator,patterns)
    from localbench.tasks._internal.shard08_cmd import evaluator as cmd_evaluator
    by_key['cmd-zmienne'].evaluator=cmd_evaluator
    # Wykonanie kontrolowane zamiast rubryki o samych wystąpieniach słów.
    from localbench.tasks._internal.shard08_xargs import evaluator as xargs_evaluator
    by_key['cli-xargs'].evaluator=xargs_evaluator
    from localbench.tasks._internal.shard08_rg import evaluator as ripgrep_evaluator
    by_key['cli-grep-ripgrep'].evaluator=ripgrep_evaluator
    from localbench.tasks._internal.shard08_gh_file import evaluator as gh_file_evaluator
    by_key['gh-znajdz-konfiguracje'].evaluator=gh_file_evaluator
    from localbench.tasks._internal.shard08_gh_pr import evaluator as gh_pr_evaluator
    by_key['gh-pr-analiza'].evaluator=gh_pr_evaluator
    # Zadania wykonywalne korzystają z istniejącego izolowanego workera;
    # porównujemy stdout, nie fragmenty scalone z diagnostyką/wyjściem stderr.
    log_base = _bash_evaluator(
        {'logs/a b.log':'ERROR ERROR\ninfo\nERROR\n',
         'logs/app.log':'plain\nERROR\n', 'logs/zero.log':'info\n'},
        [('exit_zero',''),('stdout_exact','a b.log: 3\napp.log: 1\nzero.log: 0\nTOTAL: 4\n')])
    def log_evaluator(text,reference=''):
        import secrets
        from localbench.client import LLMError
        token=secrets.token_hex(6); name=f'z {token}.log'
        extra=_bash_evaluator({f'logs/{name}':'ERROR ERROR ERROR\nERROR\n', 'logs/.hidden.log':'ERROR\n', 'logs/skip.txt':'ERROR'},
                              [('exit_zero',''),('stdout_exact',f'.hidden.log: 1\n{name}: 4\nTOTAL: 5\n')])
        empty=_bash_evaluator({'logs/skip.txt':'ERROR'},[('exit_zero',''),('stdout_exact','TOTAL: 0\n')])
        results=[ev(text,reference) for ev in (log_base,extra,empty)]
        for _,detail in results:
            if 'POMINIĘTO: INFRASTRUKTURA' in detail:raise LLMError('INFRASTRUKTURA: '+detail)
        # Bramka stdout_exact: sam exit_zero (skrypt nic nie robi, np. `echo
        # gotowe`) dawał 0.5. Częściowy fixture to 0.0, wynik to min().
        gated=[1.0 if s>=1.0 else 0.0 for s,_ in results]
        return min(gated), ' | '.join(x[1] for x in results)
    log_evaluator.requires_exec=True
    by_key['bash-logi-bledow'].evaluator = log_evaluator
    # Kandydat jest oddzielnym skryptem w workerze; argument i status dostarcza
    # zaufany harness, a plik wynikowy sprawdzany jest po wyjściu procesu.
    import re
    from localbench.sandbox import run_bash_sandboxed,bash_script_risk
    def safe_script_evaluator(text,reference=''):
        script=_extract_script(text)
        risk=bash_script_risk(script)
        if risk:return 0.,'odrzucono: '+risk
        uncommented=_shard08_semantic.powershell_without_comments(script)
        if not re.search(r'\bset\s+-euo\s+pipefail\b',uncommented) or re.search(r'\bls\b[^\n|]*\|\s*wc\s+-l',uncommented):
            return 0.,'wymagane set -euo pipefail; ls | wc -l zabronione'
        data={'candidate.sh':script,'fixtures/a.log':'a','fixtures/odd name.log':'b',
              'fixtures/line\nbreak.log':'c','fixtures/not.log.txt':'d',
              'fixtures/subdir/inner.log':'e','fixtures/a-folder.log/inner.txt':'f'}
        runs=[
          ('if bash candidate.sh fixtures >/dev/null 2>&1; then printf ok; else printf error; fi',
           [('stdout_exact','ok'),('file_exact','raport.txt::PLIKI: 3\n')]),
          ('if bash candidate.sh >/dev/null 2>&1; then printf ok; else printf error; fi',
           [('stdout_exact','error'),('file_absent','raport.txt')]),
          ('if bash candidate.sh absent >/dev/null 2>&1; then printf ok; else printf error; fi',
           [('stdout_exact','error'),('file_absent','raport.txt')]),
        ]
        results=[run_bash_sandboxed(harness,data,checks) for harness,checks in runs]
        import secrets
        token=secrets.token_hex(6)
        extra={'candidate.sh':script, f'other/.hidden-{token}.log':'a',
               f'other/normal-{token}.log':'b', 'other/skip.txt':'c',
               'other/folder.log/inner.txt':'d'}
        results.append(run_bash_sandboxed('if bash candidate.sh other >/dev/null 2>&1; then printf ok; else printf error; fi',
                                         extra,[('stdout_exact','ok'),('file_exact','raport.txt::PLIKI: 2\n')]))
        empty={'candidate.sh':script,'empty/skip.txt':'a'}
        results.append(run_bash_sandboxed('if bash candidate.sh empty >/dev/null 2>&1; then printf ok; else printf error; fi',
                                         empty,[('stdout_exact','ok'),('file_exact','raport.txt::PLIKI: 0\n')]))
        from localbench.client import LLMError
        for _,detail in results:
            if 'POMINIĘTO: INFRASTRUKTURA' in detail:
                raise LLMError('INFRASTRUKTURA: '+detail)
        return min(v for v,_ in results), ' | '.join(d for _,d in results)
    safe_script_evaluator.requires_exec=True
    by_key['bash-bezpieczny-skrypt'].evaluator=safe_script_evaluator

    host_fixtures = [
        _bash_evaluator({'logs/app.log':'host=a\nhost=b\nhost=b\nhost=c\nhost=c\nhost=c\nhost=c\n'},
                        [('exit_zero',''),('stdout_exact','c 4\nb 2\na 1\nUNIKALNE: 3\n')]),
        _bash_evaluator({'logs/app.log':'host=red\nhost=red\nhost=red\nhost=blue\nhost=blue\n'},
                        [('exit_zero',''),('stdout_exact','red 3\nblue 2\nUNIKALNE: 2\n')]),
    ]
    def host_evaluator(text, reference=''):
        import secrets
        from localbench.client import LLMError
        token=secrets.token_hex(6)
        names=[f'{token}-alpha',f'{token}-beta',f'{token}-gamma']
        lines=''.join(f'2026-01-01 INFO msg host={name}\n' for name,n in zip(names,(5,3,1)) for _ in range(n))
        expected=''.join(f'{name} {n}\n' for name,n in zip(names,(5,3,1)))+'UNIKALNE: 3\n'
        extra=[_bash_evaluator({'logs/app.log':lines},[('exit_zero',''),('stdout_exact',expected)]),
               _bash_evaluator({'logs/app.log':''},[('exit_zero',''),('stdout_exact','UNIKALNE: 0\n')])]
        results=[ev(text,reference) for ev in host_fixtures+extra]
        for _,detail in results:
            if 'POMINIĘTO: INFRASTRUKTURA' in detail:raise LLMError('INFRASTRUKTURA: '+detail)
        return min(x[0] for x in results), ' | '.join(x[1] for x in results)
    host_evaluator.requires_exec=True
    by_key['bash-przetwarzanie'].evaluator=host_evaluator

    # Niezależne zestawy wejść pozwalają porównać reverse[] i sort_by(-.size)
    # bez uznawania samej obecności składni za poprawne przetwarzanie danych.
    import re
    from localbench.sandbox import run_bash_sandboxed
    jq_fixtures=[
        ('[{"name":"duzy plik","size":42},{"name":"mały","size":11},{"name":"granica","size":10},{"name":"sredni","size":20}]',
         'duzy plik: 42\nsredni: 20\nmały: 11\n'),
        ('[{"name":"z","size":9},{"name":"k","size":101},{"name":"l","size":12}]', 'k: 101\nl: 12\n')]
    def jq_evaluator(text,reference=''):
        from localbench.client import LLMError
        health,reason=run_bash_sandboxed('jq --version',{},[('exit_zero','')])
        if health!=1:
            raise LLMError('INFRASTRUKTURA: jq niedostępne w workerze: '+reason[:250])
        script=_extract_script(text)
        if not re.search(r'\bjq\b',script) or not re.search(r'\bdata\.json\b',script):
            return 0.,'wymagane jq i data.json'
        import json,secrets
        token=secrets.token_hex(6)
        # Trzeci zbiór ma nowe nazwy na każde wywołanie, liczbę niecałkowitą,
        # granicę 10 i znaki w nazwach. Ostatni sprawdza pustą listę.
        extra=[{'name':f'{token} quote "', 'size':10.5},
               {'name':f'{token} space tab\t', 'size':19},
               {'name':f'{token} boundary', 'size':10},
               {'name':f'{token} small', 'size':1}]
        expected=f'{extra[1]["name"]}: 19\n{extra[0]["name"]}: 10.5\n'
        fixtures=jq_fixtures+[(json.dumps(extra,ensure_ascii=False),expected),('[]','')]
        results=[run_bash_sandboxed(script,{'data.json':data},[('exit_zero',''),('stdout_exact',expected)])
                 for data,expected in fixtures]
        for _,detail in results:
            if 'POMINIĘTO: INFRASTRUKTURA' in detail:raise LLMError('INFRASTRUKTURA: '+detail)
        return min(x[0] for x in results),' | '.join(x[1] for x in results)
    jq_evaluator.requires_exec=True
    by_key['cli-jq'].evaluator=jq_evaluator

    # Uruchamiany jest WYŁĄCZNIE XPath jako dane, w izolowanym interpreterze.
    # Kontrolne drzewa są różne od przykładu i zawierają granicę roku/gatunku.
    from localbench.client import LLMError
    import json
    documents=[
        '<library><book genre="scifi"><title>Dune</title><year>1965</year></book><book genre="fantasy"><title>Hobbit</title><year>1937</year></book><book genre="scifi"><title>Solaris</title><year>1961</year></book></library>',
        '<library><book genre="scifi"><title>old</title><year>1960</year></book><book genre="fantasy"><title>other</title><year>2001</year></book><book genre="scifi"><title>new</title><year>2002</year></book><book genre="scifi"><title>next</title><year>1961</year></book></library>',
    ]
    xpath_expected=[['Dune','Solaris'],['new','next']]
    def xpath_evaluator(text,reference=''):
        match=re.fullmatch(r'XPath[ \t]*:[ \t]*([^\r\n`]+)',(text or '').strip(),re.I)
        if not match:return 0.,'wymagany jeden wiersz XPath: <wyrażenie>'
        expr=match.group(1).strip()
        if len(expr)>1000:return 0.,'zbyt długie wyrażenie XPath'
        import secrets
        token=secrets.token_hex(6)
        extra=f'''<library><book><title>no-genre-{token}</title><year>2000</year></book>
        <book genre="scifi"><title>no-year-{token}</title></book>
        <book genre="scifi"><title>bad-year-{token}</title><year>unknown</year></book>
        <book genre="scifi"><title>yes-{token}</title><year>2020</year></book>
        <book genre="fantasy"><title>wrong-genre-{token}</title><year>2020</year></book></library>'''
        docs=documents+[extra,'<library/>']
        expected=xpath_expected+[[f'yes-{token}'],[]]
        code='''import json\nfrom lxml import etree\nexpr = %r\ndocs = %r\nout = []\nfor doc in docs:\n root = etree.fromstring(doc.encode(), parser=etree.XMLParser(resolve_entities=False,no_network=True))\n nodes = root.xpath(expr)\n if not isinstance(nodes,list) or any(not isinstance(n,etree._Element) or n.tag != "title" for n in nodes):\n  out.append(None)\n else:\n  out.append([n.text for n in nodes])\nprint(json.dumps(out,ensure_ascii=False))\n''' % (expr,docs)
        from localbench.quality import _run_python
        result=_run_python(code,None,timeout_s=10)
        if result.get('blocked') or 'POMINIĘTO: INFRASTRUKTURA' in result.get('output',''):
            raise LLMError('INFRASTRUKTURA: '+result.get('output',''))
        if "No module named 'lxml'" in result.get('output',''):
            raise LLMError('INFRASTRUKTURA: wymagane lxml dla xml-xpath')
        try: output=json.loads(result.get('output',''))
        except (ValueError,TypeError):return 0.,'błąd wykonania XPath: '+result.get('output','')[:160]
        flags=[a==b for a,b in zip(output,expected)] if isinstance(output,list) and len(output)==len(expected) else [False]*len(expected)
        value=sum(flags)/len(flags)
        return (1. if value==1 else min(value,.5)),f'fixture XPath: {flags}'
    xpath_evaluator.requires_exec=True
    by_key['xml-xpath'].evaluator=xpath_evaluator
