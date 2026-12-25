#!/usr/bin/env python3
"""Odtwarzalny dobór kolejnych partii kart rozszerzenia `core-v1`.

Procedura z `docs/rozszerzenie-core-v1-*.md`, zapisana jako kod:

1. Pierwotna pula: odpowiedzi z `results/bench-20261211-155835.json` z pełnym zapisem,
   zakończeniem `stop`, liczbą tokenów w granicach limitu wysłanego w żądaniu,
   oceną `scored` i efektywnym poleceniem (system + użytkownik) zgodnym z
   `results/runspec-9e0a390d7cb4.json`. Na tym rejestrze: 1013 odpowiedzi.
   Partie z innego przebiegu zapisują parę ścieżek w `ZRODLA_PARTII`;
   te same warunki obowiązują dla każdej puli.
2. Wyłączenia: kandydaci z `manifest/core-v1.json` obecni w puli (61), klucze
   wszystkich partii z `PARTIE` oraz bliskie duplikaty z `BLISKIE_DUPLIKATY`.
3. Kwota: rosnący SHA-256 tekstu `core-extension-v1:<klucz>`. Bliski duplikat
   w kwocie zastępuje następny klucz spoza kwoty, na tym samym miejscu.
4. Pierwsza partia ma jawne kwoty dziedzin. Kolejne biorą N kluczy na grupę:
   po jednym z dziedzin w kolejności malejących kwot pierwszej partii (remis:
   kolejność listy), z pominięciem dziedzin wyczerpanych. Wykonanie dzieli N
   na `code` i `sql` w proporcji 7:3 z zaokrągleniem połowy w górę; miejsce
   wyczerpanego `sql` przechodzi na kolejne klucze `code` (decyzja autora partii
   76–100). Grupy bez wykonania obejmują tylko zadania tekstowe.
   Miejsca, których wyczerpana grupa nie zapełni, przechodzą po jednym na
   grupy z zapasem, w kolejności grup; dodatkowy klucz grupy to następny
   w jej rotacji dziedzin (decyzja autora partii 101–125).
5. Kolejka rotuje grupy: Liczby, Logika, Język, Struktury, Wykonanie.
6. Reguła 2 (od partii 188–237, gdy dziedziny reguły 1 się wyczerpały): te same
   grupy i kroki 3–5, ale nowe dziedziny z `DZIEDZINY_REGULY_2`, a Wykonanie
   bierze N zadań `code` z dowolnej dziedziny (bez podziału na `sql`).
7. Reguła 3 (od partii 338–387, gdy dziedziny reguły 2 się wyczerpały): jak
   reguła 2, ale po wyczerpaniu wszystkich dziedzin grupy z `DZIEDZINY_REGULY_2`
   grupa bierze dalej, w tej samej rotacji, z dziedzin `DZIEDZINY_REGULY_3`.
8. Reguła 4 (od partii 488–537): po wyczerpaniu dwóch poziomów z reguły 3
   grupa bierze dalej z `DZIEDZINY_REGULY_4`. Wykonanie nie zmienia rodzaju zadań.
9. Reguła 5 (od partii 538–587): czwarty poziom `DZIEDZINY_REGULY_5` dla grup,
   którym zabrakło kluczy; Język nie dostaje nowego poziomu.
10. Reguła 6 (od partii 638–687): piąty poziom `DZIEDZINY_REGULY_6` z dziedzin
   spoza wcześniejszych poziomów, przypisanych grupom tematycznie.
11. Reguła 7 (od partii 832–859): grupy tekstowe jak w regule 6, a Wykonanie
   bierze kod każdego rodzaju z `RODZAJE_REGULY_7`, nie tylko `code`.
12. Reguła 8 (od partii 932–981): jak reguła 7, a Wykonanie bierze też `sql`,
   które należało do tej grupy w regule 1.

13. Reguła 9 (partia 1032–1044): wszystkie zadania z `PRZYWROCONE`, bez kwot. Grupa
    wynika z rodzaju i dziedziny, a w grupie kolejność ustala SHA jak w kroku 3.
14. Reguła 10 (od partii 1045–1119): jak reguła 8, a Wykonanie bierze też `java`, `kotlin`
    i `postgres`.
15. Reguła 11 (od partii 1120–1194): jak reguła 10, ale grupy tekstowe biorą najpierw z dziedzin
    reguły 1, do których reguły 2–10 nie sięgały, a zadania z `PIERWSZENSTWO` idą pierwsze w grupie.

Narzędzie nie czyta treści odpowiedzi ani ocen: z zapisu bierze tylko metadane
zakończenia i to, czy odpowiedź istnieje.

    python tools/dobor_rozszerzenia_rdzenia.py --sprawdz     # odtwórz partie z PARTIE
    python tools/dobor_rozszerzenia_rdzenia.py --nastepna 3  # zaproponuj kolejną partię (reguła 11)

Nową partię dopisz do `PARTIE` razem z jej dokumentem; ocenę bliskiego
duplikatu (decyzja autora) dopisz do `BLISKIE_DUPLIKATY` i opisz w dokumencie.
Zmiana polecenia zadania z puli usuwa je z puli, więc `--sprawdz` zgłosi wtedy
rozjazd z dokumentem zamiast cicho wybrać inny klucz.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys
from typing import Callable, Iterable

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

DOCS = REPO / "docs"
WYNIKI = REPO / "results" / "bench-20261211-155835.json"
RUNSPEC = REPO / "results" / "runspec-9e0a390d7cb4.json"
LISTA_RDZENIA = REPO / "manifest" / "core-v1.json"
SOL = "core-extension-v1"

GRUPY = ("Liczby", "Logika", "Język", "Struktury", "Wykonanie")
# Kwoty pierwszej partii; kolejność na liście rozstrzyga remisy.
KWOTY_PIERWSZEJ = {
    "Liczby": (("matematyka", 3), ("prawdopodobienstwo", 3), ("statystyka", 2), ("macierze", 2)),
    "Logika": (("logika", 4), ("wnioskowanie", 4), ("rozumowanie", 2)),
    "Język": (("angielski", 4), ("polski", 3), ("instrukcje", 3)),
    "Struktury": (("json", 3), ("yaml", 2), ("xml", 2), ("csv", 3)),
}
WYKONANIE_PIERWSZEJ = (("code", 7), ("sql", 3))
DZIEDZINY_KODU = frozenset({"kod", "algorytmy", "algorytmika", "debug", "struktury_danych"})
DZIEDZINY_SQL = frozenset({"dane", "sqlite"})
# Reguła 2 (decyzja autora partii 188–237): dziedziny reguły 1 wyczerpały się
# w partii 151–187. Nowe dziedziny w tych samych grupach, w kolejności malejącej
# liczby kluczy tekstowych pozostałych w puli po partii 151–187 (remis:
# alfabetycznie). Wykonanie: `code` z dowolnej dziedziny; zadania c, cpp, cs i ts
# pominięto, bo wymagają kompilatorów spoza izolowanego środowiska testów.
DZIEDZINY_REGULY_2 = {
    "Liczby": ("fizyka", "wektory", "probabilistyka"),
    "Logika": ("filozofia", "adversarial", "bledy", "anomalie"),
    "Język": ("wiedza", "llm", "wzorce"),
    "Struktury": ("logo", "regex", "dane"),
}
# Reguła 3 (decyzja autora partii 338–387): dziedziny reguły 2 wyczerpały się
# w tej partii. Każda grupa dostaje drugi poziom dziedzin, używany dopiero po
# wyczerpaniu pierwszego; kolejność: malejąca liczba kluczy tekstowych
# pozostałych w puli po kartach 338–374 (remis: alfabetycznie).
DZIEDZINY_REGULY_3 = {
    "Liczby": ("kryptografia", "ml"),
    "Logika": ("algorytmy", "debug"),
    "Język": ("programowanie", "linux", "git"),
    "Struktury": ("struktury_danych", "soap", "rest"),
}
# Trzeci poziom dziedzin, zatwierdzony dla partii 488–537. W obrębie grupy
# kolejność wynika z liczby pozostałych kluczy (remis: alfabetycznie).
DZIEDZINY_REGULY_4 = {
    "Liczby": ("olap", "powerbi"),
    "Logika": ("python", "algorytmika", "kod"),
    "Język": ("javascript", "csharp"),
    "Struktury": ("hurtownia", "grpc", "postgres"),
}
# Czwarty poziom dziedzin, zatwierdzony dla partii 538–587. Język ma zapas
# w JavaScripcie i C#, więc nie dostaje nowego poziomu. W obrębie grupy
# kolejność wynika z liczby pozostałych kluczy (remis: alfabetycznie).
DZIEDZINY_REGULY_5 = {
    "Liczby": ("gcp", "azure", "aws"),
    "Logika": ("c", "typescript", "java"),
    "Język": (),
    "Struktury": ("docker", "kubernetes", "terraform"),
}
# Piąty poziom dziedzin, zatwierdzony dla partii 638–687: reguła 5 dawała już
# tylko 24 karty, a pozostałe klucze tekstowe należały do dziedzin spoza
# wcześniejszych poziomów. Przydział do grup tematyczny (decyzja autora); w
# obrębie grupy kolejność wynika z liczby pozostałych kluczy (remis: alfabetycznie).
DZIEDZINY_REGULY_6 = {
    "Liczby": ("narzedzia", "msbuild", "nuget"),
    "Logika": ("android", "androidsdk", "vbnet", "cpp", "windbg", "kotlin"),
    "Język": ("bash", "powershell"),
    "Struktury": ("mvvm", "winforms", "wpf", "entityframework", "webforms", "orm",
                  "nhibernate", "wcf", "sqlite"),
}
# Reguła 7 (partia 832–859): po kartach 1–831 w pełnym przebiegu zostały tylko
# zadania kodowe innych rodzajów niż `code`. C i C++ mają gcc/g++ w izolacji WSL,
# pozostałe rodzaje ocenia analiza statyczna.
RODZAJE_REGULY_7 = frozenset({"code", "c", "cpp", "cs", "ts", "tf", "json"})
# Reguła 8 (partia 932–981): z rodzajów reguły 7 zostało 5 zadań. `sql` działa w izolacji
# WSL i było w Wykonaniu od reguły 1. Java, Kotlin i PostgreSQL nie mają tam narzędzi.
RODZAJE_REGULY_8 = RODZAJE_REGULY_7 | {"sql"}
# Reguła 10 (partia 1045–1119): zadania reguły 8 się wyczerpały. JDK i kotlinc leżą w `tools/`,
# a `postgres` działa przez PGlite z `tools/pg`; wszystkie trzy uruchamia izolacja WSL.
RODZAJE_REGULY_10 = RODZAJE_REGULY_8 | {"java", "kotlin", "postgres"}
REGULA_BIEZACA = 11
# klucz pominięty -> karta, której jest bliskim duplikatem (decyzja autora partii)
BLISKIE_DUPLIKATY = {
    "instr-u-wieloetapowe": "instr-u-lancuch-przeksztalcen",
    "csv-v-bom-na-poczatku": "csv-h-bom-utf8",
    "rozum-zbiornik": "mat-hard-3-zbiornik",
    # decyzje autora przy doborze partii 101–125
    "yaml-pulapka-tabulatory": "yaml-h-wciecie-tabulatorem",
    "xml-h-cdata-a-encje": "xml-h-cdata-vs-escape",
    "xml-v-przestrzenie-nazw-prefiks": "xml-h-namespaces",
    "pl-v-imieslowy-okolicznikowy": "pl-v-imieslow",
    "stat-hard-1-bayes-medyczny": "prob-bayes-test",
    "en-h-preposition": "en-collocations",
    "log-planowanie-hanoi": "u-top-python-hanoi",
    "en-u-register-shift": "en-register",
    "en-h-present-perfect-past": "en-grammar-tense",
    "zagadka-krzesla": "rozum-pulapka-dwa-pociagi",
    # decyzje autora przy doborze partii 126–150
    "rozum-h-trzy-pudelka-etykiety": "rozum-u-trzy-etykiety",
    "rozum-v-kto-zawsze-klamie": "logika-rycerze",
    "prawd-h-warunkowanie-i-prawdopodobienstwo-odwrotne": "prob-bayes-test",
    "rozum-srednia": "mat-srednia-wazona",
    "stat-hard-2-wariancja": "stat-odchylenie",
    "zagadka-wiek": "rozum-pulapka-wiek",
    "prob-drzewo": "prob-urny-bayes",
    "mat-u-dowod-nie-wprost": "log-dowod-wprost",
    "v-top-bayes-trzy-maszyny": "prob-bayes-maszyny",
    "stat-h-odchylenie-n-czy-n-minus-1": "stat-odchylenie",
    "v-top-rycerze-trzy": "logika-rycerze",
    "stat-hard-5-mediana-parzysta": "basic-mediana-3",
    "stat-u-test-wielokrotny": "stat-u-wielokrotne-testowanie",
    "prawd-h-co-najmniej-jedno": "stat-hard-4-rozklad-dwumianowy",
    # decyzje autora przy doborze partii 151–200
    "mat-prawdopodobienstwo": "prob-bez-zwracania",
    "prob-przynajmniej-jedna-szostka": "stat-hard-4-rozklad-dwumianowy",
    "logika-u-implikacja-ktora-jest-prawdziwa": "wniosk-v-z-falszu-wynika-wszystko",
    "logika-ryzyko": "prob-bayes-test",
    "prob-bayes-choroba": "prob-bayes-test",
    "prob-rozkład-dwumianowy": "stat-rozklad-dwumianowy",
    "mat-procent-skladany": "mat-procent-skladany-lata",
    "v-top-pociagi-mucha": "rozum-pulapka-dwa-pociagi",
    "mat-hard-6-prawdopodobienstwo-urodzin": "u-top-urodziny-23",
    "mat-uklad-macierzowy": "mat-uklad-rownan",
    "mat-pulapka-srednia-szybkosci": "v-top-srednia-harmoniczna",
    "mat-ciagi": "rozum-v-wytarta-liczba",
    "mat-mnozenie-2x3": "mat-mnozenie",
    "u-top-det-macierz": "mat-wyznacznik-3x3",
    "prob-niezalezne-zdarzenia": "prawd-h-niezalezne-nie-rozaczne",
    "prob-warunkowe-parzyste": "prob-sum-2-kostki",
    "prawd-v-bez-zwracania-i-wzor": "prob-karty-as",
    "mat-fibonacci": "v-top-macierz-fibonacci",
    "mac-v-rzad-a-istnienie-rozwiązania": "mac-u-macierz-odwrotna-nie-istnieje",
    "basic-srednia": "mat-srednia-wazona",
    "mat-vhard-2-trojkat-herona": "mat-geometria-trojkat",
    "mat-hard-4-srednia-harmoniczna": "v-top-srednia-harmoniczna",
    "mat-pulapka-procent-procent": "mat-hard-2-sklada-sie",
    "mat-suma-gaussa": "rozum-v-wytarta-liczba",
    "v-top-wiek-ojciec-syn": "rozum-pulapka-wiek",
    "v-top-zbiornik-trzy-krany": "mat-hard-3-zbiornik",
    "mat-geometria": "mat-pitagoras",
    "mat-vhard-5-logika-liczba": "u-top-zera-silnia",
    "mat-hard-5-procent-skladowany": "mat-procent-skladany-lata",
    "mat-lotto": "mat-kombinatoryka",
    # decyzje autora przy doborze partii 188–237 (reguła 2)
    "v-top-mnozenie-macierzy": "mat-mnozenie",
    "fil-e-de-morgan": "log-negacja-zlozona",
    "dane-h-srednia-ze-srednich-bez-wag": "mat-srednia-wazona",
    "dane-statystyka": "stat-odchylenie",
    "xml-parse": "xml-xpath",
    "basic-stolica-francji": "wiedza-stolice",
    "vec-wymiar-przestrzeni": "mat-wyznacznik-3x3",
    "logo-kwadrat": "logo-trojkat",
    "fil-b-implikacja": "wniosk-v-z-falszu-wynika-wszystko",
    "logo-gwiazda": "logo-trojkat",
    # decyzje autora przy doborze partii 238–287 (reguła 2)
    "regex-h-kotwica-wielolinijkowa": "rx-h-kotwica-wielolinijkowa",
    "u-top-monty-hall": "prob-monty-hall",
    "bledy-h-retry-bez-idempotencji": "bledy-u-timeout-a-states",
    "logo-zmienna": "logo-trojkat",
    "fiz-pulapka-jednostki": "mat-pulapka-przelicznik",
    "prob-u-warunkowanie-na-zdarzeniu-ktore-nie-zaszkodzilo": "prawd-u-warunkowanie-na-niezajsciu",
    "anom-u-szum-zygzak": "anom-h-skoki-poziomu-a-pojedyncze-szczyty",
    "adv-e-woda-50-stopni": "fiz-cieplo",
    "bledy-v-retry-bez-idempotencji": "bledy-u-timeout-a-states",
    "adv-h-rycerz-klamca-paradoks": "logika-u-zdanie-o-sobie",
    # decyzje autora przy doborze partii 288–337 (reguła 2)
    "fiz-h-masa-a-ciezar": "wiedza-v-fizykа-podstawy",
    "rx-u-catastrophe-ograniczenia": "regex-u-katastroficzne-cofanie",
    "rx-h-lacznosc-kwantfikatorow": "rx-greedy",
    "anomalie-u-sezon-a-alarm": "anomalie-h-sezonowosc-podwojna",
    "dane-pulapka-procent-od-procentu": "mat-procent-punkty",
    "vec-u-rozklad-na-baze": "vec-u-baza-zmiana",
    "logo-procedura": "logo-h-prostokat-procedura",
    "logo-analiza-obrotu": "logo-h-petla-kat",
    "logo-u-gwiazda-zmienna": "logo-u-spirala",
    "wzorce-pulapka-singleton": "wzorce-v-singleton-w-testach-rownoleglych",
    "vec-u-objętość-tetraedru": "vec-u-objętość",
    "rx-v-zachlanne-a-leniwe": "rx-greedy",
    "wzorce-u-obserwator-a-wyciek": "wzorce-v-obserwator-ktory-nie-odsubskrybowuje",
    "vec-kat-miedzy": "vec-kat-cos",
    "vec-iloczyn-mieszany": "vec-u-objętość",
    # decyzje autora przy doborze partii 338–387 (reguła 3)
    "wzorce-h-singleton-w-testach": "wzorce-v-singleton-w-testach-rownoleglych",
    "fil-m-paradoks-russella": "adv-v-zbior-wszystkich-zbiorow",
    "fiz-pulapka-srednia-predkosc": "v-top-srednia-harmoniczna",
    "vec-pole-trojkata": "vec-v-iloczyn-wektorowy-pole",
    "fiz-oporniki": "fiz-v-opor-zastepczy",
    "vec-v-prostopadlosc": "vec-prostopadlosc",
    "logo-analiza-figury": "logo-szesciokat",
    "fil-b-koniunkcja": "fil-b-alternatywa",
    "rest-h-idempotencja": "rest-idempotencja",
    "soap-u-utrzymanie-kontraktu": "soap-u-migracja-na-rest",
    "basic-fizzbuzz-slownie": "kod-fizzbuzz",
    # decyzje autora przy doborze partii 388–437 (reguła 3)
    "crypto-hash-sol": "crypto-v-hash-do-hasel",
    "crypto-rsa-pulapka-phi": "crypto-rsa-wykladniki",
    # decyzje autora przy doborze partii 438–487 (reguła 3)
    "ml-v-wyciek-z-przyszlosci": "ml-h-cecha-przyszla",
    "ml-h-dokladnosc-mylaca": "ml-u-niezbalansowane-klasy",
    "edge-regex-catastrophic": "regex-u-katastroficzne-cofanie",
    "prog-v-timeout-nie-przerywa": "bledy-u-timeout-a-states",
    "linux-sed-zamiana": "linux-sed",
    # decyzje autora przy doborze partii 488–537 (reguła 4)
    "u-top-hanoi-64": "u-top-python-hanoi",
    "git-v-cherry-pick": "git-cherry-pick",
    "git-real-tag": "git-tag",
    "algorytmika-h-zachlanne-nie-optymalne": "alg-greedy-kontrprzyklad",
    "algorytmika-u-koszt-amortyzowany": "alg-h-zlozonosc-amortyzowana",
    # decyzje autora przy doborze partii 538–587 (reguła 5)
    "py-v-gil-i-watki": "py-u-gil-a-watki",
    "python-h-domyslny-argument": "py-v-domyslny-argument-mutowalny",
    "js-nullish": "edge-falsy-zero",
    "cs-h-struktura-vs-klasa": "cs-h-struct-mutacja",
    # decyzje autora przy doborze partii 588–637 (reguła 5)
    "terraform-v-stan-zdalny-blokada": "terraform-h-stan",
    "azure-h-identity-dostep": "azure-u-managed-identity",
    # decyzje autora przy doborze partii 638–687 (reguła 6)
    "docker-h-env-arg": "docker-v-arg-a-env",
    "docker-build-cache": "docker-h-warstwy-cache",
    "docker-h-kopiowanie-a-cache": "docker-h-warstwy-cache",
    "docker-podstawy": "docker-h-warstwy-cache",
    "js-async-await": "js-u-microtask-a-makrotask",
    "js-h-petla-zamkniecie": "js-closure",
    "gcp-h-klucz-konta-serwisowego": "gcp-h-konto-uslugi-klucz",
    "azure-pulapka-klucz-w-kodzie": "azure-u-managed-identity",
    "k8s-pulapka-brak-limits": "k8s-u-requests-a-limits",
    "kt-u-singleton-stan-globalny": "wzorce-v-singleton-w-testach-rownoleglych",
    "vb-u-struktura-kopia": "cs-h-struct-mutacja",
    "bash-h-ifs-i-spacje": "linux-h-null-separator",
    "windbg-pulapka-symbole": "windbg-v-symbole-prywatne",
    "ef-u-async-w-petli": "orm-n-plus-one",
    "msbuild-h-konfiguracja-warunkowa": "msbuild-config",
    # decyzje autora partii 688–737
    "ps-u-blad-a-terminacja": "ps-blad-terminating",
    "tool-tar-archiwum": "linux-tar",
    "tool-systemd-unit": "linux-systemd",
    "tool-h-docker-warstwy": "docker-h-warstwy-cache",
    "wcf-u-diagnostyka-rozproszona": "soap-u-korelacja-i-diagnostyka",
    "nhibernate-u-sesja-a-watki": "ef-u-dlugo-zyjacy-kontekst",
    "mvvm-u-cykl-zycia-modelu": "wzorce-v-obserwator-ktory-nie-odsubskrybowuje",
    "orm-u-sekwencja-a-sesja": "orm-u-wspolbieznosc-optymistyczna",
    "nh-h-aktualizacja-cala": "orm-u-wspolbieznosc-optymistyczna",
    "android-h-obrot-ekranu": "android-u-obrot-a-stan",
    "androidsdk-u-watki-a-glowny": "android-pulapka-ui-watku",
    "mvvm-inotify": "wpf-pulapka-mvvm-brak-powiadomien",
    "mvvm-h-powiadomienie-brak": "wpf-pulapka-mvvm-brak-powiadomien",
    "nh-h-n-plus-jeden": "orm-n-plus-one",
    "sqlite-u-synchronizacja-offline": "android-u-baza-offline-sync",
    "orm-h-zapytanie-w-petli": "orm-n-plus-one",
    "wpf-v-inotifypropertychanged": "wpf-pulapka-mvvm-brak-powiadomien",
    "wpf-u-kolekcja-a-widok": "wpf-h-kolekcja-bez-odswiezania",
    "mvvm-h-kolekcja-nowa": "wpf-h-kolekcja-bez-odswiezania",
    "wpf-u-testowanie-modeli-widoku": "mvvm-u-testowanie-modelu",
    "ef-u-konflikt-wspolbieznosci": "orm-u-wspolbieznosc-optymistyczna",
    "winforms-h-cross-thread": "winforms-watki-ui",
    "winforms-h-invoke-a-async": "winforms-watki-ui",
    "webforms-pulapka-isenpostback": "webforms-h-viewstate-wielokrotnosc",
    # decyzje autora przy doborze partii 765–814
    "prob-h-oczekiwana-liczba-prob": "prawd-v-pierwsza-szostka",
    "dane-pulapka-mediana": "stat-h-srednia-a-mediana-dochnen",
    "logo-u-drzewo-binarne": "logo-rekurencja",
    "logo-pulapka-kat": "logo-h-petla-kat",
    "v-top-regex-email": "rx-email",
    "debug-mutable-default": "py-pulapka-mutable-default",
    "adv-b-kwadratowe-kolo": "adv-b-pies-kot",
    # decyzje autora przy doborze partii 832–859
    "adv-v-paradoks-zenona": "fil-m-zenon",
    "rx-h-katastrofalny-backtracking": "regex-u-katastroficzne-cofanie",
    "ds-v-amortyzowany-koszt": "alg-h-zlozonosc-amortyzowana",
    "rest-u-paginacja-kursor": "rest-paginacja",
    "llm-kwantyzacja": "llm-u-kwantyzacja",
    "crypto-rot13": "crypto-cezar",
    "crypto-h-sol-unikalna": "crypto-v-hash-do-hasel",
    # decyzje autora przy doborze partii 860–909
    "logo-h-kat-zewnetrzny": "logo-h-petla-kat",
    "llm-h-temperatura": "llm-halucynacje",
    "ml-v-rozklad-danych": "ml-u-dryf-a-progi",
    # decyzje autora przy doborze partii 932–981
    "sqlite-h-wspolbiezny-dostep": "sqlite-v-wsad-bulk",
    "pbi-v-dax-ignorowanie-filtru": "pbi-pulapka-dax-filtr",
    "olap-u-współczynnik-u-dynamiczny": "pbi-pulapka-dax-filtr",
    "olap-u-grupowanie-sets-macierz": "olap-h-grupowanie-sets",
    "llm-u-zanieczyszczenie-testu": "llm-ewaluacja",
    "anom-u-dane-ktorych-nikt-nie-zmierzyl": "anom-u-dwie-metryki-przeciwne",
    "adv-e-kwadrat-trojkat": "adv-b-pies-kot",
    # decyzje autora przy doborze partii 982–1031
    "ds-v-hash-atak-kolizjami": "alg-v-hash-kolizje",
    "prog-u-hash-i-degeneracja": "alg-v-hash-kolizje",
    "git-bisect": "tool-git-bisect",
    "u-top-jozefat-100": "v-top-jozefat-python",
    "linux-awk-suma": "linux-awk-sum",
    "linux-xargs": "linux-h-null-separator",
    "debug-u-wyscig": "prog-u-wspoldzielony-licznik-watki",
    "debug-u-pamiec-rosnaca": "java-u-wyciek-pamieci",
    "aws-v-iam-policy-arn": "aws-u-iam-rola-a-zaufanie",
    "hurtownia-u-obrazenia-wolumenowe": "olap-u-semi-additive",
    "pbi-h-metryka-nie-liczy": "powerbi-u-context-transition",
    "hurtownia-h-scd2": "hurtownia-v-scd2-a-raport",
    "py-v-domyslny-argument-a-rekurencja": "py-v-domyslny-argument-mutowalny",
    # decyzje autora przy doborze partii 1045–1119
    "ts-v-never-wyczerpanie": "ts-h-wyczerpujaca-unia",
    "grpc-v-deadline-propagacja": "grpc-v-deadline-przez-posrednika",
    "grpc-h-strumien-wolny-konsument": "grpc-u-backpressure-strumien",
    "grpc-h-streaming-bez-backpressure": "grpc-u-backpressure-strumien",
    "java-u-poziom-izolacji": "postgres-v-read-committed-i-niepowtarzalny-odczyt",
    "java-v-flaga-stopu": "java-u-watki-a-widocznosc",
    # decyzje autora przy doborze partii 1120–1194
    "json-h-null-a-brak-klucza": "json-h-null-vs-brak",
    "stat-pulapka-srednia-mediana": "stat-h-srednia-a-mediana-dochnen",
    "prob-pulapka-urodziny": "u-top-urodziny-23",
    "stat-h-korelacja-nie-przyczynowosc": "stat-korelacja",
    "mat-pulapka-0-9": "prog-h-porownanie-float",
    "wnios-klamca-paradoks": "fil-v-paradoks-klamcy-formalnie",
    "v-top-bayes-medyczny": "prob-bayes-test",
    "stat-p-wartosc": "stat-h-pvalue-to-nie-szanse",
    "yaml-u-bezpieczne-wczytywanie": "yaml-safe-load",
    "yaml-v-kotwice-merge": "yaml-zakotwiczenia",
    "json-v-merge-patch-null": "json-v-merge-patch-tablica",
    "edge-przelanie": "logika-planowanie",
    "v-top-waga-dziewiec": "zagadka-falszywa-moneta",
    "yaml-v-tabulator": "yaml-h-wciecie-tabulatorem",
    "log-rycerze-trzy": "v-top-rycerze-trzy",
    "log-paradoks-stos": "fil-u-paradoks-postepu",
}
# Zadania uznane za duplikaty, które po ponownym przeglądzie sprawdzają co innego niż
# wskazana karta. Dawne wpisy zostają powyżej, bo bez nich wcześniejsze partie wybrałyby inne klucze.
PRZYWROCONE = frozenset({
    "adv-e-woda-50-stopni",
    "algorytmika-h-pamiec-rekurencji",
    "debug-h-off-by-one-indeks",
    "debug-u-wyscig",
    "en-h-present-perfect-past",
    "k8s-pulapka-brak-limits",
    "mac-v-rzad-a-istnienie-rozwiązania",
    "mat-vhard-5-logika-liczba",
    "stat-h-odchylenie-n-czy-n-minus-1",
    "v-top-regex-email",
    "v-top-rycerze-trzy",
    "vec-u-rozklad-na-baze",
    "xml-parse",
})
# Zadania przywrócone po ponownym przeglądzie, których żadna wcześniejsza pula nie zawiera: od reguły 11
# idą pierwsze w swojej grupie.
PIERWSZENSTWO = frozenset({"azure-h-prywatny-punkt", "csv-u-wielowierszowy-parse"})
# dokument partii -> liczba kart na grupę (None: jawne kwoty pierwszej partii), reguła doboru
PARTIE: tuple[tuple[str, int | None, int], ...] = (
    ("rozszerzenie-core-v1-50.md", None, 1),
    ("rozszerzenie-core-v1-51-60.md", 2, 1),
    ("rozszerzenie-core-v1-61-75.md", 3, 1),
    ("rozszerzenie-core-v1-76-100.md", 5, 1),
    ("rozszerzenie-core-v1-101-125.md", 5, 1),
    ("rozszerzenie-core-v1-126-150.md", 5, 1),
    ("rozszerzenie-core-v1-151-187.md", 10, 1),
    ("rozszerzenie-core-v1-188-237.md", 10, 2),
    ("rozszerzenie-core-v1-238-287.md", 10, 2),
    ("rozszerzenie-core-v1-288-337.md", 10, 2),
    ("rozszerzenie-core-v1-338-387.md", 10, 3),
    ("rozszerzenie-core-v1-388-437.md", 10, 3),
    ("rozszerzenie-core-v1-438-487.md", 10, 3),
    ("rozszerzenie-core-v1-488-537.md", 10, 4),
    ("rozszerzenie-core-v1-538-587.md", 10, 5),
    ("rozszerzenie-core-v1-588-637.md", 10, 5),
    ("rozszerzenie-core-v1-638-687.md", 10, 6),
    ("rozszerzenie-core-v1-688-737.md", 10, 6),
    ("rozszerzenie-core-v1-738-764.md", 10, 6),
    ("rozszerzenie-core-v1-765-814.md", 10, 6),
    ("rozszerzenie-core-v1-815-831.md", 10, 6),
    ("rozszerzenie-core-v1-832-859.md", 10, 7),
    ("rozszerzenie-core-v1-860-909.md", 10, 7),
    ("rozszerzenie-core-v1-910-931.md", 10, 7),
    ("rozszerzenie-core-v1-932-981.md", 10, 8),
    ("rozszerzenie-core-v1-982-1031.md", 10, 8),
    ("rozszerzenie-core-v1-1032-1044.md", 10, 9),
    ("rozszerzenie-core-v1-1045-1119.md", 15, 10),
    ("rozszerzenie-core-v1-1120-1194.md", 15, 11),
)
# Partie spoza pierwotnego przebiegu zapisują własną parę wynik–RunSpec.
ZRODLA_PARTII: dict[str, tuple[pathlib.Path, pathlib.Path]] = {
    "rozszerzenie-core-v1-765-814.md": (
        REPO / "results/core-v1-765-814/bench-20261221-011116.json",
        REPO / "results/core-v1-765-814/runspec-19ca1b4fefc1.json",
    ),
    "rozszerzenie-core-v1-815-831.md": (
        REPO / "results/core-v1-765-814/bench-20261221-011116.json",
        REPO / "results/core-v1-765-814/runspec-19ca1b4fefc1.json",
    ),
    "rozszerzenie-core-v1-860-909.md": (
        REPO / "results/core-v1-860-909/bench-20261222-145232.json",
        REPO / "results/core-v1-860-909/runspec-7795acaabc04.json",
    ),
    "rozszerzenie-core-v1-910-931.md": (
        REPO / "results/core-v1-860-909/bench-20261222-145232.json",
        REPO / "results/core-v1-860-909/runspec-7795acaabc04.json",
    ),
    "rozszerzenie-core-v1-932-981.md": (
        REPO / "results/core-v1-932-981/bench-20261224-003829.json",
        REPO / "results/core-v1-932-981/runspec-3804e83e4a1c.json",
    ),
    "rozszerzenie-core-v1-982-1031.md": (
        REPO / "results/core-v1-982-1031/bench-20261224-101506.json",
        REPO / "results/core-v1-982-1031/runspec-8926858777e8.json",
    ),
    "rozszerzenie-core-v1-1032-1044.md": (
        REPO / "results/core-v1-1032-1044/bench-20261224-105914.json",
        REPO / "results/core-v1-1032-1044/runspec-6519fc41610a.json",
    ),
    "rozszerzenie-core-v1-1045-1119.md": (
        REPO / "results/core-v1-1045-1119/bench-20261224-151745.json",
        REPO / "results/core-v1-1045-1119/runspec-a2a450626f8d.json",
    ),
    "rozszerzenie-core-v1-1120-1194.md": (
        REPO / "results/core-v1-1120-1194/bench-20261224-202211.json",
        REPO / "results/core-v1-1120-1194/runspec-1967a59ae36d.json",
    ),
}

# Polecenia doprecyzowane po doborze partii: SHA-256 wysłanej treści. Karta zostaje w odtwarzanej partii,
# ale odpowiedź na dawne polecenie nie nadaje się już do oceny.
POLECENIA_PRZED_ZMIANA = {
    "en-u-modal-epistemic": "04f6c270f94713f28a873b7847dcd497b9486f8bac46c0fb0c978a2be61e5cca",
    "logika-planowanie": "f43b4474ce54f604fa238db817485b066dae2cb8f9e4eac19e03cbfa62180de7",
    "stat-vhard-3-pulapka-sredniej": "ac937066c8c9df58fd6977ccf49d3d7466b59eead699203791995ba48c5e9696",
    "edge-schody": "137a553bf03cc2c8fe98e896b0a6938d48cec441ca4be6a8b6b12374779516ac",
    "wniosk-h-swiadomy-blad": "60cfcbdb850bf872635f9b11b8d3452c026b587b19eb28eeb28e6872b0caf899",
    "pl-h-aspekt": "2673ce6d2149e02547d3fb211f97a1025d7c272ee339fc4836b10e5e4b836001",
    "instr-v-zakaz-litera": "3a46e1428d0c4185d3ba3af7155a4c990e0747d79742aff571ec1fa35a132a63",
}

Wiersz = dict  # {"key", "domain", "kind", "level"}


def sha(klucz: str) -> str:
    return hashlib.sha256(f"{SOL}:{klucz}".encode()).hexdigest()


def warunek(etykieta: str) -> Callable[[Wiersz], bool]:
    if etykieta == "code":
        return lambda w: w["domain"] in DZIEDZINY_KODU and w["kind"] == "code"
    if etykieta == "sql":
        return lambda w: w["domain"] in DZIEDZINY_SQL and w["kind"] == "sql"
    if etykieta == "kod*":
        return lambda w: w["kind"] in RODZAJE_REGULY_7
    if etykieta == "kod+sql":
        return lambda w: w["kind"] in RODZAJE_REGULY_8
    if etykieta == "kod+jvm+pg":
        return lambda w: w["kind"] in RODZAJE_REGULY_10
    if etykieta == "code*":
        return lambda w: w["kind"] == "code"
    return lambda w: w["domain"] == etykieta and w["kind"] == "text"


def kwota(pula: Iterable[Wiersz], test: Callable[[Wiersz], bool], ile: int,
          wykluczone: set[str]) -> list[str]:
    """`ile` pierwszych kluczy wg SHA; duplikat zastępuje następny spoza kwoty."""
    kolejne = sorted((w["key"] for w in pula if w["key"] not in wykluczone and test(w)), key=sha)
    zapas = [k for k in kolejne[ile:] if k not in BLISKIE_DUPLIKATY]
    wybrane = []
    for klucz in kolejne[:ile]:
        if klucz not in BLISKIE_DUPLIKATY:
            wybrane.append(klucz)
        elif zapas:
            wybrane.append(zapas.pop(0))
    return wybrane


def poziomy(grupa: str, regula: int = 1) -> list[list[str]]:
    """Kolejne poziomy dziedzin grupy; następny poziom wchodzi po wyczerpaniu poprzedniego.

    Reguła 1: malejąco wg kwot pierwszej partii (remis wg listy); reguła 2:
    `DZIEDZINY_REGULY_2`; reguły 3–6 dodają kolejne poziomy do reguły 2,
    a reguły 7, 8 i 10 mają dziedziny reguły 6. Reguła 11 stawia przed nimi dziedziny reguły 1.
    """
    if regula >= 11:
        return poziomy(grupa, 1) + poziomy(grupa, 10)
    if regula >= 2:
        poziomy_dziedzin = (DZIEDZINY_REGULY_2, DZIEDZINY_REGULY_3, DZIEDZINY_REGULY_4,
                            DZIEDZINY_REGULY_5, DZIEDZINY_REGULY_6)
        return [list(dziedziny[grupa]) for dziedziny in poziomy_dziedzin[:regula - 1]]
    return [[d for d, _ in sorted(KWOTY_PIERWSZEJ[grupa], key=lambda para: -para[1])]]


def ranking(grupa: str, regula: int = 1) -> list[str]:
    """Dziedziny grupy we wszystkich poziomach, w kolejności użycia."""
    return [d for poziom in poziomy(grupa, regula) for d in poziom]


def podzial_wykonania(na_grupe: int) -> tuple[tuple[str, int], tuple[str, int]]:
    kod = (2 * na_grupe * 7 + 10) // 20      # round(N * 0,7), połowa w górę
    return ("code", kod), ("sql", na_grupe - kod)


def etykieta_wykonania(regula: int) -> str:
    """Warunek grupy Wykonanie od reguły 2."""
    if regula >= 10:
        return "kod+jvm+pg"
    return "kod+sql" if regula >= 8 else "kod*" if regula == 7 else "code*"


def wybierz(pula: list[Wiersz], wykluczone: set[str], na_grupe: int | None,
            regula: int = 1) -> dict[str, list[str]]:
    """Klucze partii w kolejności grup; `na_grupe=None` to pierwsza partia.

    Braki wyczerpanych grup przechodzą po jednym miejscu na grupy, które
    zapełniły swój cel, w kolejności `GRUPY`, aż partia ma `5 * na_grupe`
    kluczy albo żadna grupa nie ma zapasu.
    """
    if regula == 9:
        return wybierz_przywrocone(pula, wykluczone)
    if na_grupe is None:
        return _wybierz(pula, wykluczone, None, {}, 1)
    cele = {grupa: na_grupe for grupa in GRUPY}
    wynik = _wybierz(pula, wykluczone, na_grupe, cele, regula)
    while (brak := len(GRUPY) * na_grupe - sum(map(len, wynik.values()))) > 0:
        pelne = [g for g in GRUPY if len(wynik[g]) == cele[g]]
        if not pelne:
            break
        for grupa in pelne[:brak]:
            cele[grupa] += 1
        wynik = _wybierz(pula, wykluczone, na_grupe, cele, regula)
    return wynik


def wybierz_przywrocone(pula: list[Wiersz], wykluczone: set[str]) -> dict[str, list[str]]:
    """Reguła 9: każde przywrócone zadanie, w grupie swojego rodzaju albo dziedziny."""
    wynik: dict[str, list[str]] = {grupa: [] for grupa in GRUPY}
    for w in sorted(pula, key=lambda w: sha(w["key"])):
        if w["key"] in PRZYWROCONE and w["key"] not in wykluczone:
            grupa = "Wykonanie" if w["kind"] in RODZAJE_REGULY_8 else next(
                g for g in KWOTY_PIERWSZEJ if w["domain"] in ranking(g) + ranking(g, 8))
            wynik[grupa].append(w["key"])
    return wynik


def _wybierz(pula: list[Wiersz], wykluczone: set[str], na_grupe: int | None,
             cele: dict[str, int], regula: int) -> dict[str, list[str]]:
    zajete = set(wykluczone)
    wynik: dict[str, list[str]] = {}
    for grupa in GRUPY:
        wybrane: list[str] = []
        if grupa == "Wykonanie" and regula >= 2:
            wybrane = kwota(pula, warunek(etykieta_wykonania(regula)), cele[grupa], zajete)
        elif grupa == "Wykonanie":
            kwoty = WYKONANIE_PIERWSZEJ if na_grupe is None else podzial_wykonania(na_grupe)
            for etykieta, ile in kwoty:
                wybrane += kwota(pula, warunek(etykieta), ile, zajete | set(wybrane))
            if na_grupe is not None and len(wybrane) < cele[grupa]:
                # brak `sql` (i dodatkowe miejsca) uzupełniają kolejne klucze `code`
                wybrane += kwota(pula, warunek("code"), cele[grupa] - len(wybrane), zajete | set(wybrane))
        elif na_grupe is None:
            for dziedzina, ile in KWOTY_PIERWSZEJ[grupa]:
                wybrane += kwota(pula, warunek(dziedzina), ile, zajete | set(wybrane))
        else:
            if regula >= 11:
                wybrane = sorted((w["key"] for w in pula if w["key"] in PIERWSZENSTWO - zajete
                                  and w["domain"] in ranking(grupa, regula)), key=sha)[:cele[grupa]]
            for aktywne in poziomy(grupa, regula):
                while len(wybrane) < cele[grupa] and aktywne:
                    for dziedzina in list(aktywne):
                        if len(wybrane) == cele[grupa]:
                            break
                        klucz = kwota(pula, warunek(dziedzina), 1, zajete | set(wybrane))
                        if klucz:
                            wybrane += klucz
                        else:
                            aktywne.remove(dziedzina)
        wynik[grupa] = wybrane
        zajete |= set(wybrane)
    return wynik


def kolejka(wybor: dict[str, list[str]]) -> list[tuple[str, str]]:
    """Rotacja grup: i-ta karta każdej grupy, potem (i+1)-ta."""
    dlugosc = max((len(v) for v in wybor.values()), default=0)
    return [(g, wybor[g][i]) for i in range(dlugosc) for g in GRUPY if i < len(wybor[g])]


def karty_dokumentu(nazwa: str) -> list[tuple[int, str, str]]:
    tekst = (DOCS / nazwa).read_text(encoding="utf-8")
    return [(int(n), g, k) for n, g, k in
            re.findall(r"^\| (\d+) \| (\S+) \| `([^`]+)` \|", tekst, re.M)]


def pula_z_przebiegu(wyniki: pathlib.Path, runspec: pathlib.Path) -> list[Wiersz]:
    from localbench.tasks import build_user_prompt, get_task

    zapis = json.loads(wyniki.read_text(encoding="utf-8"))
    spec = json.loads(runspec.read_text(encoding="utf-8"))
    pula = []
    for w in zapis["models"][0]["quality"]["tasks"]:
        zadanie, polecenie = get_task(w["key"]), spec["prompts"].get(w["key"])
        if (zadanie is None or polecenie is None or w.get("finish_reason") != "stop"
                or not w.get("answer") or w.get("answer_truncated")
                or not w.get("generation_attempted") or w.get("grade_status") != "scored"
                or not isinstance(w.get("tokens_out"), int) or w["tokens_out"] > w["max_tokens"]
                or zadanie.system != polecenie["system"]
                or (build_user_prompt(zadanie) != polecenie["user"]
                    and hashlib.sha256(polecenie["user"].encode()).hexdigest() != POLECENIA_PRZED_ZMIANA.get(w["key"]))):
            continue
        pula.append({"key": w["key"], "domain": w["domain"],
                     "kind": getattr(zadanie, "kind", "text"), "level": zadanie.level})
    return pula


def wykluczenia_bazowe(pula: list[Wiersz]) -> set[str]:
    kandydaci = {k["klucz"] for k in json.loads(LISTA_RDZENIA.read_text(encoding="utf-8"))["kandydaci"]}
    return {w["key"] for w in pula} & kandydaci


def main() -> int:
    ap = argparse.ArgumentParser(description="Dobór partii kart rozszerzenia core-v1")
    tryb = ap.add_mutually_exclusive_group(required=True)
    tryb.add_argument("--sprawdz", action="store_true", help="odtwórz partie z PARTIE i porównaj z dokumentami")
    tryb.add_argument("--nastepna", type=int, metavar="N", help="zaproponuj partię po N kart na grupę")
    ap.add_argument("--regula", type=int, choices=(1, 2, 3, 4, 5, 6, 7, 8, 10, 11), default=REGULA_BIEZACA,
                    help=f"reguła doboru dla --nastepna (domyślnie {REGULA_BIEZACA})")
    ap.add_argument("--wyniki", type=pathlib.Path, default=WYNIKI)
    ap.add_argument("--runspec", type=pathlib.Path, default=RUNSPEC)
    args = ap.parse_args()
    if args.nastepna is not None and args.nastepna < 1:
        ap.error("--nastepna wymaga N >= 1")
    domyslne = (args.wyniki, args.runspec)
    zrodla = (
        dict.fromkeys(ZRODLA_PARTII.get(nazwa, domyslne) for nazwa, _, _ in PARTIE)
        if args.sprawdz else (domyslne,)
    )
    for plik in dict.fromkeys(plik for para in zrodla for plik in para):
        if not plik.is_file():
            print(f"BŁĄD: brak pliku {plik}", file=sys.stderr)
            return 2

    pule = {}
    for para in zrodla:
        pula = pula_z_przebiegu(*para)
        kandydaci = wykluczenia_bazowe(pula)
        pule[para] = (pula, kandydaci)
        print(f"pula: {len(pula)}; kandydaci rdzenia w puli: {len(kandydaci)} ({para[0].name})")

    zgodne = True
    wykorzystane: set[str] = set()
    for nazwa, na_grupe, regula in PARTIE:
        karty = karty_dokumentu(nazwa)
        if args.sprawdz:
            pula, kandydaci = pule[ZRODLA_PARTII.get(nazwa, domyslne)]
            oczekiwane = kolejka(wybierz(pula, wykorzystane | kandydaci, na_grupe, regula))
            rozjazd = [(n, g, k) for (n, g, k), para in zip(karty, oczekiwane) if (g, k) != para]
            ok = len(karty) == len(oczekiwane) and not rozjazd
            zgodne &= ok
            print(f"{nazwa}: {'zgodna' if ok else 'ROZJAZD'} ({len(karty)} kart)")
            for n, g, k in rozjazd:
                print(f"  karta {n}: dokument {g}/{k}, procedura {oczekiwane[n - karty[0][0]]}")
            klucze_puli = {w["key"] for w in pula}
            brak = [k for _, _, k in karty if k not in klucze_puli]
            if brak:
                print(f"  poza pulą (np. zmienione polecenie): {brak}")
        wykorzystane.update(k for _, _, k in karty)
    if args.sprawdz:
        return 0 if zgodne else 1

    pula, kandydaci = pule[domyslne]
    wykluczone = wykorzystane | kandydaci
    po_kluczu = {w["key"]: w for w in pula}
    ostatnia = max(n for nazwa, _, _ in PARTIE for n, _, _ in karty_dokumentu(nazwa))
    pozostale = sum(w["key"] not in wykluczone for w in pula)
    print(f"pozostało w puli: {pozostale}; pominięte bliskie duplikaty: {sorted(BLISKIE_DUPLIKATY)}")
    wybor = wybierz(pula, wykluczone, args.nastepna, args.regula)
    for grupa, klucze in wybor.items():
        if len(klucze) != args.nastepna:
            print(f"UWAGA: {grupa}: {len(klucze)}/{args.nastepna} — "
                  + ("wyczerpane kwoty tej grupy; jej miejsca przeszły na grupy z zapasem"
                     if len(klucze) < args.nastepna else "dodatkowe miejsca po wyczerpanych grupach")
                  + "; opisz to w dokumencie partii", file=sys.stderr)
    for grupa in KWOTY_PIERWSZEJ:
        dziedziny = ranking(grupa, args.regula)
        plan = [dziedziny[i % len(dziedziny)] for i in range(len(wybor[grupa]))]
        faktyczne = [po_kluczu[k]["domain"] for k in wybor[grupa]]
        if faktyczne != plan[:len(faktyczne)]:
            print(f"UWAGA: {grupa}: dziedziny {faktyczne} zamiast {plan} — wyczerpana dziedzina "
                  "oddała miejsce następnej; opisz to w dokumencie partii", file=sys.stderr)
    kwoty_wykonania = (podzial_wykonania(args.nastepna) if args.regula == 1
                       else ((etykieta_wykonania(args.regula), args.nastepna),))
    for etykieta, ile in kwoty_wykonania:
        dostepne = kwota(pula, warunek(etykieta), ile, wykluczone)
        if len(dostepne) < ile:
            print(f"UWAGA: Wykonanie/{etykieta}: dostępne {len(dostepne)} z {ile}"
                  + ("; brak uzupełnia code" if etykieta == "sql" else ""), file=sys.stderr)
    nowa = kolejka(wybor)
    print("dziedziny: " + ", ".join(f"{k}={po_kluczu[k]['domain']}" for _, k in nowa))
    print("| # | Grupa | Zadanie | Poziom | Stan |\n|---:|---|---|---:|---|")
    for numer, (grupa, klucz) in enumerate(nowa, start=ostatnia + 1):
        print(f"| {numer} | {grupa} | `{klucz}` | {po_kluczu[klucz]['level']} | kolejka |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
