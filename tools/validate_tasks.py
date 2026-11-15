#!/usr/bin/env python3
"""Kontrola jakosci zadan: kazde zadanie musi "przejsc" na wzorcowej odpowiedzi.

Uzycie:
    python3 tools/validate_tasks.py            # pelna walidacja + raport
    python3 tools/validate_tasks.py --verbose  # pokaz szczegoly kazdego zadania
"""
from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.quality import _evaluate      # noqa: E402
from localbench.tasks import TASKS            # noqa: E402


FENCES = {"code": "python", "sql": "sql", "cs": "csharp", "tf": "hcl", "ts": "ts", "js": "js",
          "c": "c", "cpp": "cpp", "java": "java", "postgres": "sql", "kotlin": "kotlin"}
LOGO_DOMAINS = {"logo"}


def reference_answer(task) -> str | None:
    """Bierze rozwiazanie referencyjne zadania: kod (w ogrodzeniu) albo wzorcowa odpowiedz tekstowa."""
    if task.solution:
        # Wzorzec MOŻE już zawierać ogrodzenie (tak robią zadania z hard_top.py —
        # opakowuje je po rejestracji). Wtedy nie owijamy drugi raz, bo powstaje
        # „```python ```python ...```” i extract_code nie znajduje kodu.
        if task.solution.lstrip().startswith("```"):
            return task.solution
        if task.kind in FENCES:
            return f"```{FENCES[task.kind]}\n{task.solution}\n```"
        if task.domain in LOGO_DOMAINS:
            return f"```logo\n{task.solution}\n```"
        if task.domain in {"narzedzia", "linux", "bash", "narzedzia_os"}:
            return f"```bash\n{task.solution}\n```"
        # zadania tekstowe, ktore jednak maja kod (np. JS/regex/bash) -> ogrodzenie
        if "\n" in task.solution and ("def " in task.solution or "function " in task.solution
                                       or "=>" in task.solution or task.solution.lstrip().startswith("set ")):
            return f"```\n{task.solution}\n```"
        return task.solution
    return task.expect


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--min-score", type=float, default=0.8,
                    help="minimalny wynik dla wzorcowej odpowiedzi (domyslnie 0.8)")
    args = ap.parse_args()

    problems: list[tuple[str, str, float, str]] = []
    skipped: list[str] = []
    ok = 0

    for task in TASKS:
        answer = reference_answer(task)
        if not answer:
            skipped.append(task.key)
            continue
        score, detail = _evaluate(task, answer)
        if score >= args.min_score:
            ok += 1
            if args.verbose:
                print(f"OK   {task.domain:<13} {task.key:<28} {score:.2f}  {detail[:60]}")
        else:
            problems.append((task.domain, task.key, score, detail[:200]))
            print(f"FAIL {task.domain:<13} {task.key:<28} {score:.2f}  {detail[:120]}")

    negatives = [(t.key, neg, sc) for t in TASKS for neg in ("", "Nie wiem.", "Nie potrafię.")
                 for sc, _ in [_evaluate(t, neg)] if sc > 0.34]
    # Fałszywy punkt „z przepisania treści": zadanie z WZORCEM, któremu sama treść
    # zadania daje punkt. Grupy `must_have` łapią wtedy słowa z pytania, nie z odpowiedzi.
    from localbench.quality import PASS_THRESHOLD
    z_promptu = [(t.key, sc) for t in TASKS if (t.solution or "").strip()
                 for sc, _ in [_evaluate(t, t.prompt)] if sc >= PASS_THRESHOLD]
    print()
    print(f"Zadan: {len(TASKS)} | zwalidowanych: {ok + len(problems)} | OK: {ok} | problemy: {len(problems)} "
          f"| bez wzorca: {len(skipped)} | falszywe punkty: {len(negatives)} "
          f"| punkt z promptu: {len(z_promptu)}")
    for key, neg, sc in negatives[:10]:
        print(f"  ! {key}: odpowiedź {neg!r} daje {sc:.2f}")
    for key, sc in z_promptu[:10]:
        print(f"  ! {key}: samo PRZEPISANIE treści zadania daje {sc:.2f}")
    if skipped:
        print(f"Bez odpowiedzi referencyjnej (tylko reczna ocena): {len(skipped)} zadan, "
              f"np. {', '.join(skipped[:8])}")
    return 1 if (problems or negatives or z_promptu) else 0


if __name__ == "__main__":
    sys.exit(main())
