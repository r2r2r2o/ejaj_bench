# -*- coding: utf-8 -*-
"""Naprawy bramek po dodaniu partii V i U etapu 35."""
import ast
import re
import sys

sys.path.insert(0, "/home/user/llm-bench")
from localbench.tasks import TASKS, get_tasks

ROOT = "/home/user/llm-bench"

# ── 1. tag 'statyczna' w nowych zadaniach V i U ────────────────────────────────
STAT_DOM = {"powershell", "windbg", "winforms", "wpf", "wcf", "azure", "gcp", "grpc",
            "olap", "hurtownia", "ml", "nuget", "soap", "webforms", "mvvm", "powerbi",
            "vbnet", "nhibernate", "orm", "entityframework", "android", "androidsdk",
            "docker", "kubernetes"}

for plik in ("etap35_v.py", "etap35_u.py"):
    P = f"{ROOT}/localbench/tasks/{plik}"
    s = open(P, encoding="utf-8").read()
    # znajdz klucze zadan w tej domenie bez tagu statyczna
    braki = []
    for m in re.finditer(r"Task\(key='([^']+)', domain='([^']+)'", s):
        klucz, domena = m.group(1), m.group(2)
        if domena in STAT_DOM:
            w = m.start()
            kon = s.index("        Task(", w + 10) if "        Task(" in s[w + 10:] else len(s)
            blok = s[w:kon]
            if "tags=" not in blok:
                braki.append(klucz)
    for k in braki:
        stara = f"Task(key='{k}', domain="
        i = s.index(stara)
        # wstaw tags=[...] po difficulty
        m = re.search(r"difficulty=(\d+),\n", s[i:])
        poz = i + m.end()
        s = s[:poz] + '             tags=["statyczna"],\n' + s[poz:]
    if braki:
        ast.parse(s)
        open(P, "w", encoding="utf-8").write(s)
    print(f"{plik}: dodano tag statyczna w {len(braki)} zadaniach")

# ── 2. kolizje prefiksow w tescie etapu 33 ────────────────────────────────────
P = f"{ROOT}/tests/test_localbench.py"
s = open(P, encoding="utf-8").read()
i = s.index("def test_etap33_kazda_dziedzina_ma_trzy_h_v_u")
j = s.index("    nowe = [t for t in get_tasks() if t.key.startswith(prefiksy)]", i)
blok = s[i:j]
prefiksy = re.findall(r'"([a-z0-9-]+)"', blok)
prefiksy = [p for p in prefiksy if "-" in p]

nowe = [t.key for t in TASKS if t.key.startswith(tuple(prefiksy))]
from collections import Counter
c = Counter()
for k in nowe:
    for p in prefiksy:
        if k.startswith(p):
            c[p] += 1
kolizje = {p: n for p, n in c.items() if n > 1}
print("etap33 kolizje prefiksow:", kolizje)

for p, n in kolizje.items():
    kandydaci = [k for k in nowe if k.startswith(p)]
    # wybierz najdluzszy prefiks, ktory jest jednoznaczny
    for k in kandydaci:
        if t.key.count(k) if False else True:
            pass
    # wybierz prefiks, ktory trafia tylko w to zadanie
    for k in kandydaci:
        trafia = [x for x in nowe if x.startswith(k)]
        if len(trafia) == 1:
            stara = f'"{p}"'
            if s.count(stara) >= 1:
                s = s.replace(stara, f'"{k}"', 1)
                print(f"  {p} -> {k}")
            break

ast.parse(s)
open(P, "w", encoding="utf-8").write(s)

# ── 3/4. minimum grup: V>=5, U>=6 w domenach csv/hurtownia/olap/xml ───────────
print("\nzadania z za mala liczba grup:")
for d in ("csv", "hurtownia", "olap", "xml"):
    for t in get_tasks(domains=[d]):
        if t.kind == "code":
            continue
        req = getattr(t.evaluator, "requires", None) or []
        minim = {4: 4, 5: 5, 6: 6}.get(t.level)
        if minim and len(req) < minim:
            print(f"  {t.key}: {len(req)} grup, poziom {t.level}, potrzeba {minim}")
