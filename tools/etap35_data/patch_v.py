# -*- coding: utf-8 -*-
"""Poprawki grup w danych V: kazda grupa musi trafac w solution i NIE trafac w prompt."""
import pprint

D = "/home/user/llm-bench/tools/etap35_data"
ns = {}
exec(open(f"{D}/w1.py", encoding="utf-8").read(), ns)
V1 = [list(t) for t in ns["V1"]]

# key -> {indeks_grupy: nowa_lista}   oraz opcjonalnie ("prompt", nowy_prompt)
POPRAWKI = {
    "instr-v-trzy-powody-bez-cyfr": {
        3: ["odwag", "odwaga do refaktoryzacji", "daja odwage", "dają odwagę"],
    },
    "prog-v-kolejnosc-blokad": {
        1: ["zajmowania blokad", "zajmowanie blokad", "w tej samej"],
        2: ["krytyczne okno", "okno", "wyścig", "wyscig", "timing", "zbieg"],
    },
    "ts-v-never-wyczerpanie": {
        2: ["przypisz", "przypisanie", "koniec switch"],
        3: ["zawęża się", "zawężanie", "zawęż", "trybie strict"],
    },
    "terraform-v-depends-on": {
        1: ["niejawn", "implicit", "wynika z grafu", "graf zależności"],
        3: ["poczekaj na ten zasób", "deklaracja", "bez przekazywania wartości"],
    },
    "rest-v-429-retry-after": {
        0: ["too many requests", "limit zapytań", "limit zapytan", "przeciążonej"],
        1: ["retry-after", "retry after"],
    },
    "bash-v-domyslna-a-pusta-zmienna": {
        0: ["nieustawion", "nie jest ustawion", "brak ustawienia"],
        3: ["wartość zastępcz", "wartosc zastepcz", "fallback", "podstawia"],
    },
    "llm-v-temperatura-a-powodzenie": {
        2: ["gramatyk", "schemat", "dekoder"],
        3: ["obniż", "obniz", "szablon", "walidacj"],
    },
    "linux-v-uprawnienia-suid": {
        0: ["suid", "setuid", "set-uid"],
        3: ["nie używać suid", "nie uzywac suid", "zamiast", "grupy", "acl"],
    },
    "fiz-v-wez-ogrodowy": {
        1: ["przekrój", "przekroj", "przekroju", "mniejszy przekrój"],
        2: ["rośnie", "rosnie", "wzrasta", "większ", "wieksz"],
        3: ["kawitacj", "parowania", "poniżej ciśnienia"],
    },
    "crypto-v-iv-wielokrotny": {
        1: ["identyczn", "powtarz", "ten sam"],
        3: ["unikaln", "nowy iv", "za każdym", "za kazdym"],
    },
    "vec-v-iloczyn-wektorowy-pole": {
        1: ["prostopadł", "prostopadl", "prostopadły do obu"],
        2: ["przekątn", "przekatn", "dwa razy"],
        3: ["równoległobok", "rownoleglobok", "wyznacznik"],
    },
    "ds-v-stos-a-rekurencja": {
        0: ["ramk", "ramka", "stack overflow"],
        3: ["sterta", "heap", "pamięci sterty"],
    },
    "mac-v-transpozycja-a-obrot": {
        "prompt": "Macierz obrotu o kąt θ po transpozycji obraca o −θ. Jakie własności z tego "
                  "wynikają i jak tanio odwrócić taką macierz?",
        0: ["macierz jednostkowa", "jednostkowa"],
        1: ["wyznacznik", "det r", "bezwzględna wartość"],
        2: ["bez dzielenia", "przepisania elementów", "przepisanie elementow"],
        3: ["stabiln", "wzmocnienia błędów", "wzmocnienie bledow"],
    },
    "tool-v-rsync-ukosnik": {
        "prompt": "Polecenie kopiowania miało odtworzyć zawartość katalogu, a utworzyło katalog "
                  "w katalogu. Co było przyczyną i jak sprawdzić polecenie przed właściwą "
                  "synchronizacją?",
        0: ["końcowy ukośnik", "koncowy ukosnik", "na końcu źródła", "na koncu zrodla"],
        1: ["podkatalog o nazwie", "tworzy w celu podkatalog", "podkatalog"],
        2: ["dry-run", "próbny przebieg", "probny przebieg"],
        3: ["obowiązkowy", "zostanie usunięte", "co zostanie usuniete"],
    },
    "c-v-printf-znak": {
        2: ["char", "pojedynczego znaku"],
        3: ["bit znaku", "rozszerza się", "rozszerza sie"],
    },
    "cpp-v-nrvo-a-move": {
        1: ["przeniesienie", "przenoszen", "rvalue"],
        3: ["lokalnej zmiennej", "return obj", "bez move"],
    },
    "java-v-equals-hashcode": {
        2: ["musi być spójny", "spojny z equals", "spójny z equals"],
        3: ["niemutowaln", "mutacj", "mutowaln", "pol final", "record"],
    },
}

zmienione = 0
for t in V1:
    klucz = t[0]
    if klucz not in POPRAWKI:
        continue
    p = POPRAWKI[klucz]
    if isinstance(t[3], str) and "prompt" in p:
        t[3] = p["prompt"]
    grupy = [list(g) for g in t[4]]
    for idx, nowa in p.items():
        if idx == "prompt":
            continue
        grupy[idx] = list(nowa)
    t[4] = grupy
    zmienione += 1

print("poprawiono zadan:", zmienione, "z", len(V1))

# zapis z powrotem do w1.py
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
print("zapisano w1.py:", len(src), "znakow")
