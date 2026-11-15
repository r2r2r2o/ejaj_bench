# -*- coding: utf-8 -*-
"""Poprawki grup w danych V2 (w3.py)."""
import ast
import pprint

P = "/home/user/llm-bench/tools/etap35_data/w3.py"
ns = {}
exec(open(P, encoding="utf-8").read(), ns)
V2 = [list(t) for t in ns["V2"]]

FIX = {
    "ps-v-obiekt-a-tekst": {
        2: ["opakowuje wynik", "opakowanie", "@() opakowuje"],
        3: ["operator @()", "[array]", "rzutowanie"],
    },
    "wpf-v-inotifypropertychanged": {
        3: ["wywołać zdarzenie", "wywolac zdarzenie", "propertychanged z nazwą",
            "setterze", "seterze"],
    },
    "gcp-v-iam-dziedziczenie": {
        0: ["hierarchii", "organizacja, foldery, projekt"],
        1: ["folder", "projekt, zasób", "zasob"],
        2: ["deny", "polityki odmowy", "polityka odmowy", "warunku przypiętego"],
        3: ["pierwszeństwo", "pierwszenstwo", "sumują", "zezwolenia się sumują"],
    },
    "hurtownia-v-scd2-a-raport": {
        0: ["kilka wersji", "wersji tego samego klienta", "okresem obowiązywania"],
        2: ["zawyżone", "zawyszkone", "policzona wielokrotnie"],
        3: ["aktualności", "aktualnosci", "wersja bieżąca", "wersji obowiązującej"],
    },
    "ml-v-wyciek-target-encoding": {
        0: ["kodowanie średnią celu", "widzi swoją własną wartość"],
        1: ["całym zbiorze", "calym zbiorze", "razem z wierszem"],
        2: ["out-of-fold", "krzyżowej", "krzyzowej"],
        3: ["wygładzać", "wygladzac", "średniej globalnej", "sredniej globalnej"],
    },
    "nuget-v-central-package": {
        2: ["rozjazd", "najwyższą", "najwyzsza", "najbliższą", "najblizsza"],
        3: ["directory.packages.props", "managepackageversionscentrally"],
    },
    "docker-v-arg-a-env": {
        0: ["istnieje tylko", "tylko w czasie"],
        2: ["przenieść do env", "przeniesc do env", "przenieść"],
        3: ["środowiska uruchomionego", "srodowiska uruchomionego", "w obu fazach"],
    },
    "sqlite-v-jeden-pisarz": {
        0: ["jeden pisarz", "jednego pisarza", "tylko jednego"],
        1: ["wal", "write-ahead"],
        2: ["bazy zajętej", "busy timeout", "limit oczekiwania"],
        3: ["kolejce", "serializowan", "jednym wątku", "jednym watku"],
    },
    "android-v-kontekst-wyciek": {
        0: ["kontekst aktywności", "kontekstu aktywności", "kontekstu ekranu"],
        1: ["wyciek pamięci", "wyciek pamieci"],
        2: ["applicationcontext", "kontekstu aplikacji"],
        3: ["singleton", "statyczny", "dłużej niż aktywność", "dluzej niz aktywnosc"],
    },
    "androidsdk-v-uprawnienie-odmowa": {
        0: ["requestpermissions", "poprosić", "poprosic", "prośb", "prosb"],
        1: ["tylko zapowiedź", "tylko zapowiedz", "niebezpiecznych"],
        2: ["poziom api", "poziomie api", "wersji systemu"],
        3: ["cofnąć zgodę", "cofnac zgode", "stan zgody"],
    },
    "wniosk-v-regula-a-wyjatek": {
        0: ["niespójny", "niespojny", "sprzeczny"],
        1: ["nie a albo b", "równoważna", "rownowazna"],
        2: ["z fałszu wynika", "z falszu wynika", "wynika wszystko"],
        3: ["walidacja konsystencji", "konsystencji", "przed wnioskowaniem"],
    },
    "wzorce-v-fabryka-a-di": {
        0: ["tworzenie obiektów", "tworzenie obiektow", "odpowiada za tworzenie"],
        1: ["wstrzykiwanie zależności", "wstrzykiwanie zaleznosci", "dostarczenie"],
        2: ["konstruktory", "tworzenia obiektów", "polityka wyboru"],
        3: ["wstrzyknięta", "wstrzyknieta", "rejestracja w kontenerze"],
    },
    "algorytmika-v-zachlanne-nie-optymalne": {
        0: ["wybór zachłanny", "wybor zachlanny", "własność wyboru"],
        1: ["lokalny optymum", "lokalne optimum", "nie wraca"],
        2: ["programowanie dynamiczne", "zapamiętuje wyniki", "zapamietuje wyniki"],
        3: ["kontrprzykład", "kontrprzyklad", "optymalną podstrukturę", "optymalna podstrukture"],
    },
    "prob-v-wariancja-iloczynu": {
        0: ["nie jest poprawne", "nie jest poprawne", "to nie jest poprawne"],
        2: ["e[x²]", "e[x2]", "średnich zero", "srednich zero"],
        3: ["61", "16 + 9"],
    },
}

for t in V2:
    if t[0] not in FIX:
        continue
    g = [list(x) for x in t[4]]
    for i, nowa in FIX[t[0]].items():
        g[i] = list(nowa)
    t[4] = g

print("poprawiono:", len(FIX))

linie = ["# -*- coding: utf-8 -*-",
         '"""Dane etapu 35, czesc V — druga polowa: 32 zadania (krotki 6-polowe)."""',
         "",
         "V2 = ["]
for t in V2:
    linie.append("    (")
    for pole in t:
        linie.append("        " + pprint.pformat(pole, width=100, sort_dicts=False) + ",")
    linie.append("    ),")
linie.append("]")
src = "\n".join(linie) + "\n"
ast.parse(src)
open(P, "w", encoding="utf-8").write(src)
print("zapisano w3.py")
