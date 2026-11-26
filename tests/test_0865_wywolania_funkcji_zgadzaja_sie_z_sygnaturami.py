"""test_0865_wywolania_funkcji_zgadzaja_sie_z_sygnaturami — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wywolania_funkcji_zgadzaja_sie_z_sygnaturami():
    """Kazde wywolanie funkcji z tego samego modulu ma komplet wymaganych argumentow.

    Regresja (wada #16): `_bench_existing(...)` wolane z 8 argumentami przy 9
    wymaganych. Python zglasza to dopiero w chwili wykonania, a sciezka byla
    osiagalna tylko przy dzialajacym serwerze — wiec testy i CI tego nie widzialy.

    Analiza jest celowo waska (bez falszywych alarmow): tylko wywolania
    `nazwa(...)` po nazwie, ktora jest funkcja zdefiniowana w TYM SAMYM module.
    Wywolania przez atrybut (`self.x()`, `modul.x()`) i funkcje importowane sa
    pomijane — ich sygnatur nie znamy w tym module.
    """
    import ast
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent / "localbench"
    problemy = []
    for plik in sorted(root.rglob("*.py")):
        tree = ast.parse(plik.read_text(encoding="utf-8"))
        funkcje = {n.name: n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}
        for wezel in ast.walk(tree):
            if not isinstance(wezel, ast.Call):
                continue
            fn = wezel.func
            if not isinstance(fn, ast.Name) or fn.id not in funkcje:
                continue
            argi = funkcje[fn.id].args
            pozycyjne = [a.arg for a in argi.posonlyargs + argi.args]
            wymagane = len(pozycyjne) - len(argi.defaults)
            ma_gwiazdke = argi.vararg is not None
            ma_kwargs = argi.kwarg is not None
            podane_kw = [k.arg for k in wezel.keywords if k.arg]
            podano_slownik = any(k.arg is None for k in wezel.keywords)

            if len(wezel.args) > len(pozycyjne) and not ma_gwiazdke:
                problemy.append(f"{plik.name}:{wezel.lineno} {fn.id}(): "
                                f"{len(wezel.args)} argumentow pozycyjnych, sygnatura ma {len(pozycyjne)}")
                continue
            brakujace = [p for p in pozycyjne[len(wezel.args):wymagane]
                         if p not in podane_kw and not podano_slownik and not ma_kwargs]
            if brakujace:
                problemy.append(f"{plik.name}:{wezel.lineno} {fn.id}(): brakuje {brakujace} "
                                f"(podano {len(wezel.args)} pozycyjnych, wymagane {wymagane})")
            nieznane = [k for k in podane_kw
                        if k not in pozycyjne and k not in [a.arg for a in argi.kwonlyargs] and not ma_kwargs]
            if nieznane:
                problemy.append(f"{plik.name}:{wezel.lineno} {fn.id}(): nieznane argumenty {nieznane}")

    assert not problemy, "wywolania niezgodne z sygnaturami:\n" + "\n".join(problemy)

