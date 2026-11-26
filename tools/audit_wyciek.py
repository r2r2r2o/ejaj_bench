"""Audyt „fraza-w-promptcie": które wymagane grupy evaluatora widać już w treści zadania.

Sprawdza OBIE reprezentacje wymagań używane w rejestrze:
  * `requires` (`must_have`) — lista grup równoważnych słów,
  * `pairs` (`kw`) — lista `(etykieta, [słowa])`.

Taka grupa to darmowy punkt — model przepisujący treść ją trafi.

    python3 tools/audit_wyciek.py [--json results/wyciek.json] [--min 1]
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.tasks import TASKS        # noqa: E402
from localbench.static_eval import _norm  # noqa: E402


def _grupy(task) -> list[list[str]]:
    """Jednolita postać: lista grup, każda grupa = lista akceptowanych wariantów."""
    ev = task.evaluator
    if ev is None:
        return []
    requires = getattr(ev, "requires", None)
    if requires:
        return [[str(x) for x in g] for g in requires]
    pairs = getattr(ev, "pairs", None)
    if pairs:
        return [[str(w) for w in words] for _label, words in pairs]
    return []


def wyciek(task) -> tuple[list[list[str]], int]:
    """Zwraca listę opcji z widocznych w prompcie grup oraz liczbę wszystkich grup."""
    body = _norm(task.prompt)
    out = []
    for grupa in _grupy(task):
        for opcja in grupa:
            if _norm(opcja) in body:
                out.append(opcja)
                break
    return out, len(_grupy(task))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", help="zapisz pełny raport do pliku")
    ap.add_argument("--min", type=int, default=1,
                    help="zgłaszaj tylko zadania z co najmniej TYLU zdradzonymi grupami (domyślnie 1)")
    args = ap.parse_args()

    rekordy = []
    for t in TASKS:
        if not (t.solution or "").strip():
            continue          # bez wzorca nie ma czego bronić (i tak 0 pkt)
        opcje, n = wyciek(t)
        if not opcje or len(opcje) < args.min:
            continue
        rekordy.append({"key": t.key, "domain": t.domain, "level": t.level,
                        "wyciek": opcje, "grup": n, "wycieklo": len(opcje),
                        "udzial": round(len(opcje) / n, 3)})
    rekordy.sort(key=lambda r: (-r["udzial"], r["domain"], r["key"]))

    print(f"Zadania z wyciekiem fraz w promptcie: {len(rekordy)}")
    pelne = [r for r in rekordy if r["udzial"] >= 0.999]
    print(f"  w tym W PEŁNI zdradzone (wszystkie grupy): {len(pelne)}")
    print(f"  częściowo: {len(rekordy) - len(pelne)}\n")
    for r in rekordy:
        if r["udzial"] >= 0.999:
            print(f"  [PEŁNY] {r['domain']:16s} L{r['level']} {r['key']:32s} {r['wyciek']}")
    print()
    for r in rekordy:
        if 0.2 <= r["udzial"] < 0.999:
            print(f"  [{r['wycieklo']}/{r['grup']}] {r['domain']:16s} L{r['level']} "
                  f"{r['key']:32s} {r['wyciek']}")
    if args.json:
        os.makedirs(os.path.dirname(args.json) or ".", exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump({"rekordy": rekordy}, f, ensure_ascii=False, indent=1)
        print(f"\nRaport: {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
