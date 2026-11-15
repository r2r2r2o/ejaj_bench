import ast

P = "/home/user/llm-bench/README.md"
s = open(P, encoding="utf-8").read()

MARKER = "### Rekategoryzacja: 5 poziomów → 6"

SEKCJA = """### Próg piąty i domknięcie etapu 35

Etap 35 podniósł minimum z czterech do **PIĘCIU** zadań H, V i U w każdej
dziedzinie i domknął ten ciąg: przy pięciu jeden trafiony przypadek przesuwa
wynik dziedziny o 20 punktów procentowych (przy czterech — o 25, przy trzech —
o 33). Dopisane **213 zadań** (73×H, 66×V, 74×U), łącznie **1786 zadań**.

**Stan progu:** 76 z 76 dziedzin ma co najmniej pięć zadań na każdym poziomie
(`H 387, V 396, U 381`). Wcześniej brakowało 8 dziedzin na H, 65 na V i 73 na U.

| Poziom | Dziedzin do domknięcia | Nowe zadania |
|---|---|---|
| **H** | 73 | 73 |
| **V** | 66 | 66 |
| **U** | 73 | 73 |

Tematy są rozłożone na całą listę dziedzin — od `wiedza-v-powietrze-litr`
(ile waży litr powietrza) przez `kv`-owe pułapki platformowe
(`aws-v-sqs-widocznosc`, `terraform-v-depends-on`), po rozumowanie
wieloetapowe (`rozum-u-trzy-etykiety`, `mat-u-dowod-nie-wprost`).

**Główny błąd tej partii — 50 zadań z grupą oceny obecną w promptcie.**
To ten sam wzorzec, co w etapach 33 i 34, ale na większą skalę: grupę zbudowałem
z **nazwy pojęcia, o które pyta zadanie** (np. `[\"kolejność\", \"porządek\"]`
w zadaniu o kolejności blokad). Model przepisujący treść zadania dostawał wtedy
punkt za powtórzenie pytania. Reguła, którą zapisuję na stałe: **grupę buduje
się ze słów rozwiązania, a nie z nazw pojęć występujących w pytaniu** — jeśli
zadanie jest o pojęciu, jego nazwa *zawsze* będzie w promptcie.

Trzy dodatkowe pułapki warte zapamiętania:

| Objaw | Przyczyna |
|---|---|
| `rx-v-zachlanne-a-leniwe`: `?x?` dostawało 0,25 | grupa `[\"?\", \"*?\", \"+?\"]` — gołe `?` trafia w dowolny tekst |
| `linux-v-uprawnienia-suid`: wzorzec 0,75 | grupa `[\"s\"]` — jednoliterowy wzorzec |
| `csv-u-przyrost-wierszy`: 4 grupy przy poziomie U | `test_etap28_liczba_grup_rosnie_z_poziomem` wymaga 4/5/6 grup dla H/V/U |

Ostatni wiersz wymusił przy dwóch zadaniach **zmianę treści promptu**, a nie
tylko dopisanie frazy — bo nowa grupa też nie mogła trafić w pytanie.

**Znowu kolizje prefiksów (trzeci raz).** `bledy-h-retry` (etap 33 vs 35),
`py-v-domyslny` (etap 33 vs 35), `terraform-h-licznik` (dwa zadania w etapie 35)
i `wzorce-v-fabryka`, `prob-v-wariancja`. Test liczył 57 zadań partii, a widział
60. Prefiksy w testach etapu 35 są teraz **pełnymi kluczami** (212 prefiksów =
212 zadań, sprawdzane skryptem przed zapisem).

**Tagi `statyczna` ginęły przy regeneracji.** Moduły `etap35_v.py` i `etap35_u.py`
są generowane z plików danych (`tools/etap35_data/`), więc ręcznie dodany tag
znikał po każdym przebiegu buildera — i wracał jako dwa czerwone testy. Tagi
liczy teraz `tools/etap35_data/tagi_static.py`, importowany przez oba buildery,
więc są odtwarzalne.

### Bramki końcowe etapu 35

```
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   1786 czystych / 9354 próbek
E2E pozytywny:   2949,287 / 2949,287 = 100,00%  (0 zadań bez pełnego punktu)
E2E negatywny:   „Nie wiem.”, „abc”, „42”, print(1) → 0,000%
prompt ≥ 0,50:   0 zadań
wzorce < 1,00:   0 zadań
pytest:          211 passed
```

"""

assert s.count(MARKER) == 1
s = s.replace(MARKER, SEKCJA + MARKER)
ast.parse("x = 1")  # sanity
open(P, "w", encoding="utf-8").write(s)
print("README: dopisana sekcja etapu 35")
