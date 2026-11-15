# -*- coding: utf-8 -*-
"""Diagnostyka: dla kazdego zlego zadania pokazuje, ktore grupy trafiaja w prompt
i ktore NIE trafiaja w solution."""
import importlib
import sys

sys.path.insert(0, "/home/user/llm-bench")
from localbench.quality import _evaluate
from localbench.static_eval import _norm
from localbench.tasks import _REGISTRY

mod = importlib.import_module("localbench.tasks.etap35_u")
przed = len(_REGISTRY)
mod.fill()
nowe = _REGISTRY[przed:]

for t in nowe:
    a = _evaluate(t, t.solution or "")[0]
    b = _evaluate(t, t.prompt)[0]
    if a >= 1.0 and b < 0.5:
        continue
    pr, sol = _norm(t.prompt), _norm(t.solution or "")
    print(f"\n=== {t.key}   solution={a:.2f} prompt={b:.2f}")
    for i, g in enumerate(t.evaluator.requires):
        w_pr = [x for x in g if _norm(x) in pr]
        w_sol = [x for x in g if _norm(x) in sol]
        znacznik = ""
        if w_pr:
            znacznik += "  <<< W PROMPCIE"
        if not w_sol:
            znacznik += "  !!! BRAK W SOLUTION"
        print(f"   g{i} {znacznik}")
        if w_pr:
            print(f"      PROMPT trafia: {w_pr}")
        if not w_sol:
            print(f"      SOLUTION nie ma: {g}")
