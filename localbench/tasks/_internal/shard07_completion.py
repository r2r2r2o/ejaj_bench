"""Shard 07: ograniczone poprawki referencji i celowane evaluatory.

To nie jest ogólny interpreter MSBuild ani semantyczny oceniacz odpowiedzi.
"""
from __future__ import annotations

import re
import shlex
import xml.etree.ElementTree as ET


def _xml(text):
    from localbench.util import extract_code
    body = extract_code(text or '', ('xml',)) or (text or '')
    if len(body) > 50000 or re.search(r'<!\s*(DOCTYPE|ENTITY)', body, re.I):
        return None
    try:
        return ET.fromstring(body.strip())
    except ET.ParseError:
        return None


def _tag(el):
    return el.tag.rsplit('}', 1)[-1].lower() if isinstance(el.tag, str) else ''


def msbuild_target(text, _reference=''):
    root = _xml(text)
    if (root is None or not isinstance(root.tag,str)
        or root.tag.rsplit('}',1)[-1] not in ('Project', 'Target')):
        return 0., 'wymagany XML Project lub fragment Target'
    targets = [e for e in root.iter() if _tag(e) == 'target' and e.get('Name', '').lower() == 'wypiszinfo']
    if any(e.tag.rsplit('}',1)[-1] != 'Target' for e in targets):
        return 0., 'wielkość liter elementu Target musi być poprawna'
    # Wielokrotna definicja może nadpisać poprzednią, a Condition może
    # wyłączyć target lub wiadomość. Literalne true jest zawsze aktywne;
    # innych wyrażeń nie interpretujemy jako bezwarunkowych.
    def always_enabled(node):
        condition = node.get('Condition','').strip()
        return not condition or condition.lower() == 'true'
    if len(targets) != 1 or (root is not targets[0] and not always_enabled(root)) or not always_enabled(targets[0]):
        return 0., 'brak jednoznacznego, bezwarunkowego targetu'
    target = targets[0]
    allowed_target = {'Name','Condition','Label','BeforeTargets','AfterTargets',
                      'DependsOnTargets','Inputs','Outputs','Returns','KeepDuplicateOutputs'}
    if set(target.attrib) - allowed_target:
        return 0., 'nierozpoznany atrybut Target'
    if root is not target and target not in list(root):
        return 0., 'Target musi być bezpośrednim dzieckiem Project'
    if root is not target:
        project_elements = {'PropertyGroup','ItemGroup','ItemDefinitionGroup','Target',
                            'Choose','Import','ImportGroup','UsingTask','ProjectExtensions','Sdk'}
        if any(not isinstance(e.tag,str) or e.tag.rsplit('}',1)[-1] not in project_elements for e in root):
            return 0., 'nierozpoznany element Project'
    if any(_tag(e) in ('import', 'importgroup') for e in root.iter()):
        return 0., 'Import wymaga zewnętrznej analizy targetów'
    dependencies = [x.strip().lower() for x in target.get('DependsOnTargets', '').split(';') if x.strip()]
    available = {e.get('Name','').lower() for e in root if _tag(e) == 'target'} if root is not target else set()
    if any(dep not in available or dep == 'wypiszinfo' for dep in dependencies):
        return 0., 'nierozpoznany lub cykliczny zależny target; potrzebna ręczna analiza MSBuild'
    if root is not target and any(
        e.get('Name','').lower() in dependencies and
        any(_tag(child) == 'error' and always_enabled(child) for child in e)
        for e in root if _tag(e) == 'target'
    ):
        return 0., 'zależny target zawiera bezwarunkowy Error'
    hook = 'build' in [x.strip().lower() for x in target.get('AfterTargets', '').split(';')]
    unconditional_error = any(_tag(node) == 'error' and always_enabled(node) for node in target)
    message = False
    for node in target:
        # Bezwarunkowy Error przed komunikatem przerywa target.
        if _tag(node) == 'error' and always_enabled(node):
            break
        if (_tag(node) == 'message' and always_enabled(node)
                and node.get('Importance', '').lower() == 'high'
                and re.search(r'\$\(\s*Configuration\s*\)', node.get('Text', ''), re.I)):
            message = True
            break
    checks = [True, hook, message]
    score = sum(checks) / 3
    return (score if hook and message and not unconditional_error else min(score, .5)), f'target/hook/message={checks}, bezwarunkowy Error={unconditional_error}'


def _condition(value, config):
    if not value:
        return True
    # Obsługujemy równość i nierówność, także odwróconą kolejność operandów;
    # każda para cudzysłowów musi być zgodna (jak w rzeczywistym MSBuild).
    prop = r'''(?P<pq>['"])\s*\$\(\s*Configuration\s*\)\s*(?P=pq)'''
    literal = r'''(?P<vq>['"])\s*(?P<val>Debug|Release)\s*(?P=vq)'''
    op = r'\s*(?P<op>==|!=)\s*'
    m = re.fullmatch(r'\s*' + prop + op + literal + r'\s*',value,re.I)
    if not m:
        m = re.fullmatch(r'\s*' + literal + op + prop + r'\s*',value,re.I)
    if not m:
        return None
    equal = m.group('val').lower() == config.lower()
    return equal if m.group('op') == '==' else not equal


def msbuild_config(text, _reference=''):
    root = _xml(text)
    if root is None or not isinstance(root.tag,str) or root.tag.rsplit('}',1)[-1] != 'Project':
        return 0., 'wymagany poprawny XML Project'
    # Validate a few structural forms that real MSBuild rejects at load time.
    # This is intentionally not the MSBuild schema, and does not attempt to
    # validate arbitrary tasks, expressions or conditionally evaluated items.
    canonical = {'propertygroup':'PropertyGroup', 'itemgroup':'ItemGroup',
                 'itemdefinitiongroup':'ItemDefinitionGroup', 'target':'Target',
                 'choose':'Choose', 'when':'When', 'otherwise':'Otherwise',
                 'import':'Import', 'importgroup':'ImportGroup', 'usingtask':'UsingTask',
                 'projectextensions':'ProjectExtensions', 'sdk':'Sdk'}
    top_level = set(canonical) - {'when','otherwise'}
    if any(_tag(child) not in top_level for child in root):
        return 0., 'nierozpoznany element najwyższego poziomu Project'
    def structural_nodes(parent):
        for child in parent:
            yield child
            # ProjectExtensions contains arbitrary user-defined XML, not
            # MSBuild instructions. Only descend into structural containers.
            if _tag(child) in {'choose','when','otherwise'}:
                yield from structural_nodes(child)
    for node in structural_nodes(root):
        tag = _tag(node)
        # MSBuild element names are case-sensitive even though property names
        # are case-insensitive. Do not apply this to custom task elements.
        if tag in canonical and node.tag.rsplit('}',1)[-1] != canonical[tag]:
            return 0., 'niepoprawna wielkość liter nazwy elementu MSBuild'
        if tag == 'propertygroup' and set(node.attrib) - {'Condition','Label'}:
            return 0., 'nierozpoznany atrybut PropertyGroup'
        if tag == 'target' and set(node.attrib) - {'Name','Condition','Label','BeforeTargets',
                'AfterTargets','DependsOnTargets','Inputs','Outputs','Returns','KeepDuplicateOutputs'}:
            return 0., 'nierozpoznany atrybut Target'
    for group in root:
        if _tag(group) == 'itemgroup' and not group.get('Condition'):
            for item in group:
                if not item.get('Condition') and not any(k in item.attrib for k in ('Include','Update','Remove')):
                    return 0., 'element ItemGroup wymaga Include, Update lub Remove'
    if any(_tag(e) in ('import', 'importgroup') for e in structural_nodes(root)):
        return 0., 'Import wymaga zewnętrznej analizy; potrzebna ręczna weryfikacja MSBuild'
    # MSBuild waliduje strukturę także w nieosiągniętych gałęziach.
    # ProjectExtensions is opaque user data, not executable MSBuild markup.
    for choose in (e for e in structural_nodes(root) if _tag(e) == 'choose'):
        branches = list(choose)
        names = [_tag(branch) for branch in branches]
        if (not names.count('when') or names.count('otherwise') > 1 or
                any(name not in ('when','otherwise') for name in names) or
                ('otherwise' in names and names[-1] != 'otherwise') or
                any(not branch.get('Condition') for branch in branches if _tag(branch) == 'when') or
                any(branch.get('Condition') for branch in branches if _tag(branch) == 'otherwise')):
            return 0., 'niepoprawna struktura Choose/When/Otherwise'
    def apply(elements, config, props):
        for node in elements:
            tag = _tag(node)
            if tag == 'propertygroup':
                condition = _condition(node.get('Condition', ''), config)
                if condition is None:
                    raise ValueError('nierozpoznany warunek grupy')
                if not condition:
                    continue
                for prop in node:
                    condition = _condition(prop.get('Condition', ''), config)
                    if condition is None:
                        raise ValueError('nierozpoznany warunek właściwości')
                    if condition:
                        props[_tag(prop)] = (prop.text or '').strip()
            elif tag == 'choose':
                otherwise = None
                matched = False
                for branch in node:
                    if _tag(branch) == 'otherwise':
                        otherwise = branch
                    elif _tag(branch) == 'when':
                        if not branch.get('Condition'):
                            raise ValueError('When bez warunku')
                        condition = _condition(branch.get('Condition', ''), config)
                        if condition is None:
                            raise ValueError('nierozpoznany warunek When')
                        if condition:
                            apply(branch, config, props)
                            matched = True
                            break
                    else:
                        raise ValueError('nierozpoznana gałąź Choose')
                if not matched and otherwise is not None:
                    apply(otherwise, config, props)
            elif tag == 'import':
                # Import może zmienić właściwości i nie wolno go wykonywać
                # w rodzicu ani zgadywać jego zawartości.
                raise ValueError('Import wymaga zewnętrznej analizy')

    values = {}
    try:
        for config in ('Debug', 'Release'):
            props = {}
            apply(root, config, props)
            values[config] = props
    except ValueError as exc:
        return 0., f'{exc}; ograniczona analiza XML, potrzebna ręczna weryfikacja MSBuild'
    debug, release = values['Debug'], values['Release']
    checks = [debug.get('optimize', '').lower() == 'false',
              bool(re.search(r'(?:^|;)\s*DEBUG\s*(?:;|$)', debug.get('defineconstants', ''), re.I)),
              release.get('optimize', '').lower() == 'true',
              release.get('debugtype', '').lower() == 'none']
    score = sum(checks) / len(checks)
    return (score if all(checks) else min(score,.5)), f'Debug Optimize/DEBUG, Release Optimize/DebugType={checks}'


def dotnet_cli(text, _reference=''):
    from localbench.util import extract_code
    body = extract_code(text or '', ('bash', 'sh', 'shell')) or (text or '')
    lines = [s.strip() for s in body.splitlines() if s.strip() and not s.lstrip().startswith('#')]
    if len(lines) != 4:
        return 0., 'wymagane dokładnie cztery linie dotnet'
    try:
        commands = [shlex.split(s) for s in lines]
    except ValueError:
        return 0., 'błąd cytowania'
    # Obsługiwany jawny projekt; bez uruchamiania i bez udawania parsera shell.
    if any(not c or c[0] != 'dotnet' or any(x in c for x in (';', '&&', '|')) for c in commands):
        return 0., 'wymagane cztery bezpośrednie polecenia dotnet'
    a,b,c,d = commands
    app = lambda x: x in ('app', './app', 'app/app.csproj', './app/app.csproj')
    new = len(a) == 5 and a[1:3] == ['new','console'] and a[3] in ('-o','--output') and a[4] in ('app','./app')
    add = (len(b) == 7 and b[1] == 'add' and app(b[2]) and b[3:5] == ['package', 'Newtonsoft.Json']
           and b[5] in ('-v', '--version') and b[6] == '13.0.3')

    def project_and_options(args, boolean_options=()):
        # Ograniczona gramatyka: wartości opcji nie są argumentem projektu.
        options = {'-c':'configuration', '--configuration':'configuration',
                   '-o':'output', '--output':'output', '-f':'framework', '--framework':'framework',
                   '-r':'runtime', '--runtime':'runtime', '-v':'verbosity', '--verbosity':'verbosity'}
        positionals, values = [], {}
        i = 0
        while i < len(args):
            token = args[i]
            if token in options:
                if i + 1 >= len(args) or options[token] in values:
                    return None, None
                values[options[token]] = args[i+1]
                i += 2
            elif token in boolean_options:
                i += 1
            elif token.startswith('-'):
                return None, None
            else:
                positionals.append(token)
                i += 1
        return positionals, values

    bp, bo = project_and_options(c[2:], ('--no-restore', '--no-incremental')) if c[1:2] == ['build'] else (None, None)
    tp, _ = project_and_options(d[2:], ('--no-restore', '--no-build')) if d[1:2] == ['test'] else (None, None)
    build = bp is not None and len(bp) == 1 and app(bp[0]) and bo.get('configuration', '').lower() == 'release'
    test = tp is not None and len(tp) == 1 and app(tp[0])
    checks = [new,add,build,test]
    score = sum(checks)/4
    return (score if all(checks) else min(score,.5)), f'new/add/build/test={checks}; ograniczona gramatyka CLI'


def attach(tasks):
    from localbench.tasks._internal.shard07_references import REFERENCES, PROMPTS
    from localbench.tasks._internal import shard07_shell as shell
    from localbench.tasks._internal import shard07_js_text as js_text
    from localbench.tasks._internal import shard07_probability as prob
    from localbench.tasks._internal import shard07_cloud as cloud
    from localbench.tasks._internal.shard07_domain import RUBRICS
    by_key = {t.key: t for t in tasks}
    for key, reference in REFERENCES.items():
        by_key[key].solution = reference
        by_key[key].expect = reference
    for key, prompt in PROMPTS.items():
        by_key[key].prompt = prompt
    by_key['linux-xargs'].solution = by_key['linux-xargs'].expect = (
        "Nazwy ze spacjami i nowymi liniami są dzielone przez xargs, a ls źle nadaje się do liczenia nazw; pusty glob może dać błąd. "
        "Bezpieczne zamienniki: `find . -type f -name '*.txt' -exec rm -- {} +`; "
        "`find . -maxdepth 1 -name '*.log' -type f -printf x | wc -c`.")
    by_key['js-closure'].solution = by_key['js-closure'].expect = 'Wypisze 3, 3, 3, ponieważ var jest wspólną zmienną; z let każda iteracja ma osobne wiązanie.\n```js\nfor (let i=0; i<3; i++) setTimeout(() => console.log(i), 0);\n```'
    by_key['linux-ps-stdout'].solution = by_key['linux-ps-stdout'].expect = '> : nadpisuje plik.\n>>: dopisuje do pliku.\n2>: przekierowuje stderr.\n2>&1: kieruje stderr tam, gdzie obecnie stdout.\n$?: kod wyjścia ostatniego polecenia.'
    by_key['msbuild-config'].prompt = ("W `.csproj` ustaw w konfiguracji Debug symbol `DEBUG` i `<Optimize>false</Optimize>`, a w Release `<Optimize>true</Optimize>` oraz wyłącz generowanie plików PDB (`DebugType=none`). Użyj warunków dla `$(Configuration)`. Zwróć plik w ```xml.")
    by_key['msbuild-target'].solution = by_key['msbuild-target'].expect = '<Project><Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" Text="Konfiguracja: $(Configuration)" /></Target></Project>'
    by_key['linux-systemd'].solution = by_key['linux-systemd'].expect = '[Unit]\nDescription=Moja aplikacja\n[Service]\nExecStart=/opt/app/serwer --port 8080\nUser=app\nRestart=on-failure\nMemoryMax=512M\n[Install]\nWantedBy=multi-user.target'
    for key, evaluator in {'aws-cli-s3':cloud.s3_cli, 'aws-cli-cloudwatch':cloud.cloudwatch, 'aws-lambda-limit':cloud.lambda_limit, 'prob-u-oczekiwanie-warunkowe':prob.conditional, 'prob-v-korelacja-trzech-zmiennych':prob.covariance, 'prob-v-wariancja-iloczynu':prob.product, 'js-closure':js_text.closure, 'js-async-await':js_text.async_order, 'js-nullish':js_text.nullish, 'js-json-clone':js_text.clone, 'linux-xargs':shell.xargs, 'linux-chmod':shell.chmod, 'linux-procesy':shell.signals, 'linux-ps-stdout':shell.redirects, 'linux-potok':shell.top_ip, 'linux-grep-rygory':shell.grep_context, 'linux-grep-c':shell.grep_count, 'linux-awk-sum':shell.awk_sum, 'linux-systemd':shell.systemd, 'msbuild-config':msbuild_config, 'msbuild-target':msbuild_target,
                           'msbuild-dotnet-cli':dotnet_cli}.items():
        by_key[key].evaluator = evaluator
    by_key['js-pulapka-parseint'].evaluator = js_text.parseint(by_key['js-pulapka-parseint'].evaluator)
    by_key['js-v-null-a-undefined'].evaluator = js_text.equality(by_key['js-v-null-a-undefined'].evaluator)
    for key, evaluator in RUBRICS.items():
        by_key[key].evaluator = evaluator
    by_key['msbuild-dotnet-cli'].solution = by_key['msbuild-dotnet-cli'].expect = (
        'dotnet new console -o app\n'
        'dotnet add app package Newtonsoft.Json --version 13.0.3\n'
        'dotnet build app -c Release\n'
        'dotnet test app')
    # Odrzucamy dokładne powtórzenie samego promptu. To nie rozwiązuje
    # problemu parafraz ani promptu z doklejonym bełkotem.
    for key in ('js-async-await', 'msbuild-directory-build', 'nuget-h-transitive-a-pin',
                'aws-v-sqs-widocznosc', 'aws-h-budzet-vs-blokada', 'nhibernate-h-sesja-a-lazy'):
        task = by_key[key]
        base, prompt = task.evaluator, task.prompt
        def no_echo(text, reference='', base=base, prompt=prompt):
            if ' '.join((text or '').split()) == ' '.join(prompt.split()):
                return 0., 'samo powtórzenie pytania'
            return base(text, reference)
        task.evaluator = no_echo
