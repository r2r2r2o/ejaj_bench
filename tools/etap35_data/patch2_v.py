# -*- coding: utf-8 -*-
"""Poprawka: grupa `[^` (klasa negacji) dawala punkt za smiec `?x?` — zawezamy."""
import pprint

D = "/home/user/llm-bench/tools/etap35_data"
ns = {}
exec(open(f"{D}/w1.py", encoding="utf-8").read(), ns)
V1 = [list(t) for t in ns["V1"]]

for t in V1:
    if t[0] != "rx-v-zachlanne-a-leniwe":
        continue
    grupy = [list(g) for g in t[4]]
    print("stara g3:", grupy[3])
    grupy[3] = ["[^>]", "[^]", "klasa negacji", "negacji `[^"]
    t[4] = grupy
    print("nowa  g3:", grupy[3])

linie = ['# -*- coding: utf-8 -*-',
         '"""Dane etapu 35, czesc V — 33 zadania (krotki 6-7 polowych).',
         '',
         'Format: (key, domain, title, prompt, groups, solution[, expect])',
         'Poziom V = difficulty 4. Reguly: grupy `must_have` nie moga trafiac w prompt,',
         'a rozwiazanie musi zawierac trafienie z KAZDEJ grupy.',
         '"""',
         '',
         'V1 = [']
for t in V1:
    linie.append("    (")
    for pole in t:
        linie.append("        " + pprint.pformat(pole, width=100, sort_dicts=False) + ",")
    linie.append("    ),")
linie.append("]")
src = "\n".join(linie) + "\n"
compile(src, "w1.py", "exec")
open(f"{D}/w1.py", "w", encoding="utf-8").write(src)
print("zapisano")
