"""P3: podział zadania do własnego pliku.

NNNN_<klucz>_<LETTER>.py — NNNN = pozycja zadania w rejestrze HEAD
(zero-padded, ciągła sekwencja 0001..1786; kolejność TASKS zachowana).
LETTER = litera poziomu (B/E/M/H/V/U) wg jawnego `task.level`.

Elementy wspólne kopiowane (duplikacja, nie import) — decyzja usera.
Tryb: --apply (domyślnie dry-run z raportem).
"""
from __future__ import annotations
import ast
import collections
import importlib
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path('localbench/tasks')
CATEGORIES = {'core', 'logic', 'math', 'ds', 'data', 'code', 'shell', 'web',
              'cloud', 'dotnet', 'native', 'lang', 'llm'}
TASK_MODULES = {}   # 'core/basics' -> Path
APPLY = '--apply' in sys.argv

def module_files():
    files = []
    for cat in sorted(CATEGORIES):
        d = ROOT / cat
        for p in sorted(d.glob('*.py')):
            if p.name == '__init__.py':
                continue
            files.append(p)
    return files

FILES = module_files()
TASK_MODULE_NAMES = {str(p.relative_to(ROOT)).replace('/', '.')[:-3] for p in FILES}

def load_module_index():
    """modname -> (src, tree, statements_by_name, imports_by_name, imports_other)"""
    index = {}
    for p in FILES:
        src = p.read_text(encoding='utf-8')
        tree = ast.parse(src)
        key = str(p.relative_to(ROOT))[:-3].replace('/', '.')
        index[key] = (p, src, tree)
    return index

INDEX = load_module_index()

def stmt_names(stmt):
    names = []
    if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
        names.append(stmt.name)
    elif isinstance(stmt, ast.Assign):
        for t in stmt.targets:
            for n in ast.walk(t):
                if isinstance(n, ast.Name):
                    names.append(n.id)
    elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
        names.append(stmt.target.id)
    elif isinstance(stmt, ast.AugAssign) and isinstance(stmt.target, ast.Name):
        names.append(stmt.target.id)
    return names

def import_bindings(tree):
    """bind_name -> (module, orig_name, level) ; plus list of (bind, stmt)"""
    binds = {}
    stmts = []
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            base = node.module or ''
            for a in node.names:
                binds[a.asname or a.name] = (base, a.name, node.level)
            stmts.append(node)
        elif isinstance(node, ast.Import):
            for a in node.names:
                binds[a.asname or a.name.split('.')[0]] = (a.name, None, 0)
            stmts.append(node)
    return binds, stmts

def module_level_defs(tree):
    defs = {}
    for node in tree.body:
        for n in stmt_names(node):
            defs[n] = node
    return defs

def source_segment(src, node):
    lines = src.splitlines(keepends=True)
    return ast.get_source_segment(src, node)

def find_task_elements(tree):
    """Zwraca listę (element Task, kind) — kind='own' (zadania modułu) / 'waves' (fale)."""
    elems = []
    # modułowe _T/_WAVES
    waves_ids = set()
    for stmt in tree.body:
        tgt, val = None, None
        if isinstance(stmt, ast.AugAssign) and isinstance(stmt.target, ast.Name):
            tgt, val = stmt.target.id, stmt.value
        elif isinstance(stmt, ast.AnnAssign) and isinstance(stmt.target, ast.Name):
            tgt, val = stmt.target.id, stmt.value
        elif isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name):
            tgt, val = stmt.targets[0].id, stmt.value
        if tgt in ('_T', '_WAVES') and isinstance(val, ast.List):
            kind = 'waves' if tgt == '_WAVES' else 'own'
            for x in val.elts:
                if isinstance(x, ast.Call):
                    elems.append((x, kind))
                    if kind == 'waves':
                        waves_ids.add(id(x))
    # register(_WAVES) — fala rejestrowana z matki-list
    local_lists = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'register':
            for a in node.args:
                if isinstance(a, ast.List):
                    for x in a.elts:
                        if isinstance(x, ast.Call) and id(x) not in waves_ids:
                            elems.append((x, 'own'))
                elif isinstance(a, ast.Name):
                    if a.id in ('_T', '_WAVES'):
                        continue  # już obsłużone wyżej
                    key = a.id
                    if key not in local_lists:
                        for node2 in ast.walk(tree):
                            if isinstance(node2, ast.Assign) and any(
                                    isinstance(t, ast.Name) and t.id == key for t in node2.targets):
                                if isinstance(node2.value, ast.List):
                                    local_lists[key] = node2.value
                    if key in local_lists:
                        for x in local_lists[key].elts:
                            if isinstance(x, ast.Call):
                                elems.append((x, 'own'))
    return elems

def literal_str(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    # złączenia literałów/stałych (k= 'a' 'b')
    if isinstance(node, ast.JoinedStr):
        return None
    return None

def task_key_of(element):
    for kw in element.keywords:
        if kw.arg == 'key':
            if isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
                return kw.value.value
            return None  # nie-literał
    return None

def resolve_name(name, modname):
    """Zwraca ('def', modname, stmt) | ('import', from_module, bind) | ('builtin',) | ('unknown',)"""
    p, src, tree = INDEX[modname]
    defs = module_level_defs(tree)
    if name in defs:
        return ('def', modname, defs[name])
    binds, _ = import_bindings(tree)
    if name in binds:
        (base, orig, level) = binds[name]
        if level:  # relative import
            base = base or ''
        return ('import', (base, orig, level))
    if name in __builtins__ or name in dir(__builtins__):
        return ('builtin',)
    # modułowe nazwy jak `re`, `os` — importy
    return ('unknown',)

def collect_used_names(nodes):
    used = set()
    for node in nodes:
        for n in ast.walk(node):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load):
                used.add(n.id)
    return used

def transitive_deps(element, modname):
    """Zwraca (deps: list[(origin_mod, stmt)], imports_to_keep).

    Kolejka niesie KONTEKST modułu, w którym szukamy nazwy — kopia definicji
    z obcego modułu (np. shells.py przez tools_os) rozwiązuje swoje nazwy
    w swoim module, nie w module docelowym.
    """
    needed_stmts = collections.OrderedDict()  # (mod, name) -> (mod, stmt)
    keep_imports = []

    def binds_of(m):
        return import_bindings(INDEX[m][2])[0]

    def defs_of(m):
        return module_level_defs(INDEX[m][2])

    def push(n2, ctx):
        queue.append((n2, ctx))

    queue = [(n, modname) for n in sorted(collect_used_names([element]))]
    seen = set()
    task_mod_set = set(TASK_MODULE_NAMES)

    def target_tasks_for(base, orig, level, ctx):
        # import z modułu zadań?
        if level == 0 and (base or '').startswith('localbench.tasks.'):
            rest = base[len('localbench.tasks.'):]
            if rest in task_mod_set:
                return rest
            return None
        if level:
            pkg = ctx.split('.')[0] if '.' not in ctx else ctx.rsplit('.', 1)[0]
            rest = base or ''
            if rest in task_mod_set:
                return rest
            # import względny: ..tasks.shells albo .shells wzgl kategorii
            parts = rest.split('.')
            cand = '.'.join(parts) if parts else rest
            for prefix in ('', pkg + '.', 'shell.' if ctx.startswith('shell') else ''):
                full = prefix + cand
                if full in task_mod_set:
                    return full
        return None

    while queue:
        name, ctx = queue.pop()
        if (name, ctx) in seen:
            continue
        seen.add((name, ctx))
        defs = defs_of(ctx)
        if name in defs:
            stmt = defs[name]
            sname = stmt_names(stmt)[0] if stmt_names(stmt) else name
            sk = (ctx, sname)
            if sk not in needed_stmts:
                needed_stmts[sk] = (ctx, stmt)
                for n2 in collect_used_names([stmt]):
                    if (n2, ctx) not in seen:
                        queue.append((n2, ctx))
            continue
        binds = binds_of(ctx)
        if name in binds:
            (base, orig, level) = binds[name]
            target = target_tasks_for(base, orig, level, ctx)
            real = orig or name
            if target and real in defs_of(target):
                stmt = defs_of(target)[real]
                sk = (target, real)
                if sk not in needed_stmts:
                    needed_stmts[sk] = (target, stmt)
                    for n2 in collect_used_names([stmt]):
                        if (n2, target) not in seen:
                            queue.append((n2, target))
                continue
            # import spoza modułów zadań — zachowaj (jeśli jeszcze nie ma)
            keep_imports.append((base, orig, level))
            continue
        # nieznana — zostaw do raportu
    return list(needed_stmts.values()), keep_imports

def verbatim(p, stmt):
    src = p.read_text(encoding='utf-8')
    return ast.get_source_segment(src, stmt)

def main():
    from localbench.tasks import TASKS
    order = [t.key for t in TASKS]
    print(f'TASKS w rejestrze: {len(order)}')
    # elementy zadań per moduł
    key_index = {}
    for modname in INDEX:
        p, src, tree = INDEX[modname]
        for e, kind in find_task_elements(tree):
            k = task_key_of(e)
            if k is not None:
                key_index.setdefault(k, (modname, e, kind))
    per_mod = {}
    problems = []
    for key in order:
        found = key_index.get(key)
        if not found:
            problems.append(('brak-elementu', key))
            continue
        per_mod.setdefault(found[0], []).append((key, found[1]))
    total_elems = sum(len(v) for v in per_mod.values())
    print('elementów znalezionych:', total_elems)
    if problems:
        print('PROBLEMY:', problems)
    # weryfikacja 1:1
    all_keys = [k for v in per_mod.values() for k, _ in v]
    print('klucze unikalne:', len(set(all_keys)) == len(all_keys), 'łącznie:', len(all_keys))
    # raport kopii
    copy_stats = collections.Counter()
    unknown_all = collections.Counter()
    for i, key in enumerate(order, 1):
        for modname, elems in per_mod.items():
            for k, e in elems:
                if k == key:
                    deps, keeps = transitive_deps(e, modname)
                    for (m, s) in deps:
                        copy_stats[(m.split('/')[0] if False else m, stmt_names(s)[0] if stmt_names(s) else '?')] += 1
    print('top 10 kopiowanych elementów:')
    for (m, n), c in copy_stats.most_common(10):
        print(f'  {c:5}× {m}::{n}')
    print('łącznie kopii:', sum(copy_stats.values()))

if __name__ == '__main__':
    main()
