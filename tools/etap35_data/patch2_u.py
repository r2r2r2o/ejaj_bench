# -*- coding: utf-8 -*-
"""Poprawki grup w danych U: grupa musi trafiac w solution i NIE trafiac w prompt."""
import pprint

D = "/home/user/llm-bench/tools/etap35_data"
ns = {}
exec(open(f"{D}/w2.py", encoding="utf-8").read(), ns)
U1 = [list(t) for t in ns["U1"]]

P = {
    "wiedza-u-doba-gwiazdowa": {
        2: ["366,24", "365,24", "o jeden pełny obrót", "o jeden pelny obrot"],
        3: ["3 minut 56", "3 min 56", "1/366", "trzy minuty pięćdziesiąt", "trzy minuty piecdziesiat"],
    },
    "rozum-u-trzy-etykiety": {
        0: ["jabłka i pomarańcze", "jablka i pomarancze", "mieszanki", "mieszanka"],
        1: ["wystarczy jeden", "jeden owoc rozstrzyga", "rozstrzyga"],
        2: ["na pewno nie ma mieszanki", "nie ma mieszanki", "na pewno", "wyłącznie jabłka"],
        3: ["pozostałe pudełka", "pozostale pudelka", "wnioskujemy", "jednoznacznie"],
    },
    "instr-u-kazde-zdanie-inne": {
        0: ["pandemia", "elastyczny", "komunikacja", "skuteczność"],
        1: ["dojazd", "dojazdów", "miejsca zatrudnienia", "cyfrowych"],
        2: ["cyfrowych", "dyscypliny", "komunikacja z zespołem"],
        3: ["zadaniowo", "godzinach", "efekty"],
        "prompt": "Napisz cztery zdania o elastycznej organizacji obowiązków. Każde zdanie musi "
                  "zaczynać się inną literą, żadne nie może zawierać litery „w”, a ostatnie musi "
                  "kończyć się słowem „efekty”.",
    },
    "dane-u-kpi-nie-monotoniczne": {
        0: ["mianownik", "mianowniku", "denominator"],
        2: ["kampanii", "intencji zakupu", "sprowadza dużo osób", "sprowadza duzo osob"],
    },
    "cs-u-task-run-synchronizacja": {
        0: ["przenosi pracę", "przenosi prace", "nie czyni jej asynchroniczną", "nie czyni"],
        1: ["puli wątków", "puli watkow", "wątki puli", "watki puli"],
    },
    "ts-u-wariancja-funkcji": {
        0: ["kontrawariancj", "kontrawariantn", "kontrawariancja"],
        1: ["typowo bezpieczne", "jest typowo bezpieczne", "dla funkcji"],
        2: ["metod", "bivariancj", "bivariancja", "dwukierunkow"],
        3: ["dostanie kota", "dostanie kota", "gdy funkcja dostanie", "przechodzi"],
    },
    "aws-u-iam-rola-a-zaufanie": {
        0: ["polityka zaufania", "polityke zaufania", "bez niej"],
        1: ["warstwy uprawnień", "warstwy uprawnien", "konflikt między warstwami", "czwarta"],
        2: ["bucket", "kolejka", "s3", "kms", "granice"],
        3: ["symulacji uprawnień", "symulacji uprawnien", "wskazuje, która", "komunikat odmowy"],
    },
    "terraform-u-modul-a-stan": {
        0: ["moved", "instrukcja `moved`"],
        1: ["adres w stanie", "adres", "module."],
        2: ["pusty", "plan powinien być pusty", "plan powinien byc pusty"],
        3: ["zachowany", "pozostaje zachowany", "pozostaje", "istniejący"],
    },
    "json-u-liczba-a-lancuch": {
        1: ["alternatyw", "dwa różne typy", "dwa rozne typy", "uatrakcyjni"],
        2: ["integer", "number", "traci precyzji", "nie prowadzi zer"],
        3: ["jeden typ", "normalizacja", "jednoznaczn", "wybrać jeden"],
    },
    "linux-u-swap-a-oom": {
        0: ["cgroup", "grupy kontroln", "memory.max"],
        1: ["jądro uruchamia oom", "jadro uruchamia oom", "limit grupy", "grupy kontrolnej"],
        2: ["memory.current", "memory.events", "licznik zdarzeń", "licznik zdarzen"],
        3: ["podnieść limit", "podniesc limit", "zmniejszyć zużycie", "zmniejszyc zuzycie"],
    },
    "fiz-u-prad-staly-a-ogniwo": {
        1: ["i²·r", "i2·r", "kwadratem prądu", "kwadratem pradu", "p = i"],
        2: ["r = r", "równy r", "rowny r", "pochodna zeruje"],
        3: ["50%", "połowa mocy", "polowa mocy", "sprawność wynosi 50"],
    },
    "prawd-u-dwa-etapy-bez-zalozenia": {
        1: ["0,855", "0.855"],
        3: ["prawdopodobieństwo warunkowe", "prawdopodobienstwo warunkowe", "warunkowe", "warunk"],
    },
    "crypto-u-hash-a-mac": {
        0: ["length extension", "stanu wewnętrznego", "stanu wewnetrznego"],
        2: ["sha-2", "sha2", "merkle", "damgård", "damgard"],
        3: ["hmac", "dwukrotnie miesza klucz"],
    },
    "vec-u-rozklad-na-baze": {
        0: ["nie są prostopadłe", "nie sa prostopadle", "nie prostopadł", "nie prostopadl"],
        1: ["układ równań", "uklad rownan", "cramera"],
        3: ["alfa", "α", "β", "beta", "cramera"],
    },
    "ds-u-avl-a-hash": {
        0: ["zapytania zakresowe", "zakresow", "od-do", "przedziały", "przedzialy"],
        1: ["tablica mieszająca", "hash", "o(1)"],
        2: ["o(log n)", "log n", "gwarancję", "gwarancje"],
        3: ["sortowanej", "losowej", "przeglądanie zwraca"],
    },
    "tool-u-pipefail-kod-wyjscia": {
        0: ["ostatniego etapu", "z ostatniego", "pipefail"],
        2: ["pierwszego niezerowego", "niezerowego etapu", "niezerow"],
        3: ["pipefail", "set -eu", "pipestatus"],
    },
    "logo-u-pierwiastek": {
        0: ["herona", "średnią z", "srednia z"],
        1: ["a/x", "(x + a/x)", "iloraz"],
        2: ["zbieżność jest kwadratowa", "zbieznosc jest kwadratowa", "kwadratowa"],
        3: ["liczba poprawnych cyfr", "poprawnych cyfr", "podwaja"],
    },
    "c-u-cstring-a-rozmiar": {
        0: ["int *t", "w formie wskaźnik", "w formie wskaznik", "utracona"],
        1: ["sizeof daje rozmiar wskaźnika", "rozmiar wskaźnika", "osobno"],
        2: ["strlen", "przekazywać wskaźnik", "przekazywac wskaznik", "struktur"],
        3: ["jawnie jako parametr", "przekazać rozmiar", "przekazac rozmiar", "jest błędem"],
    },
}

for t in U1:
    if t[0] not in P:
        continue
    p = P[t[0]]
    if "prompt" in p:
        t[3] = p["prompt"]
    g = [list(x) for x in t[4]]
    for i, nowa in p.items():
        if i == "prompt":
            continue
        g[i] = list(nowa)
    t[4] = g

print("poprawiono:", len(P))

linie = ["# -*- coding: utf-8 -*-",
         '"""Dane etapu 35, czesc U — 32 zadania (krotki 6-polowe).',
         "",
         "Format: (key, domain, title, prompt, groups, solution)",
         "Poziom U = difficulty 5. Regula twarda: grupy `must_have` NIE moga trafiac w prompt.",
         '"""',
         "",
         "U1 = ["]
for t in U1:
    linie.append("    (")
    for pole in t:
        linie.append("        " + pprint.pformat(pole, width=100, sort_dicts=False) + ",")
    linie.append("    ),")
linie.append("]")
src = "\n".join(linie) + "\n"
compile(src, "w2.py", "exec")
open(f"{D}/w2.py", "w", encoding="utf-8").write(src)
print("zapisano w2.py")
