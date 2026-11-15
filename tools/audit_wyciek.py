"""Audyt „fraza-w-promptcie”: które wymagane grupy evaluatora widać już w treści zadania.

Dla każdego zadania z `requires` wypisuje grupy, których choć jeden wariant występuje
w prompcie. Taka grupa to darmowy punkt — model przepisujący treść ją trafi.

    python3 tools/audit_wyciek.py [--json results/wyciek.json] [--min 1]
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.tasks import TASKS        # noqa: E402
from localbench.static_eval import _norm  # noqa: E402


def wyciek(task) -> list[str]:
    """Zwraca listę opcji z `requires`, które już są w prompcie."""
    ev = task.evaluator
    grupy = getattr(ev, "requires", None) if ev else None
    if not grupy:
        return []
    body = _norm(task.prompt)
    out = []
    for grupa in grupy:
        for opcja in grupa:
            if _norm(str(opcja)) in body:
                out.append(str(opcja))
                break
    return out


def main(argv: list[str]) -> int:
    zapis = argv[argv.index("--json") + 1] if "--json" in argv else None
    rekordy = []
    for t in TASKS:
        if not (t.solution or "").strip():
            continue          # bez wzorca nie ma czego bronić (i tak 0 pkt)
        opcje = wyciek(t)
        if not opcje:
            continue
        n = len(t.evaluator.requires)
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
    if zapis:
        os.makedirs(os.path.dirname(zapis) or ".", exist_ok=True)
        with open(zapis, "w", encoding="utf-8") as f:
            json.dump({"rekordy": rekordy}, f, ensure_ascii=False, indent=1)
        print(f"\nRaport: {zapis}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
