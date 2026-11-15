# -*- coding: utf-8 -*-
"""Poprawki grup w danych U (w4.py i w5.py)."""
import ast
import pprint

D = "/home/user/llm-bench/tools/etap35_data"

FIX = {
    "xml-u-schema-a-typ": {
        2: ["xs:", "xsd:", "datatype", "data w złym formacie"],
        3: ["parsowanie mówi", "parsowanie mowi", "walidatora", "oczekiwany typ"],
    },
    "alg-u-pamiec-a-czas": {
        0: ["dodatkowej pamięci", "dodatkowej pamieci", "zużywa dużo"],
        1: ["trade-off", "zamian", "wymian"],
        3: ["punkt przecięcia", "punkt przeciecia", "kwadratow", "skal"],
    },
    "yaml-u-wiele-dokumentow": {
        0: ["trzy myślniki", "trzy myslniki", "separator"],
        2: ["wszystkie dokumenty", "wszystkich dokumentów", "strumień", "strumien"],
        3: ["separator", "wielu dokumentów", "wielu dokumentow"],
    },
    "wpf-u-kolekcja-a-widok": {
        1: ["zwykła lista", "zwykla lista", "milczy", "nie robi"],
        2: ["observablecollection", "zgłasza takie zmiany"],
        3: ["asymetria", "element powiadamia", "kolekcja nie wie"],
    },
    "gcp-u-sa-impersonacja": {
        0: ["token", "krótkotrwały", "krotkotrwaly"],
        1: ["tokencreator", "service account token creator"],
        2: ["nie ma klucza", "zysk", "wycieku", "rotacji"],
        3: ["dwie warstwy", "łańcuchu", "lancuchu", "rejestrowany"],
    },
    "grpc-u-backpressure-strumien": {
        0: ["serwer może wysyłać", "serwer moze wysylac", "nadmiar"],
        1: ["konsument", "odczytuje", "czyta", "kolejkuje"],
        2: ["partiami", "w locie", "ograniczać liczbę", "ograniczac liczbe"],
        3: ["kolejką", "kolejka", "bez odczytu rośnie", "bez odczytu rosnie"],
    },
    "webforms-u-sesja-a-postać": {
        0: ["postback", "post-a", "post"],
        1: ["prg", "post-redirect-get", "przekierowania"],
        2: ["przycisk wstecz", "odświeżenie", "odswiezenie"],
        3: ["znacznik przetworzenia", "już się wykonała", "juz sie wykonala"],
    },
    "docker-u-warstwy-a-rozmiar": {
        0: ["warstwa", "warstwy", "warstw"],
        1: ["nie zmniejsza obrazu", "historii warstw", "zasłania", "zaslania"],
        2: ["jednej instrukcji", "rozdzielenie", "rozdzielenie ich"],
        3: ["wieloetapowe", "artefakty", "etap budowania"],
    },
    "vb-u-watki-a-forma": {
        0: ["invoke", "marshaling"],
        1: ["wątku interfejsu", "watku interfejsu", "tylko z wątku"],
        2: ["wyścig", "wyscig", "uchwyt kontrolki", "między sprawdzeniem"],
        3: ["w środku", "w srodku", "bezpieczniej"],
    },
    "pg-u-blokada-a-transakcja": {
        0: ["pg_locks", "blokady", "łańcuch blokad", "lancuch blokad"],
        1: ["oczekującą", "oczekujaca", "wisi", "identyfikator procesu"],
        2: ["idle in transaction", "porzucona", "bezczynności", "bezczynnosci"],
        3: ["anulować zapytanie", "anulowac zapytanie", "pierwszą z brzegu"],
    },
    "orm-u-sekwencja-a-sesja": {
        0: ["blokada optymistyczna", "pole wersji", "znacznik czasu"],
        1: ["lost update", "utraconej aktualizacji", "współbieżności", "wspolbieznosci"],
        2: ["ostatni zapis wygrywa", "po cichu", "nadpisać"],
        3: ["ponowić operację", "ponowic operacje", "scalić", "scalic"],
    },
    "ef-u-async-w-petli": {
        1: ["n+1", "suma czekań", "suma czekan", "żądanie sieciowe"],
        2: ["kluczy", "klucze", "warunek po zbiorze", "contains"],
        3: ["jednym zapytaniem", "spada do jednego"],
    },
    "kt-u-synchronized-a-korutyny": {
        0: ["blokuje wątek", "blokuje watek", "zablokuje wątek"],
        1: ["mutex", "withlock", "zawiesza korutynę"],
        2: ["wiele korutyn", "obsługiwać wiele", "stoją"],
        3: ["zawęzić sekcję", "zawezic sekcje", "nie trzymać blokady", "niweczy"],
    },
    "androidsdk-u-watki-a-glowny": {
        1: ["zastyg", "egzekwowana", "inaczej egzekwowana"],
        2: ["puli wątków", "puli watkow", "executor", "wątku roboczym"],
        3: ["wątek główny ma tylko", "wynik ma być dostarczony", "dostarczony"],
    },
    "wniosk-u-kolejnosc-regul": {
        1: ["pierwsza dopasowana", "przegląda reguły", "przeglada reguly"],
        2: ["determinizm", "priorytetami", "wagi"],
        3: ["testy regresyjne", "zapisany porządek", "zapisany porzadek"],
    },
    "anomalie-u-sezon-a-alarm": {
        0: ["profil", "profilu", "profil dla"],
        1: ["ta sama godzina", "ten sam dzień", "slot", "slotu"],
        2: ["reszt", "reszcie", "odjąć oczekiwaną", "odjac oczekiwana"],
        3: ["dni robocze", "weekend", "świąt", "swiat"],
    },
    "wzorce-u-obserwator-a-wyciek": {
        0: ["lista rośnie", "lista rosnie", "referencje do obserwatorów"],
        1: ["odsubskrybować", "odsubskrybowani", "odpięcie", "odpiecie"],
        2: ["dłużej", "dluzer", "żyje dłużej", "zyje dluzej"],
        3: ["cyklu życia", "cyklu zycia", "słabych referencji", "slabych referencji"],
    },
    "algorytmika-u-heurystyka-nie-gwarancja": {
        0: ["górnej granicy", "gornej granicy", "rozwiązanie referencyjne", "rozwiazanie referencyjne"],
        1: ["reprezentatywnych", "instancjach", "rozkład wyników", "rozklad wynikow"],
        3: ["najgorszy przypadek", "najgorszym", "ryzyko gorszej"],
    },
    "prob-u-rozklad-sumy": {
        1: ["spójnikiem", "spojnikiem", "wszystkie naraz", "różne konstrukcje", "rozne konstrukcje"],
        2: ["splot", "konwolucj", "normalnego", "normaln"],
        3: ["wariancji", "wariancja", "średnią", "srednia"],
    },
}

for plik, nazwa in (("w4.py", "U2"), ("w5.py", "U3"), ("w2.py", "U1")):
    P = f"{D}/{plik}"
    ns = {}
    exec(open(P, encoding="utf-8").read(), ns)
    dane = [list(t) for t in ns[nazwa]]
    zmienione = 0
    for t in dane:
        if t[0] not in FIX:
            continue
        g = [list(x) for x in t[4]]
        for i, nowa in FIX[t[0]].items():
            g[i] = list(nowa)
        t[4] = g
        zmienione += 1
    if not zmienione:
        continue
    linie = ["# -*- coding: utf-8 -*-", '"""Dane etapu 35, czesc U."""', "", f"{nazwa} = ["]
    for t in dane:
        linie.append("    (")
        for pole in t:
            linie.append("        " + pprint.pformat(pole, width=100, sort_dicts=False) + ",")
        linie.append("    ),")
    linie.append("]")
    src = "\n".join(linie) + "\n"
    ast.parse(src)
    open(P, "w", encoding="utf-8").write(src)
    print(f"{plik}: poprawiono {zmienione} zadan")
