"""P5 — podział testów: jeden plik na funkcję/metodę testową.

Konwencja (decyzje P5, jak przy zadaniach):
  test_NNNN_<nazwa_bez_prefiksu_test_>.py  (NNNN globalne wg kolejności kolekcji pytest)
  parametryzation zostaje wewnątrz pliku
  helpery/stałe/fixtures modułu KOPIUJEMY do każdego pliku (verbatim, AST)
  conftest.py zostaje wspólny; replay_fixtures.py zostaje współdzielony
  stary plik testowy jest usuwany po wygenerowaniu

Uruchomienie:
  PYTHONPATH=. .venv/bin/python tools/split_tests.py           # dry-run (statystyki)
  PYTHONPATH=. .venv/bin/python tools/split_tests.py --apply   # zapis + kasowanie oryginałów
"""
from __future__ import annotations

import ast
import collections
import hashlib
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path('tests')
APPLY = '--apply' in sys.argv
KEEP_FILES = {'conftest.py', 'replay_fixtures.py'}   # zostają współdzielone

# ---------------------------------------------------------------- zbieranie
def iter_test_modules():
    for p in sorted(ROOT.rglob('*.py')):
        if '__pycache__' in p.parts:
            continue
        if p.name in KEEP_FILES:
            continue
        if p.name.startswith('test_') and p.name.endswith('.py'):
            yield p

TEST_MODULES = list(iter_test_modules())
INDEX: dict[pathlib.Path, tuple[str, ast.Module, pathlib.Path]] = {}
STEM_TO_PATH: dict[str, pathlib.Path] = {}
for p in TEST_MODULES:
    src = p.read_text(encoding='utf-8')
    INDEX[p] = (src, ast.parse(src), p)
    STEM_TO_PATH[p.stem] = p

def relpath(p: pathlib.Path) -> pathlib.Path:
    return p

def used_names(node):
    out = set()
    for n in ast.walk(node):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load):
            out.add(n.id)
    return out

def all_arg_names(func) -> set[str]:
    a = func.args
    names = {x.arg for x in a.posonlyargs + a.args + a.kwonlyargs}
    for x in (a.vararg, a.kwarg):
        if x:
            names.add(x.arg)
    return names

def module_level_defs(tree: ast.Module) -> dict[str, list[ast.stmt]]:
    defs: dict[str, list[ast.stmt]] = collections.defaultdict(list)
    for stmt in tree.body:
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            defs[stmt.name].append(stmt)
        elif isinstance(stmt, ast.Assign):
            for t in stmt.targets:
                for n in ast.walk(t):
                    if isinstance(n, ast.Name):
                        defs[n.id].append(stmt)
        elif isinstance(stmt, (ast.AnnAssign, ast.AugAssign)) and isinstance(stmt.target, ast.Name):
            defs[stmt.target.id].append(stmt)
    return dict(defs)

def import_bindings(tree: ast.Module) -> dict[str, tuple[str, str | None, int, str]]:
    """bind -> (module, orig, level, bind)."""
    out = {}
    for stmt in tree.body:
        if isinstance(stmt, ast.ImportFrom):
            for a in stmt.names:
                bind = a.asname or a.name
                out[bind] = (stmt.module or '', a.name, stmt.level, bind)
        elif isinstance(stmt, ast.Import):
            for a in stmt.names:
                bind = a.asname or a.name.split('.')[0]
                out[bind] = (a.name, None, 0, bind)
    return out

def own_effectful_statements(tree: ast.Module) -> list[ast.stmt]:
    """Instrukcje modułowe o efektach ubocznych (nie defs/imports/docstring) — np. spec.loader.exec_module."""
    out = []
    for stmt in tree.body:
        if isinstance(stmt, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef,
                             ast.ClassDef, ast.Assign, ast.AnnAssign, ast.AugAssign)):
            continue
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant):
            continue
        out.append(stmt)
    return out

def node_segment(src: str, node) -> str:
    """Segment źródłowy z dekoratorami (get_source_segment ucina je w 3.8+)."""
    start = node.lineno
    for d in getattr(node, 'decorator_list', ()):
        start = min(start, d.lineno)
    lines = src.splitlines(keepends=True)
    return ''.join(lines[start - 1:node.end_lineno])

BUILTINS = set(dir(__builtins__)) | {'__name__', '__file__', '__doc__', '__path__'}
STDLIB = set(getattr(sys, 'stdlib_module_names', set()))

def is_test_func(node) -> bool:
    return isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith('test_')

def stmt_names(stmt) -> list[str]:
    if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        return [stmt.name]
    if isinstance(stmt, ast.Assign):
        return [n.id for t in stmt.targets for n in ast.walk(t) if isinstance(n, ast.Name)]
    if isinstance(stmt, (ast.AnnAssign, ast.AugAssign)) and isinstance(stmt.target, ast.Name):
        return [stmt.target.id]
    return []

# ---------------------------------------------------------------- porządek kolekcji
def collection_order() -> list[tuple[str, str]]:
    out = subprocess.run([sys.executable, '-m', 'pytest', '--collect-only', '-q'],
                         capture_output=True, text=True, cwd='.')
    items = []
    for line in out.stdout.splitlines():
        line = line.strip()
        if '::' not in line:
            continue
        path, rest = line.split('::', 1)
        items.append((path, rest))
    seen = list(dict.fromkeys(items))
    return seen

ORDER = collection_order()
seen_files = []
for f, _ in ORDER:
    if f not in seen_files:
        seen_files.append(f)

entries = []   # dict(n, path, func, class_) — UNIKALNE (plik, test), kolejność kolekcji
seen_pairs = set()
for f, rest in ORDER:
    rest = rest.split('[', 1)[0]
    if '::' in rest:
        class_name, method = rest.split('::', 1)
        key = (f, class_name, method)
        if key in seen_pairs:
            continue
        seen_pairs.add(key)
        entries.append(dict(n=len(entries) + 1, path=pathlib.Path(f), func=method, class_=class_name))
    else:
        key = (f, '::', rest)
        if key in seen_pairs:
            continue
        seen_pairs.add(key)
        entries.append(dict(n=len(entries) + 1, path=pathlib.Path(f), func=rest, class_=None))
# Moduły pominięte przy kolekcji (np. module-level pytest.importorskip) — AST
# jest źródłem prawdy: ich testy też dostają osobne pliki (NNNN dokłada się na końcu).
collected_owners = {e['path'] for e in entries}
n_forced = 0
for p in TEST_MODULES:
    if p in collected_owners:
        continue
    src, tree, _ = INDEX[p]
    for stmt in tree.body:
        if is_test_func(stmt):
            entries.append(dict(n=len(entries) + 1, path=p, func=stmt.name, class_=None))
            n_forced += 1
        elif isinstance(stmt, ast.ClassDef):
            for mth in stmt.body:
                if is_test_func(mth):
                    entries.append(dict(n=len(entries) + 1, path=p, func=mth.name, class_=stmt.name))
                    n_forced += 1
if n_forced:
    print(f'z wymuszenia (moduły niewidoczne dla kolekcji, np. importorskip): {n_forced}')
print(f'zebrano pozycji: {len(ORDER)}, unikalnych (plik, test): {len(entries)}')

# ---------------------------------------------------------------- analiza zależności
class Ctx:
    def __init__(self, owner: pathlib.Path):
        self.owner = owner
        self.src, self.tree, _ = INDEX[owner]
        self.defs = module_level_defs(self.tree)
        self.binds = import_bindings(self.tree)

_CTX_CACHE: dict[pathlib.Path, Ctx] = {}

def ctx_of(path: pathlib.Path) -> Ctx:
    if path not in _CTX_CACHE:
        _CTX_CACHE[path] = Ctx(path)
    return _CTX_CACHE[path]

def sanitize(name: str) -> str:
    return re.sub(r'[^A-Za-z0-9_]+', '_', name)

def eff_and_pytestmark(tree: ast.Module):
    out = list(own_effectful_statements(tree))
    extra_seeds = set()
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign) and any(
                isinstance(n, ast.Name) and n.id == 'pytestmark'
                for t in stmt.targets for n in ast.walk(t)):
            out.append(stmt)
            extra_seeds |= used_names(stmt)
    return out, extra_seeds

def analyze(owner: pathlib.Path, target_stmt):
    """Zwraca (copies, keep_imports, effectful). copies: (origin, lineno, col, seg, names)."""
    effectful, pytestmark_seeds = eff_and_pytestmark(ctx_of(owner).tree)
    seeds = used_names(target_stmt) | pytestmark_seeds
    for s in effectful:
        seeds |= used_names(s)
    if is_test_func(target_stmt):
        seeds |= all_arg_names(target_stmt)

    copies = []          # (origin, lineno, col, seg, names)
    keep = []            # (base, orig, bind, level)
    unresolved = collections.Counter()
    queue = [(n, owner) for n in sorted(seeds)]
    seen = set()
    while queue:
        name, cur = queue.pop(0)
        if (name, cur) in seen:
            continue
        seen.add((name, cur))
        if name in BUILTINS:
            continue
        c = ctx_of(cur)
        deps = c.defs.get(name)
        if deps:
            for d in deps:
                key = (cur, d.lineno, d.col_offset)
                if any(cp[:3] == key for cp in copies):
                    continue
                copies.append((cur, d.lineno, d.col_offset,
                               node_segment(c.src, d), stmt_names(d)))
                for n2 in used_names(d):
                    queue.append((n2, cur))
            continue
        binds = c.binds
        if name in binds:
            base, orig, level, bind = binds[name]
            if level:
                keep.append((base, orig, bind, level))
                continue
            root = base.split('.')[0]
            other = STEM_TO_PATH.get(root) or STEM_TO_PATH.get(base)
            if other is not None and other != cur:
                real = orig or name
                oc = ctx_of(other)
                odeps = oc.defs.get(real)
                if odeps:
                    for d in odeps:
                        key = (other, d.lineno, d.col_offset)
                        if any(cp[:3] == key for cp in copies):
                            continue
                        copies.append((other, d.lineno, d.col_offset,
                                       node_segment(oc.src, d), stmt_names(d)))
                        for n2 in used_names(d):
                            queue.append((n2, other))
                    continue
            keep.append((base, orig, bind, level))
            continue
        unresolved[(cur.name, name)] += 1

    # uporządkuj: kopie zewnętrzne przed własnymi, w obrębie modułu po linii źródłowej
    copies.sort(key=lambda cp: (0 if cp[0] != owner else 1, cp[0].stem, cp[1], cp[2]))
    return copies, keep, effectful, unresolved

def import_lines(keep) -> list[str]:
    grouped = collections.OrderedDict()
    for base, orig, bind, level in keep:
        grouped.setdefault((base, level), []).append((orig, bind))
    lines = []
    for (base, level), items in grouped.items():
        seen_items = list(dict.fromkeys(items))
        if not level and len({o for o, _ in seen_items}) == len(seen_items) and all(o is not None and b == o for o, b in seen_items):
            # wszystkie to proste `from X import y` bez aliasów — sektory per base
            parts = ', '.join(o for o, _ in seen_items)
            lines.append(f'from {base} import {parts}')
            continue
        parts = []
        for orig, bind in seen_items:
            if orig is None:
                root = base.split('.')[0]
                lines.append(f'import {base}' + (f' as {bind}' if bind != root else ''))
                continue
            parts.append(orig if bind == orig else f'{orig} as {bind}')
        if parts:
            dots = '.' * level if level else ''
            lines.append(f'from {dots}{base} import {", ".join(parts)}')
    return lines

# ---------------------------------------------------------------- generowanie
STDLIB_USED = ['re', 'json', 'math', 'sys', 'os', 'hashlib', 'collections', 'itertools',
               'functools', 'datetime', 'time', 'random', 'secrets', 'shlex', 'subprocess',
               'pathlib', 'configparser', 'threading', 'textwrap', 'enum', 'io', 'copy',
               'unittest', 'queue', 'http', 'types', 'tempfile', 'base64', 'unicodedata']

def _strip_test(name: str) -> str:
    return name[len('test_'):] if name.startswith('test_') else name

def new_fname(e) -> str:
    fname = f'test_{e["n"]:04d}_'
    if e['class_']:
        fname += sanitize(e['class_']) + '_'
    fname += _strip_test(sanitize(e['func'])) + '.py'
    return fname

def build_file_from_verbatim(owner, fname, src, target_verbatim, copies, keep, effectful):
    origin = pathlib.Path(relpath(owner))
    copy_blob = '\n'.join(cp[3] for cp in copies if cp[3])
    keep_names = {bind for _, _, bind, _ in keep}
    toolchain = pathlib.Path(owner).name == 'test_narzedzia.py'
    future = 'from __future__ import annotations' if 'from __future__ import annotations' in src else None
    body = []
    body.append(f'"""{fname[:-3]} — wyodrębnione z {origin} (podział P5: jeden test = jeden plik).')
    body.append('')
    body.append('Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.')
    body.append('"""')
    if future:
        body.append(future)
    body.append('')
    lines = []
    std_blob = copy_blob + '\n' + target_verbatim
    for mod in STDLIB_USED:
        if re.search(r'\b' + mod + r'\.', std_blob) and mod not in keep_names:
            lines.append(f'import {mod}')
    if re.search(r'\bpytest\.', std_blob) and 'pytest' not in keep_names:
        lines.append('import pytest')
    lines.extend(import_lines(keep))
    if toolchain and not any(l == 'import pytest' for l in lines):
        lines.append('import pytest')
    body.extend(lines)
    if toolchain:
        body.append('pytestmark = pytest.mark.toolchain')
    body.append('')
    blocks = [(cp[1], cp[2], cp[3]) for cp in copies]
    for stmt in effectful:
        blocks.append((stmt.lineno, stmt.col_offset, node_segment(ctx_of(owner).src, stmt)))
    uniq = {}
    for ln, col, seg in blocks:
        uniq[(ln, col)] = seg
    for ln in sorted(uniq):
        body.append(uniq[ln])
        body.append('')
    body.append(target_verbatim)
    body.append('')
    return '\n'.join(body)

def build_file(e, target_stmt, copies, keep, effectful, src):
    fname = new_fname(e)
    verbatim = node_segment(src, target_stmt)
    return fname, build_file_from_verbatim(e['path'], fname, src, verbatim, copies, keep, effectful)

    copy_blob = '\n'.join(cp[3] for cp in copies if cp[3])
    keep_names = {bind for _, _, bind, _ in keep}
    future = 'from __future__ import annotations' if 'from __future__ import annotations' in src else None

    body = []
    origin = pathlib.Path(relpath(e['path']))
    body.append(f'"""{e["func"]} — wyodrębnione z {origin} (podział P5: jeden test = jeden plik).')
    body.append('')
    body.append('Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.')
    body.append('"""')
    if future:
        body.append(future)
    body.append('')
    # importy
    lines = []
    # stdlib dodatki potrzebne przez kopie (np. `re` w skopiowanym helperze)
    std_blob = copy_blob + '\n' + node_segment(src, target_stmt)
    for mod in STDLIB_USED:
        if re.search(r'\b' + mod + r'\.', std_blob) and mod not in keep_names:
            lines.append(f'import {mod}')
    if re.search(r'\bpytest\.', std_blob) and 'pytest' not in keep_names:
        lines.append('import pytest')
    lines.extend(import_lines(keep))
    body.extend(lines)
    body.append('')
    # kopie (wybrane, w kolejności źródłowej) + effectful (interleaved po linii)
    blocks = [(cp[1], cp[2], cp[3]) for cp in copies]
    for s in effectful:
        blocks.append((s.lineno, s.col_offset, node_segment(ctx_of(e['path']).src, s)))
    # deduplikacja effectful vs copies (pytestmark może być już skopiowany jako Assign)
    uniq = {}
    for ln, col, seg in blocks:
        uniq[(ln, col)] = seg
    for ln in sorted(uniq):
        body.append(uniq[ln])
        body.append('')
    # test (verbatim)
    body.append(node_segment(src, target_stmt))
    body.append('')
    return fname, '\n'.join(body)

# ---------------------------------------------------------------- filtrowanie klasy (unittest)
def filtered_class(src: str, classnode: ast.ClassDef, method_name: str):
    lines = src.splitlines(keepends=True)

    def block(node) -> str:
        start = node.lineno
        for d in getattr(node, 'decorator_list', ()):
            start = min(start, d.lineno)
        return ''.join(lines[start - 1:node.end_lineno])

    header_start = min([d.lineno for d in classnode.decorator_list] + [classnode.lineno])
    header_end = classnode.body[0].lineno - 1
    parts = [''.join(lines[header_start - 1:header_end])]
    for stmt in classnode.body:
        keep = True
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef)) and stmt.name.startswith('test_'):
            keep = stmt.name == method_name
        if keep:
            parts.append(block(stmt))
    text = '\n'.join(part.rstrip('\n') for part in parts)
    return text + '\n'

# ---------------------------------------------------------------- main
FORCE_ONLY = '--force-only' in sys.argv
plan_entries = entries
if FORCE_ONLY:
    import json as _json
    collected_n = sum(1 for _ in ORDER)
    # wymuszone wpisy to te wynikające z modułów bez pozycji w kolekcji
    owners_from_collection = {pathlib.Path(f) for f, _ in ORDER}
    plan_entries = [e for e in entries if e['path'] not in owners_from_collection]
    print(f'--force-only: plan ograniczony do {len(plan_entries)} wymuszonych plików')

plan = []
all_unresolved = collections.Counter()
for e in plan_entries:
    p = e['path']
    if p not in INDEX:
        print('POMINIĘTO (nie test_*.py lub keep):', p)
        continue
    src, tree, _ = INDEX[p]
    if e['class_']:
        stmt = next((s for s in tree.body if isinstance(s, ast.ClassDef) and s.name == e['class_']), None)
        if stmt is None:
            print('BRAK klasy', e['class_'], 'w', p)
            continue
        class_src = filtered_class(src, stmt, e['func'])
        # analiza na przefiltrowanej klasie (verbatim segment to dokładnie to, co nasi użytkownicy widzą)
        class_stmt = ast.parse(class_src).body[0]
        copies, keep, effectful, unresolved = analyze(p, class_stmt)
        fname = new_fname(e)
        content = build_file_from_verbatim(p, fname, src, class_src, copies, keep, effectful)
        plan.append((p, fname, content))
        all_unresolved.update(unresolved)
        continue
    stmt = next((s for s in tree.body if is_test_func(s) and s.name == e['func']), None)
    if stmt is None:
        print('BRAK funkcji', e['func'], 'w', p)
        continue
    copies, keep, effectful, unresolved = analyze(p, stmt)
    fname, content = build_file(e, stmt, copies, keep, effectful, src)
    plan.append((p, fname, content))
    all_unresolved.update(unresolved)

print(f'plan: {len(plan)} plików')
if all_unresolved:
    print('NIEROZWIĄZANE NAZWY (do przejrzenia):')
    for (mod, name), c in sorted(all_unresolved.items()):
        print(f'  {mod}: {name} ×{c}')

if not APPLY:
    sample = next((a for a in sys.argv if a.startswith('--sample=')), None)
    filt = None
    if sample:
        filt = sample.split('=', 1)[1]
    shown = 0
    for p, f, c in plan:
        if filt is None:
            if shown >= 3:
                break
        elif filt not in str(p):
            continue
        if shown >= 2:
            break
        print('=' * 80)
        print(p, '->', f)
        print(c[:3000])
        shown += 1
    sys.exit(0)

def rewrite_replay_fixture():
    fx = pathlib.Path('JSONdata/test_data/replay63-index.json')
    if not fx.is_file():
        print('replay63-index.json — brak, pomijam')
        return
    raw = fx.read_text(encoding='utf-8')
    data = json.loads(raw)
    mapping = {}
    for e in entries:
        old_file = str(e['path']).replace('\\', '/')
        new_path = str(pathlib.Path(e['path']).parent / new_fname(e)).replace('\\', '/')
        mapping[(old_file, e['class_'], e['func'])] = new_path
    missing = []
    for row in data['rows']:
        for key in ('test', 'runtime_test'):
            v = row.get(key)
            if not v:
                continue
            parts = v.split('::')
            old_file = parts[0]
            if len(parts) == 2:
                cls, func = None, parts[1]
            elif len(parts) == 3:
                cls, func = parts[1], parts[2]
            else:
                missing.append(v)
                continue
            newp = mapping.get((old_file, cls, func))
            if newp is None:
                # może już przepisane na nowy format — odpuść, jeśli plik istnieje i ma funkcję
                if pathlib.Path(old_file).is_file():
                    content_new = pathlib.Path(old_file).read_text(encoding='utf-8')
                    if f'def {func}(' in content_new:
                        continue
                missing.append(v)
                continue
            row[key] = newp + v[len(old_file):]
    if missing:
        print('NIE ZNALEZIONO w planie (replay63-index.json NIE zmieniono):')
        for v in missing:
            print('  ', v)
        sys.exit(1)
    out = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if out != raw:
        fx.write_text(out, encoding='utf-8')
        print('replay63-index.json — zaktualizowano nodeid (test/runtime_test)')
    else:
        print('replay63-index.json — bez zmian')

import json

for p, fname, content in plan:
    (p.parent / fname).write_text(content, encoding='utf-8')
print('zapisano', len(plan), 'plików testów')
rewrite_replay_fixture()
usuniete = 0
for p in sorted({e['path'] for e in plan_entries}):
    if p in INDEX:
        p.unlink()
        usuniete += 1
print('usunięto', usuniete, 'oryginalnych modułów testowych')
