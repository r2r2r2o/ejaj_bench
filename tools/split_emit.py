"""P3 emitter — generuje pliki per zadanie (NNNN_<key>_<L>.py), _modules.py,
przepisuje __init__.py, usuwa moduły źródłowe, przepinarza _internal.
Uruchomienie: PYTHONPATH=. .venv/bin/python tools/split_emit.py [--apply]
"""
from __future__ import annotations
import ast
import collections
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path('localbench/tasks')
APPLY = '--apply' in sys.argv
CATEGORIES = ['cloud', 'code', 'core', 'data', 'dotnet', 'ds', 'lang', 'llm', 'logic', 'math', 'native', 'shell', 'web']

import importlib
split = importlib.import_module('tools.split_tasks')
INDEX = split.INDEX
TASK_MODULE_NAMES = split.TASK_MODULE_NAMES
find_task_elements = split.find_task_elements
task_key_of = split.task_key_of
transitive_deps = split.transitive_deps
module_level_defs = split.module_level_defs
import_bindings = split.import_bindings
stmt_names = split.stmt_names
collect_used_names = split.collect_used_names

from localbench.tasks import TASKS, level_letter
from localbench.tasks import LEVELS

ORDER = [t.key for t in TASKS]
TASK_BY_KEY = {t.key: t for t in TASKS}

# mapa klucz -> (modname, element, modsrc)
KEY_INDEX = {}
forcings = {}
for modname, (p, src, tree) in INDEX.items():
    for e, kind in find_task_elements(tree):
        k = task_key_of(e)
        if k is not None:
            KEY_INDEX.setdefault(k, (modname, e, kind))

def element_of(key):
    m, e = KEY_INDEX[key]
    return m, e, INDEX[m][1]

BUILTINS = set(dir(__builtins__)) | {'__name__', '__file__'}
MODULE_FILES: dict[str, pathlib.Path] = {}   # modname -> path
for modname, (p, _, _) in INDEX.items():
    MODULE_FILES[modname] = p

def level_letter_of(task):
    return level_letter(task.level)

def title_of(task):
    t = (task.title or task.key).replace('\n', ' ').strip()
    t = t.replace('"""', '""')
    return t

def sanitize_filename(s):
    return s.replace('/', '_')

def indent_block(seg, base_col, pad=4):
    # WAŻNE: tylko pierwszy wiersz jest dosuwany; wiersze kontynuacji pozostają
    # BAJTOWO IDENTYCZNE — wcięcia w nich mogą być treścią stringów trójcudzysłowowych.
    lines = seg.split('\n')
    return (' ' * pad + lines[0]) + ('\n' + '\n'.join(lines[1:]) if len(lines) > 1 else '')

lazy_pat = re.compile(r'(?m)^([ \t]+)from (localbench\.tasks\.[A-Za-z_.]+|\.\.[A-Za-z_.]*|\.[A-Za-z_][A-Za-z0-9_.]*) import ([^\n]+)$')

def scrub_lazy_imports(text):
    """Usuń LENIVE importy z modułów zadań (kopiowane byłyby zepsute). Zwraca (text, [(mod, name), ...])."""
    needed = []
    def repl(m):
        indent, base, imported = m.group(1), m.group(2), m.group(3)
        mod = None
        if base.startswith('localbench.tasks.'):
            cand = base[len('localbench.tasks.'):]
            if cand in TASK_MODULE_NAMES:
                mod = cand
        elif base.startswith('.'):
            pkg = base.strip('.')
            if pkg in TASK_MODULE_NAMES:
                mod = pkg
        if mod:
            for part in imported.split(','):
                part = part.strip()
                if not part:
                    continue
                nm = part.split(' as ')[0].strip()
                if nm != '*':
                    needed.append((mod, nm))
            return ''
        return m.group(0)
    return lazy_pat.sub(repl, text), needed

report = {'files': 0, 'copies': 0, 'unknown': collections.Counter(), 'imports': collections.Counter()}
planned = []   # (nnnn, cat, fname, content)

for nnn, key in enumerate(ORDER, 1):
    modname, element, kind = KEY_INDEX[key]
    src = INDEX[modname][1]
    p, msrc, tree = INDEX[modname]
    cat = modname.split('.')[0]
    task = TASK_BY_KEY[key]
    letter = level_letter_of(task)
    fname = f'{nnn:04d}_{sanitize_filename(key)}_{letter}.py'
    deps, keep_imports = transitive_deps(element, modname)
    # klucz: (modname, nazwa) dep — utrzymywać oryginalną kolejność wg pliku źródłowego
    used = collect_used_names([element])
    copied_names = set()
    copy_blocks = []
    lazy_needed = []
    for (m, stmt) in deps:
        names = stmt_names(stmt)
        copied_names.update(names)
    elem_src = ast.get_source_segment(src, element)
    elem_src, ln = scrub_lazy_imports(elem_src)
    lazy_needed.extend(ln)
    copy_blocks = []
    for (m, stmt) in deps:
        src_m = INDEX[m][1]
        blk = ast.get_source_segment(src_m, stmt)
        blk, ln = scrub_lazy_imports(blk)
        lazy_needed.extend(ln)
        copy_blocks.append((INDEX[m][0], stmt.lineno, blk, stmt_names(stmt)))
    # LENIVE importy z modułów zadań → kopie na poziomie modułu
    seen_lazy = set()
    extra = []
    for mod, nm in lazy_needed:
        if (mod, nm) in seen_lazy:
            continue
        seen_lazy.add((mod, nm))
        if nm in copied_names or nm in BUILTINS:
            continue
        defs = module_level_defs(INDEX[mod][2])
        if nm in defs:
            stmt = defs[nm]
            blk = ast.get_source_segment(INDEX[mod][1], stmt)
            blk2, ln2 = scrub_lazy_imports(blk)
            lazy_needed.extend(ln2)
            copied_names.add(nm)
            extra.append((INDEX[mod][0], stmt.lineno, blk2, stmt_names(stmt)))
    copy_blocks.extend(extra)
    copy_blocks.sort(key=lambda x: (str(x[0]), x[1]))
    # nazwy użyte do importów = used(element po scrubie) ∪ used(kopie) − skopiowane − builtins
    try:
        used = collect_used_names([ast.parse(elem_src)])
    except SyntaxError:
        used = collect_used_names([element])
    all_used = set(used)
    for (_, _, block, _) in copy_blocks:
        all_used |= collect_used_names([ast.parse(block)]) if False else set()
    # prościej: used name po kopiach zbierz AST-owo
    for (_, _, block, _) in copy_blocks:
        try:
            all_used |= collect_used_names([ast.parse(block)])
        except SyntaxError:
            all_used |= set(re.findall(r'\b[A-Za-z_][A-Za-z0-9_]*\b', block))
    needed = all_used - copied_names - BUILTINS - {'Task', 'register', '_T'}
    # importy: z oryginalnego modułu
    binds, _ = import_bindings(tree)
    imports_needed = []
    seen_imports = set()
    # zachowaj kolejność pierwszego wystąpienia w oryginalnym module
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            for a in node.names:
                bind = a.asname or a.name
                if bind in needed and bind not in seen_imports and bind not in copied_names:
                    base = node.module or ''
                    imports_needed.append(('from', base, bind, a.name, node.level))
                    seen_imports.add(bind)
        elif isinstance(node, ast.Import):
            for a in node.names:
                bind = a.asname or a.name.split('.')[0]
                if bind in needed and bind not in seen_imports and bind not in copied_names:
                    imports_needed.append(('import', a.name, bind, None, 0))
                    seen_imports.add(bind)
    leftover = sorted(needed - seen_imports - copied_names)
    if leftover:
        report['unknown'][modname] = leftover
    # kopie i element mogą używać stdlib-modułów (np. `re`) — upewnij się, że są importowane
    STDLIB_USED = ['re', 'json', 'math', 'sys', 'os', 'hashlib', 'collections', 'itertools',
                   'functools', 'datetime', 'time', 'random', 'secrets', 'shlex', 'subprocess',
                   'pathlib', 'configparser', 'threading', 'textwrap', 'enum', 'io', 'copy']
    blob = elem_src + '\n' + '\n'.join(b for _, _, b, _ in copy_blocks)
    std_add = []
    for mod in STDLIB_USED:
        if re.search(r'\b' + mod + r'\.', blob):
            std_add.append(f'import {mod}')
    # reconstrukcja linii importu
    grouped = collections.OrderedDict()
    for kind, base, bind, orig, level in imports_needed:
        if kind == 'from':
            if level:
                report['unknown'][modname] = [f'relative-import:{base}']
                continue
            grouped.setdefault(('from', base), []).append((bind, orig))
        else:
            grouped.setdefault(('import', base), []).append((bind, None))
    import_lines = []
    for (kind, base), items in grouped.items():
        if kind == 'from':
            parts = []
            for bind, orig in items:
                parts.append(orig if bind == orig else f'{orig} as {bind}')
            import_lines.append(f'from {base} import {", ".join(parts)}')
        else:
            for bind, _ in items:
                import_lines.append(f'import {bind}')
    # docstring
    title = title_of(task)
    doc = f'"""{key} — {title}\n\nPoziom {letter} ({LEVELS[task.level][1]}). Plik wygenerowany w podziale P3\n(jedno zadanie = jeden plik, NNNN = pozycja w rejestrze HEAD).\n"""'
    # HEAD: web/js_tasks.fill() wołał attach_solutions() — solution dla 3 kluczy
    inject_solution = task.solution if (
        modname == 'web.js_tasks' and task.solution and 'solution=' not in elem_src) else None
    # HEAD: math/hard_top.fill() ogradzał `zadania` (lokalna lista, kind='own') w ```język```
    fence_wrap = kind == 'own' and modname == 'math.hard_top'
    body = [doc, 'from __future__ import annotations', '']
    # kolejność importów: future, localbench/stdlib mix — sortuj: stdlib/3rd-party wg dot-prefixu, localbench na końcu? Prościej: zachowaj kolejność oryginalną; zduplikuj 'Task, register' z localbench.tasks na początku jeśli nie ma
    # dołóż brakujące Task/register do istniejącego importu localbench.tasks;
    # jeśli go nie ma — osobna linia na początku
    final_lines = []
    merged = False
    for line in std_add:
        if line not in import_lines:
            import_lines.append(line)
    for line in import_lines:
        if line.startswith('from localbench.tasks import '):
            merged = True
            names = line[len('from localbench.tasks import '):].split(', ')
            for need in ('Task', 'register'):
                if need not in names:
                    names.append(need)
            line = 'from localbench.tasks import ' + ', '.join(dict.fromkeys(names))
        final_lines.append(line)
    if not merged:
        final_lines.insert(0, 'from localbench.tasks import Task, register')
    body.extend(final_lines)
    body.append('')
    if copy_blocks:
        for _, _, block, names in copy_blocks:
            body.append(block)
            body.append('')
    body.append('_T: list[Task] = [')
    base_col = element.col_offset
    body.append(indent_block(elem_src, base_col, pad=4))
    body.append(']')
    body.append('')
    body.append('')
    body.append('def fill() -> None:')
    if inject_solution is not None:
        body.append('    if not _T[0].solution:')
        body.append(f'        _T[0].solution = {inject_solution!r}')
    if fence_wrap:
        body.append('    _JEZYK = {"code": "python", "c": "c", "cpp": "cpp", "sql": "sql"}')
        body.append('    for _t in _T:')
        body.append('        if _t.solution and "```" not in _t.solution:')
        body.append('            _jez = _JEZYK.get(_t.kind)')
        body.append('            if _jez:')
        body.append('                _t.solution = f"```{_jez}\\n{_t.solution}\\n```"')
    body.append('    register(_T)')
    body.append('')
    content = '\n'.join(body)
    planned.append((nnn, cat, fname, content, key))
    report['files'] += 1
    report['copies'] += len(copy_blocks)

print('zaplanowano plików:', report['files'], 'kopii:', report['copies'])
if report['unknown']:
    print('NIEZNANE NAZWY (do ręcznego przejrzenia):')
    for m, u in sorted(report['unknown'].items()):
        print(' ', m, '->', u)

if not APPLY:
    # pokaż 3 przykłady
    for nnn, cat, fname, content, key in planned[:2] + planned[700:701] + planned[-1:]:
        print('=' * 80)
        print(f'{cat}/{fname}')
        print(content[:1500])
    sys.exit(0)

# zapis
for nnn, cat, fname, content, key in planned:
    out = ROOT / cat / fname
    out.write_text(content, encoding='utf-8')
print('zapisano pliki.')

# _modules.py — jawna kolejność rejestracji (HEAD)
mods = ',\n    '.join(f'"{cat}.{fname[:-3]}"' for nnn, cat, fname, _, _ in planned)
modules_py = (
    '"""Jawna lista modułów zadań w kolejności rejestracji (HEAD).\n\n'
    'Wygenerowane w podziale P3 — jeden plik = jedno zadanie (NNNN_<klucz>_<POZIOM>.py).\n'
    'Kolejność: wymagana do zachowania kolejności TASKS (NNNN = pozycja w rejestrze HEAD).\n'
    'Bez autodiscovery: każdy wpis to dosłowna nazwa modułu.\n"""\n\n'
    'MODULES: tuple[str, ...] = (\n    ' + mods + '\n)\n'
)
(ROOT / '_modules.py').write_text(modules_py, encoding='utf-8')
print('zapisano _modules.py')


def _internal_copies():
    """Kopiuje _run_bash/_extract_script/_bash_evaluator (z shells.py) do _internal."""
    shells = INDEX['shell.shells']
    src = shells[1]; tree = shells[2]
    wanted = {}
    for stmt in tree.body:
        for n in stmt_names(stmt):
            if n in ('_run_bash', '_extract_script', '_bash_evaluator', 'BASH_HARNESS'):
                wanted[n] = stmt
    # kolejność zależności: BASH_HARNESS, _extract_script, _run_bash, _bash_evaluator
    order = ['BASH_HARNESS', '_extract_script', '_run_bash', '_bash_evaluator']
    copies = [(n, ast.get_source_segment(src, wanted[n])) for n in order if n in wanted]
    closure = set(order)
    # potrzebne nazwy z kopii (uproszczone: dołącz kw/has_num? nie — tylko modułowe elementy z shells)
    TARGETS = {
        '_internal/ext.py': ['_extract_script', '_run_bash'],
        '_internal/shard07_shell.py': ['_extract_script', '_run_bash'],
        '_internal/shard08_gh_file.py': ['_extract_script'],
        '_internal/shard08_gh_pr.py': ['_extract_script'],
        '_internal/shard08_rg.py': ['_extract_script'],
        '_internal/shard08_xargs.py': ['_extract_script'],
        '_internal/shard08_review.py': ['_bash_evaluator', '_extract_script', '_run_bash', 'BASH_HARNESS'],
    }
    task_mods = TASK_MODULE_NAMES
    for rel, names in TARGETS.items():
        fp = pathlib.Path('localbench/tasks') / rel
        text = fp.read_text(encoding='utf-8')
        # usuń importy z modułów zadań (modułowe i leniwe wewnątrz funkcji)
        text = re.sub(r'(?m)^(\s*)from localbench\.tasks\.shell\.shells import [^\n]*\n', '', text)
        text = re.sub(r'(?m)^(\s*)from \.\.tasks\.shells import [^\n]*\n', '', text)
        text = re.sub(r'(?m)^(\s*)from \.\. import shells [^\n]*\n', '', text)
        # wstaw kopie po ostatnim ex-porcie na poziomie modułu wg AST
        tree2 = ast.parse(text)
        insert_at = 0
        for node in tree2.body:
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                insert_at = max(insert_at, node.end_lineno)
        lines = text.splitlines(keepends=True)
        blocks = []
        for n in order:
            if n not in names:
                continue
            blk = dict(copies)[n]
            blocks.append('\n# ── kopia z dawnego shell/shells.py (podział P3: kopiuj, nie importuj)\n' + blk + '\n')
        text = ''.join(lines[:insert_at]) + ''.join(blocks) + ''.join(lines[insert_at:])
        # kopie używają `re` — dołóż import, jeśli brak na poziomie modułu
        if not any(l.startswith(('import re', 'import re,')) or l.rstrip() == 'import re' for l in text.splitlines()):
            tree3 = ast.parse(text)
            ins = 0
            for node in tree3.body:
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    ins = max(ins, node.end_lineno)
            ls = text.splitlines(keepends=True)
            text = ''.join(ls[:ins]) + 'import re\n' + ''.join(ls[ins:])
        fp.write_text(text, encoding='utf-8')
        print('_internal: osadzono kopie w', rel)


def rewire_internal_imports():
    # ext.py: leniwy import w sh_eval — usuń (kopie już na poziomie modułu)
    fp = pathlib.Path('localbench/tasks/_internal/ext.py')
    text = fp.read_text(encoding='utf-8')
    text = text.replace("    from ..tasks.shells import _run_bash\n", "    # _run_bash osadzony kopią na poziomie modułu (P3)\n")
    fp.write_text(text, encoding='utf-8')
    # shard08_review.py: leniwe importy wewnątrz funkcji
    fp = pathlib.Path('localbench/tasks/_internal/shard08_review.py')
    text = fp.read_text(encoding='utf-8')
    text = text.replace("    from localbench.tasks.shell.shells import _bash_evaluator\n", "    # _bash_evaluator: kopia na poziomie modułu (P3)\n")
    text = text.replace("        \n", "        ")  # leave blank harmless
    fp.write_text(text, encoding='utf-8')


def rewrite_category_inits():
    doc = {
        'core': 'rdzeń: wiedza ogólna, podstawy, inżynieria, przypadki brzegowe, adversarial, filozofia',
        'logic': 'logika, dedukcja, zagadki, rozumowanie trudne',
        'math': 'matematyka, statystyka, prawdopodobieństwo, fizyka, macierze/wektory, trudna matematyka',
        'ds': 'algorytmy i struktury danych',
        'data': 'dane (CSV/JSON/XML) i formaty',
        'code': 'kod: Python/YAML, regex, kryptografia, wiedza o programowaniu, debug, zadanie na kod',
        'shell': 'shell i narzędzia konsolowe: bash, linux, narzędzia, git',
        'web': 'JavaScript i TypeScript',
        'cloud': 'chmura i infrastruktura: AWS, GCP/Azure (mieszane), IaC/Terraform/REST',
        'dotnet': '.NET: C#, WPF/WinForms/WCF/WebForms/VB.NET, MSBuild, architektura/BI',
        'native': 'kod wykonywany natywnie: C/C++, Java/Kotlin, SQL (PGlite)',
        'lang': 'języki: polski, angielski, logo',
        'llm': 'LLM: fine-tune vs RAG, embeddingi, KV-cache, MoE',
    }
    for cat, note in doc.items():
        content = (f'"""{cat} — {note}.\n\n'
                   f'Dzielnik P3: jedno zadanie = jeden plik (NNNN_<klucz>_<POZIOM>.py).\n'
                   f'Kolejność rejestracji: localbench/tasks/_modules.py::MODULES.\n"""\n')
        (pathlib.Path('localbench/tasks') / cat / '__init__.py').write_text(content, encoding='utf-8')
    print('przepisano 13 __init__.py kategorii')


def patch_tasks_init():
    fp = pathlib.Path('localbench/tasks/__init__.py')
    src = fp.read_text(encoding='utf-8')
    start = src.index('def _load() -> None:')
    end = src.index('    keys = [t.key for t in _REGISTRY]')
    new_load = '''def _load() -> None:
    if _REGISTRY:
        return
    import importlib

    from . import _modules

    # P3: jeden plik = jedno zadanie; kolejność z MODULES (rejestr HEAD).
    for name in _modules.MODULES:
        importlib.import_module(f".{name}", __package__).fill()

    # Odpowiedzi referencyjne dla zadań, które miały tylko `expect` (patrz
    # `_internal/uzupelnienia.py`). Musi być PO wszystkich `fill()` — moduły rejestrują
    # zadania leniwie, a część dopisuje `solution` we własnym `fill()`.
    from ._internal import uzupelnienia
    uzupelnienia.attach(_REGISTRY)

    # Grupy oceny dla zadań, w których wymagania były dosłownie w treści pytania
    # (patrz `_internal/grupy_ocena.py`). Nadpisuje TYLKO `evaluator` — `expect`/
    # `solution` zostają bez zmian, więc istnieje jeden punkt prawdy o odpowiedzi.
    from ._internal import grupy_ocena
    grupy_ocena.attach(_REGISTRY)

    # Wybrane poprawki wymagają pierwszeństwa nad późnymi grupami oceny.
    from ._internal import integracja_review
    integracja_review.attach(_REGISTRY)
    from ._internal import shard07_completion
    shard07_completion.attach(_REGISTRY)

    # Shard 08: celowe pierwszeństwo nad starszymi grupami i wzorcami.
    from ._internal import shard08_review
    shard08_review.attach(_REGISTRY)

    # Strip ogrodzenia ``` dla evaluatorów parsujących cały tekst.
    from ._internal import fence_strip
    fence_strip.attach(_REGISTRY)

    # Jawne literalne requires dla zadań liczonych przez test etap28 (ostatnie).
    from ._internal import literal_requires
    literal_requires.attach(_REGISTRY)

'''
    src = src[:start] + new_load + src[end:]
    fp.write_text(src, encoding='utf-8')
    print('przepisano _load() w tasks/__init__.py')


def delete_modules():
    for modname, (p, _, _) in INDEX.items():
        p.unlink()
    print(f'usunięto {len(INDEX)} dawnych modułów zadań')


if APPLY and '--apply-full' in sys.argv:
    _internal_copies()
    rewire_internal_imports()
    rewrite_category_inits()
    patch_tasks_init()
    delete_modules()
    print('P3 zastosowane.')
