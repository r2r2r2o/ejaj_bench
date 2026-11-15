# -*- coding: utf-8 -*-
"""Wstawia do tests/test_localbench.py poprawiony test niezdefiniowanych nazw."""
import ast

P = "/home/user/llm-bench/tests/test_localbench.py"
s = open(P, encoding="utf-8").read()

# usun poprzednia (bledna) wersje testu
start = s.index("def test_wszystkie_nazwy_w_funkcjach_sa_zdefiniowane():")
koniec = s.index("\n\ndef ", start + 10) if "\n\ndef " in s[start + 10:] else len(s)
s = s[:start] + s[koniec + 2:]

NOWY = '''def test_wszystkie_nazwy_w_funkcjach_sa_zdefiniowane():
    """Zadna funkcja nie uzywa nazwy, ktorej nie ma w module ani w otoczeniu.

    Regresja z code review: `autobench()` mialo
    `started_procs: list[tuple[subprocess.Popen, int]] = []` bez `import subprocess`.
    `from __future__ import annotations` tego NIE ratuje — to nie jest adnotacja
    funkcji, a adnotacja ZMIENNEJ z przypisaniem, wiec wyrazenie jest ewaluowane
    w czasie wykonania. Test `test_autobench_dry_run_lists_models` przechodzil,
    bo konczyl sie na `dry_run` PRZED ta linia, a pelny przebieg `autobench`
    wywalal sie NameError przy pierwszym uzyciu.

    Zakres analizy (celowo waski, zeby nie bylo falszywych alarmow):
      * nazwy wiazane w funkcji: parametry, przypisania (takze rozpakowanie
        krotki `A, B = ...`), `for`, `with ... as`, `except ... as`, `global`,
        `nonlocal`, nazwy zagniezdzonych def/lambda;
      * `for`/`with`/`try`/`if` NIE tworza zasiegu w Pythonie, wiec wszystko
        w ciele funkcji jest lokalne;
      * zagniezdzona funkcja widzi nazwy funkcji nadrzednej (domkniecia);
      * nazwy na poziomie modulu: importy, def/class, przypisania, `for`, `with`;
      * `self`, `cls`, `__file__` sa zawsze dopuszczalne.
    """
    import ast as _ast
    import builtins
    from pathlib import Path

    def nazwy_wiazane(funkcja):
        lok = set()
        for w in _ast.walk(funkcja):
            if isinstance(w, _ast.Name) and isinstance(w.ctx, (_ast.Store, _ast.Del)):
                lok.add(w.id)
            elif isinstance(w, _ast.ExceptHandler) and w.name:
                lok.add(w.name)
            elif isinstance(w, _ast.Lambda):
                for a in w.args.posonlyargs + w.args.args + w.args.kwonlyargs:
                    lok.add(a.arg)
                for a in (w.args.vararg, w.args.kwarg):
                    if a:
                        lok.add(a.arg)
            elif isinstance(w, (_ast.FunctionDef, _ast.AsyncFunctionDef, _ast.ClassDef)):
                if w is not funkcja:
                    lok.add(w.name)
            elif isinstance(w, (_ast.Global, _ast.Nonlocal)):
                lok.update(w.names)
        for a in funkcja.args.posonlyargs + funkcja.args.args + funkcja.args.kwonlyargs:
            lok.add(a.arg)
        for a in (funkcja.args.vararg, funkcja.args.kwarg):
            if a:
                lok.add(a.arg)
        return lok

    def nazwy_globalne(drzewo):
        g = set(dir(builtins))
        for w in _ast.walk(drzewo):
            if isinstance(w, _ast.Import):
                for a in w.names:
                    g.add((a.asname or a.name).split(".")[0])
            elif isinstance(w, _ast.ImportFrom):
                for a in w.names:
                    g.add(a.asname or a.name)
            elif isinstance(w, (_ast.FunctionDef, _ast.AsyncFunctionDef, _ast.ClassDef)):
                g.add(w.name)
            elif isinstance(w, (_ast.Assign, _ast.AnnAssign, _ast.AugAssign)):
                cele = w.targets if isinstance(w, _ast.Assign) else [w.target]
                for t in cele:
                    for n in _ast.walk(t):        # `A, B = ...` tez
                        if isinstance(n, _ast.Name) and isinstance(n.ctx, _ast.Store):
                            g.add(n.id)
            elif isinstance(w, (_ast.For, _ast.AsyncFor)):
                for n in _ast.walk(w.target):
                    if isinstance(n, _ast.Name):
                        g.add(n.id)
            elif isinstance(w, (_ast.With, _ast.AsyncWith)):
                for it in w.items:
                    if it.optional_vars is not None:
                        for n in _ast.walk(it.optional_vars):
                            if isinstance(n, _ast.Name):
                                g.add(n.id)
            elif isinstance(w, _ast.ExceptHandler) and w.name:
                g.add(w.name)
        return g

    root = Path(__file__).resolve().parent.parent / "localbench"
    problemy = []

    for plik in sorted(root.rglob("*.py")):
        if "__pycache__" in str(plik):
            continue
        drzewo = _ast.parse(plik.read_text(encoding="utf-8"))
        globalne = nazwy_globalne(drzewo)

        def analiza(funkcja, otoczenie):
            widoczne = nazwy_wiazane(funkcja) | otoczenie | globalne | {
                "self", "cls", "__file__", "__name__"}

            def sprawdz(wezel):
                for w in _ast.iter_child_nodes(wezel):
                    if isinstance(w, (_ast.FunctionDef, _ast.AsyncFunctionDef)):
                        analiza(w, widoczne)          # domkniecie: widzi nasze nazwy
                        continue
                    if isinstance(w, _ast.ClassDef):
                        continue                       # osobny zasieg, nie mieszamy
                    if (isinstance(w, _ast.Name) and isinstance(w.ctx, _ast.Load)
                            and w.id not in widoczne):
                        problemy.append(f"{plik.name}:{w.lineno} w {funkcja.name}(): "
                                        f"niezdefiniowana nazwa '{w.id}'")
                    sprawdz(w)
            sprawdz(funkcja)

        for wezel in drzewo.body:
            if isinstance(wezel, (_ast.FunctionDef, _ast.AsyncFunctionDef)):
                analiza(wezel, set())

    assert not problemy, ("niezdefiniowane nazwy:\\n" + "\\n".join(problemy[:10]))
'''

s = s.rstrip("\n") + "\n\n\n" + NOWY
ast.parse(s)
open(P, "w", encoding="utf-8").write(s)
print("wstawiono poprawiony test")
