# Audyt promptów i duplikatów (etap 28)

## 1. Audyt promptów — czy treść zdradza odpowiedź

Miara: `_evaluate(task, task.prompt)` — przepisujemy prompt jako „odpowiedź modelu”
i patrzymy, ile punktów by dostał. Klasy:

| klasa | znaczenie |
|---|---|
| ZDANE ZA DARMO | prompt ≥ progu — treść sama zdaje |
| CZĘŚCIOWY | 0.5 ≤ prompt < próg |
| NIEPUNKTOWANY | prompt nie łapie nic |
| OK | 0 < prompt < 0.5 |

```bash
python3 -W ignore tools/audit_promptow.py --json results/audyt_promptow.json
python3 tools/audit_wyciek.py  --json results/wyciek.json   # które KONKRETNIE frazy wyciekły
python3 tools/audit_liczby.py  --json results/liczby.json   # oczekiwana liczba = liczba z promptu
```

### Wynik

| stan | ZDANE ZA DARMO (bez solution) | ZDANE ZA DARMO z `solution` |
|---|---|---|
| wejściowy | 193 | **55** |
| po sesji naprawczej | 135 | **11** |

Zadań „w pełni zdradzonych frazami” (wszystkie grupy `requires` widać w treści):
**9 → 0**. Zadań, w których oczekiwana liczba była liczbą z promptu: **6 → 0**.

### Wzorce naprawione (powtarzalne)

1. **Nazwa pojęcia w promptcie.** Pytanie „czym różni się `ClusterIP` od `NodePort`”
   dawało punkty za samo powtórzenie nazw. Naprawa: opisać problem objawowo
   („tylko wewnątrz klastra / port na każdym węźle / zewnętrzny balanser”),
   a nazwy zostawić jako część odpowiedzi.
2. **Liczba w treści = oczekiwana odpowiedź.** `number_is(8.0)` przy danych 6/12/8 h.
   Naprawa: zmienić dane tak, by wynik nie był żadną z podanych liczb (5/15/10 → 6 h).
3. **Zbyt szeroka fraza.** Gołe `"nie"`, `"a"`, `"b"`, `"c"`, `"3"` łapały fragmenty słów
   (`Niektóre`, `bogata`, `(C)`). Naprawa: fraza musi być rozróżnialna albo tokenowa.
4. **Odmiana nie łapie rdzenia.** Konkluzja `"świadomoś"` nie trafiała w `"świadomość"`.
   Naprawa: używać rdzeni (`"świadom"`, `"przyczynow"`), nie form słownikowych.
5. **Fallback „znajdź liczbę gdziekolwiek”.** `_stairs` brał `\b4\b` z treści zadania.
   Naprawa: usunięty — liczba musi być podana jako odpowiedź.
6. **Evaluator nagradzał BŁĘDNĄ odpowiedź.** `blad-niespojne-dane` oczekiwał kwoty
   sprzedawcy (96,03) zamiast poprawnej (96,86). Naprawa + nowe `solution`.

### Zostawione świadomie (11 zadań, prompt = 0.50)

Próg zaliczenia to 0.5, więc te zadania **nie są zdane za darmo** — mieszczą się
dokładnie na granicy „częściowo”. Powód: 2 z 4–5 grup to nazwy pojęć, których
zadanie nie da się sformułować bez użycia (np. „wyjaśnij paradoks Simpsona”
wymaga słowa „Simpson”). Każde ma warstwę uzasadnienia, której przepisanie
promptu **nie** zapewnia.

## 2. Duplikaty

```bash
python3 tools/audit_duplikaty.py --prog 0.55 --json results/duplikaty.json
```

Miara: Jaccard na słowach treściowych promptu (`jp`) i na `solution` (`js`).
Rozwiązania <4 słów treści są pomijane (placeholdery dają `js` = 1.00 fałszywie).

| para | jp/js | decyzja |
|---|---|---|
| `kod-parser-csv` ↔ `csv-parser` | 0.67/1.00 | **zróżnicowane** — `csv-parser` przepisany na `parsuj_csv` z polami wielolinijkowymi |
| `kod-lru` ↔ `ds-lru-kod` | 0.52/0.91 | **zróżnicowane** — `ds-lru-kod` to teraz `TTLCache` (LRU + wygasanie, 4 scenariusze testowe) |
| `dane-sql-join` ↔ `dane-sql-grupowanie` | 0.56/0.65 | **OK** — inny problem: `JOIN`+`HAVING COUNT(*)` per klient vs `GROUP BY miasto`; wspólny tylko schemat tabel |
| `fil-b-koniunkcja` ↔ `fil-b-alternatywa` | 0.57/0.14 | **OK** — różne spójniki i różne odpowiedzi; `js` = 0.14 potwierdza odrębność treści |
| `c-petla-suma` ↔ `java-petla-suma` | 0.62/0.33 | **OK** — inny język, inny test |

Zero powtórzonych kluczy, zero identycznych promptów.

## 3. Regresja

Każda zmiana promptu/evaluatora przechodzi:
```bash
python3 tools/validate_tasks.py          # 1097/1097, 0 problemów
python3 -m pytest tests -q               # 174 testów
```

## 4. `max_tokens` — dlaczego matematyka się ucinała

**Objaw:** 221 ucięć `finish_reason=length` w przebiegu; matematyka wypadała najsłabiej.

**Diagnoza.** Pierwszy model pomiaru (`tools/audit_max_tokens.py` v1) mnożył długość
`solution` przez mnożnik poziomu. Wynik: **0 za ciasnych zadań w matematyce** — czyli
mierzył nie to. Błąd polegał na tym, że zadania liczbowe mają krótki wzorzec
(„Średnia: 18 km/h” ≈ 60 tokenów), więc limit 250 wyglądał na hojny.

Tymczasem model **przed podaniem wyniku prowadzi wyprowadzenie** — i to ono zjada
limit. Ucięcie następuje w środku rozumowania, a nie na końcu odpowiedzi.

**Poprawiony model** (v2): narzut jest ADDYTYWNY (stała liczba tokenów na szkic),
rośnie z poziomem, niezależnie od długości wzorca:

```
potrzeba = len(solution)/3.0 + SZKIC[level] + 40
SZKIC = {1: 70, 2: 110, 3: 160, 4: 200, 5: 250, 6: 310}
```

**Wynik pomiaru:** 53 zadania za ciasne, z tego **21 w matematyce i statystyce**
(najwięcej ze wszystkich dziedzin — zgodne z obserwacją).

**Naprawa — i jej korekta po weryfikacji na prawdziwym przebiegu.**

Pierwsze podejście (model szacunkowy) podniosło limity w 94 zadaniach. Weryfikacja na
realnym przebiegu (`bench-20261111-040202.json`, 681 zadań, **221 ucięć**) pokazała,
że to **za mało**: 147 z 221 uciętych zadań miało limit wciąż równy `tokens_out`,
czyli dokładnie ten, na którym się ucięło. Szacunek zaniżał zapotrzebowanie o ~40%.

Właściwa metoda jest **dowodowa**: skoro zadanie ucięło się na `tokens_out`, to wiemy
dokładnie, ile tokenów było potrzebne — co najmniej tyle. Reguła:

```
nowy_limit = max(obecny, zaokrąglone_do_50(tokens_out × 1.3))
```

Podniesione: **179 zadań** (dowód z przebiegu), wzrost budżetu tych zadań o 35%,
całego rejestru — o 4%.

Weryfikacja (`tools/audit_max_tokens.py --przebieg <plik>`):

| miara | wynik |
|---|---|
| ucięcia pokryte (nowy limit > zużycie) | **221 / 221** |
| niekryte | **0** |
| zapas na uciętych: mediana | 150 tokenów |

Narzędzie ma teraz dwa tryby: `--przebieg` (dowodowy, do stosowania po każdym
przebiegu) i szacunkowy (gdy przebiegu nie ma).

**Skutek uboczny złapany przez testy.** Podniesienie limitów zmieniło `task_cost()`,
co ujawniło kruchość testu ETA: podawał `wall_s=2.0` niezależnie od kosztu zadania,
czyli symulował „każde zadanie trwa tyle samo” — sprzeczne z własnym modelem kosztu.
Przy bardziej zróżnicowanych kosztach ETA słusznie rosła. Test poprawiony, by podawać
czas proporcjonalny do kosztu; dokładność ETA: **2,0%** (rejestracja) i **3,5%**
(przeplatane) przy progu 15%.
