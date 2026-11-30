"""Niezależny od verifiera wymóg izolacji wykonania odpowiedzi.

Klasyfikacja semantyczna verifiera nie dowodzi, że jego evaluator jest
statyczny: np. niektóre taski `text/consistency` wykonują kod przez sandbox.
Ta funkcja opisuje bieżący task; brama bezpieczeństwa musi ją sprawdzić na
żywym obiekcie przed każdym wywołaniem, nie ufać staremu manifestowi.
"""
from __future__ import annotations
from typing import Any

EXECUTION_KINDS = frozenset({"code", "sql", "postgres", "cs", "c", "cpp", "java",
                             "kotlin", "ts", "js", "tf", "logo", "bash"})


def execution_requirement(task: Any) -> str:
    """`always`, `if_cs_compile`, `none`; zależy tylko od deklaracji taska."""
    if getattr(getattr(task, "evaluator", None), "requires_exec", False):
        return "always"
    kind = getattr(task, "kind", "text")
    if kind == "cs":
        return "if_cs_compile"
    return "always" if kind in EXECUTION_KINDS else "none"


def requires_execution(task: Any, *, cs_compile: bool = False) -> bool:
    required = execution_requirement(task)
    return required == "always" or (required == "if_cs_compile" and bool(cs_compile))
