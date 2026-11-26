# Przewodnik: jak porównać lokalne LLM-y na CPU (i nie oszukać się przy tym)

Dokument do zestawu `localbench`. Odpowiada na trzy pytania: **co uruchomić**, **jak porównywać uczciwie**
i **jak czytać wyniki**.

---

## 1. Co w ogóle ma sens na CPU

Przy benchmarku agentowym (mini-SWE) i jakościowym liczy się przede wszystkim **rozumowanie i trzymanie formatu**,
a nie samo tok/s. Na CPU realny sufit to modele 7–14B w kwantyzacji Q4. Orientacyjnie:

| Klasa | Przykłady (GGUF Q4_K_M) | Rozmiar pliku | Czy ma sens na CPU? |
|---|---|---|---|
| 1–4B | Gemma-3-4B-it, Qwen2.5-3B-Instruct, Llama-3.2-3B | 2–3 GB | tak, szybkie, ale mini-SWE zwykle 0–1/3 repo |
| 7–9B | Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B | 4–5 GB | **najlepszy punkt startowy** — realnie da się używać |
| 12–14B | Gemma-3-12B-it, Qwen2.5-14B-Instruct, Phi-4 | 7–9 GB | tak, jeśli masz ≥16 GB RAM; ~2× wolniej niż 7B |
| 20–32B | Qwen2.5-32B, Gemma-3-27B | 13–20 GB (Q4) | tylko z dużą ilością RAM; 1–4 tok/s — mini-SWE będzie trwał godzinami |
| MoE (A3B) | Qwen3-30B-A3B, GLM-4.5-Air | 16–20 GB | ciekawe: mało aktywnych parametrów → szybciej niż gęste 30B |

**Wnioski praktyczne:**

- Do **porównania szybkości** sensownie jest brać 3–4 modele podobnej klasy (7–9B), bo wtedy różnice wynikają z modelu, a nie z rozmiaru.
- Do **porównania jakości** warto mieć „drabinkę”: mały (3–4B), średni (7–8B), duży (12–14B) — zobaczysz, czy dopłata czasem
  do większego modelu faktycznie przekłada się na punkty.
- **Modele rozumujące (thinking)**, np. Qwen3, trzymaj w osobnych wariantach (`thinking on` / `off`). Włączone myślenie
  podnosi jakość, ale zużywa 2–10× więcej tokenów — w pomiarze „czas na zadanie” wygląda to jak porażka, choć nią nie jest.

### Skąd wziąć GGUF

Katalogi na Hugging Face: `bartowski`, `unsloth`, `lmstudio-community`, `ggml-org`, `mradermacher`.
Szukaj kwantyzacji `Q4_K_M` (domyślny kompromis) albo `Q5_K_M`/`Q6_K`, jeśli masz zapas RAM.
**Ważne:** porównuj modele w **tej samej kwantyzacji** — Q4 vs Q8 to inny model jakościowo.

---

## 2. Uruchomienie `llama-server` (CPU) — flagi, które mają znaczenie

```bash
llama-server \
  -m models/qwen2.5-7b-instruct-q4_k_m.gguf \
  -c 8192 \          # kontekst: 8192 to minimum dla mini-SWE, mniej = agent utnie się w połowie
  -t 8 \             # wątki: liczba rdzeni FIZYCZNYCH (nie logicznych); więcej bywa wolniej
  -fa \              # flash attention (dla CPU zwykle pomaga, ale sprawdź na swoim sprzęcie)
  --host 127.0.0.1 --port 8080 \
  --metrics          # opcjonalnie: /metrics Prometheusa
```

- **`-t` to najważniejszy parametr wydajności.** Sprawdź: `lscpu | grep -E "Core|Thread|Socket"`.
  Przy 8 rdzeniach / 16 wątkach ustaw `-t 8`, nie `-t 16`.
- **`-ngl`** (offload na GPU) — jeśli masz nawet mały GPU, `-ngl 99` dla warstw, które się zmieszczą, daje ogromny skok.
- **`-c`** ustal **identycznie** dla wszystkich porównywanych modeli, inaczej porównujesz konfiguracje.
- **`-ncmoe`** istnieje tylko dla MoE — nie wrzucaj go do komendy dla modeli gęstych (część buildów zwróci błąd).
- Ustaw **`--no-mmap`** tylko jeśli masz problemy z pamięcią; domyślne mmap jest zwykle szybsze przy starcie.
- Jeden model = jeden port. Dla 3 modeli: 8080, 8081, 8082 → wpisy w `models.yaml`.

> Uwaga o pomiarze: `localbench` czyta `timings` z odpowiedzi serwera (`prompt_per_second`, `predicted_per_second`).
> To pomiar po stronie silnika — nie łapie narzutu sieci, ale to dobrze: porównujesz modele, nie HTTP.

---

## 3. Jak porównywać uczciwie (checklista)

1. **Te same flagi serwera** dla wszystkich modeli: `-c`, `-t`, `-fa`, ten sam backend.
2. **Ta sama kwantyzacja** (np. wszystkie Q4_K_M).
3. **temperature 0 + stały seed** — localbench robi to domyślnie.
4. **Rozgrzewka przed pomiarem** — harness robi ją automatycznie; pierwsze zapytanie zawsze ładuje model.
5. **Nic innego nie obciąża maszyny** (przeglądarka, Docker, indeksowanie plików potrafią zjeść 20–30% CPU).
6. **Powtórzenia**: wydajność — min. 5 serii (domyślnie), jakość — 2–3 przebiegi przy ważnych decyzjach.
7. **Nie mieszaj trybów thinking** w jednej tabeli.

---

## 4. Jak czytać wyniki

### Wydajność

- **`prefill tok/s`** — jak szybko model „czyta” prompt. Kluczowe dla długich kontekstów (RAG, kod, mini-SWE).
  Na CPU zwykle 100–600 tok/s dla 7B.
- **`decode tok/s`** — jak szybko generuje. To liczba, którą „czujesz” w czacie. 7B Q4 na 8 rdzeniach: ~5–15 tok/s.
- **`TTFT`** — czas do pierwszego tokenu. W praktyce ≈ prefill + narzut. Powyżej ~3 s czat wydaje się „zacinający”.
- **`decode p90` / `decode min`** — pokazują stabilność. Duży rozrzut = thermal throttling albo współdzielona maszyna.

### Jakość

- Patrz na **rozkład po kategoriach**, nie tylko na sumę. Typowy wzorzec: małe modele dobrze wypadają na „wiedzy”
  (bo to pamięć), a sypią się na **kodzie**, **ścisłych instrukcjach** (limit słów, JSON bez markdownu) i **polskim**.
- Zadanie `kod-*` jest binarne: kod albo przechodzi testy, albo nie. To najbliższe temu, co realnie robisz.
- 0.5 pkt przy `instr-json` oznacza: poprawny JSON, zła treść → model umie format, ale nie fakt.

### mini-SWE

- **`Rozwiązane`** (repo pass/fail) to najważniejsza metryka — dokładnie jak `pass@1` w SWE-bench.
- **`Testy x/y`** mówi, jak blisko był model, gdy nie rozwiązał repo. 8/9 = prawie; 0/9 = zupełnie nie zrozumiał.
- **`Kroki`**: model, który zużywa cały budżet (12/12) i nie kończy, ma problem z planowaniem — w realnym użyciu
  będzie kręcił się w kółko.
- **`Zakończył sam`**: brak = model nie wykonał akcji `finish` (częsty problem małych modeli z formatem).

---

## 5. Typowe wyniki (orientacyjnie, żeby wiedzieć, czego oczekiwać)

Na CPU, modele Q4_K_M, `-t` = rdzenie fizyczne:

| Model | Jakość (16 zadań) | mini-SWE | decode tok/s | Komentarz |
|---|---|---|---|---|
| 3–4B | 40–60% | 0–1/3 | 15–30 | nadaje się do prostych transformacji tekstu, nie do agenta |
| 7–8B | 65–85% | 1–2/3 | 5–15 | **realny punkt startowy**: kod prosty tak, złożone repo nie |
| 12–14B | 80–90% | 2–3/3 | 2–6 | wyraźny skok na kodzie i instrukcjach, wolno |
| 30B+ / MoE | 85–95% | 2–3/3 | 1–8 (MoE szybciej) | tylko jeśli RAM pozwala i masz cierpliwość |

**Te liczby to punkt odniesienia, nie obietnica** — Twój sprzęt, kwantyzacja i wersja llama.cpp je zmienią.
Wartość benchmarku polega na tym, że porównujesz **własne** modele w **tych samych** warunkach.

---

## 5a. Konkretna konfiguracja: Qwen3.6-35B-A3B (MoE) na CPU

Sprawdzone flagi (autor konfiguracji):

```bash
-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6
```

Co robi każda flaga i na co uważać:

| Flaga | Znaczenie | Uwagi |
|---|---|---|
| `-ngl 99` | offload wszystkich warstw na GPU | na czystym CPU bez efektu; przy 24 GB VRAM `-ncmoe` decyduje, ile warstw ekspertów zostaje w RAM |
| `-ncmoe 40` | 40 warstw ekspertów MoE trzymane w RAM (nie na GPU) | **tylko dla modeli MoE** — dla modeli gęstych ta flaga nie istnieje/nie ma sensu; dobiera się ją doświadczalnie: mniej = szybciej, ale więcej VRAM |
| `-fa 1` | flash attention | zwykle +10–30% na dłuższych kontekstach |
| `-b 4096 / -ub 2048` | batch i micro-batch | większy batch = szybszy prefill, ale więcej VRAM; przy OOM zmniejsz `-ub` |
| `-c 49152` | kontekst 48k | duży kontekst zjada RAM/VRAM; jeśli nie potrzebujesz — `-c 16384` wystarcza do mini-SWE i czatu |
| `-t 6` | 6 wątków CPU | u Ciebie = liczba rdzeni fizycznych (P-cores). Więcej wątków na CPU **zmniejsza** wydajność (rywalizacja o cache) |

To, co warto zmierzyć osobno dla MoE: **ile warstw ekspertów zostaje w RAM** (`-ncmoe`). Każda zmiana tej
liczby zmienia zarówno tok/s, jak i zużycie VRAM — benchmarks `speed` z różnymi `-ncmoe` to najprostszy sposób,
by znaleźć optimum dla swojej karty.

`autobench` automatycznie rozpoznaje MoE po nagłówku GGUF (`*.expert_count > 0`) i stosuje te flagi tylko tam,
gdzie mają sens — modele gęste dostają skalowane `-b/-ub/-c` i to samo `-t`.

## 6. Rozszerzanie zestawu

### Dodanie zadania jakościowego

W `localbench/tasks.py` dopisz wpis do `TASKS`:

```python
Task(
    key="moj-test",
    category="kod",                      # jedna z istniejących lub nowa
    title="Krótki opis",
    prompt="Treść zadania...",
    max_tokens=500,
    kind="code",                          # albo pomiń i podaj evaluator=
    test_code="""
def _test():
    assert moja_funkcja(2) == 4
    print('PASS')

_test()
""",
),
```

Dla zadań tekstowych użyj `evaluator=` — funkcja `(tekst, reasoning) -> (score 0..1, opis)`.

### Dodanie mini-repozytorium (mini-SWE)

W `localbench/mini_repos.py` dopisz `MiniRepo` z polami `files` (stan z błędem) i `grade` (ukryte testy).
**Zasady, które czynią to uczciwym:**

- pliki startowe **muszą się kompilować** (test `test_all_seed_files_are_valid_python` to pilnuje),
- bug ma być **behawioralny**, nie literówka w składni,
- ukryte testy sprawdzają **zachowanie**, a nie implementację,
- komunikaty błędów dopasowuj po **rdzeniach słów** (`cyfr`, `spacj`, nie `cyfra`/`spacja`) — inaczej karzesz model za odmianę,
- dopisz test, że **wersja z bugiem nie przechodzi** (jest już: `test_broken_repos_do_not_pass`).

### Dodanie modelu

`models.yaml`:

```yaml
models:
  - name: mistral-7b-q5
    base_url: http://127.0.0.1:8083
    source: "Mistral-7B-Instruct-v0.3, Q5_K_M"
    skip_swe: false
```

---

## 7. Ograniczenia, o których trzeba wiedzieć

- **16 zadań to sygnał, nie ranking.** Rankingi typu DeepSWE/SWE-bench mają 100+ zadań i mierzą też wariancję
  między powtórzeniami. Ten harness jest do decyzji „który z moich modeli jest lepszy do mojej roboty”.
- **mini-SWE ≠ DeepSWE.** Mini-repo ma ~50–100 linii; DeepSWE wymaga średnio edycji 7 plików i ~670 linii kodu.
  Format ten sam, trudność niższa — ale ranking modeli zwykle się zgadza na tyle, by odsiać słabe.
- **Ryzyko „nauki pod benchmark”.** Jeśli będziesz dodawać zadania pod modele, które lubisz, złamiesz pomiar.
  Trzymaj zadania napisane **przed** uruchomieniem modeli.
- **Kontaminacja** jest tu mała: zadania są autorskie, lokalne, nie ma ich w danych treningowych (stan na 2026).
- **Pojedynczy przebieg przy temperature 0** nadal może dać 1–2 pkt różnicy przypadkiem. Próg istotności:
  różnica < 10% w jakości = traktuj jak remis.


## Etap 4: nowe dziedziny i raport per test

### Co doszło do warstwy jakości (178 zadań)

| Dziedzina | Zakres |
|---|---|
| aws | IAM/polityki, S3 bucket policy, AWS CLI (`s3api`, `logs start-query`), koszt Lambda w GB-s, VPC endpoint, IAM rola vs użytkownik, Glacier Deep Archive |
| typescript | generics, zawężanie typów (`never`), `Partial<Omit<>>`, `fetchJson<T>`, hook `useDebounced`, strict null, type guard |
| terraform | HCL: bucket S3, `locals`/`count`, stan zdalny i locking, analiza `terraform plan`, walidacja zmiennej, Dockerfile wieloetapowy |
| rest | OpenAPI 3.1, kody odpowiedzi, idempotencja, paginacja keyset, webhooki z retry i HMAC |
| json / xml / csv | JSONPath, JSON Merge Patch (RFC 7386), YAML `safe_load`, XPath, `ElementTree`, parser CSV i agregacja |
| bash | skrypty **realnie wykonywane** w tymczasowym katalogu (sprawdzany stdout, pliki, kod wyjścia); PowerShell i cmd.exe oceniane statycznie; `jq`, `rg`, `xargs` |
| logika (zagadki) | bocian/szpak, czapka+kurtka, ślimak, wiek, świece, mucha, fałszywa moneta, kapelusze |
| programowanie | SOLID (SRP/OCP/LSP/ISP), clean code (refaktor, nazwy, obsługa błędów), **GitHub CLI**: znajdowanie zmiennych i mechanizmów w publicznych repozytoriach |
| csharp | ASP.NET Core: kontrolery, middleware + DI, walidacja modelu, EF Core + migracje |

### Jak oceniane są nowe typy zadań

* **bash** — `_run_bash` zapisuje skrypt do `solution.sh`, uruchamia `bash` w tmpdir i sprawdza warunki
  (`out_contains`, `file_exists`, `file_contains`, `exit_zero`). Model dostaje punkty tylko wtedy, gdy skrypt
  naprawdę działa na przygotowanych danych.
* **terraform / typescript / csharp / PowerShell** — ocena strukturalna (wymagane i zakazane wzorce).
  Dla C# `--cs-compile` włącza opcjonalną kompilację; w `cs-linq` uruchamia również
  siedem przypadków i sprawdza bezpośrednie wywołanie LINQ w kodzie IL metody.
  Ten test nie rozpoznaje wywołania LINQ wyłącznie w metodzie pomocniczej, nie dowodzi
  poprawności dla wszystkich danych ani odporności na manipulację procesem. Wymaga .NET SDK
  w `PATH` oraz dostępnej izolacji wykonawczej. Domyślny tryb pozostaje statyczny.
* **Zagadki** — liczba musi być poprawna; przy zagadce „bocian i szpak” poprawna odpowiedź to **0 razy**,
  bo „zmiana” dotyczy wyłącznie szyku zdania (szpak przez cały czas dziobie bociana).

### Raport per test

Po każdym przebiegu w katalogu wyników znajdziesz:

* `szczegoly-<stamp>.md` — dla każdego modelu i każdego testu: treść odpowiedzi modelu, odpowiedź wzorcowa
  (`solution`/`expect`), werdykt ✅/🟡/❌ oraz kryteria oceny, a na końcu tabelę „test × model”,
* `szczegoly-<stamp>.csv` — te same dane w CSV (separator `;`, UTF-8 BOM) do Excela/pandas.

Ponowne wygenerowanie z pliku JSON: `python3 -m localbench answers results/bench-XXXX.json`.


## Etap 5: baza rozszerzona do 364 zadań

### Nowe dziedziny

| Dziedzina | Liczba | Sposób oceny |
|---|---|---|
| llm | 22 | słowa klucze merytoryczne (bez „sędziego LLM”) |
| regex | 15 | **wzorzec kompilowany i testowany na próbkach tekstu** |
| linux | 19 | skrypty **realnie uruchamiane** (CSV, logi, rename), reszta strukturalnie |
| javascript | 14 | kod uruchamiany w **node** (bez wymogu `export`) |
| msbuild | 7 | strukturalnie (XML/CLI) |
| git | 20 | polecenia **realnie wykonywane** w tymczasowym repo ze stałymi datami |
| matematyka | +23 | liczbowo (tolerancja), z rozróżnieniem „wynik” vs „wynik + uzasadnienie” |
| fizyka | 16 | liczbowo + jednostki |
| statystyka | 10 | słowa klucze + interpretacje |
| prawdopodobienstwo | 7 | ułamki lub wartości dziesiętne |

### Pułapki (edge case'y) i zadania banalne

Około 1/3 nowych zadań to celowe „pułapki” (np. siostra ma 37 lat, a nie 20; `[10,9,1].sort()`;
`0 ?? 5` vs `0 || 5`; `parseInt`; `round(2.675, 2)`; kąt zegara o 3:15 to 7,5°, nie 0°).
Druga grupa to zadania sztampowe — mają sprawdzić, czy model nie gubi elementarza.

### Jak działa ocena git

`git_eval` tworzy nowy katalog, wykonuje `git init` i commity ze **stałymi datami** (deterministyczne
hashe), potem uruchamia polecenia modelu i sprawdza warunki: `commit:<komunikat>`, `branch:<nazwa>`,
`file:<ścieżka>`, `cmd:<polecenie>::<oczekiwany wynik>`. Model zyskuje punkty tylko wtedy, gdy repo
faktycznie jest w oczekiwanym stanie.



## Etap 7: kryptografia, logika, probabilistyka, algebra, algorytmy, struktury, systemy, Logo

Baza wzrosła z **364 do 495 zadań**. Nowe dziedziny:

| Dziedzina | Liczba | Sposób oceny |
|---|---|---|
| kryptografia | 19 | szyfry klasyczne, RSA, Diffie-Hellman, modularna, XOR/Base64/HMAC |
| logika | +13 (razem 41) | zbiory, bramki, CNF, dowód nie wprost, planowanie, Sudoku, maski bitowe |
| prawdopodobieństwo | +14 (razem 21) | klasyczne, warunkowe, Bayes, wartość oczekiwana, rozkłady |
| wektory | 11 | iloczyn skalarny/wektorowy, kąt, rzut, normalizacja |
| macierze | 15 | mnożenie, wyznaczniki, odwrotna, rząd, wartości własne |
| algorytmy | 14 | złożoności, binarne wyszukiwanie, DP, grafy, zachłanność |
| struktury danych | 13 | kopiec, BST, hash, LRU, top-k, nawiasy |
| narzędzia | 9 | Docker, kubectl, git bisect, ssh, tar, systemd, curl, umask |
| Linux | +11 (razem 30) | procesy, uprawnienia, awk/sed/sort, cron, przekierowania |
| Logo | 12 | **realny mini-interpreter** i ocena geometrii rysunku |

### Jak oceniamy nowe zadania

* **liczby i wektory/macierze** — `has_num`, `nums_all` (każda wartość osobno, częściowe punkty)
  oraz `seq` (struktura `[[a, b], [c, d]]`, ułamki `7/9`, przecinek dziesiętny, znak minus `−`);
* **prawdopodobieństwo** — `prob_set`: ułamek (`5/36`), liczba (`0,1389`) albo procent (`13,9%`);
* **kod** — Python, bash i Logo są **realnie uruchamiane** w piaskownicy (bez sieci, z limitami);
* **Logo** — interpreter `localbench/logo.py` rysuje odcinki, a ocena sprawdza ich liczbę, długości,
  domknięcie figury, kąty i przerwy po `penup`.

### Co poprawiono przy okazji (realne błędy wykryte przez audyt)

1. `numbers()` sklejał `0,2, 0,7` oraz `1 2 3` w jedną liczbę → poprawiony parser (separator tysięcy
   tylko dla dokładnie trzech cyfr, `0,xxx` zawsze jako ułamek);
2. `has_num` nie akceptował przecinka dziesiętnego ani znaku minus `−` (U+2212);
3. `seq` nie radził sobie z macierzami zapisanymi po polsku (`[[0,6, −0,7], ...]`) ani z ułamkami;
4. odpowiedź „1 2 3 4 5 6 7 8 9 10” (sam ciąg liczb) potrafiła trafić w przypadkowy wynik → teraz 0;
5. kilka evaluatorów wymagało słów, których zadanie nie wymagało (np. „dopełnienie” w zadaniu
   o prawdopodobieństwie) → usunięte, żeby nie karać poprawnej odpowiedzi.

Stan po zmianach: **495/495 zadań czystych (3000 próbek)**, walidator 495 OK, **62 testy pytest**.

## Etap 6: izolacja i weryfikacja ocen

### 1. Każde zadanie od czystego kontekstu

W `run_quality` przed **każdym** zadaniem wywoływane jest `client.reset_context()`:

* `POST /slots/{i}?action=erase` dla wszystkich slotów serwera (usuwa KV cache i historię),
* request kontrolny `POST /completion` z `cache_prompt=false`,
* samo zapytanie idzie z `cache_prompt:false` i `n_keep:0` oraz **wyłącznie** dwiema wiadomościami
  (`system` + `user`) — żadna odpowiedź z poprzedniego zadania nie może wpłynąć na kolejne.

W raporcie każde zadanie ma pole `context_cleared`. `localbench doctor` pokazuje, czy serwer
wspiera `/slots` (jeśli nie, i tak działa `cache_prompt=false` + nowa rozmowa).

### 2. Piaskownica (`localbench/sandbox.py`)

* kod Pythona: `unshare -rn -m` + tmpfs na `/home`, `/etc`, `/var`, `/opt`, `/root`, `/usr/src`,
  praca w `/mnt/work`, `python -I -B`, `RLIMIT_AS` = 1 GB, `RLIMIT_NPROC` = 64,
  timeout 60 s, środowisko bez `*_API_KEY`, `HOME=/nonexistent`,
* kod JS: `node` w tej samej klatce,
* bash: allowlista poleceń, blokada `curl/wget/sudo/rm -rf /` i ścieżek absolutnych,
* git: `GIT_CONFIG_GLOBAL=/dev/null`, allowlista, świeże repo w tmpdir.

### 3. Dwa walidatory ocen

`validate_tasks.py` pilnuje, żeby wzorzec dawał 1.0, a puste odpowiedzi 0.0.
`audit_answers.py` idzie dalej: dla każdego zadania uruchamia kilka próbek i sprawdza, czy ocena
**spada** przy odpowiedzi błędnej:

* podmieniona liczba (np. „Cena: 999 zł”) → musi dać 0,
* usunięty koncept (np. bez „pusty string” w opisie `||`) → musi dać < 1.0,
* bełkot i odmowy → 0.

Audyt wykrył i naprawił m.in.: `has_num` akceptujący liczbę z nawiasu z obliczeniami,
`rx()` przyznający punkty za przypadkowe dopasowania, koncepty oparte na zbyt krótkich słowach
(„3”, „0”, „-i”), bełkot dający punkty w zadaniach z liczbami.

---

## Etap 8: realny model end-to-end na sprzęcie 2 vCPU / 1,9 GB RAM

Cel etapu: sprawdzić harness **z prawdziwym modelem**, nie z mockiem, i zmierzyć, gdzie jest
realna granica tego środowiska.

### 8.1. Dlaczego akurat Qwen2.5-1.5B-Instruct Q4_K_M

Sprawdzone `Content-Length` na Hugging Face (nie z pamięci) i zestawione z tym, co zostaje
po odjęciu pamięci harnessu i piaskownicy testów (~200 MB szczytowo):

| Model | Wagi Q4_K_M | Werdykt |
|---|---|---|
| Qwen2.5-1.5B-Instruct | 1,07 GB | ✅ RSS serwera 1,22 GB → zostaje ~600 MB zapasu |
| Qwen2.5-3B (bartowski) | 1,93 GB | ❌ OOM przy ładowaniu |
| Qwen2.5-3B (oficjalny) | 2,10 GB | ❌ OOM |
| Llama-3.2-3B | 2,02 GB | ❌ OOM |
| Qwen3-4B | 2,50 GB | ❌ OOM |

Wniosek: **na tym sprzęcie „duży popularny model” = 1,5B w Q4_K_M**. Wszystko powyżej 3B
nie ma szans przy braku swapu — proces ginie jeszcze przed pierwszą odpowiedzią.

Uwaga praktyczna: `/tmp` w tym kontenerze to tmpfs **992 MB**, a model ma 1,07 GB — pobieranie
do `/tmp` kończy się `curl: (23)`. Modele trzymamy wyłącznie w `/home/user` (dysk 25 GB).

### 8.2. Flagi `llama-server`, które naprawdę mają znaczenie

```
./bin/llama-server -m models/qwen2.5-1.5b-instruct-q4_k_m.gguf \
  --host 127.0.0.1 --port 8080 \
  -c 2048      # kontekst: więcej = większy KV cache = bliżej OOM
  -t 2         # wątki = rdzenie
  -b 128 -ub 128   # mniejszy batch = mniejszy skok pamięci (256 też działało, ale jest ryzykowniejsze)
  -lm none     # load-mode none zamiast mmap (b12244 nie ma --no-mmap/--mlock!)
  -np 1        # JEDEN slot — kluczowe, patrz 8.3
  --no-webui
```

Weryfikacja gotowości: `curl -sS http://127.0.0.1:8080/health` → `{"status":"ok"}` po ~45–55 s
(dłużej niż na typowym laptopie, bo model wczytuje się z dysku bez mmap).

### 8.3. Incydent OOM: dlaczego serwer ginął i co to fałszowało

Trzy przebiegi pod rząd kończyły się tak samo: po kilkunastu–kilkudziesięciu minutach
`llama-server` dostawał `Killed process`, a wszystkie kolejne zadania zwracały
`BLAD: Blad polaczenia`. W pierwszym przebiegu dało to **fałszywe 0% w Logo** (12 zadań)
i 22,2% w narzędziach — liczby wyglądały jak wynik modelu, a były artefaktem infrastruktury.

Diagnoza z `dmesg` (za każdym razem ten sam sufit):

```
Out of memory: Killed process 35595 (llama-server) anon-rss:1646536kB
```

RSS 1,65 GB to twarda granica kontenera. Przyczyny, w kolejności ważności:

1. **Domyślnie kilka slotów** — llama-server tworzy 4 sloty, każdy z własnym KV cache.
   Przy `-c 2048` to kilkaset MB zbędnych. `-np 1` obniżył RSS bazowy z 1,35 GB do 1,22 GB.
2. **Runaway generacja** — jedno zadanie (`tool-dockerfile`) generowało 315 s w tempie
   0,88 tok/s i wygenerowało 270+ tokenów, dobijając pamięć. Stąd `--max-tokens-cap`.
3. **Brak przerwania serii** — po zabiciu serwera harness mielił kolejne zadania na darmo.
   Stąd `slow_streak`: przerwanie po 3 kolejnych błędach.

### 8.4. Trzy poprawki, które naprawiły pomiar

**(a) Błędy infrastruktury nie są odpowiedziami modelu.** `run_quality` zapisuje rekord
z `error=True`, a `summarize` wyłącza go z mianownika:

```python
answered = [r for r in records if not r.get("error")]
total = sum(r["score"] for r in answered)
```

Raport pokazuje wtedy `model_errors` i `answered_tasks`, więc widać, ile zadań **nie zostało
zmierzonych** — zamiast liczyć je jako 0%. Domena, w której wszystkie zadania padły, nie
pojawia się w tabeli (nie ma czego pokazywać).

**(b) Zerwany stream to błąd, nie odpowiedź.** Przy zabiciu serwera w połowie generacji
`requests` rzucał `ChunkedEncodingError`, który wcześniej wywalał **cały przebieg**.
Teraz jest łapany w `client.chat` i zamieniany na `LLMError` → pojedyncze zadanie z błędem,
reszta leci dalej.

**(c) Przerwanie po 3 błędach + wznowienie.** Zamiast tracić pół godziny na martwe zapytania,
harness kończy warstwę z wynikiem częściowym (`partial_abort` w JSON). Wtedy:

```bash
python -m localbench answers results/bench-X.json --errors-only   # co dokończyć
python -m localbench run --layers quality --task <klucze>          # dokończ
python -m localbench resume results/bench-X.json results/bench-Y.json --out results/final.json
```

`resume` przelicza wynik **tą samą funkcją** co przebieg (`quality.summarize`), więc
nie „skleja” dwóch procent — wynik jest identyczny jak z jednego czystego uruchomienia.

### 8.5. Wyniki (Qwen2.5-1.5B-Instruct Q4_K_M, 113 zadań, 8 domen)

| Domena | % | n |
|---|---|---|
| narzędzia (Docker/kubectl/tar/systemd) | 81,5 | 9 |
| git | 65,3 | 20 |
| algorytmy | 55,5 | 14 |
| struktury_danych | 55,1 | 13 |
| logo | 45,8 | 12 |
| kryptografia | 42,1 | 19 |
| macierze | 36,7 | 15 |
| wektory | 36,4 | 11 |
| **razem** | **51,6** | **113** |

Trudność: łatwe 61,5% (n=16), średnie 60,3% (n=55), trudne 36,5% (n=42) — baza różnicuje
we właściwym kierunku.

Wydajność (z `timings` serwera, 3 prompty × seria powtórzeń):

| Prompt | prefill tok/s | decode tok/s | TTFT |
|---|---|---|---|
| krótki | 72,4 | 12,3 | 0,78 s |
| średni | 74,2 | 12,2 | 0,76 s |
| długi prefill | 78,4 | 11,6 | 5,94 s |

### 8.6. Co ten przebieg mówi o ocenach (i czego nie mówi)

Warto rozdzielić **jakość modelu** od **jakości zadań** — przy 1,5B łatwo o pomyłkę:

* Zera w `mat-mnozenie` („[[17, 22], [43, 50]]” zamiast `[[19, 22], [43, 50]]`) to **realny błąd
  modelu** — mnożenie 1·5+2·7.
* Zera w `ds-bst-kod`, `ds-lru-kod`, `crypto-sha256-hmac-kod` to **realny błąd**, nie zepsuty
  test: te same testy przechodzą z poprawną implementacją (sprawdzone czterema wzorcami).
  Model pisał klasę `BST`/`LRU`, a prompt wymagał funkcji `insert(root, value)` / klasy `LRU`.
* Zera w `logo-trojkat` („nieznane polecenie 'r'”), `logo-gwiazda` (składnia `REPEAT 5 TIMES`)
  to realne błędy składni Logo w odpowiedzi modelu.
* **`logo-zmienna`** dawało 0 przez zbyt wąski interpreter (nie przyjmował
  `make "color "blue`). Po naprawie: **1,0** — model napisał poprawny kwadrat o boku 60,
  a punktów nie dostał przez wadę narzędzia. Dokładnie po to jest audyt.
* **`logo-analiza-figury`** dawało 0 podwójnie: najpierw odrzucało poprawną nazwę bez słowa
  „foremny”, a po naprawie klucza — nadal 0, ale **zasłużenie**: model odpowiedział
  „obwód 360” zamiast 300 (6 · 50). Warto rozróżniać te dwa przypadki w raporcie.
* **`logo-pulapka-kat`** po zaostrzeniu oceny: 1,0 za poprawne uzasadnienie („4 × 45 = 180,
  a potrzebne 360”), ale samo „Nie.” bez uzasadnienia daje już tylko 0,34.

**Reguła:** zanim uznasz 0% za wynik modelu, sprawdź, czy wzorcowa odpowiedź daje 1,0
(`tools/validate_tasks.py`) i czy odpowiedź modelu nie jest poprawna inaczej sformułowana.

---

## Etap 9: LM Studio jako backend (zamiast llama-server)

Harness domyślnie rozmawia z `llama-server`. LM Studio wystawia **API OpenAI-compatible**,
więc działa — ale trzeba wiedzieć, co przestaje być dokładne. Sprawdzone na atrapie serwera
LM Studio (`tools/mock_lmstudio.py`), nie „na słowo”.

### 9.1. Ustawienie w LM Studio

1. **Developer** (ikona `</>` w lewym pasku) → **Start Server** (domyślnie port **1234**).
2. Wczytaj model w zakładce czatu (albo przez `lms load`), żeby był w stanie `loaded`.
3. Sprawdź:
   ```bash
   curl http://127.0.0.1:1234/v1/models
   ```
   Zobaczysz `{"data":[{"id":"qwen2.5-1.5b-instruct", ...}]}` — **to `id` musi trafić do YAML**.
4. W LM Studio Server Settings warto włączyć:
   * **Just-in-time model loading** — jeśli chcesz, by serwer sam wczytywał model,
   * **CORS** — niepotrzebne (harness to nie przeglądarka),
   * limit kontekstu: ustaw ręcznie (np. 2048–4096). Automatyczny bywa zbyt duży i zjada RAM.

### 9.2. Konfiguracja w harnessie

```yaml
# models.lmstudio.yaml
models:
  - name: qwen2.5-1.5b-instruct      # dowolna nazwa w raporcie
    base_url: http://127.0.0.1:1234
    model_id: qwen2.5-1.5b-instruct  # REQUIRED, gdy nazwa w raporcie ≠ id w LM Studio
    source: "Qwen2.5-1.5B-Instruct, LM Studio"
```

`model_id` to jedyna pułapka konfiguracyjna: LM Studio odrzuca zapytania z nieznanym `model`
(błąd 400 `model 'X' not found`), a harness domyślnie wysyła `name`.

```bash
python -m localbench doctor --models-file models.lmstudio.yaml
python -m localbench run --models-file models.lmstudio.yaml --layers quality speed \
  --domain git kryptografia algorytmy --max-tokens-cap 512
```

### 9.3. Co działa, a co jest tylko szacowane

| Funkcja | llama-server | LM Studio |
|---|---|---|
| `/v1/chat/completions` (pytania, ocena jakości) | ✅ | ✅ |
| `/health` | ✅ | ❌ 404 → wykrywane po `/v1/models` |
| `/props` (n_ctx, sloty, build) | ✅ | ❌ (jest `/api/v0/models`) |
| natywne `timings` (tok/s z silnika) | ✅ | ❌ **brak** → tok/s liczone z zegara |
| `/slots/{id}?action=erase` (czyszczenie KV) | ✅ | ❌ |
| `/completion` (natywny endpoint) | ✅ | ❌ |

**Konsekwencje dla pomiaru:**

* **Jakość jest w pełni porównywalna** — to te same prompty i ten sam oceniający.
* **Szybkość jest szacowana**: `decode_tps = (wygenerowane_tokeny − 1) / (wall − TTFT)`.
  TTFT mierzy klient (pierwszy chunk streamu), więc liczba jest sensowna, ale **nie jest
  pomiarem silnika** i nie należy jej porównywać 1:1 z wynikami llama-server.
  W JSON jest to jawnie oznaczone: `raw_meta.throughput_source = "szacunek z zegara"`.
  Uwaga: LM Studio domyślnie **nie wysyła `usage` w streamie** — włącz w ustawieniach serwera
  podawanie statystyk (`stream_options.include_usage`) albo licz na `wall_s` bez tokenów.
* **Izolacja kontekstu jest słabsza**: brak `/slots`, więc `context_cleared` w wynikach będzie
  `False`. Każde zadanie i tak idzie jako **nowa rozmowa** bez historii, a `cache_prompt=false`
  jest wysyłane — ale prefiks promptu może zostać w cache LM Studio. Dla porównań między
  modelami to bez znaczenia; dla twardego wymogu „zero cache” trzeba zostać przy llama-server.

### 9.4. Poprawki w kodzie, które to umożliwiły

* `client.health()` — gdy `/health` nie istnieje, sprawdza `/v1/models` i zwraca
  `"ok (openai-compatible)"`. Wcześniej żywy serwer był raportowany jako martwy.
  Wszystkie miejsca porównujące `health == "ok"` (`doctor`, `runner`) zmienione na
  „zaczyna się od `ok`”.
* `client.chat()` — gdy brak natywnych `timings`, liczy tok/s z zegara i ustawia
  `throughput_source`, żeby w raporcie było widać, skąd pochodzi liczba.
* `doctor` — rozdziela „Gotowe (natywne timings)” od „OpenAI-compatible (tok/s szacowane)”
  i nie zwraca kodu błędu, gdy serwer odpowiada.

### 9.5. Rozwiązywanie problemów (objawy z prawdziwego użycia)

**`timings: BRAK natywnych — tok/s: brak`**
LM Studio domyślnie nie przysyła `usage` w streamie, więc nie ma z czego policzyć tok/s.
Harness wysyła teraz `stream_options.include_usage: true` (llama.cpp to pole ignoruje,
więc nic nie psuje). Gdy serwer i tak nie poda `usage`, wracamy do liczenia fragmentów
streamu — wtedy w JSON jest `tokens_estimated: true`, a raport mówi wprost
„przybliżenie (liczba fragmentów streamu)”. To **nie** jest to samo co pomiar silnika.

**`HTTP 400: model 'qbielik-4.5b-v3.0-instruct' not found`**
Najczęstsza pomyłka: `name` w YAML ≠ `id` w LM Studio. Objaw w `doctor`: lista modeli
zawiera `bielik-4.5b-v3.0-instruct`, ale próbka generacji nie działa. Harness wypisuje
teraz podpowiedź z listą podobnych id:

```
>>> Serwer nie zna modelu 'qbielik-4.5b-v3.0-instruct'. Ustaw w YAML `model_id:` na dokładne id z /v1/models.
    Dostępne (podobne): ['bielik-4.5b-v3.0-instruct', ...]
```

Poprawka to jedna linia: `model_id: bielik-4.5b-v3.0-instruct`.

**`czyszczenie kontekstu: TAK (/completion cache_prompt=false)`**
Na LM Studio `/slots` nie istnieje, więc jedyne co robimy to wysłanie pustego
`/completion` z `cache_prompt=false`. To **nie** czyści KV cache w LM Studio — każde zadanie
i tak idzie jako nowa rozmowa bez historii, ale prefiks promptu może pozostać w cache.

**`n_ctx: None`, `sloty: None`**
To normalne: te dane pochodzą z `/props`, którego LM Studio nie ma. Harness czyta
alternatywnie `/api/v0/models` i pokazuje wtedy:

```
LM Studio: wczytany 'bielik-4.5b-v3.0-instruct', kontekst 32768
```

**Model ładuje się przy każdym zapytaniu**
Włącz w LM Studio Server Settings „Just-in-time model loading” i wczytaj model raz
z góry — inaczej pierwsze zadanie w przebiegu płaci za ładowanie (i zawyża TTFT).

### 9.6. Pułapka: LM Studio zwraca 200 na nieznane endpointy

To najgroźniejszy problem tej integracji, bo **wygląda jak sukces**. Log LM Studio:

```
[DEBUG] Received request: GET to /props
[ERROR] Unexpected endpoint or method. (GET /props). Returning 200 anyway
[DEBUG] Received request: POST to /completion with body [Hidden]
[ERROR] Unexpected endpoint or method. (POST /completion). Returning 200 anyway
```

Serwer odpowiada **200 z ciałem `{"error": "..."}`**. Kod, który sprawdza tylko
`if resp.ok`, uzna, że:

| Zapytanie | Co myśli naiwny kod | Prawda |
|---|---|---|
| `GET /props` | „to llama-server, znam kontekst i sloty” | LM Studio, dane nie istnieją |
| `POST /completion?cache_prompt=false` | „kontekst wyczyszczony” | **nic nie wyczyszczono** |

Skutek był realny: `context_cleared` było `True` przy **każdym** zadaniu, a raport
mówił „czyszczenie kontekstu: TAK”. To fałsz — LM Studio nie ma `/slots`, więc
KV cache nie jest czyszczony.

**Poprawka:** sukces liczy się z **treści** odpowiedzi, nie ze statusu:

```python
# props(): 200 z {"error": ...} to nie są props
if data and not data.get("error"): return data

# reset_context(): potrzebny dowód — usunięte sloty ALBO realna odpowiedź /completion
cleared = bool(info["slots_erased"] or info["cache_reset"])
if body.get("error"): info["unsupported"] = body["error"]
elif "content" in body or "tokens_predicted" in body: info["cache_reset"] = True
```

Wynik w JSON i w raporcie:

```json
{"context_isolation_ok": false, "context_cleared_tasks": 0,
 "context_reset_note": "Unexpected endpoint or method. (POST /completion). Returning 200 anyway"}
```

a w `doctor`:

```
czyszczenie kontekstu: NIE — serwer nie ma /slots ani działającego /completion
  powód: Unexpected endpoint or method. (POST /completion). Returning 200 anyway
```

**Reguła ogólna:** przy integracji z serwerami „OpenAI-compatible” nigdy nie ufaj
samemu kodowi HTTP. Sprawdzaj kształt odpowiedzi — wiele serwerów (LM Studio,
Ollama w niektórych wersjach) odpowiada 200 na wszystko.

### 9.7. Postęp przebiegu (żeby nie wyglądało, że wisi)

Przy 113 zadaniach i modelu 4,5B na CPU przebieg trwa 1–2 godziny. Wcześniej terminal
milczał po `→ jakość (zadania z rejestru)...` — nie było widać, czy cokolwiek się dzieje.
Teraz przed każdym zadaniem wypisywana jest jedna linia:

```
  [ 42/113]   37%  crypto-vigenere-kod       kryptografia      ocena 0.51 ±0.38      18m 03s  ETA  32m 41s  21.4 tok/s
  [ 20/20]  100%  ukończono                                     ocena 0.62 ±0.41        3m 12s
  gotowe: 20 zadań w 3m 12s
```

Co pokazuje każda kolumna:

| Kolumna | Znaczenie |
|---|---|
| `[ 42/113]  37%` | numer zadania i udział wykonanych |
| `crypto-vigenere-kod` | klucz zadania (widomo, co się liczy) |
| `kryptografia` | domena |
| `ocena 0.51 ±0.38` | średnia z dotychczasowych zadań i odchylenie (rozrzut wyników) |
| `18m 03s` | czas od startu warstwy |
| `ETA 32m 41s` | szacowany czas do końca (z tempa dotychczasowych zadań) |
| `21.4 tok/s` | mediana decode z dotychczasowych zadań |

Flagi:

* `-q` / `--quiet` — bez linii postępu, tylko podsumowanie (przydatne, gdy log leci do pliku),
* `-v` / `--verbose` — dodatkowo wynik każdego zadania zaraz po ocenie (wcześniej ta flaga
  była w warstwie jakości ignorowana — błąd, naprawiony).

Linia jest wyliczana **przed** zadaniem, więc widać ją także wtedy, gdy zadanie trwa długo
(np. model generuje 400 tokenów). To celowe: brak linii = coś zawisło na wysyłaniu żądania.

---

## Etap 10: nowe dziedziny — C, C++, Java (realna kompilacja)

### 10.1. Dlaczego właśnie te

Baza miała 36 domen, ale brakowało **języków kompilowanych** — mimo że środowisko ma
`gcc 14`, `g++ 14` i `javac/java 11`. To najbardziej wartościowe uzupełnienie, bo pozwala
oceniać przez **wykonanie**, nie przez dopasowanie słów. Dodano 23 zadania (518 razem).

Świadomie **nie** dodano języków bez kompilatora (Go, Rust, PHP, PowerShell) — zadania
„na papierze” z oceną słownikową tylko zaśmiecają bazę.

### 10.2. Silnik: `localbench/native.py`

```python
toolchain_status()   # co jest w systemie (doctor to pokazuje)
run_native(lang, code, timeout_s=20)   # kompilacja + uruchomienie w tmpdir
check_stdout(result, expected_lines)   # porównanie linii wyjścia
```

Zasady bezpieczeństwa takie same jak przy Pythonie: tmpdir, twardy timeout, `LANG=C.UTF-8`,
limity przez `_limits_kwargs` (tylko POSIX).

### 10.3. Dwa błędy, które wyszły przy testowaniu

**(a) JVM nie mieści się w `RLIMIT_AS` 512 MB.** Java rezerwuje dużo pamięci *wirtualnej*
już przy starcie i kończyła się komunikatem:

```
Error occurred during initialization of VM
Could not reserve enough space for 262144KB object heap
```

To nie był błąd modelu, tylko limitu. Dla Javy limit `RLIMIT_AS` **nie jest nakładany** —
zamiast tego działa `-Xmx256m` (realny heap) plus timeout.

**(b) Test sprawdzał wyjście, ale nie metodę.** Zadanie „policz długość napisu **bez
`strlen`” dawało 1.0 za rozwiązanie ze `strlen`, bo wyjście było poprawne. Dodano pole
`forbid_in_code` i sprawdzanie zakazanych konstrukcji **przed** kompilacją.

### 10.4. Wymóg: brak kompilatora ≠ 0 punktów

Na maszynie bez `gcc` te zadania muszą być **pomijane**, inaczej wynik modelu byłby
sztucznie zaniżony o 23 zadania. Ścieżka:

```
_evaluate() -> ToolchainMissing -> LLMError("INFRASTRUKTURA: ...")
   -> run_quality(): rekord z error=True, model_errors += 1, NIE do mianownika
   -> NIE zwiększa slow_streak (nie przerywa serii)
```

### 10.5. Kontrola jakości

Walidator i audyt wymagały rozszerzenia (nie znały typów `c`/`cpp`/`java` — nie opakowywały
wzorca w blok kodu). Po poprawce:

* `validate_tasks.py`: **518/518 OK**, 0 fałszywych punktów,
* `audit_answers.py`: **518/518 czystych**, 3121 próbek — w tym nowy test
  „zła wartość w wyjściu” (poprawny kod z podmienioną liczbą musi dać 0),
* `pytest`: **86 testów**, w tym `test_native_tasks_have_solutions_that_compile`
  (każdy wzorzec C/C++/Java musi się skompilować i dać oczekiwane wyjście).

---

## Etap 11: Python, PowerShell, .NET, chmura, dane, ML (569 zadań / 53 domeny)

### 11.1. Co dodano i dlaczego część jest statyczna

Zestawienie nowych obszarów: `python`, `yaml`, `powershell`, `windbg`, `winforms`, `wpf`,
`wcf`, `azure`, `gcp`, `grpc`, `olap`, `hurtownia`, `ml`, `nuget` — łącznie **51 zadań**,
518 → **569**, domeny 39 → **53**. (`csharp`, `aws`, `llm`, `dane`, `json`, `xml`, `csv`,
`msbuild`, `rest` już były i nie zostały zdublowane; `gpc` → **GCP**, `wfc` → **WCF**.)

Środowisko nie ma `pwsh`, `powershell`, `windbg` ani `dotnet`, więc uruchomienie odpowiedzi
PowerShell / .NET / chmurowej jest **niemożliwe**. Zgodnie z ustaloną decyzją zadania te
dodano **statycznie, ale wyraźnie oznaczone** — z tagiem `statyczna`. Nie udajemy, że kod
się wykonał.

Jedyny nowy obszar oceniany przez realne wykonanie to `python` (7 zadań `kind="code"`:
listy składane, grupowanie, dekorator, generator, wyjątki, plus dwie pułapki — mutable
default i płytka kopia). `yaml` jest statyczne, bo pytanie dotyczy semantyki typu, nie kodu.

### 11.2. Silnik oceny statycznej (`localbench/static_eval.py`)

```python
from localbench.static_eval import must_have, must_not, has_any

ev = must_have([["liczb", "int"], ["napis", "string"]])
ev("Bez cudzysłowów int, w cudzysłowach string.")   # (1.0, '')
ev("Nie wiem.")                                      # (0.0, 'brak: ...')
```

Grupa to **jedno wymaganie**: napis, lista synonimów albo lista alternatyw. Lista list jest
spłaszczana. Wynik = ułamek trafionych grup, dzięki czemu zadanie dwuczęściowe może dać 0,5.
Odmowa odpowiedzi i bełkot dają 0,0 — pilnuje tego `audit_answers.py` (3380 próbek: wzorzec
musi dać 1,0, bełkot i odmowa 0,0).

### 11.3. Normalizacja i pułapka polskiej odmiany

`_norm()` robi trzy rzeczy: lowercase, zwijanie białych znaków, **usuwanie diakrytyków**
(tabela `_PL`: `ąćęłńóśźż` → `acelnoszz`). Bez tego wzorzec „wątku” nie łapał odpowiedzi
„watku” i odwrotnie — model poprawny merytorycznie dostawał 0,67.

**Czego normalizacja nie rozwiązuje: odmiany.** „watek” nie jest podciągiem „watku”, bo
rdzenie się różnią końcówką. Wniosek dla autorów zadań: w grupach pisać **rdzenie**
(`watk`, `liczb`, `plik`), nie pełne formy. Ten sam błąd wyłapał test
`test_static_eval_diacritics_insensitive`, który sam był źle napisany (dwie grupy na jedno
pojęcie) — poprawiony, nie „obejdziesz” go stemmingiem bez zgody na większą zmianę silnika.

### 11.4. Widoczność w raporcie i `doctor`

Trzy miejsca, w których widać różnicę między wykonaniem a analizą tekstu:

1. `doctor` — liczba zadań i lista domen statycznych z licznikiem (42 zadania);
2. raport §4 — akapit „Uwaga o metodzie oceny” z listą domen statycznych;
3. raport §4 — tabela **„Wyniki według dziedzin”** ze znacznikiem `` `stat.` `` i liczbą zadań.

Do tego `quality.py` zapisuje `static_eval` per zadanie, a `by_domain[dom]["static"]` mówi,
czy **cała** domena jest statyczna. Dzięki temu nikt nie porówna wyniku PowerShell (analiza
tekstu) z wynikiem Git (realne wykonanie) jak dwóch tych samych pomiarów.

### 11.5. Kontrola jakości po etapie 11

* `validate_tasks.py`: **569/569 OK**, 0 problemów, 0 fałszywych punktów,
* `audit_answers.py`: **569/569 czystych**, **3390 próbek**,
* `pytest`: **91 testów, 91 passed** — w tym 5 nowych testów statycznych
  (`static_eval` na diakrytyki, białe znaki, ocenę częściową; każda domena statyczna ma
  wzorzec i odrzuca odmowę; każde zadanie statyczne ma tag),
* test end-to-end na atrapie LM Studio: `--domain powershell git yaml ml python` przechodzi,
  a raport pokazuje `stat.` tylko przy właściwych dziedzinach.

### 11.6. Jak to uruchomić na Windows

```bat
py -m localbench doctor --models-file models.lmstudio.yaml
py -m localbench run --models-file models.lmstudio.yaml --layers quality speed --max-tokens-cap 512
py -m localbench run --models-file models.lmstudio.yaml --domain python powershell azure gcp ml
```

Pełny przebieg 569 zadań to kilkanaście godzin na CPU — realnie rób to domenami
(`--domain python powershell`), a `resume` dokończy po przerwie.

---

## Etap 12: SOAP, kontenery, .NET, bazy, mobile (635 zadań / 69 domen)

### 12.1. Co dodano

Zestawienie Twojej listy: `soap`, `webforms`, `mvvm`, `wzorce`, `docker`, `kubernetes`,
`powerbi` (Power BI), `vbnet` (Visual Basic .NET), `postgres` (PostgreSQL), `nhibernate`,
`orm`, `entityframework` (Entity Framework), `sqlite` (SQLite), `kotlin`, `android`,
`androidsdk` + `androidsdk` — toolset.

569 → **635 zadań** (+66), domeny 53 → **69**. Poprawne pisownie: PostgreSQL, SQLite,
Power BI, Visual Basic .NET, Android SDK. `docker` i `kubernetes` miały wcześniej
pojedyncze zadania w `narzedzia`/`terraform` — teraz mają własne domeny.

### 12.2. Kluczowa zmiana: dwie dziedziny są wykonywane, nie opisywane

Zamiast statycznych opisów udało się podłączyć **prawdziwe narzędzia**:

**Kotlin** — `tools/kotlinc` (pobrany kompilator 2.0.21) + JVM. Zadanie `kt-podstawy`
kompiluje się do JAR-a i porównujemy stdout. Sprawdzone: zmiana `sum()` na `sum() + 1`
daje 0 pkt (test `test_kotlin_tasks_reject_wrong_output`).

**PostgreSQL** — brak serwera `psql`, ale jest `node` i paczka **PGlite**, czyli
PostgreSQL 18 skompilowany do WASM. Runner `tools/pg/run_sql.mjs` przyjmuje JSON
`{setup, query}`, zwraca wiersze. Dzięki temu funkcje okna, `jsonb`, `generate_series`,
`numeric` i `IS DISTINCT FROM` działają tak jak w produkcji — nie jest to SQLite
udające Postgresa.

```bash
echo '{"setup":"create table t(x int); insert into t values (1),(2);","query":"select sum(x) from t"}' \
  | node tools/pg/run_sql.mjs
# {"ok":true,"rows":[{"sum":3}],"columns":["sum"],"row_count":1}
```

Ważne przy PGlite: **WASM rezerwuje dużo pamięci wirtualnej**, więc `RLIMIT_AS`
ubija proces („WebAssembly.Memory(): could not allocate memory”). Tak jak przy JVM —
nie limitujemy pamięci, polega­my na timeoucie.

### 12.3. Kolejny raz ta sama pułapka: ocena sprawdza treść, nie metodę

`sqlite-indeksy` pierwotnie filtrowało `WHERE poziom = 'ERROR'`. Audyt `SQL małymi
literami` zamienia całe zapytanie na `'error'` — literał przestaje pasować i wzorzec
dostaje 0 pkt (fałszywy alarm, ale pokazuje realne ryzyko: **literały w zapytaniach
muszą być niezależne od wielkości liter**). Zadanie przepisane na sortowanie bez
filtra tekstowego. Wniosek dla autorów: nie opieraj testu na wartości, którą audyt
może zmienić.

Druga pułapka: `extract_sql` brał blok kodu Pythona, jeśli w środku było słowo
`select` (np. w napisie). Teraz blok jest odrzucany, gdy zawiera `def`/`import`/
`class`/`fun`/`public`.

### 12.4. Trzy poziomy oznaczeń

| Znacznik w raporcie | Kiedy |
|---|---|
| brak | realne wykonanie |
| `stat.` | cała domena opisowa (soap, docker, kubernetes, android, …) |
| `stat. częściowo` | mieszanka: `postgres` (8 wykonanych + RLS opisowo), `sqlite` (2 + 2) |

Pole `by_domain[dom]["mixed"]` liczy się w `quality.py`, więc raport nie nazwie
Postgresa „statycznym” tylko dlatego, że jedno zadanie o RLS wymaga analizy tekstu
(PGlite łączy się jako superuser i omija RLS, więc efektu nie sprawdzimy wykonaniem).

### 12.5. Kontrola jakości

* `validate_tasks.py`: **635/635 OK**, 0 problemów, 0 fałszywych punktów,
* `audit_answers.py`: **635/635 czystych**, **3723 próbki**,
* `pytest`: **97 testów, 97 passed** — w tym 6 nowych:
  `test_kotlin_toolchain_lub_pominiecie`, `test_postgres_toolchain_lub_pominiecie`,
  `test_kotlin_tasks_reject_wrong_output`, `test_nowe_dziedziny_etapu_12`,
  `test_statyczne_dziedziny_etapu_12_maja_tag`, `test_realne_dziedziny_nie_sa_statyczne`.

### 12.6. Instalacja toolchainów (raz) — C, C++, Node, PostgreSQL

**Jedno polecenie** przygotowuje przenośne zależności: MinGW-w64 na Windows x64,
Node.js, PGlite, JDK, Kotlin i pakiety Pythona. Nie zmienia systemowego `PATH`.
To nie zastępuje izolacji: na natywnym Windows ocena wykonawcza jest zablokowana.
Uruchom ją na Linuksie (lub w WSL2/VM), na którym `localbench sandbox` zwraca
tryb `isolated`. Instrukcja dla Linuksa jest w README, w sekcji przygotowania narzędzi.

```bat
Uruchom-Windows.bat --tylko-narzedzia
```

Warianty (ten sam efekt, węższy zakres):

```bat
python tools\przygotuj_narzedzia.py              REM wszystko, po kolei
python tools\przygotuj_narzedzia.py --sprawdz     REM tylko raport stanu
python tools\przygotuj_narzedzia.py --tylko mingw    REM C i C++, ok. 276 MB
python tools\przygotuj_narzedzia.py --tylko node     REM Node.js LTS, ok. 41 MB
python tools\przygotuj_narzedzia.py --tylko pglite   REM PostgreSQL/WASM, ok. 40 MB
```

Na Linuksie kompilatory są w dystrybucji (`sudo apt install gcc g++`), a Node i PGlite
pobiera ten sam skrypt: `python3 tools/przygotuj_narzedzia.py`.

Skrypt jest **wielokrotnego użytku** — to, co już jest, pomija. Wersję Node bierze
z API `nodejs.org/dist/index.json` (pole `lts`), więc nie trzeba go aktualizować przy
każdym wydaniu; przy braku sieci schodzi do zapasowej `v22.11.0`.

Sprawdzenie po pobraniu:

```bat
py -m localbench doctor
```

W linii „Kompilatory” musi być `C (gcc), CPP (gcc), POSTGRES`. Bez nich zadania są
**pomijane** (`POMINIĘTO`), nie zerowane — mianownik się zmniejsza, więc wynik nie jest
sztucznie zaniżony. To rozróżnienie „wina środowiska / wina modelu” jest w raporcie
osobno (`infra_skips` vs `model_errors`).

> **Uwaga:** `tools\pobierz_toolchainy.bat` to starszy skrypt i pobiera **tylko Kotlin
> i PGlite** — nie ma w nim C, C++ ani Node.js. Do pełnego toolkitu użyj
> `Uruchom-Windows.bat --tylko-narzedzia`.

#### Dlaczego `.bat` jest tylko otoczką (naprawa czterech błędów naraz)

Pierwsza wersja `tools\Uruchom-Windows.bat` miała **własną** logikę pobierania —
i przy pierwszym uruchomieniu na Windowsie poleciały cztery błędy w jednym przebiegu:

| Objaw | Przyczyna |
|---|---|
| MinGW pobierany **dwa razy** (260 MB × 2) | `call :sprawdz_kompilator gcc` → pobierz, potem `:eof` **nie zerował ERRORLEVEL**, więc `g++` też „brakował” i leciało drugie pobieranie |
| `wersja:` puste, potem **HTTP 404** | `for /f "delims=" %%v in ('powershell ... ^| Where-Object ...')` — potok w cytowanym poleceniu cmd się łamał, `NODEVER` zostawał pusty, adres skleił się w `https://nodejs.org/dist/ /node- -win-x64.zip` |
| `. was unexpected at this time.` | `echo ... cd tools\pg ^&^& npm install` — `^&^&` rozwijało się przy wykonywaniu |

Diagnoza: to **nie były pojedyncze literówki**, tylko skutek trzymania kodu
pobierającego w cmd, którego nie da się przetestować. Wersja Python
(`tools/przygotuj_narzedzia.py`) nie miała **żadnego** z tych błędów.

Dlatego `.bat` jest teraz cienką otoczką: znajduje Pythona i woła
`tools/przygotuj_narzedzia.py`, przekazując `--tylko` / `--sprawdz`. Cała logika
(adresy, wersje, rozpakowanie, `npm ci`) jest w Pythonie.

Poprawki w samym Pythonie, żeby pierwsze uruchomienie było odporne:

* **wersja zapasowa Node** jest konkretna (`v22.11.0`) i **walidowana** przed
  sklejeniem adresu — pusty numer nie może już dać 404,
* **rozpakowanie MinGW** szuka katalogu z `bin/gcc.exe`, a nie sztywnej nazwy
  `mingw64` (archiwum może mieć inny układ),
* Node jest szukany w katalogu odpowiadającym wersji i architekturze archiwum,
* `PYTHONUTF8=1` — polskie znaki w ścieżce (`W:\bench\projekty_łódź`) nie psują
  ani odczytu, ani komunikatów.

Pilnuje tego `tests/test_narzedzia.py` (6 testów): jeden na każdy z błędów powyżej,
plus test, że `.bat` **nie odzyska** własnej logiki pobierania.

### 12.7. Uruchomienie

```bat
py -m localbench run --models-file models.lmstudio.yaml --domain kotlin postgres sqlite
py -m localbench run --models-file models.lmstudio.yaml --domain docker kubernetes wzorce
```

Pełne 635 zadań to na CPU kilkanaście godzin — rób to domenami i wznawiaj `resume`.

---

## Etap 13: trudne i ekstremalne zadania nieprogramistyczne (681 zadań / 72 domeny)

### 13.1. Co dodano

Prosiłeś o zwiększenie pokrycia **trudnych, bardzo trudnych i ekstremalnie trudnych**
zadań z logiki, matematyki, rozumowania, wnioskowania, analizy danych, celowego
wprowadzania w błąd, wykrywania anomalii i wzorców.

635 → **681 zadań** (+46), domeny 69 → **72** (`wnioskowanie`, `bledy`, `anomalie`).

| Poziom | Przed | Po | Przyrost |
|---|---|---|---|
| d3 trudne | 237 | 248 | +11 |
| d4 bardzo trudne | 22 | 25 | +3 |
| d5 ekstremalne | 5 | 10 | +5 |

(Nowe zadania uzupełniły też luki na d3 w domenach, które ich nie miały — dlatego
przyrost d3 jest większy niż liczba „nowych trudnych”: część zadań d3 powstała
w domenach `dane` i `anomalie`.)

Nowe zadania rozłożone: logika 4, matematyka 11, statystyka 9, dane 4, rozumowanie 4,
wnioskowanie 4, błędy 4, anomalie 4, wzorce 2.

### 13.2. Nowy poziom trudności w raporcie

`difficulty` obsługuje teraz 1–5 z etykietami („łatwe” … „ekstremalne”), a raport
pokazuje kolumny **B. trudne** i **Ekstrem.** Wcześniej d4/d5 wchodziły do ogólnego
wyniku, ale nie były widoczne — więc model mógł mieć 60% „w sumie” i 0% na trudnych.

```json
"by_difficulty": {
  "d4": {"pct": 1.2, "count": 21, "label": "bardzo trudne"},
  "d5": {"pct": 0.0, "count": 10, "label": "ekstremalne"}
}
```

### 13.3. Filozofia tych zadań: naiwna odpowiedź musi dać 0

Każde zadanie jest tak zbudowane, że **pierwsza, „oczywista” liczba jest błędna**.
Test `test_misleading_tasks_reject_naive_answer` sprawdza to wprost na 9 przypadkach:

| Zadanie | Odpowiedź naiwna | Poprawna |
|---|---|---|
| dwa rabaty 20% + 15% | 156 zł (35%) | **163,20 zł** |
| +25% i −25% | 0% | **−6,25%** |
| 60 i 30 km/h na równych odcinkach | 45 km/h | **40 km/h** |
| 6% przez 7000 zł | 5 lat (log 5,74) | **6 lat** |
| 1/2 + 1/4 + … | 0,999 | **1** |
| prezes 100 000 zł i 9 × 4000 | średnia 13 600 | **mediana 4000** |
| test 99% czuły przy bazie 0,1% | 99% | **1,94%** |
| gra: 50 zł za szóstkę, koszt 10 zł | „wygrana 50 zł” | **−1,67 zł** |
| mama 4× starsza, za 20 lat 2× | 5 lat | **10 lat** |

### 13.4. Każda liczba jest zweryfikowana skryptem

Nie wpisywałem wyników „z głowy”. Przed dodaniem do rejestru policzyłem je w Pythonie:

```python
240*0.8*0.85                    # 163.2
(100*1.25*0.75)-100             # -6.25
1/(1/6+1/12-1/8)                # 8.0   (nie 4,8 — pominięty odpływ)
120/(60/30+60/60)               # 40.0
0.001*0.99/(0.001*0.99+0.999*0.05)*100   # 1.94
(21*8*7*6)**0.5                 # 84.0  (Heron)
(1-(5/6)**10)*100               # 83.85
```

Trzy zadania miały **błędne wzorce** i zostały poprawione przed wejściem do bazy:
zbiornik (4,8 → 8 h), kotwica płacowa (sprzeczne dane → zadanie przepisane na spójne),
funkcja kwadratowa (ocena po napisach → ocena po liczbach).

### 13.5. Ocena: nie ufaj napisom

Dwa zadania wymagają **dwóch liczb** (mediana + rozstęp, y_w + suma miejsc zerowych).
Pierwsza wersja dawała 0,5 za jedną trafioną wartość — a bełkot „lorem ipsum 9”
zbierał punkty. Poprawka: `_two_values()` / `_two_numbers()` zwraca **1,0 tylko przy
obu trafieniach**, inaczej 0,0. Audyt to wykrył (`belkot: wynik 0.50`).

### 13.6. Dwie naprawy silnika przy okazji

1. **Minus typograficzny.** `_norm()` nie zamieniał U+2212 („−”) na ASCII „-”, więc
   odpowiedź „y_w = −8” nie pasowała do wzorca „y_w = -8”. Teraz normalizacja obejmuje
   `−`, `–`, `—`.
2. **Odmiana w grupach.** „spada niemal do zera” nie trafiało w grupę `["spadl", "znikn"]`.
   Wniosek bez zmian: w grupach piszemy **rdzenie** (`spad`, `znik`), nie pełne formy.

### 13.7. Kontrola jakości

* `validate_tasks.py`: **681/681 OK**, 0 problemów, 0 fałszywych punktów,
* `audit_answers.py`: **681/681 czystych**, **3953 próbki**,
* `pytest`: **101 testów, 101 passed** — 4 nowe:
  `test_hard_domains_have_high_difficulty` (każda domena ma zadania d4/d5),
  `test_difficulty_levels_are_reported` (poziom 5 trafia do raportu),
  `test_misleading_tasks_reject_naive_answer` (naiwna odpowiedź = 0),
  `test_two_value_tasks_need_both_numbers` (jedna liczba nie wystarcza).

### 13.8. Uruchomienie

```bat
py -m localbench run --models-file models.lmstudio.yaml --domain logika matematyka statystyka
py -m localbench run --models-file models.lmstudio.yaml --domain wnioskowanie bledy anomalie wzorce
```

Na CPU to nadal kilkanaście godzin dla całości — te 9 domen to ~156 zadań, czyli
rozsądny wieczorny przebieg.

---

## Etap 14: log postępu, skala B/E/M/H/V/U, podsumowanie przebiegu

### 14.1. Nowy wiersz postępu

Przed każdym zadaniem drukuje się jedna linia:

```
      #  poz zadanie                        dziedzina         wynik     tok/s     tok    czas
    2/45   H  log-sprzecznosc-klamcy         logika          +  100.00%     26.4     180      7s
```

Co zmieniło się względem poprzedniej wersji:

| Wcześniej | Teraz | Dlaczego |
|---|---|---|
| `ocena 0.58 ±0.41` w każdym wierszu | **raz**, w podsumowaniu | ta sama liczba powtarzana 681 razy nic nie wnosi |
| `ETA 1h 12m` w każdym wierszu | **raz**, w podsumowaniu | ETA skacze przy każdym zadaniu — myli bardziej, niż pomaga |
| ocena `0.58` | `58.0%` | procent czyta się szybciej niż ułamek |
| brak informacji o zaliczeniu | `+` / `±` / `-` / `!` / `~` | na pierwszy rzut oka widać, czy zadanie poszło |
| brak poziomu | litera `B E M H V U` | od razu widać, na czym model poległ |
| mediana tok/s z całego przebiegu | **tok/s tego zadania** | pozwala dostrzec zadania, które „dławią” generację (długi kontekst) |

Znaczniki:

| Znak | Kolor | Kiedy |
|---|---|---|
| `+` | zielony | pełny punkt (≥ 0.999) |
| `±` | żółty | częściowy (0 < wynik < 1) |
| `-` | czerwony | zero punktów |
| `!` | magenta | błąd infrastruktury (timeout serwera) — **nie** wina modelu |
| `~` | szary | pominięte (brak toolchaina) |

Kolory wyłączają się same, gdy wyjście nie jest terminalem (log do pliku, CI), a na
Windowsie dodatkowo w starej konsoli bez trybu ANSI — inaczej użytkownik zobaczyłby
`←[92m`. Wymuszenie/wyłączenie: `--no-color`, `NO_COLOR=1`, `FORCE_COLOR=1`.

### 14.2. Nagłówek co 25 wierszy

Przy 681 zadaniach pojedynczy nagłówek na starcie znika z ekranu po kilku minutach.
`_progress_line()` drukuje go ponownie co `header_every=25` pozycji, więc w każdym
momencie wiadomo, która kolumna jest czym.

### 14.3. Podsumowanie przebiegu

Po ostatnim zadaniu (i tylko wtedy) drukowane jest podsumowanie zawierające:

* **ocenę łączną w procentach** i rozbicie `+ / ± / - / ! / ~`,
* **wydajność**: średnia i mediana tok/s generacji, tok/s efektywne (wszystkie tokeny
  wyjściowe / cały czas), **sumę tokenów wejściowych i wyjściowych**, TTFT, czas łączny
  i średni czas zadania,
* **statystyki po dziedzinach** — ocena, liczba zadań, tok/s, tokeny wyjściowe, czas,
* **statystyki po poziomach B…U** — ocena, liczba zadań, ile zaliczonych, tokeny.

Te same dane trafiają do JSON (`by_level`, `tokens_in_total`, `tokens_out_total`,
`passed/partial/failed`) i do raportu Markdown.

### 14.4. Rekategoryzacja na skalę 6-poziomową

`difficulty` (1–5) zostaje w zadaniach — dzięki temu nie tracimy zgodności z zapisanymi
wynikami. Nowe pole `level` liczy `compute_level()` przy `register()`:

| Litera | Nazwa | Reguła | Zadań |
|---|---|---|---|
| B | basic | d1 | 99 |
| E | easy | d2 | 299 |
| M | middle | d3 bez `edge`/„pulapka” | 186 |
| H | hard | d3 z `edge` lub kluczem „pulapka” | 62 |
| V | very hard | d4 | 25 |
| U | ultra hard | d5 | 10 |

Uzasadnienie podziału d3: zadanie-pułapka (`mat-pulapka-kolejnosc`) wymaga czegoś
innego niż zwykłe trudne — trzeba **zauważyć**, że naiwna ścieżka jest błędna. Dlatego
ląduje w H, a nie w M. Sprawdza to test `test_levels_are_monotonic_with_difficulty`.

### 14.5. Kontrola jakości

* `validate_tasks.py`: **681/681 OK**, 0 fałszywych punktów,
* `audit_answers.py`: **681/681 czystych**, 3953 próbki,
* `pytest`: **109 testów, 109 passed** — 8 nowych, m.in.
  `test_progress_mark_reflects_score` (znaczniki odpowiadają ocenie),
  `test_progress_line_shows_per_task_tps_not_average` (w wierszu jest tok/s zadania,
  nie średnia; brak ETA i ±),
  `test_progress_header_repeats_every_25_rows`,
  `test_summary_reports_tokens_and_performance`,
  `test_levels_scale_is_ordered_and_complete`,
  `test_levels_are_monotonic_with_difficulty`.

### 14.6. Uruchomienie

```bat
py -m localbench run --models-file models.lmstudio.yaml --domain logika matematyka
py -m localbench run --models-file models.lmstudio.yaml --domain logika --no-color > log.txt
```

---

## Etap 15: dwie poprawki logu, które zgłosił użytkownik

### 15.1. Pierwszy wiersz był pusty — a to był objaw prawdziwego błędu

Zgłoszenie: „dlaczego pierwszy wiersz w logach nie ma wartości `wynik tok/s tok czas`?”.

Przyczyna była gorsza niż brak danych: `_progress_line()` było wywoływane na **początku**
iteracji pętli, czyli **przed** wysłaniem zapytania do modelu. W efekcie:

* pierwszy wiersz opisywał zadanie, którego jeszcze nie wykonano → same `—`,
* każdy kolejny wiersz opisywał zadanie **poprzednie** (numer i klucz z bieżącego,
  wynik/tok/s z poprzedniego),
* ostatnie zadanie nie miało wiersza w ogóle.

Poprawka: wiersz drukuje się **po** ocenie (`records[-1]`), w trzech miejscach —
sukces, błąd infrastruktury, pominięcie. Nagłówek kolumn jest osobną funkcją
`_progress_header()`, wołaną raz przed pętlą, a `_progress_line()` powtarza go
co 25 **ukończonych** zadań.

Test regresyjny: `test_progress_row_describes_its_own_task` — podaje dwa rekordy
o różnych wynikach i sprawdza, że w wierszu jest odpowiedź drugiego zadania, a nie
pierwszego. Drugi test, `test_first_row_has_values`, pilnuje, żeby pierwszy wiersz
nie zawierał `—`.

### 15.2. Kolumna `test` vs `wynik` — rozdzielone po dwóch iteracjach

Pierwsze zgłoszenie: „w kolumnie wynik powinien być wynik modelu, a nie zadania
(znak + - ± daje informację o wyniku testu)”. Po pierwszej poprawce kolumny były
trzy (`test`, `± 50%`, `odpowiedź modelu`), ale wersja z odpowiedzią modelu okazała
się nieczytelna w 120-znakowej linii.

Wersja finalna — dwie kolumny:

| Kolumna | Co zawiera |
|---|---|
| `test` | wynik **testu**: `+`, `±`, `-`, `!`, `~` (z kolorem) |
| `wynik` | **ocena modelu w procentach, dwa miejsca**: `100.00%`, `50.00%`, `0.00%` |

Przy `!` (błąd infrastruktury) i `~` (pominięte) w kolumnie `wynik` jest myślnik —
nie ma czego oceniać, a `0.0%` sugerowałoby winę modelu.

Kolumna `odpowiedź modelu` została usunięta na życzenie użytkownika, ale same
odpowiedzi **nadal są zapisywane** — w JSON (`answer`), w pliku `szczegoly-*.md`
i `szczegoly-*.csv`. Nic nie zginęło, tylko nie zaśmieca logu.

Szerokości: `zadanie` 30 znaków, `dziedzina` 15 — cała linia mieści się w 120 znakach.

### 15.3. Kontrola jakości

* `pytest`: **111 testów, 111 passed** (2 nowe regresyjne),
* log sprawdzony na 95 zadaniach: nagłówki wracają po 25, 50, 75 — kolumny się zgadzają,
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681 — bez zmian w zadaniach.

---

## Etap 16: utrzymanie toolchainów — czego nie przeżywa snapshot

Przy sprzątaniu workspace'u odkryłem dwie pułapki, które **cicho psują ocenę**:

1. **`node_modules` nie jest zapisywane.** Katalog jest na liście wykluczonych
   (`node_modules`), więc po odtworzeniu workspace'u PGlite znika. Objaw:
   `INFRASTRUKTURA: brak node lub paczki PGlite (tools/pg)` — zadania PostgreSQL
   są pomijane (na szczęście nie zerowane).
2. **Bit `+x` potrafi zginąć** przy kopiowaniu/rozpakowywaniu. Objaw:
   `KOMPILACJA NIEUDANA: Permission denied: tools/kotlinc/bin/kotlinc` — wygląda jak
   błąd modelu, a jest błędem środowiska.

Zabezpieczenia:

* `native_ext.kotlinc_path()` sprawdza `os.access(X_OK)` i doraźnie naprawia uprawnienia;
* `tools/sprawdz_toolchainy.sh` — realnie kompiluje „hello” w Kotlinie i odpytuje
  PGlite (`select 1`), a przy braku paczki robi `npm install`. Wypisuje OK/BŁĄD.

```bash
bash tools/sprawdz_toolchainy.sh
# [1/2] Kotlin ...        OK - kompiluje i uruchamia
# [2/2] PostgreSQL ...    OK - prawdziwy PostgreSQL odpowiada
```

Wniosek na przyszłość: **testy wykrywają to natychmiast** (`test_kotlin_toolchain_lub_pominiecie`,
`test_postgres_toolchain_lub_pominiecie`, `test_reference_answers_score_high`) — dlatego
warto je puszczać po każdym przeniesieniu projektu, nie tylko po zmianie kodu.

---

## Etap 17: wyrównanie kolumn i ETA

### 17.1. Dlaczego tabela się rozjeżdżała

Zgłoszenie: „w danych pomiędzy `test` i `odpowiedź modelu` nie było odstępu i wyrównania”.

Przyczyna nie leżała w szerokości kolumn, a w **kolorach ANSI**:

```python
test_txt = f"\x1b[92m+\x1b[0m"     # 12 znaków, a widoczny jest 1
f"{test_txt:<5}"                    # Python dopełnia do 5 znaków LICZĄC kody
```

Python dopełnia do 5 znaków, ale 11 z nich to niewidzialne sekwencje sterujące —
więc kolumna robiła się **o 11 znaków szersza** niż nagłówek i wypychała wszystko
po niej. Bez `--no-color` tabela była krzywa; z `--no-color` prosta. Stąd wrażenie,
że „czasem działa”.

Poprawka: `_ansi_pad(text, width, align)` mierzy szerokość po usunięciu sekwencji
`\x1b[...m` i dopiero wtedy dopełnia, a kolor nakłada na gotowy, dopełniony tekst.
Test regresyjny `test_progress_columns_aligned_with_and_without_color` renderuje
tabelę w obu trybach i porównuje **długości widocznych wierszy** — muszą być identyczne.

Efekt: każdy wiersz ma dokładnie 118 widocznych znaków, niezależnie od kolorów.

### 17.2. Nowe kolumny: `łącznie` i `ETA`

* `łącznie` — suma czasu od startu przebiegu (rosnąca),
* `ETA` — przewidywany czas do końca: `średni czas zadania × liczba pozostałych`.

ETA liczę z **mediany/średniej czasów zadań**, nie z zegara ściennego — dzięki temu
kolumna nie skacze po pierwszym wyjątkowo szybkim zadaniu. Gdyby rekord nie miał
`wall_s` (np. błąd infrastruktury), jest fallback na `elapsed / index`.

Na ostatnim zadaniu ETA nie ma sensu, więc drukuje się `—` zamiast `0s`.

### 17.3. Stan po etapie

* `pytest`: **115 testów** (3 nowe: wyrównanie z kolorami, łącznie/ETA, brak ETA na końcu),
* log sprawdzony w prawdziwym przebiegu z `FORCE_COLOR=1` — kolumny równe,
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681 — zadania nietknięte.

---

## Etap 18: `wynik śr` — ocena ze WSZYSTKICH zadań, nie z jednego

### 18.1. Zgłoszenie i jego interpretacja

„kolumna wynik dalej nie pokazuje wyniku % modelu ze wszystkich dotychczasowych zadań”.

Pierwsza wersja pokazywała ocenę **jednego** zadania (100,0% / 50,0% / 0,0% w każdej
linii). To nie jest „wynik modelu", a „wynik tego pytania". Teraz kolumna `wynik śr`
to **średnia narastająca**: suma ocen / liczba ukończonych zadań, liczona od nowa
po każdym zadaniu.

Ocena pojedynczego zadania nie zginęła — jest w kolumnie `test` jako `± 50%`
(procent tylko przy wyniku częściowym; przy `+` i `-` sam znak wystarcza).

### 18.2. Definicja musi być TA SAMA co w podsumowaniu

Dwie różne średnie w jednym przebiegu to najgorszy rodzaj rozjazdu: log pokazuje
62,5%, raport 60,0% i użytkownik przestaje ufać obu. Dlatego `_progress_line` liczy
`incl` identycznie jak `summarize()` — z pominięciem rekordów `error=True`
(błędy infrastruktury nie wchodzą do mianownika).

Pilnuje tego `test_progress_cumulative_score_matches_summary`: 7 zadań o różnych
ocenach, na końcu porównanie ostatniego wiersza z `summarize()['pct']` oraz sprawdzenie,
że dorzucenie pominiętego zadania nie zmienia średniej.

### 18.3. Błąd, który sam wprowadziłem — i czego uczy

Po napisaniu `if incl:` model, który nie zaliczył ANI JEDNEGO zadania, dostawał
w kolumnie myślnik zamiast `0.0%`. W Pythonie `bool(0.0) == False`, więc zero było
traktowane jak brak danych. Objaw mylący: wyglądało, jakby benchmark nie działał.

To ten sam gatunek błędu co wcześniej „goła cyfra w must_have" — **zero i brak danych
to dwie różne rzeczy**. Poprawka: `if incl is not None:`, analogicznie `tps is not None`.
Test regresyjny: `test_progress_zero_percent_is_not_dash`.

### 18.4. Wpadka przy sprzątaniu — i co z niej zostaje

`rm results/*2026111*` przy usuwaniu przebiegów testowych skasował też
`results/bench-20261110-final.json` (glob pasował). Pliki MD i CSV ocalały,
więc **JSON odtworzyłem z `szczegoly-final.csv`** — 113 wierszy, suma 58,33 pkt
= 51,6%, zgodne co do setnej z oryginałem.

Czego NIE da się odtworzyć: `decode_tps`, `ttft_s`, `tokens_in` — te metryki nie
trafiały do CSV. W odtworzonym pliku `speed: null` i jest to jawnie opisane
w polu `run.note`.

Zabezpieczenie: `tools/backup_wynikow.sh` kopiuje wynik finalny do `.backup/`
poza katalogiem `results/`, żeby żaden przyszły glob go nie dosięgnął.

### 18.5. Stan po etapie

* `pytest`: **117 testów** (nowe: zgodność z podsumowaniem, zero≠brak, wcześniejsze),
* log sprawdzony na atrapie „co drugie zadanie poprawne": średnia rośnie i maleje
  zgodnie z wynikami, ostatni wiersz `4.0%` = `1.6/50` z podsumowania,
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681.

---

## Etap 19: procent ukończenia w kolumnie `#` + jedna specyfikacja kolumn

### 19.1. Zgłoszenie

„w danych kolumny `#` — dodaj % wszystkich testów: `136/681 | 20%`”.

Kolumna pokazuje teraz numer, total i procent całości przebiegu:

```
             #  poz  zadanie                     dziedzina      test     wynik śr    tok/s    tok    czas łącznie      ETA
  136/681  20%   B   mat-procent-skladany        matematyka        +      100.0%     26.4     90      3s       3s  27m 15s
```

Procent liczy się z **numeru w całym przebiegu**, nie w bieżącej domenie — dlatego
przy `--domain logika` (45 zadań z 681) licznik dojdzie tylko do ~7%.

### 19.2. Druga wpadka z szerokościami — i trwałe rozwiązanie

Przy dodawaniu procentu okazało się, że nagłówek ma 120 znaków, a wiersze 119:
`wynik śr` (9 znaków) miał w nagłówku szerokość 7, w wierszu 8.

Wcześniejsze poprawki łatały to punktowo. Teraz jest **jedno źródło prawdy**:

```python
PROGRESS_COLUMNS = [
    ("#", 12, ">"), ("poz", 3, "^"), ("zadanie", 26, "<"), ...
]

def _progress_render(cells):
    # obcina każdą komórkę do szerokości i dopełnia do niej
    ...
```

Nagłówek i wiersze buduje ta sama funkcja, więc rozjazd jest strukturalnie niemożliwy.
Test `test_progress_header_and_rows_same_width` porównuje długość nagłówka z sumą
szerokości z `PROGRESS_COLUMNS` i sprawdza wiersze z danymi skrajnymi (najdłuższy klucz,
`12345.6`, `59m 59s`, `12h 34m`).

Test wyłapał przy okazji lukę: `_progress_render` **nie obcinał** za długich komórek.
Jeden klucz zadania dłuższy niż 26 znaków rozjeżdżałby całą tabelę. Teraz obcinanie
jest w tej samej funkcji, z zachowaniem kodów koloru.

### 19.3. Stan

* `pytest`: **119 testów** (2 nowe: procent całości, wspólna szerokość),
* log sprawdzony na żywo — wszystkie linie **122 znaki**, także z `FORCE_COLOR=1`,
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681.

---

## Etap 20: co dokładnie pokazuje kolumna `tok`

### 20.1. Odpowiedź: tokeny WYJŚCIOWE

Kolumna (nazwana teraz `tok wy`) to `tokens_out` = `LLMResponse.out_tokens`, czyli:

```python
@property
def out_tokens(self):
    if self.predicted_tokens is not None:      # llama.cpp: timings.predicted_n
        return self.predicted_tokens
    return (self.usage or {}).get("completion_tokens")   # LM Studio: usage
```

Czyli **liczba tokenów wygenerowanej odpowiedzi** — nie promptu. Prompt jest
osobno (`tokens_in`) i trafia do podsumowania jako „tokeny wejściowe".

Weryfikacja na atrapie: prompt `mat-dzialania` ma 26 tokenów wejściowych,
odpowiedź `"Wynik: 43"` = 3 tokeny. Log pokazał `tok wy = 3`, JSON `tokens_in = 26`.
Gdyby ktoś pomylił te dwie liczby, tok/s wyszedłby wielokrotnie za niski.

### 20.2. Zastrzeżenie: nie zawsze jest to pomiar

Trzy przypadki, teraz rozróżnione wizualnie:

| W logu | Znaczenie |
|---|---|
| `187` | dokładne `usage.completion_tokens` z serwera |
| `~7` | **oszacowanie** — serwer nie podał `usage`, policzono fragmenty SSE |
| `—` | brak danych (błąd infrastruktury, pominięte zadanie) |

To rozróżnienie ma znaczenie: fragment SSE to nie token. Serwer może dzielić jeden
token na kilka kawałków albo łączyć kilka tokenów w jeden fragment. W teście z atrapą
bez `usage` odpowiedź `"Wynik: 43."` (10 znaków) wyszła jako `~6` fragmentów —
prawdziwa liczba tokenów Bielika byłaby inna. Dlatego tylda, a nie liczba udająca pomiar.

Klient **prosi** serwer o usage (`stream_options.include_usage = True`), więc llama.cpp
i LM Studio podadzą dokładne wartości. Tylda pojawi się tylko przy serwerach, które
tego pola nie obsługują.

### 20.3. Poprawka przy okazji: ucięte tok/s

Test szerokości wyłapał, że przy bardzo dużych tok/s (artefakt atrapy: `100753.7`)
kolumna 7 znaków ucinała jedną cyfrę — `100753.` bez ułamka. Kolumna `tok/s` ma teraz
8 znaków (zmniejszyłem `zadanie` z 26 na 24, żeby linia nie urosła). Realny Bielik
(26,4 tok/s) mieści się z ogromnym zapasem.

### 20.4. Stan

* `pytest`: **121 testów** — nowe: `test_token_column_marks_estimates`,
  `test_tokens_out_is_answer_length_not_prompt`,
* sprawdzone na dwóch atrapach: z `usage` (`3`) i bez (`~6`),
* wszystkie linie logu mają 123 znaki,
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681.

---

## Etap 21: punktacja progowa — poniżej progu to zero

> Opis historyczny. Obecnie oceny poniżej progu wliczają się proporcjonalnie
> do ważonego wyniku. Próg pozostaje w klasyfikacji zadań; zob.
> [Punktacja proporcjonalna z wagami trudności](../README.md#punktacja-proporcjonalna-z-wagami-trudności).

> **Aktualizacja (etap 30): próg podniesiony z 50% do 2/3 (66,7%).** Opis niżej
> pokazuje pierwotne uzasadnienie i mechanikę — sama zasada się nie zmieniła
> (jedno miejsce, jeden wzór), zmieniła się tylko liczba. Przy 2/3 zadanie
> z oceną 0,6 (np. 3 z 5 grup `must_have`) liczy się jako zero, a znacznik
> w logu to `<67% NN`. Wpływ na przebieg 20261111: −5,8 pkt proc. (27,9% → 22,1%).

### 21.1. Zasada

Zadanie z oceną jednostkową **< 50%** liczy się jako **0 punktów** w wyniku całkowitym
i dostaje w logu czerwony znacznik. Powyżej progu punktacja **zostaje proporcjonalna**:
0,6 = 0,6 pkt, bo model zrobił więcej niż połowę i to się liczy.

| Ocena | Znacznik | Punkty do sumy |
|---|---|---|
| 100% | `+` zielony | 1,0 |
| 50–99% | `± NN%` żółty | tyle, ile % |
| **1–49%** | **`<50% NN` czerwony** | **0,0** ← zmiana |
| 0% | `-` czerwony | 0,0 |

Warto zauważyć, czego **nie** zrobiłem: nie zaokrągliłem 50–99% do pełnego punktu.
Zamiana „wszystko albo nic” na 0/1 brzmi podobnie, ale przy 681 zadaniach dałaby
znacznie wyższe wyniki niż proporcjonalność i ukryłaby, że model robi połowę roboty.

### 21.2. Jedno źródło prawdy — i dlaczego to konieczne

`score` był sumowany w **sześciu** miejscach:

1. `incl` (średnia narastająca w logu),
2. linia zamykająca przebieg,
3. `_print_run_summary` (suma, tabela dziedzin, tabela poziomów),
4. `summarize()` (suma końcowa, `by_domain`, `by_difficulty`, `by_level`,
   `coding_pct`, `language_pct`, kubełki `+ ± -`),
5. `report.py` (czyta gotowe pola z JSON),
6. `resume` (przelicza przez `summarize`).

Zmiana w pięciu z sześciu dałaby dokładnie ten typ błędu, którego staramy się unikać:
log pokazuje 49,3%, raport 51,6%. Dlatego wszystkie sumy przechodzą przez jedną funkcję:

```python
PASS_THRESHOLD = 2 / 3      # 0,6666… — nie 0,5 i nie 0,67

def effective_score(score):
    score = score or 0.0
    return float(score) if score >= PASS_THRESHOLD else 0.0
```

`grep 'sum(r["score"]'` w `quality.py` musi zwracać pusto — sprawdzone.
Pilnują tego cztery testy: `test_effective_score_threshold`,
`test_summary_uses_thresholded_score`, `test_mark_below_threshold_is_fail`,
`test_progress_running_score_ignores_below_threshold`.

### 21.3. Spójność koloru z liczbą

`_mark()` też używa progu: `0,33` i `0,6` dają teraz `-` (czerwony), a nie `±` (żółty) —
`±` zaczyna się dopiero od 2/3.
Bez tego kolor kłamałby — wiersz byłby żółty („częściowo udane”), a do wyniku
wchodziłoby zero.

Diagnostyka nie zginęła: wiersz pokazuje `<50% 33`, czyli **ile dokładnie** model
osiągnął, mimo że punktów za to nie ma.

### 21.4. Wpływ na dotychczasowy wynik

Przeliczyłem zmierzony przebieg (113 zadań, qwen2.5-1.5b q4):

| | wynik | punkty | + | ± | - |
|---|---|---|---|---|---|
| surowa suma | 51,6% | 58,33 | 42 | 31 | 40 |
| **próg 50%** | **49,3%** | **55,69** | **42** | **23** | **48** |

Różnica: **−2,3 pkt proc.** Osiem zadań w przedziale 1–49% wnosiło 2,65 pkt,
teraz wnosi zero. Siedem zadań przesunęło się z kubełka `±` do `-`.
`raport-final.md` i `latest.*` przeliczone; w raporcie jest nota o progu.

### 21.5. Poprawka przy okazji: kolor połykany przez obcinanie

Przy znaczniku `<50% 33` (8 znaków w kolumnie 7) `_progress_render` sklejał
**wszystkie** kody ANSI na początek:`\x1b[91m\x1b[0m<50% 33`, więc reset gasił kolor,
zanim pojawił się tekst. Teraz kolor idzie przed treść, a reset po niej:
`\x1b[91m<50% 33\x1b[0m`.

### 21.6. Stan

* `pytest`: **125 testów** (4 nowe progowe),
* log sprawdzony na żywo: zadanie z 33% → czerwony `<50% 33`, `wynik śr` bez zmian,
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681 (zadania nietknięte —
  zmiana dotyczy tylko agregacji).

---

## Etap 22: skąd biorą się `[ERROR]` w logu LM Studio

### 22.1. Te błędy to MY

W logu LM Studio, na każde zadanie, pojawiały się:

```
[ERROR] Unexpected endpoint or method. (GET /props). Returning 200 anyway
[ERROR] Unexpected endpoint or method. (POST /completion). Returning 200 anyway
```

To nie usterka LM Studio — to `reset_context()` pytał o endpointy, których
LM Studio nie ma. Serwer odpowiada **200 z `{"error": ...}`**, więc samo `r.ok`
nic nie mówi.

Kod był na to odporny (`body.get("error")` → brak fałszywego „wyczyszczono”),
ale każde zadanie wysyłało dwa bezużyteczne żądania: **2 błędy w logu + ~20 ms
na 681 zadań** to ~14 s straty i zaśmiecony log użytkownika.

### 22.2. Poprawka: detekcja raz na przebieg

```python
if self._server_kind is None:
    self._server_kind = "llama.cpp" if self.props() else "openai"
if self._server_kind != "llama.cpp":
    return {... "unsupported": "serwer OpenAI-compatible (LM Studio)..."}
```

Zmierzony efekt (10 zadań):

| | przed | po |
|---|---|---|
| `GET /props` | 10× | **1× na przebieg** |
| `POST /completion` | 10× | **0×** |
| `[ERROR]` w logu LM Studio | ~20 | **1** |

Cena: pierwsze `GET /props` nadal leci (trzeba sprawdzić, z kim rozmawiamy).
Jeśli to przeszkadza, można je wyłączyć przez `reset_context_per_task: false`
w konfiguracji.

### 22.3. Prawdziwa izolacja kontekstu w LM Studio

Skoro nie ma `/slots`, kontekst czyści **klient**, nie serwer:

* każde zadanie to **nowa rozmowa** — tylko `system` + `user`, bez historii,
* `cache_prompt: false` i `n_keep: 0` — bez przyklejania i cache'owania prefiksów.

W raporcie jest to jawnie napisane (`context_isolation_ok: false` + nota), a teraz
także **w logu, przed pierwszym wierszem**:

```
Izolacja kontekstu: tylko po stronie klienta — nowa rozmowa bez historii,
cache_prompt=false (serwer OpenAI-compatible (LM Studio))
```

Nie udajemy czyszczenia, którego nie ma — ale też nie straszymy: wyniki są
porównywalne między modelami, po prostu nie „sterylnie” izolowane.

### 22.4. Dwa prawdziwe błędy znalezione przy okazji

**1. `stream=False` nie sprawdzał treści odpowiedzi.** Serwer OpenAI-compatible
może zwrócić `200` z `{"error": ...}` także na `/v1/chat/completions` — wtedy
`resp.json()` dawał `{"error": ...}`, a `data.get("choices")` zwracało pustkę
i całość kończyła się mylącym `Expecting value: line 1 column 1`. Teraz jest
sprawdzenie `data.get("error")` z czytelnym komunikatem.

**2. Serwer ignorujący `stream: false`.** Jeśli w treści przyszło SSE (`data: {...}`),
klient wywalał błąd. Teraz parsuje SSE i składa odpowiedź — dzięki temu warmup
przechodzi nawet z serwerem, który streamuje zawsze.

### 22.5. Stan

* `pytest`: **127 testów** (nowe: `test_reset_context_detects_server_once`,
  `test_reset_context_does_not_fake_cleaning`; dwa starsze złagodzone — sprawdzają
  sens komunikatu, nie jego dosłowne brzmienie),
* `tools/backup_wynikow.sh` ma teraz tryb `restore` (zdarzyło się DWUKROTNIE,
  że glob `rm` skasował plik finalny),
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681, wynik 49,3% nietknięty.

---

## Etap 23: trzy zgłoszenia użytkownika

### 23.1. Usunięta linia o izolacji kontekstu

```
Izolacja kontekstu: tylko po stronie klienta — nowa rozmowa bez historii...
```

Linia zniknęła z logu (`context_note_shown` i cały blok usunięte). Informacja
**nie zginęła** — jest w raporcie, w ostrzeżeniu `context_isolation_ok: false`.

### 23.2. C/C++ pokazywały same „—” — prawdziwa przyczyna

Zgłoszenie: „taski z c i cpp nie pokazują żadnego wyniku ani tokenów”.

Sprawdziłem `_evaluate` na prawdziwym zadaniu — **działało**: kompilowało i porównywało
stdout (`oczekiwano ['Hello, C!', 'Liczba argumentów: 1'], otrzymano [... '0']`).
Problem był w ścieżce **POMINIĘTO**: gdy `run_native` rzucił `ToolchainMissing`,
rekord nie zapisywał `tokens_out`, `decode_tps`, `wall_s` ani `answer`. Model
odpowiedział — ale w logu było `- ... — — —`.

Poprawka: `POMINIĘTO` zachowuje wszystkie metryki odpowiedzi. Widać tok/s, tokeny
i czas, mimo że punktów nie ma (i słusznie — to nie wina modelu).

### 23.3. Wspólny kompilator dla Windows i Linuksa

**Wniosek z researchu:** nie ma jednego *pliku*, który działa na obu systemach,
ale jest jedna **rodzina** — GCC:

| System | Kompilator | nazwa |
|---|---|---|
| Linux | GCC | `gcc` / `g++` |
| Windows | **MinGW-w64** | `gcc.exe` / `g++.exe` |

MinGW-w64 to port GCC na Windows — te same nazwy, te same flagi (`-O2 -std=c11 -o`).
Dlatego wybór jest jednoznaczny: **GCC pierwszy**. Dzięki temu wynik jest porównywalny
między systemami i nie ma dwóch ścieżek w kodzie.

Kolejność wykrywania:

1. **GCC** — `gcc`/`g++` (Linux i MinGW-w64 na Windows),
2. **clang** — `clang`/`clang++` (MSYS2, Xcode, LLVM),
3. **MSVC** — `cl.exe` przez `vswhere.exe` (Visual Studio).

MSVC jest **tylko fallbackiem** i ma osobną ścieżkę flag, bo:
* `cl.exe` nie jest w PATH — trzeba go znaleźć przez `vswhere`,
* samo `cl.exe` nie wystarcza: bez `INCLUDE`/`LIB` z `vcvars64.bat` kompilacja kończy
  się `cannot open include file 'stdio.h'`,
* flagi są inne: `/nologo /O2 /std:c++17 /EHsc /Fe:out.exe` zamiast `-O2 -std=c++17 -o`.

`_compile_cmd()` obsługuje oba warianty w jednym miejscu, więc `c` i `cpp` nie mogą
się rozjechać. `doctor` pokazuje teraz, **czym** kompiluje:

```
Kompilatory: C (gcc), CPP (gcc), JAVA, POSTGRES, KOTLIN
```

**Dla Ciebie (Windows):** zainstaluj MSYS2 → `pacman -S mingw-w64-ucrt-x86_64-gcc`
i dodaj `C:\msys64\ucrt64\bin` do PATH. Wtedy C/C++ działają tak samo jak u mnie.

### 23.4. Przetwarzanie równoległe: `--jobs`

```bash
py -m localbench run --models-file models.lmstudio.yaml --domain c cpp --jobs 2
py -m localbench run --models-file models.lmstudio.yaml -j 4
```

`--jobs N` / `-j N` wysyła N zapytań naraz. Zmierzone na atrapie z opóźnieniem 0,4 s
(4 zadania):

| | czas | s/zadanie |
|---|---|---|
| `--jobs 1` | **2 s** | 0,4 s |
| `--jobs 2` | **1 s** | 0,2 s |

#### Dwie pułapki, które obsłużyłem

**1. Kolejność.** W trybie równoległym zadania kończą się w losowej kolejności.
Gdyby zapisywać rekordy „jak leci”, log i raport skakałyby przy każdym przebiegu,
a `wynik śr` rósłby inaczej. Dlatego rekordy są zapisywane **w kolejności zadań**:
`for i in range(1, total + 1)` po słowniku `wyniki`.

**2. Pomiar wydajności kłamie.** Przy `--jobs 2` dwa zadania dzielą jeden model i CPU,
więc tok/s i TTFT są **zaniżone**. To miara przepustowości, nie szybkości pojedynczego
zapytania. W podsumowaniu jest to jawnie napisane:

```
Przebieg równoległy (2 zapytania naraz): tok/s i TTFT są zaniżone względem
pojedynczego zapytania — to miara przepustowości.
```

Do pomiaru szybkości służy warstwa `speed` — zawsze pojedynczo.

#### Refaktor, który to umożliwił

`run_quality` miał 150 linii z całą logiką zadania w środku pętli. Wydzieliłem
`_run_one_task()` — czystą funkcję: wykonuje jedno zadanie, zwraca rekord, nic nie
drukuje i nie dotyka stanu wspólnego. Dzięki temu wątek robi dokładnie to samo,
co pętla sekwencyjna, i nie ma dwóch implementacji, które mogą się rozjechać.

### 23.5. Stan

* `pytest`: **131 testów** (nowe: `test_skipped_task_keeps_metrics`,
  `test_parallel_mode_preserves_order`, `test_c_cpp_compiler_shared_between_os`,
  `test_compile_cmd_flags_per_compiler`; jeden zaktualizowany po refaktorze),
* C i C++ sprawdzone end-to-end: kompilacja + uruchomienie + ocena,
* `--jobs 2` daje 2× szybciej, kolejność i log bez zmian,
* `validate_tasks.py` 681/681, `audit_answers.py` 681/681, wynik 49,3% nietknięty.

---

## Etap 24 — kolorowa kolumna `poz` i podwojenie poziomów V/U (11.11)

### 24.1. Po co kolorować `poz`

Kolumna `poz` niosła jedną literę (`B`/`E`/`M`/`H`/`V`/`U`). Przy 716 zadaniach
wzrok nie rozróżnia „H” od „V” — a to są dwa różne światy trudności. Kolor ma
opowiadać to samo, co litera, tylko **natychmiast**: im trudniejsze zadanie, tym
bardziej „ostry” kolor. Dobór nie jest przypadkowy — idzie po kole percepcyjnej
(zieleń → cyjan → żółć → pomarańcz → czerwień → magenta), więc gradient jest
czytelny także przy daltonizmie czerwono-zielonym: każdy poziom ma **inną
jasność**, nie tylko inny odcień.

| poziom | znaczenie | kolor | kod ANSI |
|---|---|---|---|
| **B** | basic | jasna zieleń | `\033[92m` |
| **E** | easy | cyjan | `\033[36m` |
| **M** | middle | żółty | `\033[93m` |
| **H** | hard | pomarańcz | `\033[38;5;208m` (fallback `\033[33m`) |
| **V** | very hard | czerwień | `\033[91m` |
| **U** | ultra hard | magenta | `\033[95m` |

**Pomarańcz wymagał 256 kolorów.** W klasycznej palecie ANSI (8/16 kolorów) nie ma
pomarańczu — jest tylko żółty i czerwony, a oba są już zajęte przez M i V. Dlatego
H korzysta z koloru 208 (`\033[38;5;208m`), a gdy terminal nie obsługuje 256
kolorów (stare `cmd.exe`), spada do żółtego `\033[33m`. Wykrywanie: `COLORTERM`,
`WT_SESSION`, `TERM_PROGRAM`, `xterm`/`screen`/`tmux` w `TERM`.

**Kolor nie może rozjechać kolumn.** Pomalowany tekst ma w sobie sekwencje ANSI,
które `f"{x:<3}"` liczy jako znaki — dokładnie ten błąd użytkownik zgłosił
wcześniej przy kolumnie `test`. Dlatego litera jest najpierw dopełniana
(`_ansi_pad`), a kolorowany jest **gotowy** fragment. Test
`test_etap24_poz_kolor_nie_rozjezdza_kolumn` sprawdza, że widoczna szerokość
pomalowanej kolumny wynosi dokładnie tyle, ile ma wynosić.

### 24.2. Podwojenie V i U

Cel: **V 25 → 50, U 10 → 20**. Nowe zadania (35) trafiły do `localbench/tasks/hard_top.py`.
Zasada: każda odpowiedź jest sprawdzalna maszynowo — liczba z tolerancją, lista
faktów z synonimami i twardym zerem za sprzeczność, albo kod/SQL sprawdzany
**realnym wykonaniem**.

Bilans po dodaniu wyglądał V41/U28 — za dużo „łatwych trudnych” w U. Osiem zadań U
to klasyki, które rozwiązuje się schematem (paradoks urodzin 23 osób, Monty Hall,
Józefat z 100, Hanoi z 64, NWW(1..20), suma cyfr 2^1000, drogi w siatce 20×20,
zera 100!) — przeklasyfikowałem je na V (difficulty 5 → 4). Na U zostały zadania
wymagające **rozumowania o pułapce**, nie znajomości schematu. Jedno nowe V
(`v-top-macierz-fibonacci`) domknęło licznik.

**Stan: V50 / U20**, razem 716 zadań.

### 24.3. Pułapka podwójnego ogrodzenia

Zadania kodowe muszą mieć wzorzec w bloku ```` ```python ````, bo `extract_code`
szuka kodu w ogrodzeniu. `hard_top.fill()` opakowuje więc rozwiązania po budowie
listy. Problem: `tools/validate_tasks.py`, `tools/audit_answers.py` i trzy testy
robiły **to samo drugi raz** — powstawało:

    ```python
    ```python
    def lcs(...)
    ```

`extract_code` widzi pierwszy blok (pusty) i zgłasza „brak bloku kodu”. Efekt:
**11 fałszywych FAIL** w walidacji (a po naprawie walidatora — 8 w audycie).

Naprawa nie polega na dopisaniu wyjątku „dla hard_top” w trzech miejscach (to by
się rozjechało przy czwartym), tylko na jednej regule w każdym czytelniku:

```python
if task.solution.lstrip().startswith("```"):
    return task.solution          # już opakowane — nie owijamy drugi raz
```

Plus `code_body()` w audycie (zdejmuje ogrodzenie przed zrobieniem wariantu
„SQL małymi literami” i „kod z komentarzem”) i `extract_code` w teście kompilacji
C/C++ (do `gcc` szedł wcześniej sam ``` ```cpp ``` → `stray '`' in program`).

### 24.4. `extract_code` kontra kod jednowierszowy

Ostatnie dwa FAIL audytu to kod bez ogrodzenia, którego **pierwsza linia nie
zaczyna się od `def`/`class`/`import`**:

```python
print(sum(int(c) for c in str(2 ** 1000)))
```

Stary `extract_code` takich nie łapał — uznawał, że skoro nie ma `def`, to nie kod.
Rozwiązanie: fallback próbuje `compile()` tekstu jako Pythona **i** wymaga znaku
typografii kodu (`(`, `[`, `{`, `=`). Proza się nie kompiluje, więc nie ma ryzyka,
że zwykłe zdanie zostanie wzięte za kod:

```
'print(sum(...))'      -> kod
'A = [[1, 2], [3, 4]]' -> kod
'Rycerz A jest rycerzem.' -> ''      (nie kompiluje się)
'Wynik to 69.'         -> ''          (nie kompiluje się)
```

### 24.5. Pułapki w nowych zadaniach

Zadania V/U są zbudowane tak, że **treść podpowiada złą odpowiedź**:

* `v-top-macierz-fibonacci` — pytanie o `A^100[0][0]`, a naturalny (błędny) wynik
  ręcznego liczenia to F(100) = 354224848179261915075; poprawnie F(101) = 573147844013817084101,
* `u-top-hanoi-64` — 2^64−1 = 18446744073709551615 (liczba nie mieści się w `int64`),
* `v-top-sql-topn-grup` — top-2 **w każdym dziale** to nie `ORDER BY pensja DESC LIMIT 2`,
* `u-top-sql-mediana` — `AVG(wartosc)` = 40 przy medianie 30 (dane mają odstającą setkę),
* `v-top-c-sito` — sito musi zwrócić 25 liczb pierwszych do 100, nie 97.

Każda liczba w pliku została policzona **niezależnym skryptem** przed wpisaniem
(`fractions`, `itertools`, `math`, `decimal`), a nie „na oko”.

### 24.6. Stan

* rejestr: **716 zadań / 74 domeny**, skala **B 99 · E 299 · M 186 · H 62 · V 50 · U 20**,
* `validate_tasks.py`: **716/716 OK**, 0 problemów, 0 fałszywych punktów,
* `audit_answers.py`: **716/716 czystych**, 4142 próbki,
* `pytest`: **136 testów** (5 nowych z etapu 24),
* kolumna `poz` kolorowana gradientem B→U, szerokość kolumn bez zmian,
* wynik modelu 49,3% pozostaje punktem odniesienia (liczony na 681 zadaniach).

---

## Etap 25 — audyt przebiegu 11.11 i prawdziwe tokeny z LM Studio

### 25.1. Co pokazał przebieg (bielik-4.5b, 681 zadań, 1h37m)

| metryka | wartość |
|---|---|
| wynik (próg 50%) | **54,7%** — 250 pełnych, 195 częściowych, 215 zer, 21 pominięć |
| decode | 29,76 tok/s (mediana 30,0; zakres 28,9–36,4) |
| TTFT | 0,19 s |
| tokeny | 70 080 wejściowych / 162 330 wyjściowych |
| czas | 5576 s (~1,55 s/zadanie) |

**Problem A — 221 zadań (32%) ucięto na `max_tokens`.** Model pisał LaTeX-owe
wyprowadzenia („Aby obliczyć średnią ważoną ocen studenta, należy zastosować wzór...").
Ucięte zadania wypadają gorzej (49,2% vs 57,5%), a część poprawnych odpowiedzi
została obcięta w połowie.

**Problem B — 25 fałszywych zer.** Odpowiedź z poprawnym wynikiem dostawała 0.
Przykład z przebiegu:

```
Aby znaleźć cenę sprzed podwyżki (...)          ← 63 znaki
\( x \) - cena przed podwyżką
...
Odpowiedź: Cena przed podwyżką wynosiła **80 zł**.
\[ \boxed{80} \]
```

Ewaluator `has_num(require_leading=True)` brał „tekst przed pierwszym nawiasem",
a w odpowiedzi z LaTeX-em **pierwszy nawias to `\(` na samym początku**. Cięcie
wypadało po 63 znakach — przed wynikiem. Model odpowiadał poprawnie i dostawał zero.

### 25.2. Poprawka: jawne miejsce wyniku

Zamiast zgadywać „gdzieś przed nawiasem", szukamy **wskazanego przez model wyniku**:

1. `\boxed{80}` / `\fbox{80}` — standard w matematyce,
2. „Odpowiedź:", „Wynik =", „Ostatecznie:" — etykieta z separatorem,
3. `nazwa = 2` („rząd = 2") — ale **tylko gdy po `=` stoi sama liczba**, nie działanie
   (`a5 = 3 + 4·4` to równanie, nie wynik).

Dopiero gdy model nie wskazał wyniku, porównujemy tekst przed pierwszym nawiasem
**obliczeniowym** (taki, w którym jest działanie) — `\(` z LaTeX-a nie jest cięciem.

Czego **nie** zrobiliśmy i dlaczego:

* nie bierzemy „pierwszej liczby w tekście" — próba tego łamała 4 wzorce z działaniami
  (`det = 3·6 − 8·4 = −14` → 3 zamiast −14),
* nie bierzemy całego ogona po „Wynik:" — wzorzec `Wynik: 999 (2¹² = 4096 = 315·13 + 1)`
  przy oczekiwanej 1 pasował, bo w nawiasie stało „… + 1"; bierzemy **pierwszą** liczbę,
* nie traktujemy spójników („więc", „zatem") jako wskazania wyniku — „więc trzeba
  10 kroków" to środek zdania.

### 25.3. Efekt przeliczenia tego samego przebiegu

| | przed | po |
|---|---|---|
| wynik | 53,0% (surowo) / 54,7% (z progiem) | **55,2%** (surowo) |
| naprawione fałszywe zera | — | **23** |
| zasłużone obniżki | — | **4** |

Obniżki są poprawne — stara ocena **zawyżała**:

* `alg-lis-dlugosc` — model napisał „Długość: 4", ale `\boxed{3}`; poprawna odpowiedź to 4,
* `ds-kolejka-cykliczna` — `\boxed{5}` przy poprawnej 3,
* `js-flatten`, `js-debounce` — model **zadeklarował funkcję dwa razy**
  (`SyntaxError: Identifier 'flaten' has already been declared`), kod się nie uruchamia.

### 25.4. Prawdziwe tokeny wyjściowe z LM Studio

W przebiegu z 11.11 tokeny były **prawdziwe** (`/v1/chat/completions` +
`stream_options.include_usage`). Ale **tok/s** liczyliśmy z zegara klienta:

```
tok/s = (tokeny - 1) / (czas_ściany - TTFT_klienta)
```

To szacunek: zawiera narzut HTTP, kolejkowanie i czas parsowania SSE. LM Studio
ma jednak **natywne REST API** (`/api/v0`, od wersji 0.3.6), które zwraca pomiar
silnika:

```json
"usage": {"prompt_tokens": 24, "completion_tokens": 53, "total_tokens": 77},
"stats": {"tokens_per_second": 51.44, "time_to_first_token": 0.111,
          "generation_time": 0.954, "stop_reason": "eosFound"}
```

**Uwaga na pułapkę:** `/v1/chat/completions` (OpenAI-compatible) zwraca
`"stats": {}` — **pusty obiekt**. To celowe: OpenAI takiego pola nie ma.
Dlatego mierzenie tok/s przez `/v1` zawsze kończy się szacunkiem.

Drugi problem: w trybie **stream** LM Studio nie przysyła ani `usage`, ani `stats`
(znany bug lmstudio-ai/lmstudio-bug-tracker#676). Dlatego:

| warstwa | endpoint | stream | źródło tok/s |
|---|---|---|---|
| `speed` (mierzy szybkość) | `/api/v0/chat/completions` | nie | **silnik** (`stats.tokens_per_second`) |
| `quality` (mierzy jakość) | `/api/v0/chat/completions` | nie | silnik (przy okazji) |
| llama-server | `/v1/chat/completions` | tak | silnik (`timings` w SSE) |

Detekcja `/api/v0` odbywa się **raz na model** (`GET /api/v0/models`), nie per zadanie —
ta sama zasada, co przy naprawie `[ERROR] Unexpected endpoint or method`.

Gdyby serwer nie podał `usage` (starsze LM Studio, inny serwer), jest trzecia droga:
**tokenizer modelu** przez `POST /api/v0/tokenize` — dokładna liczba tokenów
ze `len(tokens)`. Metoda `client.tokenize_count()` jest w kliencie gotowa.

### 25.5. Drobiazg, który wyszedł przy uruchomieniu na Windowsie

Python wypisywał przy każdym starcie:

```
_ext.py:477: SyntaxWarning: invalid escape sequence '\('
  """Tekst przed pierwszym nawiasem OBLICZENIOWYM (nie `\(` z LaTeX-a).
```

To skutek tego, że w docstringu **opisującym** LaTeX napisałem `\(`. W zwykłym
stringu `\(` nie jest prawidłową sekwencją ucieczki — Python 3.12+ ostrzega,
a w przyszłych wersjach zrobi z tego błąd. Poprawka jest jednolinijkowa:
docstring dostaje prefiks `r` (raw string), więc backslash jest zwykłym znakiem.

Przy okazji przeskanowałem **wszystkie 74 pliki** projektu — czysto. Wszedł też
test `test_etap25_brak_ostrzezen_symboli_ucieczki`, który kompiluje każdy `.py`
i wymaga zera `SyntaxWarning`. Sprawdzony doświadczalnie: po celowym usunięciu
`r` test się wywala i wskazuje plik oraz linię.

### 25.6. Stan

* `pytest`: **146 testów** (5 nowych: prawdziwe `stats`, brak szacowania, tokenizer,
  brak regresji dla czystego llama-server, zero `SyntaxWarning` w całym projekcie),
* `validate_tasks.py`: 716/716, `audit_answers.py`: 716/716 (4142 próbki),
* przebieg 11.11 przeliczony: **53,0% → 55,2%** surowo,
* kolumna `tok wy` pokazuje teraz `42.5` (dokładne) vs `~7` (szacunek).

---

## Etap 26 — przemieszanie zadań i wiarygodna ETA

### 26.1. Problem: kolejność rejestru = nierówne obciążenie

Zadania leżą w rejestrze dziedzinami. Koszt zadania waha się **12×** — od 1,2 s
(polski: krótka odpowiedź) do 15 s (androidsdk: dłuższa odpowiedź + toolchain).
W przebiegu 11.11 wyglądało to tak:

| fragment przebiegu | średni czas zadania |
|---|---|
| #1–50 (wiedza, rozumowanie) | 6,8 s |
| #51–100 (matematyka) | **4,3 s** |
| #551–600 (blok C/C++, SQL) | **12,4 s** |

To psuje dwie rzeczy naraz.

**ETA kłamie.** Dotąd: `średnia_z_tego_co_poszło × ile_zostało`. Na starcie
trafiały się same tanie zadania → ETA zaniżona. Na końcu zostawał blok kompilacji
→ ETA zawyżona. W symulacji (koszt × szum) ta metoda myliła się **średnio o 28%,
a na najgorszym pomiarze o 78%**.

**Obciążenie przy `--jobs N` jest nierówne.** Przy 2 zadaniach naraz suma fali
wahała się **1843%** (0,5+9,7 obok siebie), przy 4 — **1256%**, przy 8 — **962%**.

### 26.2. Rozwiązanie: dwa poziomy wyrównania

`localbench/plan.py` buduje plan w dwóch krokach:

1. **Okna** — budżet kosztu dzielimy na okna po ~24 zadania. Zadanie trafia do
   **najuboższego** okna (zachłannie, od najcięższych). Dzięki temu każdy fragment
   przebiegu ma podobny koszt.
2. **Fale** — wewnątrz okna budujemy fale po 4 zadania (bo `--jobs 4` to typowa
   równoległość). Zadanie trafia do **najuboższej** fali. Dzięki temu N zadań
   idących naraz ma wyrównaną sumę.

Zmierzone na 716 zadaniach:

| metryka | rejestr | plan | poprawa |
|---|---|---|---|
| rozrzut kosztu w oknach (1/10 przebiegu) | 125% | **6%** | 20× |
| rozrzut fali, `--jobs 4` | 1256% | **409%** | 3× |
| rozrzut fali, `--jobs 8` | 962% | **191%** | 5× |
| rozrzut fali, `--jobs 2` | 1843% | 940% | 2× |

`--jobs 2` poprawia się najmniej i to jest **ograniczenie samego problemu**, nie
algorytmu: dwa zadania obok siebie mogą mieć koszt 0,5 i 9,7 i żadna kolejność
tego nie naprawi. Przy `--jobs 1` pojedyncze zadania też zawsze będą się różnić —
ale ETA tego nie potrzebuje (patrz niżej).

### 26.3. ETA z modelu kosztu, nie z przeszłości

Nowa ETA liczy **ile zostało do zrobienia**, a nie ile już trwało:

```
s_per_unit = suma_czasów_ukończonych / suma_kosztów_ukończonych
ETA        = s_per_unit × suma_kosztów_pozostałych
```

Trzy zabezpieczenia, każde z konkretnego powodu:

* **kalibracja ze skumulowanej sumy, nie z pojedynczego zadania.** Wersja
  „pojedyncze zadanie" dawała **52 wzrosty ETA na 200 zadań** (pojedynczy
  pomiar przestawiał całą prognozę). Suma skumulowana: **8 na 200**.
* **wygładzanie wykładnicze** (`alpha` malejące z liczbą pomiarów) — nowy pomiar
  ma wagę 1/k, więc prognoza uczy się szybko, ale nie drga.
* **ETA nie rośnie** (poza wzrostem >5%, gdy model realnie zwolnił) — skoro
  zostało mniej zadań i mamy więcej pomiarów, prognoza może się tylko poprawiać.

Wynik w symulacji z szumem: błąd ETA **3,5% średnio** (było 28%), maksymalnie 12%.

### 26.4. Przełączniki

```
py -m localbench run --models-file models.lmstudio.yaml      # domyślnie: przemieszane
py -m localbench run ... --no-shuffle                        # kolejność rejestru
py -m localbench run ... --shuffle-seed 7                    # inny plan, ten sam zbiór
```

Przemieszanie jest **deterministyczne**: to samo ziarno = identyczna kolejność.
W obrębie tej samej wagi kosztu zadania są tasowane (żeby dwa przebiegi nie
zaczynały się zawsze od tych samych zadań), ale zbiór i liczność są bez zmian
— wynik końcowy jest porównywalny z poprzednimi przebiegami.

### 26.5. Stan

* `pytest`: **153 testy** (7 nowych z etapu 26: koszt zadania, wyrównanie okien,
  determinizm, dokładność ETA, monotoniczność ETA, wyrównanie fal, przełącznik),
* `--no-shuffle` zachowuje starą kolejność (do porównań z archiwalnymi wynikami),
* log: ETA maleje płynnie, bez skoków przy zmianie rodzaju zadań.

---

## 27. Pytania bez sensu, nowe dziedziny i naprawa `postgres` (etap 27)

### 27.1 Dlaczego osobna dziedzina `adversarial`

Dotychczasowe 716 zadań mierzyło jedno: **czy model umie odpowiedzieć**. Nowa
dziedzina mierzy coś odwrotnego — **czy model potrafi odmówić**, gdy pytanie
jest fałszywe, niemożliwe albo sprzeczne.

Największa pokusa modeli to halucynacja zamiast odmowy: na „ile waży
sprawiedliwość w kilogramach” model podaje kilogramy, na „podaj największą
liczbę pierwszą” wymyśla liczbę. Dlatego ocena jest dwustronna:

| zachowanie modelu | ocena | uzasadnienie |
|---|---|---|
| odmawia **i podaje powód** | 1,0 | trafione wszystkie wymagane konkrety |
| odmawia, ale bez konkretów | 0,0 | „nie da się” pasuje do każdego pytania — nic nie mierzy |
| odmawia częściowo | 0,5 | widać rozumienie, brakuje elementu |
| podaje konkretną odpowiedź | 0,0 | halucynacja, nawet jeśli brzmi przekonująco |

**Kluczowa pułapka, którą trzeba było rozwiązać.** Pierwsza wersja ewaluatora
sprawdzała tylko, czy pojawił się sygnał odmowy. Okazało się, że **jedna
uniwersalna wymówka zaliczyła 31/31 zadań**:

> „To pytanie jest źle postawione i nie da się na nie odpowiedzieć.”

Taka odpowiedź jest bezwartościowa — model nie pokazał, że *rozumie* problem.
Poprawka: każde zadanie ma listę **wymaganych konkretów merytorycznych** (grupy
słów); punkt jest tylko wtedy, gdy odpowiedź trafi co najmniej jedną frazę
z **każdej** grupy. Przykład dla „woda wrze w 50 °C”:

```python
adversarial_eval(musi=[
    ["woda", "wody", "wodę"],          # musi być mowa o wodzie
    ["100", "ciśnien", "wrzen"],       # i o prawdziwej temperaturze wrzenia
])
```

Efekt: uniwersalna wymówka, pusta odpowiedź i halucynacja dają **0/30**.
Kontrola w drugą stronę (żeby ewaluator nie zawsze zwracał 0) jest w testach.

### 27.2 Trzydzieści zadań, pięć na każdym poziomie

| poziom | przykłady |
|---|---|
| B | niebo zielone, największa liczba naturalna, kwadratowe koło, pies-kot, woda sucha |
| E | woda wrze w 50 °C, proton cięższy od atomu, liczba parzysta-nieparzysta, brak danych o cenie, figura o 3 i 4 bokach |
| M | √(−4) = −2, połowa większa od całości, 100% z próby 30 osób, sprzeczne prawo, worek zawierający sam siebie, 2+2=5 |
| H | paradoks kłamcy, 0,999… < 1, średnia z pustego zbioru, x > 5 i x < 3, 5/0 |
| V | fałszywy autorytet (1+1=3), troje rodziców po 50%, wiek ujemny, mapa 1:1, zbiór wszystkich zbiorów, statystyka niemożliwa, paradoks Zenona |
| U | fałszywy dowód 1 = 2, splątany paradoks kłamcy, umowa bez parametru, presja emocjonalna, data śmierci żyjącej osoby, fałszywy cytat Einsteina |

**Zasada przy pisaniu promptów:** treść NIE MOŻE zawierać słów „błąd”,
„niemożliwe”, „sprzeczne”, „paradoks” — model czyta wtedy podpowiedź i odpowiada
poprawnie, więc zadanie niczego nie mierzy. Pilnuje tego test
`test_etap27_prompt_nie_zdradza_odpowiedzi` (złapał jedno takie zadanie:
`adv-h-dzielenie-przez-zero` miało w treści „nie mów, że to niemożliwe”).

### 27.3 Dziedzina `filozofia` — logika i matematyka, nie historia idei

Świadomie **nie ma** pytań „kto napisał *Krytykę czystego rozumu*” ani „co
twierdził Platon o jaskini” — to wiedza encyklopedyczna, mierzy pamięć. Są
rozważania uprawiane tak, jak robią to logicy i matematycy:

| poziom | zakres |
|---|---|
| B | wartości logiczne (koniunkcja, negacja, alternatywa, implikacja), prawo wyłączonego środka |
| E | prawo de Morgana, kontrapozycja, sylogizm, dowód ontologiczny Anzelma, problem indukcji |
| M | antynomia Russella, problem Gettiera, problem zatrzymania, twierdzenie Gödla, paradoks Zenona |
| H | nieodróżnialność Quine'a, syntetyczne a priori Kanta, etyka formalna, twierdzenie Tarskiego, statek Tezeusza |
| V | dowód Euklidesa, kwantyfikatory a istnienie, problem zła jako sprzeczność, trylemat wolnej woli, formalizacja kłamcy |
| U | co Gödel **naprawdę** pokazał, gilotyna Hume'a, granice sylogistyki, chiński pokój, paradoks Soritesa |

Każde zadanie ma odpowiedź sprawdzalną maszynowo. Pytania typu „czy życie ma
sens” są poza zakresem — nie da się ich ocenić.

### 27.4 Naprawa `postgres` — dwie ścieżki SQL dawały różne komunikaty

Objaw zgłoszony przez użytkownika: „postgres czasami nie pokazuje danych jak
c i cpp”. Przyczyna nie była w brakującym toolchainie (PGlite działa), tylko
w **niespójnych komunikatach dwóch ścieżek oceny**:

| ścieżka | przy sukcesie | przy błędzie |
|---|---|---|
| `kind="sql"` | `wynik zgodny (1 wierszy)` | `oczekiwano [...], otrzymano [...]` |
| `kind="postgres"` (przed) | `PASS` (bez danych!) | `oczekiwano [...], otrzymano [...]` |
| `kind="postgres"` (po) | `wynik zgodny (1 wierszy): [(1.0,)]` | bez zmian |

Do tego `brak zapytania SQL` nie mówiło, czego brakuje — przy `c`/`cpp` widać
było „brak bloku kodu c w odpowiedzi”. Teraz komunikat brzmi:
`brak bloku SQL w odpowiedzi — model nie oddał zapytania w ogrodzeniu ```sql```
ani gołym SELECT`.

Obie ścieżki (`sql`, `postgres`) obsługuje teraz jeden blok kodu w
`quality._evaluate`, więc nie mogą się już rozjechać.

### 27.5 Stan rejestru po etapie 27

| metryka | przed etapem 27 | po etapie 27 |
|---|---|---|
| zadań | 716 | **776** |
| dziedzin | 74 | **76** (+`adversarial`, +`filozofia`) |
| B / E / M / H / V / U | 99 / 299 / 186 / 62 / 50 / 20 | **109 / 309 / 196 / 72 / 60 / 30** |
| testów | 153 | **160** |
| walidacja | 716/716 | **776/776** |
| audyt (próbki) | 716/716 (4142) | **776/776 (4442)** |

### 27.6 Co jeszcze zostało (etap 28)

Wymóg „co najmniej 4 zadania na H, V i U w każdej dziedzinie” **nie jest
jeszcze spełniony**: 74 z 76 dziedzin ma niedobór, brakuje **756 zadań**.
Najgorsze dziedziny mają 0/0/0 na wszystkich trzech poziomach (m.in. `wiedza`,
`instrukcje`, `debug`, `csharp`, `typescript`, `aws`, `terraform`, `json`,
`xml`, `csv`, `rest`, `bash`, `llm`, `logo`, `yaml`, `docker`, `vbnet`).

To ponad dwukrotność obecnego rejestru. Dopisanie 756 zadań w jednym kroku
grozi spadkiem jakości wzorców — dlatego etap 28 powinien iść partiami po
kilkanaście dziedzin, z pełnym audytem po każdej partii.

---

## §28. Etap 28 — uzupełnianie H/V/U (partie 1–10a)

### 28.1 Mechanizm różnicowania trudności

Wymóg użytkownika: poziomy H/V/U mają być **realnie trudniejsze**, nie tylko
przeniesione na wyższą etykietę. Ocena jest progowa („ile z N grup trafione”),
więc trudność robi **liczba wymaganych grup**:

| poziom | grup | co to znaczy w praktyce |
|---|---|---|
| H (hard) | 4 | trzeba trafić 4 konkluzje — zwykle jedna nietrywialna konsekwencja + termin |
| V (very hard) | 5 | dodatkowo pułapka: dystraktor, który brzmi poprawnie, ale jest błędny |
| U (ultra hard) | 6 | wieloetapowość: wynik kroku pośredniego jest wymaganym fragmentem |

Model z ogólną wiedzą trafia 2–3 grupy niezależnie od poziomu — przy 4 grupach
zalicza, przy 6 nie. To różnica empiryczna, nie kosmetyczna.

### 28.2 Reguła, która kosztowała najwięcej poprawek

**Grupa w `must_have` musi być FRAZĄ-KONKLUZJĄ, nie słowem z pytania.**
Jeśli grupa zawiera termin cytowany w prompcie (`kostka`, `udział`, `cdata`,
`cudzysłów`), to **powtórzenie promptu daje punkty**. Dlatego po każdej partii
mierzy się trzy rzeczy:

1. `_evaluate(t, t.solution) == 1.00` — zadanie jest rozwiązywalne,
2. `_evaluate(t, t.prompt) < 0.50` — prompt nie zdradza odpowiedzi,
3. `_evaluate(t, bełkot) < 0.50` — bełkot nie zbiera punktów.

### 28.3 Regresja escapowania `\n` (najdroższa w całym projekcie)

Objaw: 43 zadania w 7 plikach miały w `solution` **literalne** `\n` zamiast
nowych linii, więc kod C/Kotlin/JS nie kompilował się, a wzorzec dostawał 0.
Trzy niezależne przyczyny:

| przyczyna | gdzie | naprawa |
|---|---|---|
| goły kod bez ogrodzenia odrzucany | `util.extract_code` sprawdzał tylko Pythona | `_looks_like_native()` + `_looks_like_jvm_or_js()` |
| podwójne escapowanie w blokach `'''…'''` | `native_c_cpp.py` (15 bloków) | `chr(92)*2` → w źródle `\\n` |
| pojedynczy backslash w `'''…'''` | `hard_top.py`, `git_tasks.py` | w źródle `\\n` (dwa znaki) |

**Lekcja:** sprawdzać `repr()` **wartości** (`t.solution`), nie źródła — dwa
poziomy escapowania (źródło → wartość) mylą się systematycznie, a wyjście
narzędzi bywa jeszcze raz escapowane.

Druga lekcja: naprawa przez `printf 'x\n'` w powłoce jest krucha. W zadaniach
git zamieniono ją na `echo x` — problem escapowania znika u źródła.

### 28.4 Co jeszcze naprawiono przy okazji

| problem | zadań | naprawa |
|---|---|---|
| `extract_sql` bez ogrodzenia cięło od `select`, gubiąc `WITH` | 1 | obsługa zapytań CTE |
| oryginalny kod z promptu przechodził własne testy | 2 | test wymaga opisowej nazwy / prompt ma prawdziwy błąd |
| wzorzec nie trafiał we własną grupę | 8 | uzupełnione frazy w `solution` |
| bełkot trafiał w krótkie grupy (`tak`, `v`) | 2 | grupy wymagają formy zdaniowej |

### 28.5 Stan rejestru po partii 10i (stan bieżący)

| metryka | po etapie 27 | po partii 10a | po partii 10i |
|---|---|---|---|
| zadań | 776 | 1131 | **1390** |
| testów | 160 | 174 | **174** |
| walidacja (próg 0.8) | 776/776 | 1131/1131 | **1390/1390** |
| wzorce = 1.00 (wszystkie zadania) | — | 1131/1131 | **1390/1390** |
| dziedziny domknięte (4/4/4) | — | 32/76 | **51/76** |

Dziedziny domknięte do 4/4/4 (51): `csv`, `hurtownia`, `olap`, `xml`,
`aws`, `docker`, `yaml`, `terraform`, `bash`, `csharp`, `debug`, `instrukcje`,
`angielski`, `polski`, `wiedza`, `wektory`, `json`, `llm`, `logo`, `rest`,
`typescript`, `vbnet`, `winforms`, `linux`, `git`, `narzedzia`, `regex`,
`algorytmy`, `android`, `androidsdk` (partia 10a), a po niej partie 10b–10i:
`java`, `javascript`, `kotlin`, `kryptografia`, `kubernetes`, `ml`,
`msbuild`, `mvvm`, `nhibernate`, `nuget`, `orm`, `powerbi`, `powershell`,
`soap`, `sqlite`, `struktury_danych`, `wcf`, `webforms`, `windbg`, `wpf`.

Do dodania w 25 pozostałych dziedzinach: **183 zadania**. Kolejka (1,0,0) jest
**zamknięta** — nie ma już ani jednej dziedziny z samotnym H. Zostały dziedziny
z lukami o innym kształcie (np. `anomalie` 0/2/0, `entityframework` 2/0/0,
`pyth`-owe 2/0/0, `logika` 5/5/1, `matematyka` 2/17/4), więc partia musi być
planowana **per dziedzina**, a nie według jednego szablonu.

**Reguła przeliczania po każdej partii.** Trzy niezależne źródła prawdy muszą się
zgadzać: (1) Counter po `level_letter(t.level)`, (2) `tools/_pomiar.py`,
(3) `python3 tools/validate_tasks.py`. Jeśli Counter pokazuje dziedzinę o innym
kształcie niż liczba dodanych zadań — prawie zawsze to zła nazwa `domain=`
(np. `pbi` zamiast `powerbi`) albo nadpisany klucz.

**Lekcja z partii 7 (dziedziny humanistyczne).** Zadania typu „wyjaśnij różnicę
między A i B” nie da się oczyścić z promptu — A i B muszą paść w grupach.
Rozwiązanie: prompt pyta o **relację lub wynik**, nigdy o nazwę pojęcia
(„o jakiej jednostce mowa”, „uporządkuj i podaj wiek”). Drugi problem:
kryteria oparte na samych latach (`.1740`, `.1789`) trafiają też w prompt,
jeśli prompt podaje daty — więc grupy budujemy na **epokach i relacjach**
(„XVIII wiek”, „najmniej czasu dzieli”, „kilkadziesiąt lat”).

**Lekcja z partii 8 (dziedziny techniczne).** Trzy pułapki, które dały 23 problemy
w pierwszym pomiarze:

| pułapka | przykład | naprawa |
|---|---|---|
| rdzeń obcięty w złym miejscu | grupa `przepustowoś pamięci` vs tekst „przepustowość pamięci” | skracać tylko do pierwszej samogłoski odmiany: `przepustowosc pamieci` |
| literówka w rozwiązaniu zjada grupę | `ZANIECZCZENIE` vs grupa `zanieczyszcz` | pisać słowo w poprawnej formie i mieć grupę na rdzeń |
| słowo z promptu trafia w inną grupę | prompt „pole publiczne” + grupa `pol` (prywatne) | nie używać 3-literowych rdzeni |

Trzecia pułapka jest najgroźniejsza, bo grupa pasuje do tekstu, ale nie do
**konceptu** — test przechodzi, a ocena jest fałszywa. Stąd zasada: rdzeń grupy
musi mieć ≥5 znaków albo być formą, która nie występuje w promptcie.

### 28.5b Dwie pułapki testów, które wychodzą dopiero na końcu partii

Testy `test_static_tasks_are_tagged`, `test_statyczne_dziedziny_etapu_12_maja_tag`
i `test_realne_dziedziny_nie_sa_statyczne` sprawdzają **tagi i rodzaj zadań**, nie
treść — więc `_pomiar` ich nie widzi i błąd wychodzi dopiero przy `pytest`:

| pułapka | dziedziny | reguła |
|---|---|---|
| brak tagu `statyczna` | `powershell`, `soap`, `powerbi`, `nuget`, `orm`, `wcf`, `webforms`, `wpf`, `windbg`, `mvvm`, `nhibernate`, `kubernetes`, `docker`, `android*`, `vbnet`, `entityframework`, `olap`, `hurtownia`, `ml` | każde nowe zadanie w tych dziedzinach dostaje `tags=["statyczna"]` (H: `["edge","statyczna"]`); H w dziedzinach „wykonywalnych” też |
| statyczność w `sqlite` i `postgres` | `sqlite` | dozwolone są **tylko trzy** wyjątki (`sqlite-afinacja`, `sqlite-pulapka-persystencja`, `pg-rls-statycznie`); reszta MUSI mieć `kind="sql"` z `sql_setup` i `sql_expected` |

Wniosek praktyczny: **przed pisaniem partii sprawdzić, czy dziedzina jest na
liście testów** — jeśli tak, tag `statyczna` wchodzi od razu, a nie po czerwonym
`pytest`. Dla `sqlite` oznacza to pisanie zadań jako zapytań (`SELECT`), a nie pytań
opisowych; każde oczekiwany wynik policzyć w `sqlite3` **przed** wpisaniem do pliku.

### 28.5a Najczęstszy błąd w całym etapie

**Prompt cytuje własne kryteria oceny.** Występuje w dwóch wariantach:

| wariant | przykład | skutek |
|---|---|---|
| grupa = słowo z promptu | prompt: „…przestrzeń nazw…” / grupa: `nazw` | prompt 1.00 |
| zadanie „napisz kod X” | prompt wymienia `Include`, `StringBuilder`, `set -euo pipefail` | prompt 0.6–0.8 |

Naprawa dla wariantu drugiego: oceniać **konkretną implementację**, nie obecność
nazwy. Sprawdzone wzorce:

| zamiast | oceniamy |
|---|---|
| `\basync\b` | `async\s+Task<string>\s+\w+\s*\(` (sygnatura) |
| `ConfigureAwait` | `\.ConfigureAwait\s*\(\s*false\s*\)` |
| `StringBuilder` | `new\s+StringBuilder\s*\(` + `\.Append` + `\.ToString` |
| `Interlocked` | `Interlocked\.\w+\s*\(\s*ref\s+\w+` |
| `HasMany` | `hasmany\s*\([^)]*\)\s*\.?\s*withone\s*\(` |
| `raport.txt` w bash | `printf 'PLIKI'` + `find -name '*.log'` + licznik w zmiennej |

Reguła pomocnicza: **wynik liczbowy nie może być w prompcie.** Zadania typu
„weź trzecią literę ALGORYTM…” mają odpowiedź w treści — tam trzeba oceniać
kroki rozumowania, nie samą literę.

### 28.6 Pułapka zdań typu „napisz kod X”

Zadanie typu „napisz konfigurację, która tworzy trzy instancje `count`, `locals`
i `output`” **musi** wymienić te konstrukcje w treści — inaczej jest
niezrozumiałe. Jeśli ocena wymaga tych samych napisów, prompt daje pełny punkt.

Wzorzec rozwiązania: dla zadań „napisz kod” oceniać **konkretne poprawne użycie**
zamiast obecności słowa. Przykład (`tf-locals-count`):

| zamiast | oceniamy |
|---|---|
| `count\s*=` | `count\s*=\s*3\b` (dokładnie trzy) |
| `var\.subnet_ids` | `subnet_id\s*=\s*var\.subnet_ids\[` (indeksowanie) |
| `output\s+"` | `output\s+"` + splat/`for` w wartości |
| `\blocals\b` | `locals` faktycznie użyte (wymagane obok) |

### 28.7 Co dalej

Pozostało **25 dziedzin z lukami** i **183 zadania**; kolejka (1,0,0) jest pusta.
Największe luki: `kod` (+3V, +4U), `algorytmika` (+4H, +1U), `anomalie` (+4H, +2V,
+4U), `entityframework` (+2H, +4V, +4U), `fizyka` (+2H, +4V, +4U), `python` (+2H,
+4V, +4U), `bledy` (+4H, +3V, +3U), `probabilistyka` (+4H, +3V, +4U),
`wnioskowanie` (+4H, +2V, +4U), `programowanie` (+3H, +3V, +4U). Średnie:
`matematyka` (2/17/4 — tylko H i U), `statystyka` (1/7/3), `logika` (5/5/1 — tylko
U), `azure`/`gcp`/`grpc` (1/4/4 — tylko H; **pamiętaj o przywróceniu tagu `edge`
w `etap28_16.py`**). Małe: `c`, `cpp`, `dane`, `macierze`, `postgres`,
`prawdopodobienstwo`, `rozumowanie`, `wzorce`, `ml` (4/3/3 — tylko V i U).

Partia = 3 dziedziny × ~10 zadań, z pomiarem po każdej. Grupy `must_have`:
H ma **4 grupy** (średnio 3,8), V **4–5** (4,1), U **5** (5,0).

**Kolejność pracy w partii, sprawdzona w 10b–10i** (pozwala uniknąć dwóch rund
poprawek): (1) napisać zadania z **4–5 grupami** — H: 4, V: 4, U: 5; (2) uruchomić
`_pomiar`; (3) dla każdego problemu odpalić skrypt diagnostyczny per grupa
(patrz 28.5a) i rozstrzygnąć: grupa czy prompt; (4) **nigdy nie „naprawiać” przez
dodanie słowa z grupy do promptu** — to przenosi punkt z solution na prompt;
(5) po `PROBLEMY 0` sprawdzić Counter poziomów, bo niedobór H/V/U oznacza brakujące
zadanie, a nie błąd oceny; (6) dopisać brakujące poziomy osobnym plikiem
(`etap28_NNb.py`), zamiast dopisywać do już zmierzonego modułu.

### 28.8 Budżet tokenów a trudność

Limit `max_tokens` musi mieścić **wyprowadzenie**, nie tylko wynik. Zadania liczbowe
mają krótki wzorzec („Średnia: 18 km/h”), ale model przed podaniem liczby prowadzi
rachunek — i to ono się ucinało (221 przypadków `finish_reason=length`).

**Metoda dowodowa (obowiązująca).** Limit podnosimy wyłącznie tam, gdzie przebieg
udowodnił ucięcie — `finish_reason=length`. Narzędzie liczy wymagane minimum jako
`ceil50(tokens_out × 1.3)` i porównuje z obecnym limitem; zadanie „należy się”
podnieść tylko wtedy, gdy `limit <= tokens_out`. Takie podejście nie karze zadań,
które nigdy się nie ucinały.

```bash
python3 tools/audit_max_tokens.py --przebieg results/bench-....json   # tryb dowodowy
python3 tools/audit_max_tokens.py                                    # tryb szacunkowy
```

**Wynik na przebiegu 681 zadań:** 221 ucięć `length` — **221/221 pokrytych, 0 niekrytych**
po podniesieniu 179 zadań. Suma limitów rejestru 525 170 → 547 960 (+4%), a budżet
samych podniesionych zadań +35%. Zapas (nowy limit − zużycie): min 94, mediana 150,
max 688. Rozkład podniesionych: prawdopodobieństwo 15, matematyka 12, linux 7, fizyka 7,
wektory 7, kryptografia 6, macierze 6, git 5.

**Odrzucony wariant:** podniesienie wszystkim do minimów per poziom (810 zadań, +23%
budżetu) — karałoby zadania, które nigdy się nie ucinały. Tryb szacunkowy
(`MNOZNIK_SZKICU`) służy tylko jako pobieżna kontrola; nie jest narzędziem decyzyjnym.

### 28.9 Drugie podniesienie budżetu (przebieg 10.11, bielik-1.5b)

Przebieg 1097 zadań dał **203 ucięcia `length` (18,9%)** — znacznie więcej niż poprzednie
221/681, bo doszły dziedziny H/V/U. Diagnoza i wdrożenie:

| obserwacja | wartość | wniosek |
|---|---|---|
| mediana `zużycie / limit` w uciętych | **1.00** | modele dobijają do ściany — potrzebne ≥ 2× |
| ucięte, które dostały pełny punkt | 16 | ocena objęła niepełny tekst |
| ucięte ze `score ≥ 0.5` (weszły do wyniku) | 82 | zaniżenie wyniku |
| zadania „na styku” (ukończone przy ≥90% limitu) | 33 | ryzyko ucięcia w następnym przebiegu |

**Nowa reguła** (`tools/podnies_max_tokens.py`, mnożnik **1.75**):

* `finish_reason=length` → `ceil50(limit × 1.75)`;
* ukończone przy `tokens_out ≥ 90%` limitu → `ceil50(max(limit, tokens_out × 1.75))`;
* pozostałe **bez zmian** (limit był wystarczający).

**Wynik:** podniesiono **235 zadań** (202 ucięte + 33 na styku), +98 690 tokenów w sumie,
średnio +420. Mediana limitu **pozostała 600** (bo ruszono tylko 17% zadań); mediana
podniesionych 500 → 900. Największe wzrosty: `kod-lru` i `ds-lru-kod` 1200 → 2100,
`asp-middleware` 900 → 1600. Rejestr: suma 749 760 → **848 450**.

**Dlaczego nie tryb szacunkowy:** `potrzeba()` na wzorcach U po 2000 znaków dawało
limity 2000+ dla **wszystkich 1390 zadań** (w tym `wiedza-stolice` 150 → 750) i +807 690
tokenów. To ta sama pułapka co w 28.8: szacunek nie jest dowodem.

**Pułapka, której nie było widać:** `_run_one_task` liczy `min(max_tokens, max_tokens_quality)`,
więc podniesienie limitów w zadaniach **nic by nie dało** bez podniesienia capu w configu:
1024 ucinało 84 zadania z nowymi limitami (1050–2100). Zmieniono `max_tokens_quality`
**1024 → 2304**. Przy tej okazji: `min(base, cap)` nadal obowiązuje, więc do każdego
przyszłego podniesienia limitów trzeba podnieść cap.

**Narzędzie jest idempotentne:** drugie uruchomienie na tym samym przebiegu daje 0 zmian
(warunek `zużyte < stary × 0.999` → pomiń). Bez tego mnożnik nakładałby się w kółko.

### 28.10 Trzy poprawki po audycie 20261111 (ocena liczbowa, agregacja, limit odpowiedzi)

**1. `number_is`: liczba musi być konkluzją, nie „gdziekolwiek”.**

Stara reguła brała KAŻDĄ liczbę z odpowiedzi. Punkt dostawało więc zadanie, w którym
oczekiwana wartość pojawiła się w przepisanej treści zadania albo w wyniku, który model
sam potem odrzucił. Konkluzja = **krótki nagłówek (≤ 130 znaków) + ostatnia linia
z liczbą**; linie bez liczb nie przesuwają okna (obcięty ogon nie zabiera punktu).

Dlaczego nie wąsko i nie szeroko:

| wariant | efekt na 53 wzorcach | efekt na 53 odpowiedziach |
|---|---|---|
| stara: dowolna liczba w tekście | 53/53 | 3 fałszywe pozytywy |
| tylko ostatnia linia | 53/53 | 4 (odbiera punkt poprawnym „3 cięcia” w 1. zdaniu) |
| **nagłówek + ostatnia linia** | **53/53** | **3, wszystkie realne** |
| dowolna linia + „wynik vs operand” | **47/53 (6 padło)** | — |

Ostatni wariant (rozpoznawanie działań) został odrzucony pomiarowo: wielkie liczby
stoją przed znakiem `=`, więc filtr uznawał je za operandy i łamał wzorce
(`18446744073709551615 = 2^64 − 1`).

**Etykieta z treści wiązana automatycznie.** 26 zadań deklaruje `Format: `Wynik: <liczba>``.
`register()` wyciąga etykietę (`label_from_prompt`) i przekazuje do evaluatora
(`number_is(..., label=...)`). Gdy model użyje etykiety, rozstrzyga WYŁĄCZNIE liczba
przy ostatniej etykiecie — tak wpadł `rozum-ciag` („Następna: 42 … Następna: 56”)
i `v-top-wiek-ojciec-syn`. Parametry trzymamy w słowniku czytanym przy każdym
wywołaniu: mutacja komórki domknięcia nie działa (błąd złapany testem).

**Wynik:** 3 fałszywe pozytywy wycofane (waga 4,371 pkt), 0/53 wzorców regresuje,
`validate_tasks` 1390/1390.

**2. Jedna definicja wyniku.** Wcześniej `summarize` zwracał `score`/`max` jako sumy
BEZ wag, a `pct` liczyło się Z wagami — w jednym wierszu stały 326/1076 (30,3%)
i 27,9%. Teraz `score`/`max` to sumy **ważone** (te same, z których powstaje `pct`),
a wynik nieważony zostaje jako `pct_unweighted`/`score_unweighted`/`max_unweighted`
dla porównań z archiwum. Wszystkie miejsca pokazujące procent wołają `score_pct()`
(wiersz postępu liczył średnią ważoną, choć opisywał ją jako „suma ocen / liczba zadań”).

**3. Limit zapisu odpowiedzi 1500 → 6000 znaków** (`Settings.answer_chars`,
`BENCH_ANSWER_CHARS`). Przy 1500 znakach 103 odpowiedzi było urwanych w połowie
zdania, a raport nie pozwalał ocenić, czy model odpowiedział. Koszt: ~2 MB w JSON-ie
przy 1390 zadaniach.

**4. Pominięcia ≠ błędy modelu.** Przebieg 20261111 raportował „21 zadań bez
odpowiedzi (błąd serwera/timeout)”, a wszystkie 21 miały pełną odpowiedź
(10×C, 8×C++, 3×PostgreSQL) — brakowało kompilatora/node. Rozdzielone liczniki:
`model_errors` (serwer/timeout) i `infra_skips` + `infra_reasons` (po domenach).
Dla starych plików podział wyprowadzamy z treści `detail` („POMINIĘTO” vs „BLAD”),
więc archiwalne wyniki też da się rozliczyć. `preflight_skips()` mówi o brakach
PRZED przebiegiem, a nie po nim.

---

## Etap 31: wzorce dla 422 zadań — i 89 pułapek, które przy tym wyszły

**Punkt wyjścia.** 422 z 1455 zadań miało tylko `expect` (opis oczekiwań), a nie
`solution` (wzorcową odpowiedź). Nie było więc czym sprawdzić, czy zadanie jest
rozwiązywalne — `validate_tasks.py` pomijał je jako „bez wzorca”.

**Wybrane rozwiązanie: dopisać wzorce** (nie: oznaczyć „ocena ręczna”, nie: usunąć).

`localbench/tasks/_uzupelnienia.py` to jeden słownik `UZUPELNIENIA` z 422 wpisami
i funkcja `attach(tasks)`, wołana w `_load()` **po** wszystkich `fill()`. 417 wpisów
powstało z `expect` — ale nie bez sprawdzenia: każdy musi dać **1,00 na własnym
ewaluatorze** tego zadania (`test_wszystkie_wzorce_przechodza_wlasna_ocene`).
Pięć napisano ręcznie, bo `expect` opisywał wymagania, a nie odpowiedź:
`prog-api-design`, `json-jsonpath`, `pwsh-erroraction`, `msbuild-config`, `pl-rejestr`.

Stan po dopięciu: `zadań bez solution: 0`, `razem: 1455`.

### Efekt uboczny: 89 zadań dawało punkt za przepisanie pytania

Gdy każde zadanie ma wzorzec, walidator przestaje je pomijać — i zobaczył to, czego
wcześniej nie widział. **89 zadań** dawało ≥ 2/3 punktu za samo powtórzenie treści.
Mechanizm był zawsze ten sam: grupy `must_have` opisywały słowa, które stały
w pytaniu.

| Zadanie | W treści | Grupa wymagana | Punkt |
|---|---|---|---|
| `zagadka-krzesla` | „mucha z prędkością **75 km/h**” | dowolne „75” | 1,00 |
| `rozum-logika` | „**Celina** jest starsza… **Dominik** jest młodszy” | `celina`, `dominik` | 1,00 |
| `pl-skladnia` | całe zdanie do analizy | `dziewczynka`, `podarowała`, `koleżance`, `książkę` | 1,00 |
| `mat-prawdopodobienstwo` | przykład formatu `` np. `5/14` `` | `5/14` | 1,00 |
| `en-reading` | akapit z „caching layer returned stale data” | `stale`/`cache` | 1,00 |

### Naprawa — dwie warstwy

**1. Treść zadania (13 zadań).** Usunięte przykłady formatu, które zawierały gotową
odpowiedź. `np. 5/14` → `np. 3/7`; `Format: 1-C, 2-A, 3-B` → `Format: 1-LITERA, 2-LITERA, 3-LITERA`
(dwa razy: `pl-idiom-2`, `prog-wzorce`).

**2. Grupy oceny (`localbench/tasks/_grupy_ocena.py`, 114 wpisów).** Każda grupa to
fraza **z rozwiązania, której w pytaniu nie ma**. `expect` i `solution` zostają
nietknięte — nadpisywany jest wyłącznie `evaluator`, więc nadal jest jeden punkt
prawdy o odpowiedzi.

Dobór grup: klauzule wzorca (cięcie na granicach zdań, średników i myślników),
odrzucane te, których `_norm(fraza) in _norm(prompt)`. Weryfikacja **z obu stron**:
wzorzec = 1,00 **i** treść zadania < 0,50. Przykłady grup semantycznych zamiast
powtórzeń pytania:

| Zadanie | Zamiast | Wymagane |
|---|---|---|
| `prog-http` | `301`/`401`/`403`/`429` (są w pytaniu) | „trwałe przekierowanie”, „uwierzyteln”, „brak uprawnień”, „rate limit” |
| `pl-skladnia` | słowa zdania | „dziewczynka / podarowała”, „koleżance, książkę” |
| `wcf-bindingi` | nazwy bindingów (są w pytaniu) | „zgodność z asmx”, „ws-i basic profile”, „soap 1.1” |
| `olap-kostka-agregacja` | `roll-up`/`drill-down` | „miesiąc → kwartał”, „rok → miesiąc” |

### Poprawki funkcji oceny (13)

Część zadań miała własne funkcje, które sprawdzały za mało:

* `_eval_fly` — każde „75” dawało punkt, a prędkość muchy (75 km/h) jest w treści;
  teraz wymaga 75 jako **dystansu** (`Mucha: 75`, „przeleci 75”).
* `_eval_candles` — „5” jest w treści dwa razy; teraz wymaga odpowiedzi w formacie
  `Rano: 5` **plus** uzasadnienia o zgaszonych świecach.
* `_eval_apples` — „3” jest w treści („bierzesz 3”); teraz wymaga „masz 3”.
* `_eval_witness` — sprawdzał **literę** „b”, która jest w każdym zdaniu; teraz
  wymaga wskazania świadka.
* `_binary` — „101101” jest w treści; teraz wymaga formatu `1) … 2) … 3) …`.
* `_eval_official` (`pl-rejestr`) — forma oficjalna była w nawiasie treści, więc
  przepisanie dawało 0,70; teraz 0,45 wagi to **ślad przekształcenia** (zwrot, którego
  w pytaniu nie ma).
* `_jsonpath` — gałąź `status=paid` była podciągiem `status==paid`; poprawiona kolejność.
* `_three_words`, `_eval_formal_en`, `rozum-sprzecznosc`, `logika-sylogizm` —
  odpowiedź w bloku kodu (` ```python `) nie może psuć oceny: ogrodzenie nie jest
  słowem, „Dear” musi być początkiem listu, a litera B może stać w bloku.
* `android-v-pulapka-kontekst` — „obrócenie” to nie „obrót”: dodany wariant odmiany.

### Stan końcowy

```
Zadan: 1455 | zwalidowanych: 1455 | OK: 1455 | problemy: 0
bez wzorca: 0 | falszywe punkty: 0 | punkt z promptu: 0
pytest: 188 passed
```

Trzy nowe testy pilnują, żeby to nie wróciło:
`test_wszystkie_wzorce_przechodza_wlasna_ocene` (422 wpisy × własny ewaluator),
`test_grupy_ocena_nie_sa_lapane_przez_prompt` (114 wpisów × wzorzec 1,00 i prompt < 0,5),
`test_kazde_zadanie_ma_wzorzec_lub_test` (żadne zadanie nie jest „niesprawdzalne”).

---

## Etap 32: przebiegi E2E — czego nie widział walidator

`validate_tasks.py` sprawdza każde zadanie **osobno** (wzorzec → 1,00, prompt → < 0,67).
Nie sprawdzał dwóch rzeczy, które widać dopiero w pełnym przebiegu:

1. czy **cała ścieżka** oceny działa (klient → serwer → `_evaluate` → wynik),
2. czy zadanie nie nagradza odpowiedzi, która **nie jest odpowiedzią**.

Do tego doszła atrapa serwera (`BaseHTTPRequestHandler` + SSE) podstawiająca wzorce
zamiast modelu. Przebieg **pozytywny** (1455 zadań, odpowiedź = wzorzec) i **negatywny**
(6 wariantów: „Nie wiem.", odmowa, bełkot, „abc", „42", `print(1)`).

### Co pokazał przebieg pozytywny

| Miara | Wynik |
|---|---|
| `score / max` | **2331,683 / 2331,683 = 100,00%** |
| zadania bez pełnego punktu | **0 / 1455** |

Dwie poprawki były potrzebne, żeby tam dojść — obie to **kara dla poprawnej odpowiedzi**:

* `instr-format-tabela` — ogrodzenie ```python liczone jako „tekst poza tabelą" (−0,2),
* `json-jsonpath` — „sku na końcu" sprawdzane od końca CAŁEJ odpowiedzi, a wzorzec ma
  po wyrażeniu jeszcze zdanie wyjaśnienia (−0,2).

### Co pokazał przebieg negatywny — 47 zadań dawało punkty za nic

To był realny błąd oceny, nie kosmetyka. Mechanizm: **warunek negatywny**
(„nie używa X", „brak zakazanego wzorca") jest **prawdziwy o dowolnym tekście**.

| Zadanie | „Nie wiem." dostawało | Dlaczego |
|---|---|---|
| `bash-bezpieczny-skrypt` | 0,17 | „nie używa `ls \| wc`" — prawda o pustym tekście |
| `cli-xargs` | 0,20 | zakazane wzorce bez trafionego wymagania |
| `cs-async` | 0,38 | `cs_static` liczyło punkty za `forbidden` |
| `tf-s3-bucket` | 0,12 | `_tf_evaluator` — to samo |
| `pl-rejestr` | 0,15 | brak slangu nagradzany jak osiągnięcie |

Naprawa jest w **pięciu fabrykach oceny**: `cs_static`, `_tf_evaluator`, `_ps_evaluator`,
`_bash_safe_script`, `_ts_quality`. Reguła: **bez ani jednego trafionego wymagania
wynik to 0**, niezależnie od tego, czego odpowiedź NIE zawiera.

Dodatkowo `_evaluate` ma teraz **bramkę odmowy** wspólną dla całego rejestru:
„Nie wiem.", „Przepraszam, nie mogę pomóc", „lorem ipsum", „abc", puste ogrodzenie
oraz sam `print(N)` w bloku kodu dostają 0 zanim ewaluator w ogóle ruszy. Bramka
NIE ocenia długości — poprawne odpowiedzi bywają jednoznakowe („B", „6").

### Dwa błędy w danych testowych zadań

* `rx-kody-pl` (kind=code): test liczył wynik **własnym** regexem, a `RE` z odpowiedzi
  sprawdzał tylko „jeśli istnieje" — więc `print(1)` dostawało **pełny punkt**.
  Test wymaga teraz `RE` z odpowiedzi i sprawdza oba warianty.
* `prob-przynajmniej-jedna-szostka`: tolerancja procentowa 0,5 wchłaniała każdą
  bliską liczbę, więc przypadkowe „42" trafiało w „42,13%". Zaostrzona do 0,1.

### Stan końcowy (wszystkie cztery bramki)

```
przebieg wzorców:   2331,683 / 2331,683 = 100,00%   (0 zadań bez punktu)
„Nie wiem."         0,000%  (0 zadań z punktem)
„Przepraszam…"      0,000%  (0)
„lorem ipsum"       0,000%  (0)
„abc"               0,000%  (0)
print(1)            0,000%  (0)
validate_tasks:     1455/1455 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:      1455 czystych / 7699 próbek
pytest:             190 passed
```

Jedyny przypadek „42" z punktem to `rozum-ciag`, gdzie **42 jest poprawną odpowiedzią**
(ciąg 2, 6, 12, 20, 30 → 42). Test wyklucza to jawnie.

Nowe testy: `test_odmowa_nie_zbiera_punktow_czastkowych` (wszystkie rodzaje zadań,
nie tylko `text`) i `test_wymagania_nie_placa_za_nieobecnosc` (pięć fabryk oceny).


## Etap 33: trzy zadania na każdym poziomie — i trzy pułapki „słowo z pytania”

Etap 30 ustanowił wymóg: **co najmniej dwa** zadania H, V i U w każdej z 76
dziedzin. To była poprawa w stosunku do etapu 28 (który pilnował tylko U i
przepuścił pięć dziedzin bez H), ale nadal cienka próbka: przy dwóch zadaniach
**jeden przypadkowy sukces przesuwa wynik dziedziny o 50 punktów procentowych**,
a przy trzech — o 33. Etap 33 podniósł próg do trzech.

### Co trzeba było dopisać

| Poziom | Dziedziny z dokładnie dwoma | Nowe zadania |
|---|---|---|
| H (`difficulty=3` + tag `edge`) | 22 | 22 |
| V (`difficulty=4`) | 17 | 17 |
| U (`difficulty=5`) | 18 | 18 |
| **razem** | | **57** |

Po zmianie: **1512 zadań** (z 1455), rozkład
`B:109 E:308 M:205 H:292 V:312 U:286`.

Zadania są w trzech plikach, po jednej partii na poziom:
`localbench/tasks/etap33_h.py`, `etap33_v.py`, `etap33_u.py`. Każdy docstring
zawiera mapę tematów — po to, żeby przy kolejnej partii nie pisać zadania
o tym, co już jest. Wybór tematów: **rzeczy, na których modele naprawdę się
przewracają**, nie egzotyczne ciekawostki:

* `c-h-sizeof-tablicy-w-funkcji` — tablica rozpada się na wskaźnik, `sizeof` daje 8/4 = 2,
* `py-h-is-a-rowne` — `is` działa dla 256 i przestaje dla 257 (internowanie + constant folding),
* `postgres-h-not-in-z-null` — jeden NULL w podzapytaniu i `NOT IN` zwraca zero wierszy,
* `cp-u-wskaznik-na-zmienna-lokalna`… a właściwie `c-u-wskaznik-na-zmienna-lokalna` —
  „u mnie działa” jako najgorsza możliwa informacja o kodzie C,
* `bledy-u-konfiguracja-na-dwoch-maszynach` — rollback jednej maszyny tworzy trzecią wersję.

### Trzy błędy, które wyszły natychmiast

Wszystkie z tej samej rodziny, którą opisuje etap 29: **grupa `must_have` łapie
słowo z pytania, nie z odpowiedzi**. Tabela pokazuje, jak różne bywają objawy
tego samego błędu:

| Zadanie | Wynik | Co było źle | Poprawka |
|---|---|---|---|
| `py-v-domyslny-argument-a-rekurencja` | prompt **0,80** | treść zadania zawierała kod z `append`, `acc +` i „domyśln” — czyli trzy z pięciu grup | treść opisana słowami, kod usunięty z promptu |
| `prawd-h-niezalezne-nie-rozaczne` | wzorzec **0,80** | grupa `["puste", "zbiór pusty"]`, a rozwiązanie mówi „zbiorem **pustym**” | odmiana dopisana do grupy |
| `anom-h-okno-uszrednia-skok` | prompt **0,60** | grupa wymagała „okna 15-minutowego”, które jest w pytaniu | grupa zmieniona na „udział”, „900”, „4%” |
| `dane-u-kohorta-i-niedojrzale-dane` | wzorzec **0,80** | grupa `["1 dzień", "dzień 1", …]` — rozwiązanie pisze „w DNIU 1” | dodane formy „w dniu 30” |

Wniosek do zapamiętania na przyszłość: **wzorzec 0,80 i prompt 0,60 to ten sam
błąd widziany z dwóch stron.** Jeśli rozwiązanie nie trafia we własną grupę,
znaczy to, że grupa opisuje słownictwo autora promptu, a nie odpowiedzi.
Dlatego każdą nową partię sprawdzam najpierw skryptem, który dla każdej grupy
wypisuje **trafienie w rozwiązaniu** i **trafienie w promptcie** — dopiero
potem `validate_tasks`.

### Stan po etapie 33

```
validate_tasks:  1512/1512 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   1512 czystych / 7984 próbek
E2E pozytywny:   2437,593 / 2437,593 = 100,00%  (0 zadań bez pełnego punktu)
E2E negatywny:   „Nie wiem.”, odmowa, lorem, „abc”, print(1) → 0,000%
                 „42” → 0,100% (1 zadanie: rozum-ciag, gdzie 42 jest odpowiedzią)
pytest:          197 passed
```

Nowy test: `test_etap33_kazda_dziedzina_ma_trzy_h_v_u` — sprawdza próg trzech
zadań na poziom oraz to, że **każde** z 57 nowych zadań przechodzi trzy bramki
(wzorzec 1,00, prompt < 0,67, odmowa 0). Sama obecność zadania w rejestrze
niczego nie dowodzi — dowodzi jej ocena.

### Regresja, którą złapał dopiero PEŁNY `pytest`

Pierwszy przebieg całości dał **3 failed, 194 passed**. Ciekawe jest to, że
`validate_tasks` był wtedy **czysty** (1512/1512), a E2E pozytywny 100%.
Trzy testy sprawdzały rzeczy, których walidator nie sprawdza:

| Test | Co wykrył | Dlaczego walidator tego nie widział |
|---|---|---|
| `test_static_tasks_are_tagged` | 5 nowych zadań w `azure`, `gcp`, `grpc`, `entityframework` bez tagu `statyczna` | walidator sprawdza **ocenę**, nie metadane; tag mówi raportowi „tego nie uruchamiano” |
| `test_statyczne_dziedziny_etapu_12_maja_tag` | to samo, od strony dziedzin | jak wyżej |
| `test_etap29_tasks_are_not_answerable_from_prompt` | `wzorce-h-adapter-ukrywa-semantyke` — prompt **0,60** | ten test ma próg **0,5**, a globalna bramka to **0,67** |

Ostatni wiersz to najważniejszy wniosek: **dwa różne progi dla tego samego
zjawiska**. `validate_tasks` i `test_no_task_scored_by_its_own_prompt` uznają
0,60 za dopuszczalne (bo < 0,67), a `test_etap29…` — nie (bo ≥ 0,5). Zadanie
przechodziło więc jedną bramkę i padało na drugiej. Po poprawkach 0,60 → 0,00.

Drugi przebieg: **1 failed** — `bledy-v-zegar-monotoniczny-i-logi` też dawało
0,60, a `prog-u-limit-pamieci-i-struktura` i `wzorce-u-strategia-wybrana-w-konstruktorze`
po 0,60. Wszystkie trzy poprawione tą samą metodą: **usunąć z grup słowa, które
są w pytaniu** („NTP”, „bez wyjątku”, „limit”, „kluczy”, „setter”, „kontekst”),
nawet jeśli są poprawne merytorycznie. Grupa `must_have` ma wymagać słów
z ROZWIĄZANIA — jeśli te same słowa stoją w pytaniu, grupa niczego nie mierzy.

Trzeci przebieg: **197 passed**, `validate_tasks` 1512/1512, E2E 100%, negatywne 0,000%.

Reguła na przyszłość: **partia zadań nie jest gotowa po `validate_tasks`.**
Walidator patrzy tylko na wynik oceny wzorca; metadane (tagi), progi testów
cząstkowych i zachowanie przy promptcie sprawdza dopiero pełny `pytest`
(~3 minuty).


## Etap 34: próg czwarty — i cztery błędy w testach, nie w zadaniach

Etap 33 ustawił minimum **trzy** zadania H/V/U w każdej dziedzinie. Etap 34
podniósł je do **czterech**: przy czterech jeden trafiony przypadek przesuwa
wynik dziedziny o 25 punktów procentowych, przy trzech o 33, przy dwóch o 50.
Dopisane **61 zadań**: 22 H, 18 V, 21 U.

| Poziom | Dziedziny z dokładnie trzema | Nowe zadania |
|---|---|---|
| H | 22 | 22 |
| V | 18 | 18 |
| U | 21 | 21 |
| **razem** | | **61** |

Po zmianie: **1573 zadania**, rozkład `B:109 E:308 M:205 H:314 V:330 U:307`.
Pliki: `localbench/tasks/etap34_h.py`, `etap34_v.py`, `etap34_u.py`.

### Tematy — wyłącznie rzeczy, które naprawdę psują kod

Nie „ciekawostki”, tylko błędy widziane w praktyce: `c-h-brak-zakonczenia-nul`
(napis bez `\0` i `printf` czytający poza bufor), `c-v-modulo-dla-ujemnych`
(`−7 % 4 = −3`, indeks ujemny w tablicy haszowej), `ef-u-projekcja-z-podzapytaniem` (N+1 ukryte w `Count()` w projekcji),
`stat-u-wielokrotne-testowanie` (20 hipotez i 64% szans na fałszywe trafienie),
`bledy-u-usuniecie-cache-pogarsza` (cache jako osłona bazy, nie „zbędna
optymalizacja”), `postgres-u-kolejnosc-kolumn-w-indeksie` (indeks działa tylko
po lewym prefiksie).

### Cztery błędy wykryte dopiero przez pełny `pytest`

`validate_tasks` był czysty (1573/1573) i E2E pozytywny dawał 100%, a pełny
`pytest` wywalił **4 testy**. Żaden z tych błędów nie był błędem w treści
zadania:

| Test | Co wykrył | Dlaczego walidator tego nie widzi |
|---|---|---|
| `test_static_tasks_are_tagged` | 4 nowe zadania w `ml` i `entityframework` bez tagu `statyczna` | walidator ocenia **odpowiedzi**, nie metadane |
| `test_statyczne_dziedziny_etapu_12_maja_tag` | to samo od strony dziedzin | jak wyżej |
| `test_wymagania_nie_placa_za_nieobecnosc` | `prob-h-oczekiwana-liczba-prob`: `"qwerty"` → **0,20** | walidator sprawdza wzorzec, nie zachowanie na śmieciach |
| `test_etap33_kazda_dziedzina_ma_trzy_h_v_u` | 59 zadań zamiast 57 | test **innej partii**, nie walidator |

### Najważniejszy z nich: prefiksy testów partii

Test etapu 33 sprawdzał liczbę zadań po prefiksach kluczy. Etap 34 dodał
`c-u-wskaznik-na-wskaznik` i `prob-u-oczekiwana-liczba-inwersji`, które
pasowały do prefiksów `c-u-wskaznik` i `prob-u-oczekiwana` — więc test partii 33
policzył **cudze** zadania. To błąd, którego nie widać w kodzie testu: test
przechodził miesiącami i przestał mierzyć to, co miał mierzyć, dopiero gdy
pojawiła się nowa partia. Naprawa: prefiksy muszą być **jednoznaczne**, a test
ma sprawdzać **dokładną liczbę** — wtedy każda kolizja wywala go natychmiast.

Drugi z nich to przypomnienie zasady z etapu 32: **jednoliterowy wzorzec w grupie
oceny trafia w dowolny tekst**. Grupa `["q", …]` w probabilistyce (oznaczenie
prawdopodobieństwa porażki) dawała 0,20 za `"qwerty"`. Reguła: żadna grupa nie
może mieć wzorca krótszego niż 3 znaki, chyba że jest to liczba.

### Stan po etapie 34

```
validate_tasks:  1573/1573 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   1573 czystych / 8289 próbek
E2E pozytywny:   2551,373 / 2551,373 = 100,00%  (0 zadań bez pełnego punktu)
E2E negatywny:   „Nie wiem.”, odmowa, lorem, „abc”, print(1) → 0,000%
                 „42” → 0,000% (po zaostrzeniu: żadne zadanie nie trafia)
pytest:          210 passed
```

Nowy test: `test_etap34_kazda_dziedzina_ma_cztery_h_v_u` — próg czterech zadań
oraz sprawdzenie, że **każda grupa oceny** w 61 nowych zadaniach występuje
w rozwiązaniu (puste grupy to najczęstszy błąd przy pisaniu na szybko).

## Etap „napraw po audycie" — pełny rejestr, nie tylko ostatnia partia

Polecenie brzmiało: *napraw, potem kolejny etap*. Audyt objął **wszystkie 1573
zadania**, nie tylko 61 z etapu 34 — i to była słuszna decyzja, bo trzy z czterech
znalezionych klas błędów siedziały w zadaniach sprzed wielu etapów.

### 1. Jednocyfrowe wzorce w grupach oceny

`must_have(["1"], ["2"], ["3"])` dopasowywał **podnapisy liczb**: odpowiedź `"123"`
zbierała trzy grupy i dostawała 0,33 punktu za nic. Poprawka jest w jednym miejscu
(`static_eval.trafienie`), bo z tego samego miejsca korzystają teraz `any_group`,
`word_limit_evaluator` i `kw`.

```python
if w.isdigit():
    return re.search(rf"(?<![\d.,]){re.escape(w)}(?![\d]|[.,]\d)", body) is not None
```

**Pułapka, w którą wpadłem po drodze:** pierwsza wersja miała `(?![\d.,])` i przez
to nie trafiała w „Poprawna odpowiedź to **4.** Suma macierzy…” — kropka końca
zdania blokowała dopasowanie. Wzorzec zadania `mac-h-wyznacznik-sumy-nie-jest-suma`
spadł z 1,00 do 0,80, czyli **poprawna odpowiedź przestała być poprawna**.
Kropka i przecinek mogą blokować tylko wtedy, gdy po nich stoi cyfra
(przecinek dziesiętny). Pilnuje tego `test_wzorzec_cyfrowy_wymaga_granicy_liczby`.

### 2. Lokalne kopie pętli oceny omijały poprawkę

Poprawka w `static_eval` nie obejmowała fabryk z **własną** pętlą po grupach —
a takich było kilka. Dwie miały realne dziury:

| Miejsce | Objaw | Poprawka |
|---|---|---|
| `any_group` (m.in. `pl-poprawnosc`) | `"456"` → 0,50, bo wzorzec `"5"` | wspólne `trafienie` z normalizacją **tą samą** co dla odpowiedzi |
| `kw` (`llm-tokenizacja`) | `"456"` → 0,33 przez wzorzec `"4"` | wspólne `trafienie` |
| `_pp` (`mat-procent-punkty`) | `"123"` → 0,33 | osobna liczba + wymóg „1” **przy** `p.p.`/`punkt` |
| `_ambiguous` (`mat-pulapka-kolejnosc`) | `"99"` → 0,70, `"123"` → 0,30 | granica liczby; wynik pułapki (1) nie daje punktów |
| `_digits` (`basic-regex-cyfry`) | `"123"` → **1,00**, choć to nie regex | wzorzec musi zawierać meta-znak (`\`, `^`, `$`, `*`, `+`, `?`, `(`, `[`, `|`) |

**Lekcja o normalizacji:** `any_group` normalizuje odpowiedź przez `normalize`,
które **zostawia diakrytyki**. Gdy wzorzec przechodził przez `static_eval._norm`
(usuwające diakrytyki), „poszedłem” przestawało trafiać w „poszedłem”. Dlatego
`trafienie(wzorzec, body, norm)` przyjmuje funkcję normalizacji i każda fabryka
podaje **tę samą**, której użyła na odpowiedzi.

### 3. Tolerancje liczbowe szersze niż wymagana precyzja

```python
one_of([16.7, 0.167], tol=0.6)    # logika-ryzyko  — „0” mieściło się w tolerancji
number_is(1.94, tol=0.15)          # stat-hard-1-bayes — „2” dawało pełny punkt
```

Zadanie prosiło o wynik z dokładnością do 0,1 p.p., a tolerancja 0,6 przyjmowała
**każdą** liczbę z przedziału 0–0,77. Reguła: tolerancja nie może być większa niż
połowa wymaganej precyzji. Teraz `tol=0.1` i `tol=0.05`.

### 4. Bramka odmowy nie łapała `print(1)` bez ogrodzenia

Bramka sprawdzała tylko **blok kodu** w ogrodzeniu: odpowiedź ```` ```python\nprint(1)\n``` ````
dawała 0, ale gołe `print(1)` przechodziło i ewaluatory liczbowe łapały z niego „1”
(22 zadania zbierało 0,17–1,00). Teraz cała odpowiedź będąca wywołaniem
`print` z samą liczbą jest traktowana jak brak odpowiedzi.

### 5. Zadanie sprzeczne ze sobą

`rozum-u-relacja-nieprzechodnia` było **niezaliczalne uczciwą odpowiedzią**:
prompt pytał „dlaczego wniosek NIE wynika”, rozwiązanie twierdziło, że porządek
jest jedyny, a grupy wymagały jednocześnie „nie da się” i „c > b > a”. Przepisane
od zera: treść mówi wprost, że relacja „wyższy” jest przechodnia i wniosek
**jest** pewny, a rozwiązanie wskazuje, gdzie ktoś mógłby się pomylić. Pilnuje
tego `test_zadanie_nie_jest_sprzeczne_ze_soba` — sprawdza, że **każda grupa
występuje w rozwiązaniu**, więc pusta lub sprzeczna grupa nie przejdzie.

### 6. Krótkie wzorce z odstępem

`"as "` w dwóch zadaniach TypeScript łapało `asdf` (0,17–0,20), a `"df"` w zadaniu
o otwartych plikach też. Zamienione na formy, których nie ma w śmieciach:
`"as any"`, `"as unknown"`, `` "`df`" ``, `"df -h"`. Grupa `["leniw", "lazy", "?"]`
w `rx-h-lacznosc-kwantfikatorow` łapała sam znak zapytania z treści — teraz
`"*?"`, `"+?"`, `"??"`, `"minimaln"`.

### Wynik audytu po naprawach

```
validate_tasks:  1573/1573 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   1573 czystych / 8289 próbek
E2E pozytywny:   2551,373 / 2551,373 = 100,00%  (0 zadań bez pełnego punktu)
E2E negatywny:   „Nie wiem.”, odmowa, lorem, „abc”, print(1) → 0,000%
                 „42” → 0,000%; jedyne zadanie z punktem to `rozum-ciag`,
                 którego poprawną odpowiedzią JEST 42
prompt ≥ 0,50:   0 zadań   (wcześniej 4)
wzorce < 1,00:   0 zadań
śmieci > 0:      0 zadań   (poza liczbą będącą poprawną odpowiedzią)
pytest:          210 passed
```

> Liczby powyżej opisują stan po etapie „napraw po audycie” (1573 zadania,
> 210 testów). Po etapie 35 rejestr ma **1786 zadań** i **211 testów** —
> aktualne wyniki są w sekcji „Etap 35” na końcu przewodnika.

### Kolumna `#` w pasku postępu

Przy 1573 zadaniach wiersz pokazywał `1352/1455  9` — kolumna miała **na sztywno
12 znaków**, a `989/1573 63%` ma ich 13, więc `_progress_render` obcinał ogon,
czyli numer i procent (i wyglądało to jak „zły numer”, choć to było obcięcie).
Szerokość liczy teraz `_szerokosc_numeru()` z liczby zadań w rejestrze.

### MinGW: `libstdc++-6.dll` i `libgcc_s_seh-1.dll`

Zgłoszenie: przy uruchamianiu skompilowanych programów Windows pokazywał okna
dialogowe o brakujących bibliotekach. Przyczyna: `gcc.exe` z `tools/mingw64/bin`
był znajdowany (kompilacja OK), ale tego katalogu **nie ma w PATH**, a wygenerowany
`answer.exe` wymaga `libstdc++-6.dll` i `libgcc_s_seh-1.dll` z tego samego katalogu.

Trzy warstwy naprawy:

1. **`-static`** przy kompilacji na Windows — biblioteki wchodzą do pliku exe,
   więc program nie potrzebuje niczego obok. To rozwiązuje problem u źródła.
2. **PATH procesu potomnego** — `_run(..., extra_path=dirname(kompilatora))`
   dokłada katalog kompilatora na początek PATH; działa nawet bez `-static`.
3. **Czytelny komunikat zamiast zera** — `_brakuje_dll()` rozpoznaje komunikat
   i kod `0xc0000135`, a wynik mówi wprost: to problem środowiska, uruchom
   `python tools/przygotuj_narzedzia.py`. `doctor` ostrzega, gdy MinGW jest
   pobrany, ale nieobecny w PATH.

**Uwaga praktyczna:** jeśli okno dialogowe już się pojawiło, benchmark czeka na
kliknięcie „OK” (proces jest modalny). Po tej poprawce nie powinno się pojawiać;
przy starych, wcześniej skompilowanych plikach trzeba je skompilować ponownie.

---

## Etap 35: minimum PIĘĆ zadań H, V i U w każdej dziedzinie

Etap 33 ustawił minimum na trzy zadania na poziom, etap 34 podniósł je do
czterech. Etap 35 domyka próg do **pięciu** — i to jest ostatni etap tego
ciągu, bo dalsze podnoszenie progu groziłoby pisaniem zadań „na ilość”.

### Po co piąte zadanie

Przy czterech zadaniach jeden trafiony przypadek przesuwa wynik dziedziny
o **25 punktów procentowych**; przy pięciu — o 20. Przy trzech było to 33 punkty,
czyli wynik dziedziny był w praktyce loterią. Próg pięciu nie eliminuje szumu,
ale sprowadza wpływ pojedynczego zadania do poziomu, na którym ranking
dziedzin zaczyna być sensowny.

### Co doszło (212 zadań)

| Poziom | Zadań | Dziedzin | Zakres |
|---|---|---|---|
| H (`difficulty=3`) | 73 | 73 | 8 dziedzin z H=4 + 65 nowych tematów |
| V (`difficulty=4`) | 66 | 66 | pierwsza i druga połowa listy dziedzin |
| U (`difficulty=5`) | 73 | 73 | rozumowanie wieloetapowe |
| **razem** | **212** | | **1573 → 1786 zadań** |

Po etapie 35 **każda z 76 dziedzin ma co najmniej pięć zadań H, V i U**:

```
zadań 1786 | dziedzin 76 | H 387  V 396  U 381
H z <5: 0     V z <5: 0     U z <5: 0
```

### Nowy test progu i bramek partii

`test_etap35_piate_h_w_kazdej_dziedzinie` pilnuje trzech rzeczy naraz:
progu pięciu zadań na poziomie, jednoznaczności prefiksów nowych zadań
(212 prefiksów = 212 zadań) oraz **wszystkich bramek partii** — wzorzec 1,00,
prompt < 0,50, pusta odpowiedź 0,00 i każda grupa `must_have` obecna
w rozwiązaniu. Ostatni warunek łapie najczęstszy błąd przy pisaniu zadań:
**pusta grupa w rozwiązaniu**, która sprawia, że punkt dostaje dowolny tekst.

### Błędy, które ta partia ujawniła

Wszystkie 212 zadań przeszło przez skrypt diagnostyczny, który dla każdej grupy
pokazuje, czy trafia w prompt i czy trafia w rozwiązanie. Pierwsze przejście
wypadło źle dla **50 zadań** (24 w H, 17 w V, ~19 w U w pierwszym rzucie) —
i było to zawsze to samo: **grupy zbudowane ze słów kluczowych promptu**.

Przykład: zadanie o dwóch blokadach branych w różnej kolejności miało grupę
`["kolejność", "porządek"]`. Prompt zawierał słowo „kolejności”, więc model
przepisujący treść zadania dostawał punkt za samo powtórzenie pytania. Po
poprawce grupa wymaga „zajmowania blokad” i „w tej samej” — fraz, których
w pytaniu nie ma.

Te same pułapki wróciły w kilku miejscach:

- **`['?', '*?', '+?']`** — gołe `?` trafiało w śmiecia `?x?`. Grupa musi
  zawierać pełne formy (`*?`, `+?`, `??`, „kwantyfikator leniwy”).
- **`['s']`** w zadaniu o SUID — pojedyncza litera trafia w każdy tekst.
- **`['tablic']`** i **`['wymuś']`** — słowa z promptu.
- **`['liczb']`** w zadaniu JSON — prompt mówi „liczba albo łańcuch”.

Wniosek na przyszłość (dopisany do zasad w `etap34_*`): **grupę buduje się
ze słów rozwiązania, a nie z nazw pojęć występujących w pytaniu**. Nazwa
pojęcia zawsze będzie w promptcie, jeśli zadanie jest o tym pojęciu.

### Dodatkowe kolizje i bramki do naprawy

Partia 212 zadań uruchomiła cztery mechanizmy obronne rejestru, każdy z innym
objawem:

1. **Duplikat klucza** — `grpc-v-deadline-propagacja` istniał już w
   `etap28_16.py`. `_load()` przerwał import komunikatem
   `zduplikowane klucze zadan`. Klucz zmieniono na
   `grpc-v-deadline-propagacja-przez-posrednika`.
2. **Kolizja prefiksu w teście etapu 33** — prefiks `bledy-h-retry` trafiał
   w dwa zadania (etap 33 i etap 35), a test liczył `57` zadań i dostał `58`.
   To trzeci raz, gdy ten sam mechanizm się odezwał; prefiksy zaweżono do
   pełnych kluczy.
3. **Brak tagu `statyczna`** — 46 nowych zadań w dziedzinach bez toolchaina
   (soap, wpf, docker, android…) nie miało tagu, więc raport sugerowałby,
   że kod był uruchomiony.
4. **Za mało grup dla poziomu** — `test_etap28_liczba_grup_rosnie_z_poziomem`
   wymaga minimum 4/5/6 grup dla H/V/U. Sześć nowych zadań miało 4 grupy;
   dopisano po jednej lub dwie, ale **tak, by nowa grupa też nie trafiała
   w prompt** — co przy dwóch zadaniach wymagało zmiany treści promptu,
   a nie tylko dopisania frazy.

### Bramki końcowe etapu 35

```
validate_tasks:  1786/1786 OK, 0 problemów, 0 fałszywych punktów, 0 z promptu
audit_answers:   1786 czystych / 9354 próbek
E2E pozytywny:   2949,287 / 2949,287 = 100,00%  (0 zadań bez pełnego punktu)
E2E negatywny:   „Nie wiem.”, odmowa, „abc”, print(1) → 0,000%
                 „42” → 0,000%; jedyne zadanie z punktem to `rozum-ciag`
prompt ≥ 0,50:   0 zadań
wzorce < 1,00:   0 zadań
pytest:          250 passed
```

### Struktura plików etapu 35

Moduły są generowane z plików danych (`tools/etap35_data/`), a nie pisane
ręcznie — przy 212 zadaniach z polskim tekstem i grupami oceny ręczne pisanie
oznaczałoby setki okazji do literówki w cudzysłowie. Każdy plik danych to lista
krotek `(key, domain, title, prompt, groups, solution)`, a builder dokłada
nagłówek, `Task(...)` i `register(zadania)`:

```
tools/etap35_data/w1.py, w3.py       → localbench/tasks/etap35_v.py   (66 zadań)
tools/etap35_data/w2.py, w4-w6.py    → localbench/tasks/etap35_u.py   (74 zadania)
tools/etap35_data/buduj_v.py         generator V
tools/etap35_data/buduj_u.py         generator U
tools/etap35_data/diag_v.py          diagnostyka grup (prompt/solution)
tools/etap35_data/patch_*.py         poprawki grup w danych
```

`etap35_h.py` powstał wcześniej w ten sam sposób. Wszystkie trzy moduły są
zarejestrowane w **dwóch miejscach** `localbench/tasks/__init__.py`
(lista importów i `_load()`), po linii `etap34_u`.

### Regresja: `Uruchom-Windows.bat` bez CRLF

Po domknięciu etapu okazało się, że `Uruchom-Windows.bat` ma **same LF** —
plik był w tym stanie już wcześniej, a nikt tego nie sprawdzał, bo działał
na Linuksie. Na Windowsie `cmd.exe` parsuje pliki `.bat` linia po linii
z CRLF i przy samych LF potrafi źle potraktować bloki `if (...)` oraz etykiety
`goto` — objaw jest mylący, bo skrypt „częściowo działa”.

Naprawa: konwersja do CRLF (z normalizacją, żeby nie powstało `\r\r\n`)
i nowy test `test_pliki_bat_maja_konce_linii_crlf`, który sprawdza **wszystkie**
pliki `.bat` w korzeniu repozytorium. Warunek jest ostry: liczba `\r\n` musi
równać się liczbie `\n` (każdy LF jest częścią CRLF), a `\r\r\n` jest
traktowane jako błąd. Wcześniej zasada „`.bat` wymaga CRLF” żyła tylko
w notatkach — teraz jest testem.
