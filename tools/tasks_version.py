#!/usr/bin/env python3
"""CLI wersjonowania zestawu pytań.

Rdzeń (skróty CONTENT/RUBRIC/SET) mieszka w `localbench/tasks_version.py`,
bo korzysta z niego `runner` przy każdym przebiegu. Tutaj jest tylko obsługa
argumentów — `--compare` (dwa manifesty), `--runs` (dwa WYNIKI na wspólnych
zadaniach), `--check` (czy wynik nie jest przestarzały).

Użycie:
    python3 tools/tasks_version.py
    python3 tools/tasks_version.py --compare a.json b.json
    python3 tools/tasks_version.py --runs stary.json nowy.json
    python3 tools/tasks_version.py --check results/bench-....json
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench.tasks_version import (   # noqa: E402
    compute_manifest,
    oznacz_rozjazd,
    porownaj,
    porownaj_przebiegi,
    zapisz,
)


def main() -> int:
    ap = argparse.ArgumentParser(description="Wersja zestawu pytań")
    # #87: `results/` jest w .gitignore (historyczne artefakty). Manifest
    # ZESTAWU to część KODU — musi być w repo, żeby świeży checkout CI miał
    # z czym porównać compute_manifest(). Jawny `--out results/...` nadal
    # działa, ale domyślnie piszemy do ścieżki wersjonowanej.
    ap.add_argument("--out", default=os.path.join("manifest", "tasks-manifest.json"))
    ap.add_argument("--compare", nargs=2, metavar=("A", "B"),
                    help="porównaj dwa manifesty zamiast liczyć nowy")
    ap.add_argument("--runs", nargs=2, metavar=("A", "B"),
                    help="porównaj dwa PLIKI WYNIKÓW na wspólnych zadaniach")
    ap.add_argument("--check", metavar="WYNIK.json",
                    help="sprawdź, czy plik wynikowy zgadza się z bieżącym zestawem")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    if args.check:
        with open(args.check, encoding="utf-8") as fh:
            dokument = json.load(fh)
        d = oznacz_rozjazd(dokument)
        if d.get("powod"):
            print(f"ROZJAZD: {d['powod']}")
        elif d["zmienil_sie"]:
            print(f"ROZJAZD: wynik mierzył inny zestaw niż bieżący ({d['aktualny_zestaw']})")
            if d.get("inna_tresc"):
                print("  zmieniona TREŚĆ pytań")
            if d.get("inna_ocena"):
                print("  zmieniony MECHANIZM oceniania")
        else:
            print(f"ZGODNE: wynik mierzył ten sam zestaw ({d['aktualny_zestaw']})")
        return 0

    if args.runs:
        d = porownaj_przebiegi(args.runs[0], args.runs[1])
        if d.get("blad"):
            print(f"BŁĄD: {d['blad']}")
            if d.get("modele_a"):
                print(f"  A: {', '.join(map(str, d['modele_a']))}")
                print(f"  B: {', '.join(map(str, d['modele_b']))}")
            return 2
        for e in ("a", "b"):
            x = d[e]
            print(f"{e.upper()}: {x['model']}")
            print(f"    zadań {x['tasks']:5}   pct {x['pct']:6.2f}%   "
                  f"zestaw {x['set_label'] or '— (brak wersji)'}")
            print(f"    na wspólnych: {x['score_wspolne']:.1f}/{x['max_wspolne']:.1f} = {x['pct_wspolne']:.2f}%")
        print(f"  wspólne zadania: {d['wspolne']}  (tylko A: {d['tylko_a']}, tylko B: {d['tylko_b']})")
        roznica_wsz = round(d["b"]["pct"] - d["a"]["pct"], 2)
        roznica_wsp = round(d["b"]["pct_wspolne"] - d["a"]["pct_wspolne"], 2)
        print(f"  różnica B-A: {roznica_wsz:+} pkt proc. na pełnych zbiorach, "
              f"{roznica_wsp:+} pkt proc. na wspólnych")
        # Pliki mogą zawierać więcej modeli — porównujemy JEDEN (ten sam po nazwie).
        # Wcześniej działo się to po cichu: użytkownik widział różnicę dla jednego
        # modelu i mógł sądzić, że dotyczy całego pliku.
        if len(d.get("modele_a") or []) > 1 or len(d.get("modele_b") or []) > 1:
            print(f"  UWAGA: porównano TYLKO model {d['a']['model']!r} "
                  f"(A ma {len(d.get('modele_a') or [])} modeli, B — {len(d.get('modele_b') or [])})")
        war = d.get("concurrency") or {}
        if war.get("rozne"):
            print(f"  ⚠️  RÓŻNE WARUNKI PRZEBIEGU: A sekwencyjnie ({war['a']}), "
                  f"B --jobs {war['b']}")
            print("      jakość jest porównywalna, ale tok/s i TTFT NIE")
        return 0

    if args.compare:
        with open(args.compare[0], encoding="utf-8") as fh:
            a = json.load(fh)
        with open(args.compare[1], encoding="utf-8") as fh:
            b = json.load(fh)
        d = porownaj(a, b)
        print(f"A: {a.get('set_label')}  ({a.get('task_count')} zadań)")
        print(f"B: {b.get('set_label')}  ({b.get('task_count')} zadań)")
        for pole in ("tylko_w_pierwszym", "tylko_w_drugim", "zmieniona_tresc", "zmieniona_ocena"):
            lista = d[pole]
            print(f"  {pole:18} {len(lista):5}" + (f"  np. {lista[:3]}" if lista else ""))
        print(f"  bez zmian          {d['bez_zmian']:5}")
        return 0

    manifest = compute_manifest()
    zapisz(manifest, args.out)
    if not args.quiet:
        print(f"Zadań:        {manifest['task_count']}")
        print(f"CONTENT       {manifest['content_hash'][:16]}")
        print(f"RUBRIC        {manifest['rubric_hash'][:16]}")
        print(f"ZESTAW        {manifest['set_label']}")
        print(f"Manifest:     {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
