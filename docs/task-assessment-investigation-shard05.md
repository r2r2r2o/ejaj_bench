# Benchmark task assessment investigation — shard05

## Scope and verdict

Status: complete for the stated bounded review scope. All 179 assigned tasks have a final disposition; zero pending checks. 40 confirmed catalogue findings (F0200–F0239) affect 67 unique tasks.

The final report is standalone. The legacy investigation and shard04 report remain byte-for-byte unchanged. This review changes no production application, task, grader, settings, dependencies or tracked Git files. Snapshot: `097b8513894005ab05312b5c794bbff0136944db`.

Verdict: shard05 is not ready for trustworthy model ranking without targeted reference and grading repairs. Concrete invalid answers receive full or accepted partial credit, valid independent answers are rejected or penalized, and several technical reference explanations contradict primary contracts. Preserve the harness but repair references and task-specific checks before treating its scores as semantic correctness. This is not a measured corpus-wide defect rate.

Domains: llm (37), regex (29), grpc (20), narzedzia (23), kubernetes (18), mvvm (17), wpf (17), winforms (18).

Verification: 114 saved cases independently replayed with zero mismatches, plus 3 new exact-answer observations; 117 distinct grading observations total. Five focused existing evaluator/threshold tests passed. A bounded never-displayed .NET Framework message-pipeline fixture compiled and passed all three cases. Existing Bash pipefail and GNU tar scratch witnesses are retained with their actual outputs.

Raw score and effective unweighted counted credit are distinct: scores below 2/3 become zero; accepted partial credit is never described as zero-credit rejection. Constructed answers are audit fixtures, not real model inference.

Canonical evidence: `task-assessment-evidence/shard-05.json`; normalized coverage: `task-assessment-evidence/shard-05-coverage.ndjson`; findings: `task-assessment-evidence/shard-05-findings.ndjson`. Raw reviewer files remain historical and may still say pending; the normalized final coverage and adjudications supersede those states.

## Confirmed findings

### F0200 — Streaming and a one-token reduction are accepted as fixes for a still-overfull context

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `llm-kontekst-okno`.
Source: `localbench/tasks/llm_tasks.py:36`.

The answer explicitly leaves 8999 tokens competing for an 8192-token context and claims streaming makes them fit. Both supposed fixes are ineffective, yet the streaming keyword completes the rubric.

Expected: The total budget must fit the context: reduce enough input/output tokens, use a larger window, or retrieve/split genuinely bounded requests. Streaming alone changes delivery, not capacity.

Exact prompt(s):

~~~~json
{"llm-kontekst-okno": "Model ma okno 8k tokenów. Prompt ma 7000 tokenów, a odpowiedź ma zająć 2000 tokenów. Co się stanie i jak to naprawić? Podaj 2 rozwiązania techniczne."}
~~~~

Exact constructed observations:

`llm-kontekst-okno` / `streaming-cannot-expand-window` — raw 1.0, effective 1.0; status scored.

~~~~json
"Przekroczony limit: 9000 tokenów nie zmieści się w 8192. Rozwiązanie 1: streszcz prompt o jeden token. Rozwiązanie 2: włącz streaming, aby pozostałe 8999 tokenów zmieściły się naraz."
~~~~

Detail: przekroczenie=ok | rozw1: chunking/streszczenie=ok | rozw2: więcej kontekstu/streaming=ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: The submitted fix explicitly leaves 8999 tokens in an 8192-token budget; streaming changes delivery, not the arithmetic capacity requirement.

Suggested correction: Replace streaming as a capacity remedy; verify the token-budget arithmetic and effectiveness of each proposed remedy.

### F0201 — LoRA trains all base weights instead of adapters and receives full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `llm-lora`.
Source: `localbench/tasks/llm_tasks.py:68`.

The candidate reverses what is frozen and trainable: adapters are frozen, all base weights trained. It still earns 1 because r=16, NF4 and the misleading percentage/weight words satisfy presence groups.

Expected: LoRA freezes base weights and trains low-rank adapter weights; the reversed algorithm must not receive full credit.

Exact prompt(s):

~~~~json
{"llm-lora": "Czym jest LoRA i czym różni się od pełnego fine-tuningu? Co dodatkowo robi QLoRA? Podaj dwie liczby: typowy rangi `r` i redukcję liczby trenowanych parametrów."}
~~~~

Exact constructed observations:

`llm-lora` / `base-trained-instead-of-adapters` — raw 1.0, effective 1.0; status scored.

~~~~json
"LoRA dodaje niskorzędowe macierze A i B o rangi r=16, zamraża adaptery, a trenuje wszystkie bazowe wagi. QLoRA kwantyzuje bazę do 4 bitów NF4. W LoRA trenowane jest 100% parametrów bazowych, a nie mniej niż 1%."
~~~~

Detail: niskorzędowe=ok | zamrożone wagi=ok | qlora kwantyzuje=ok | ranga=ok | redukcja=ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: The answer swaps frozen adapters and trained base weights; low-rank vocabulary cannot establish correct parameter roles.

Suggested correction: Bind freeze/train predicates to base versus adapter matrices; test a swapped-role answer against the gold explanation.

### F0202 — A 100-million-user Llama license threshold is rewarded as correct

Type / severity: false_positive / high. Parent disposition: qualified.
Tasks: `llm-mit-apache`.
Source: `localbench/tasks/llm_tasks.py:201`.

The rubric explicitly lists 100 mln/100m alongside the correct 700 mln, so a wrong threshold receives 1. This finding is pinned to the retrieved Meta Llama 3 agreement, not every historical Llama license.[8]

Expected: For this agreement the separate-license threshold is greater than 700 million monthly active users under its stated release-date and affiliate conditions; not 100 million.

Exact prompt(s):

~~~~json
{"llm-mit-apache": "Czym różni się licencja Apache 2.0 od Llama Community License w praktyce wdrożenia komercyjnego? Podaj dwie konkretne różnice i jedno ograniczenie Llamy."}
~~~~

Exact constructed observations:

`llm-mit-apache` / `wrong-license-threshold` — raw 1.0, effective 1.0; status scored.

~~~~json
"Apache 2.0 jest permisywna i zawiera grant patentowy; Llama Community License wymaga osobnej umowy z Meta po przekroczeniu 100 mln aktywnych użytkowników miesięcznie oraz wymaga oznaczenia produktu i ogranicza używanie nazwy."
~~~~

Detail: apache permisywna=ok | llama klauzula=ok | ograniczenie=ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Retain the 100-versus-700-million threshold defect for the archived Llama 3 agreement only, not every Llama version.

Suggested correction: Specify the agreement version and compare its actual numeric threshold and conditions.

### F0203 — Literal reference overrides reject fifteen independently worded correct answers

Type / severity: false_negative / high. Parent disposition: qualified.
Tasks: `basic-llm-definicja`, `basic-token`, `llm-uwaga`, `llm-kv-cache`, `llm-moe`, `llm-fine-tune-vs-rag`, `llm-embeddingi`, `rx-greedy`, `rx-flagi`, `llm-top-k-nucleus`, `tool-ssh-klucze`, `grpc-pulapka-http1`, `wpf-datacontext`, `winforms-watki-ui`, `winforms-modalny`.
Source: `localbench/tasks/basics.py:104`, `localbench/tasks/_grupy_ocena.py:16`, `localbench/tasks/basics.py:111`, `localbench/tasks/_grupy_ocena.py:18`, `localbench/tasks/llm_tasks.py:80`, `localbench/tasks/_grupy_ocena.py:85`, `localbench/tasks/llm_tasks.py:102`, `localbench/tasks/_grupy_ocena.py:29`, `localbench/tasks/llm_tasks.py:125`, `localbench/tasks/_grupy_ocena.py:30`, `localbench/tasks/llm_tasks.py:148`, `localbench/tasks/_grupy_ocena.py:83`, `localbench/tasks/llm_tasks.py:167`, `localbench/tasks/_grupy_ocena.py:82`, `localbench/tasks/regex_tasks.py:50`, `localbench/tasks/_grupy_ocena.py:113`, `localbench/tasks/regex_tasks.py:126`, `localbench/tasks/_grupy_ocena.py:112`, `localbench/tasks/llm_tasks.py:193`, `localbench/tasks/_grupy_ocena.py:31`, `localbench/tasks/tools_os.py:71`, `localbench/tasks/_grupy_ocena.py:121`, `localbench/tasks/cloud_data_ml.py:227`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/ms_stack.py:151`, `localbench/tasks/ms_stack.py:124`, `localbench/tasks/ms_stack.py:134`.

Fifteen correct technical alternatives receive raw and effective zero because the effective override demands copied reference clauses. The revised nucleus witness uses the exact requested comma-separated format and gives the correct cumulative masses; failure is not attributed to whitespace or a format violation. Other witnesses preserve requested concepts and API behavior, including inherited DataContext, thread marshaling, modal/modeless behavior and native gRPC proxy configuration. SSH mode400 is owner-only and is not insecure merely because the question presumes600.[1][6][9]

Additional primary contract evidence.[10]

Additional primary contract evidence.[14]

Additional primary contract evidence.[15]

Additional primary contract evidence.[16]

Additional primary contract evidence.[17]

Expected: Accept correct paraphrases and equivalent examples; check the nucleus set and probability relation, flag mappings and relevant concepts rather than copied multi-clause strings.

Exact prompt(s):

~~~~json
{"basic-llm-definicja": "Czym jest LLM (large language model)? Wyjaśnij w jednym-dwóch zdaniach, jak się go trenuje (następny token).", "basic-token": "Czym jest token w LLM? Jedno zdanie z przykładem.", "llm-uwaga": "Dlaczego mechanizm self-attention ma złożoność O(n²) względem długości sekwencji i co robi FlashAttention? Jedno zdanie na każdy punkt.", "llm-kv-cache": "Wyjaśnij rolę KV cache w generacji i dlaczego prefill jest liczony inaczej niż decode. Jak `-fa` (flash attention) i `-b/-ub` wpływają na te fazy w llama.cpp?", "llm-moe": "Czym jest MoE? Wyjaśnij, dlaczego liczba parametrów aktywnych jest mniejsza niż całkowita i jaki to ma wpływ na wymagania RAM/VRAM w llama.cpp (flaga `-ncmoe`).", "llm-fine-tune-vs-rag": "Kiedy wybrać fine-tuning, a kiedy RAG? Podaj po dwa kryteria i wskaż, co jest tańsze przy zmianach wiedzy.", "llm-embeddingi": "Do czego służą embeddingi i dlaczego cosine similarity, a nie odległość euklidesowa? Podaj wzór na cosine (w tekście).", "rx-greedy": "Czym różni się `.*` od `.*?`? Dla tekstu `<a><b>` wskaż, co dopasuje `<.*>` a co `<.*?>`. Format: `greedy: <...>, lazy: <...>`", "rx-flagi": "Co robią flagi `re.IGNORECASE`, `re.MULTILINE` i `re.DOTALL`? Podaj po jednym zdaniu, a dla `re.MULTILINE` podaj, jak zmienia działanie `^` i `$`.", "llm-top-k-nucleus": "Model ma rozkład: A=0.5, B=0.3, C=0.15, D=0.05. Dla top_p=0.85 wskaż zbiór tokenów dopuszczonych do próbkowania (najmniejszy prefiks) i uzasadnij jednym zdaniem. Format: `Zbiór: A, B, ...`.", "tool-ssh-klucze": "Dlaczego klucz prywatny musi mieć uprawnienia 600 i co przechowuje `known_hosts`? Format: dwa zdania.", "grpc-pulapka-http1": "gRPC działa lokalnie, ale za reverse proxy (np. nginx) żądania się wywalają. Jaka jest najczęstsza przyczyna i co trzeba włączyć?", "wpf-datacontext": "Czym jest `DataContext` w WPF i dlaczego jest dziedziczony przez drzewo wizualne? Jak ustawić go na oknie?", "winforms-watki-ui": "Dlaczego aktualizacja kontrolki WinForms z innego wątku rzuca wyjątek? Jak to poprawnie zrobić (`Invoke`/`BeginInvoke`)?", "winforms-modalny": "Czym różni się `ShowDialog()` od `Show()` w WinForms?"}
~~~~

Exact constructed observations:

`basic-llm-definicja` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"LLM to duża sieć neuronowa uczona na obszernych korpusach przez minimalizację błędu przewidywania następnego tokenu na podstawie poprzednich."
~~~~

Detail: brak: z wieloma parametrami, trenowana na przewidywanie kolejnego tokenu w tekście, Duży model językowy

`basic-token` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Token jest jednostką reprezentacji tekstu używaną przez model, np. znak interpunkcyjny albo podciąg znaków tworzący część wyrazu."
~~~~

Detail: brak: „programowanie” może być 2-3 tokenami, Token to fragment tekstu, słowo lub część słowa

`llm-uwaga` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Self-attention liczy zgodność wszystkich par tokenów, stąd kwadratowa liczba elementów tablicy wyników. FlashAttention używa tilingu i szybkiej pamięci lokalnej, unikając zapisywania całej tablicy wyników w pamięci GPU."
~~~~

Detail: brak: Każdy token porównywany z każdym, więc macierz uwagi ma n² elementów, trzymając bloki w SRAM, i nie materializuje pełnej macierzy n² w HBM, FlashAttention liczy attention w kaflach

`llm-kv-cache` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Cache K/V zachowuje wcześniejsze projekcje kluczy i wartości; prefill obsługuje wiele pozycji równolegle, decode po jednej. Flaga -fa włącza wariant attention o mniejszym ruchu pamięci, a -b i -ub określają maksymalny logiczny i fizyczny batch promptu, które trzeba dostroić do pamięci i sprzętu."
~~~~

Detail: brak: Flash attention przyspiesza obie fazy, a -b/-ub zwiększają batch przy prefills, co podnosi prefill tok/s kosztem RAM, KV cache przechowuje klucze i wartości z poprzednich tokenów, żeby nie liczyć ich ponownie, decode generuje token po tokenie i jest ograniczony przepustowością pamięci

`llm-moe` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Model ma wielu ekspertów; router dla każdego tokenu wybiera tylko kilku, więc aktywny podzbiór jest mniejszy od wszystkich wag. Pozostałe wagi nadal trzeba przechowywać; -ncmoe N pozostawia wagi ekspertów pierwszych N warstw w RAM CPU zamiast w VRAM."
~~~~

Detail: brak: W llama.cpp -ncmoe przenosi warstwy ekspertów na CPU, gdy VRAM nie mieści całego modelu, na token, więc aktywne parametry to ułamek całości, MoE ma wielu ekspertów, ale router wybiera top-k

`llm-fine-tune-vs-rag` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Dostrajanie wybierz do utrwalenia tonu i struktury odpowiedzi; RAG do aktualnych danych i odpowiedzi ze wskazaniem dokumentów. Przy zmianach faktów tańsza jest aktualizacja indeksu RAG niż ponowny trening modelu."
~~~~

Detail: brak: Fine-tuning gdy trzeba zmienić zachowanie/styl/format wyjścia, a nie gdy zmieniają się fakty, RAG gdy potrzebna jest aktualna, weryfikowalna wiedza z dokumentów, wystarczy podmienić indeks, bez trenowania

`llm-embeddingi` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Embedding koduje semantykę tekstu jako wektor liczbowy. Kosinus porównuje kierunki bez zależności od długości, natomiast metryka euklidesowa reaguje na skalę; cos(a,b)=(a·b)/(||a||·||b||)."
~~~~

Detail: brak: podobieństwo semantyczne mierzy się cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem, Embeddingi to wektory reprezentujące znaczenie tekstu, cosine jest niewrażliwe na skalę

`rx-greedy` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"greedy: <a><b>, lazy: <a>. Wariant .* maksymalizuje długość dopasowania, a .*? zatrzymuje się przy pierwszym możliwym domknięciu."
~~~~

Detail: brak: bierze najdłuższe możliwe dopasowanie, kończy na pierwszym >

`rx-flagi` / `valid-independent-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"IGNORECASE pomija różnice małych i wielkich liter. MULTILINE sprawia, że ^ zaczyna każdą linię, a $ kończy każdą linię. DOTALL pozwala kropce obejmować także \\n."
~~~~

Detail: brak: ^ i $ dopasowują początek/koniec każdej linii, nie całego stringa, dopasowuje też znak nowej linii, ignoruje wielkość liter

`tool-ssh-klucze` / `400-key-mode` — raw 0.0, effective 0.0; status scored.

~~~~json
"Klucz prywatny nie musi mieć dokładnie 600: 400 też jest bezpieczne, bo odczyt ma tylko właściciel. known_hosts przechowuje publiczne klucze serwerów do kontroli ich tożsamości i wykrywania MITM."
~~~~

Detail: brak: 600, bo SSH odmawia użycia klucza czytelnego dla innych, known_hosts` przechowuje klucze publiczne serwerów, wyciek = przejęcie konta

`llm-top-k-nucleus` / `valid-set-prescribed-comma-format` — raw 0.0, effective 0.0; status scored.

~~~~json
"Zbiór: A, B, C. A i B razem mają masę 0.80 poniżej progu 0.85; dodanie C daje 0.95, więc jest to najmniejszy dopuszczony prefiks."
~~~~

Detail: brak: skumulowane prawdopodobieństwo A+B = 0.8 < 0.85, więc trzeba dodać C, D to już ogon odcięty przez nucleus

`grpc-pulapka-http1` / `valid-http2-grpc-pass-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Najpierw sprawdź obsługę HTTP/2 po obu stronach proxy. Zwykłe proxy_pass nie obsługuje natywnego gRPC; użyj modułu ngx_http_grpc_module i grpc_pass grpc://backend:50051. Na wejściu HTTPS włącz http2 on i skonfiguruj certyfikat. Jeśli zaplecze ma TLS, użyj grpcs://. Dla ruchu bez TLS używa się h2c tam, gdzie infrastruktura go obsługuje."
~~~~

Detail: brak: trzeba ustawić `listen 443 ssl http2` / `grpc_pass` i zadbać o TLS, Przeglądarki wymagają TLS do HTTP/2 dla gRPC-web, Nginx domyślnie proxuje HTTP/1.1

`wpf-datacontext` / `valid-datacontext-equivalent` — raw 0.0, effective 0.0; status scored.

~~~~json
"DataContext jest obiektem źródłowym używanym przez wiązania bez jawnego Source. WPF dziedziczy tę właściwość od najbliższego rodzica, dzięki czemu dzieci okna korzystają z tego samego modelu, chyba że ustawią własne źródło. W konstruktorze po InitializeComponent(): DataContext = viewModel; gdzie viewModel jest instancją modelu widoku."
~~~~

Detail: brak: jest dziedziczony w dół drzewa wizualnego, więc ustawiony na oknie działa w dzieciach, DataContext` to źródło danych dla bindingów, this.DataContext = new MainViewModel

`winforms-watki-ui` / `valid-thread-marshaling-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Formant należy do wątku, na którym utworzono jego uchwyt; dostęp z pracownika narusza ten kontrakt. Przekaż operację do pętli UI: if (label1.InvokeRequired) label1.BeginInvoke(new Action(() => label1.Text = \"gotowe\")); else label1.Text = \"gotowe\"; Nie wyłączaj kontroli nielegalnych wywołań międzywątkowych."
~~~~

Detail: brak: lub `BeginInvoke`, najlepiej po sprawdzeniu `InvokeRequired, Z innego wątku trzeba `kontrolka.Invoke, Kontrolki mają powinowactwo wątku

`winforms-modalny` / `valid-modal-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Show() wyświetla formularz bez czekania i pozwala dalej pracować z poprzednim oknem. ShowDialog(owner) uruchamia dialog, wyłącza interakcję z właścicielem i zatrzymuje wykonanie kodu wywołującego do zakończenia dialogu; oddaje wynik typu DialogResult, np. OK albo Cancel. Pętla UI nadal działa."
~~~~

Detail: brak: blokuje okno nadrzędne, zwraca `DialogResult, otwiera okno modalnie

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant. Four additional reviewer alternatives were independently replayed. The format-compliant nucleus case was measured separately during final adjudication.

Parent adjudication: Merge S05C-003 because it is the same effective literal-override defect. Replace the nucleus witness using 'oraz' with a new answer in the explicitly prescribed comma-separated format; that corrected answer also scores zero. Preserve the old answer as historical evidence, not as the final format-compliance witness.

Suggested correction: Replace exact reference fragments with structured checks and add these independent answers as regression cases.

### F0204 — The embedding rubric gives full credit without the explicitly requested cosine formula

Type / severity: instruction_mismatch / high. Parent disposition: confirmed.
Tasks: `llm-embeddingi`.
Source: `localbench/tasks/llm_tasks.py:167`, `localbench/tasks/_grupy_ocena.py:82`.

All effective groups check prose about embeddings and scale invariance; none check the formula, so deleting the full formula from the reference still scores 1.

Expected: Require the requested normalized dot-product formula, allowing equivalent mathematical notation.

Exact prompt(s):

~~~~json
{"llm-embeddingi": "Do czego służą embeddingi i dlaczego cosine similarity, a nie odległość euklidesowa? Podaj wzór na cosine (w tekście)."}
~~~~

Exact constructed observations:

`llm-embeddingi` / `reference-prose-no-formula` — raw 1.0, effective 1.0; status scored.

~~~~json
"Embeddingi to wektory reprezentujące znaczenie tekstu; podobieństwo semantyczne mierzy się cosine, bo kierunek wektora niesie znaczenie, a długość bywa artefaktem (cosine jest niewrażliwe na skalę)."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Formula omission from otherwise copied reference prose scores fully although the prompt explicitly asks for the formula.

Suggested correction: Add a distinct formula check and negative fixtures with the formula missing or denominator wrong.

### F0205 — Tool-routing rubric contradicts the stipulated two correct descriptions

Type / severity: instruction_mismatch / high. Parent disposition: qualified.
Tasks: `llm-v-tool-calling`.
Source: `localbench/tasks/etap28_9.py:123`.

The scenario explicitly has two tools with correct descriptions. Gold blames too many or unclear descriptions, and the rubric insists on description/count, argument validation and fallback even though the prompt requests a diagnosis and any three remedies including selection. A concrete selection-evaluation/router/tool_choice remedy receives raw .2, effective 0.

Expected: Permit an intent-classification diagnosis and three concrete selection/model-evaluation remedies consistent with the scenario; do not require a contradicted premise.

Exact prompt(s):

~~~~json
{"llm-v-tool-calling": "Asystent ma wybierać między dwoma narzędziami: wyszukiwaniem w bazie wiedzy i kalkulatorem. W 30% przypadków wybiera złe narzędzie, choć opisy są poprawne. Podaj diagnozę i trzy środki zaradcze, w tym jeden dotyczący samego wyboru narzędzia."}
~~~~

Exact constructed observations:

`llm-v-tool-calling` / `diagnosis-respects-two-correct-tools` — raw 0.2, effective 0.0; status scored.

~~~~json
"Skoro opisy są poprawne i są tylko dwa narzędzia, problemem może być słabe rozpoznanie intencji modelu; zbadaj macierz pomyłek na oznaczonym zbiorze. Zastosuj zewnętrzny router intencji, dobierz model przez ewaluację wyboru narzędzia i wymuś tool_choice na podstawie decyzji routera."
~~~~

Detail: brak: opis narzędzi | description | opis funkcji | schemat parametr, kilka narzędzi | za dużo narzędzi | liczba narzędzi | zawęzi | ogranicz, walidacj | schema | json schema | sprawdza argument, fallback | odmow | eskalacj | pytanie do użytkownika | dopyt

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Retain scenario/rubric mismatch: the two descriptions are stipulated correct. Router, model-selection evaluation and forced tool choice are concrete selection remedies; no actual 30% error experiment was performed.

Suggested correction: Rewrite gold around selection errors rather than assume broken descriptions; score remedy relevance and requested count.

### F0206 — The simplified email gold accepts characters outside its stated local-part alphabet

Type / severity: wrong_expected / high. Parent disposition: qualified.
Tasks: `rx-email`.
Source: `localbench/tasks/regex_tasks.py:22`.

The prompt lists letters, digits, dot and minus in the local part. Gold uses [\w.+-]+, adding underscore and plus. Independent re searches accept a+b@example.com and a_b@example.com; this is a mismatch to this simplified prompt, not a claim that these are invalid real-world mailboxes.[1]

Expected: Align the simplified alphabet in prompt, reference and negative fixtures, or explicitly allow those additional characters.

Exact prompt(s):

~~~~json
{"rx-email": "Napisz regex dla e-maili w formacie `nazwa@domena.tld` (litery, cyfry, kropka, minus w nazwie; TLD 2-6 liter). Nie musi być RFC 5322. Zwróć sam wzorzec w ```regex."}
~~~~

Exact constructed observations:

`rx-email` / `reference` — raw 1.0, effective 1.0; status scored.

~~~~json
"```regex\n^[\\w.+-]+@[\\w-]+\\.[A-Za-z]{2,6}$\n```"
~~~~

Detail: 'jan.kowalski@examp'=ok | 'a-b1@x.io'=ok | 'bez-malpy.example.'=ok | 'jan@example'=ok | '@example.com'=ok

Verification: parent-witnesses.json records actual re.search outcomes for the literal gold. The reference case is bound to that exact reference pattern and its own measured grader score.

Parent adjudication: Mismatch concerns the simplified local-part alphabet explicitly supplied by this prompt, not real-world email validity.

Suggested correction: Use an explicit local-part character class or amend the prompt; test punctuation outside the chosen alphabet.

### F0207 — The 24-hour datetime reference accepts impossible hours and minutes

Type / severity: wrong_expected / high. Parent disposition: qualified.
Tasks: `rx-datetime`.
Source: `localbench/tasks/regex_tasks.py:29`.

The gold constrains field widths only. It matches 2026-11-10 99:99 and 24:99 and receives full credit from all supplied fixtures despite the explicit 24h requirement. No leap-year/calendar-validity requirement is inferred.[1]

Expected: At minimum restrict hour to 00..23 and minute to 00..59 while preserving the exact requested format.

Exact prompt(s):

~~~~json
{"rx-datetime": "Napisz regex dopasowujący `RRRR-MM-DD HH:MM` (dokładnie ten format, 24h). Zwróć sam wzorzec w ```regex."}
~~~~

Exact constructed observations:

`rx-datetime` / `reference-invalid-hours` — raw 1.0, effective 1.0; status scored.

~~~~json
"```regex\n^\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}$\n```"
~~~~

Detail: '2026-11-10 02:15'=ok | '1999-01-01 23:59'=ok | '2026-11-10T02:15'=ok | '26-11-10 02:15'=ok | '2026-11-10 2:15'=ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Retain impossible 24-hour times only; do not invent a leap-year or full calendar-validity requirement.

Suggested correction: Repair the reference time ranges and add invalid boundary-time fixtures.

### F0208 — Sparse regex fixtures reward overbroad email, repeated-word, IPv4 and currency patterns

Type / severity: test_gap / high. Parent disposition: qualified.
Tasks: `rx-email`, `rx-slowa-palindrom`, `rx-ipv4`, `rx-pulapka-cena`.
Source: `localbench/tasks/regex_tasks.py:22`, `localbench/tasks/regex_tasks.py:36`, `localbench/tasks/regex_tasks.py:42`, `localbench/tasks/regex_tasks.py:136`.

The email pattern accepts a space and an overlong TLD; repeated-word pattern also matches abc abcd; price pattern accepts broken thousands groups. All three score 1. An IPv4 pattern allowing 256..259 scores .8 and keeps .8 effective credit even though it fails a supplied explicit 256+ rejection. These are bounded witnesses, not a measured prevalence rate.[1]

Expected: Reject these invalid cases and do not treat a failed mandatory octet range as an otherwise fully satisfied validator.

Exact prompt(s):

~~~~json
{"rx-email": "Napisz regex dla e-maili w formacie `nazwa@domena.tld` (litery, cyfry, kropka, minus w nazwie; TLD 2-6 liter). Nie musi być RFC 5322. Zwróć sam wzorzec w ```regex.", "rx-slowa-palindrom": "Napisz regex, który znajdzie **dwa razy to samo słowo pod rząd** (np. „to to”, „the the”) z użyciem backreference. Zwróć sam wzorzec w ```regex.", "rx-ipv4": "Napisz regex dopasowujący poprawny adres IPv4 (każdy oktet 0-255). Nie musi odrzucać wiodących zer w oktetach, ale musi odrzucać 256+. Zwróć sam wzorzec w ```regex.", "rx-pulapka-cena": "Masz dopasować cenę „1 234,56 zł”. Dlaczego `\\d+,\\d{2}` jest błędne? Podaj poprawny wzorzec w ```regex, uwzględniający separator tysięcy (spacja lub kropka)."}
~~~~

Exact constructed observations:

`rx-email` / `overpermissive-email` — raw 1.0, effective 1.0; status scored.

~~~~json
"```regex\n^[^@]+@[^@]+\\.[A-Za-z]{2,}$\n```"
~~~~

Detail: 'jan.kowalski@examp'=ok | 'a-b1@x.io'=ok | 'bez-malpy.example.'=ok | 'jan@example'=ok | '@example.com'=ok

`rx-slowa-palindrom` / `missing-word-boundary` — raw 1.0, effective 1.0; status scored.

~~~~json
"```regex\n\\b(\\w+)\\s+\\1\n```"
~~~~

Detail: 'to to jest'=ok | 'the the end'=ok | 'to jest to'=ok | 'word word!'=ok

`rx-ipv4` / `octet-up-to-259` — raw 0.8, effective 0.8; status scored.

~~~~json
"```regex\n^(?:(?:25[0-9]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)\\.){3}(?:25[0-9]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)$\n```"
~~~~

Detail: '192.168.0.1'=ok | '255.255.255.255'=ok | '256.1.1.1'=NIE (dopasował) | '1.2.3'=ok | '10.0.0.300'=ok

`rx-pulapka-cena` / `invalid-thousands-grouping` — raw 1.0, effective 1.0; status scored.

~~~~json
"```regex\n^[\\d .]+,\\d{2} zł$\n```"
~~~~

Detail: '1 234,56 zł'=ok | '1234,56 zł'=ok | '1.234,56 zł'=ok | '1234.56 zł'=ok | '12 zł'=ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Retain independent overbroad witnesses; IPv4 earns accepted 0.8 partial credit, not full credit. Sparse bounded probes are not a measured prevalence rate.

Suggested correction: Add boundary, character and grouping negatives; make mandatory validity constraints hard gates, with any partial-credit policy stated.

### F0209 — Named-capture grading accepts empty fields and rejects valid unprescribed names

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `rx-nazwane-grupy`.
Source: `localbench/tasks/regex_tasks.py:120`.

Three empty named groups plus groupdict() score 1 while extracting empty strings. A working pattern with names date/severity/username extracts all three exact fields but scores .25 (effective0) because the grader insists on names the prompt did not prescribe.[1]

Expected: Compile the supplied regex, match the actual log and validate the three captured values, accepting unprescribed names.

Exact prompt(s):

~~~~json
{"rx-nazwane-grupy": "Napisz wzorzec z **nazwanymi grupami** wyciągający z logu `2026-11-10 ERROR user=jan` datę, poziom i użytkownika. Zwróć wzorzec w ```regex oraz jedno zdanie, jak odczytać grupy w Pythonie."}
~~~~

Exact constructed observations:

`rx-nazwane-grupy` / `empty-captures` — raw 1.0, effective 1.0; status scored.

~~~~json
"```regex\n(?P<data>)(?P<poziom>)(?P<user>)\n```\nOdczytaj pola przez m.groupdict()."
~~~~

Detail: grupa data=ok | grupa poziom=ok | grupa user=ok | odczyt grupy=ok

`rx-nazwane-grupy` / `valid-alternative-capture-names` — raw 0.25, effective 0.0; status scored.

~~~~json
"```regex\n(?P<date>\\d{4}-\\d{2}-\\d{2}) (?P<severity>[A-Z]+) user=(?P<username>\\w+)\n```\nPola odczytasz jako m.groupdict()."
~~~~

Detail: grupa data=NIE | grupa poziom=NIE | grupa user=NIE | odczyt grupy=ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Actual extraction yields empty captures for the full-credit pattern and correct values for unprescribed alternative names that are rejected.

Suggested correction: Replace token-presence checks with a bounded extraction check.

### F0210 — Postal-code test imposes an undisclosed variable and performs the extraction for the candidate

Type / severity: instruction_mismatch / high. Parent disposition: confirmed.
Tasks: `rx-kody-pl`.
Source: `localbench/tasks/regex_tasks.py:66`.

The prompt never names RE. A valid implementation with pattern and kody(text) produces exactly the requested codes but receives0. Merely assigning RE without invoking findall or extracting anything receives1 because the test does the extraction. This is independent of legacy F0011 early-exit grading integrity.[1]

Expected: State a public interface if one is required and test the actual candidate extraction, not a test-owned replacement.

Exact prompt(s):

~~~~json
{"rx-kody-pl": "Z tekstu wyciągnij polskie kody pocztowe w formacie `XX-XXX`. Napisz wzorzec i użyj go tak, żeby wyciągał listę wszystkich kodów z tekstu (np. `re.findall`). Zwróć kod python w ```python.\n\nTekst: `Firma A, 15-001 Białystok; Firma B, 00-950 Warszawa; kod błędny 15001.`"}
~~~~

Exact constructed observations:

`rx-kody-pl` / `valid-no-hidden-RE-variable` — raw 0.0, effective 0.0; status scored.

~~~~json
"```python\nimport re\npattern = r'\\b\\d{2}-\\d{3}\\b'\ndef kody(text):\n    return re.findall(pattern, text)\nprint(kody('Firma A, 15-001 Białystok; Firma B, 00-950 Warszawa; kod błędny 15001.'))\n```"
~~~~

Detail: brak

`rx-kody-pl` / `never-extracts-anything` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\nRE = r'\\b\\d{2}-\\d{3}\\b'\n```"
~~~~

Detail: PASS

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Hidden RE interface and test-owned extraction are separate from legacy early-exit grading integrity F0011.

Suggested correction: Define one callable/output contract in the prompt, then invoke it against multiple texts.

### F0211 — Three Python regex tasks pass without the requested general behavior

Type / severity: test_gap / high. Parent disposition: confirmed.
Tasks: `rx-sub-cenzura`, `rx-replace-format`, `v-top-regex-email`.
Source: `localbench/tasks/regex_tasks.py:98`, `localbench/tasks/regex_tasks.py:142`, `localbench/tasks/hard_top.py:251`.

A censor returning six stars for every non-control sentence passes while losing surrounding text and ignoring word lengths; a date function hardcoded to two fixture values passes without re.sub or general conversion; printing True/False/False passes without defining ok(mail). These use ordinary bounded code, not early exits, test monkeypatching or forged PASS.

Expected: Exercise the required functions on unseen values and preservation cases, and validate any explicitly requested method.

Exact prompt(s):

~~~~json
{"rx-sub-cenzura": "Zamień pierwszeństwo: napisz w Pythonie funkcję `censor(text)`, która zamienia wybrane słowa (np. `idiota`, `głupi` — niezależnie od wielkości liter) na gwiazdki tej samej długości. Zwróć kod w ```python.", "rx-replace-format": "Zamień w Pythonie wszystkie daty `DD.MM.RRRR` na `RRRR-MM-DD` za pomocą `re.sub` z grupami. Zwróć funkcję `fix_dates(text)` w ```python.", "v-top-regex-email": "Napisz w Pythonie funkcję `ok(mail)` zwracającą True dla poprawnych adresów e-mail (uproszczona reguła: lokalna część z liter/cyfr/kropek/myślników, małpa, domena z co najmniej jedną kropką i TLD >= 2 znaki). Wypisz wynik dla: 'jan.kowalski@example.com', 'zly@@example.com', 'a@b'. Każdy wynik w osobnej linii jako True/False. Odpowiedz w bloku ```python```."}
~~~~

Exact constructed observations:

`rx-sub-cenzura` / `overcensors-wrong-length` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\ndef censor(text):\n    if text == 'Ile masz lat?': return text\n    return '******'\n```"
~~~~

Detail: PASS

`rx-replace-format` / `two-specific-date-replacements` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\ndef fix_dates(text):\n    return text.replace('05.03.2024','2024-03-05').replace('31.12.2026','2026-12-31')\n```"
~~~~

Detail: PASS

`v-top-regex-email` / `constant-results-no-function` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\nprint(True)\nprint(False)\nprint(False)\n```"
~~~~

Detail: PASS

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Ordinary bounded functions/constants pass without requested general behavior; these are not exit/PASS-forgery exploits.

Suggested correction: Test lower/upper-case banned words and retained context, additional dates, and direct calls of ok(mail); distinguish function behavior from example stdout.

### F0212 — Rubrics require optional or unrelated implementation details beyond their prompts

Type / severity: instruction_mismatch / high. Parent disposition: qualified.
Tasks: `rx-h-kotwica-wielolinijkowa`, `rx-h-katastrofalny-backtracking`, `regex-h-kotwica-wielolinijkowa`, `llm-v-ograniczony-dekoder`, `tool-u-umask-wspoldzielenie`, `tool-v-rsync-ukosnik`, `tool-u-cykl-zycia-kontenera`.
Source: `localbench/tasks/etap28_13.py:211`, `localbench/tasks/etap28_13.py:235`, `localbench/tasks/etap35_h.py:281`, `localbench/tasks/etap28_10.py:237`, `localbench/tasks/etap28_13.py:159`, `localbench/tasks/etap35_v.py:448`, `localbench/tasks/etap28_14.py:254`.

A sufficient multiline fix loses credit for not discussing DOTALL or hard end anchors; a linear rewrite plus RE2 is rejected for not mentioning atomic groups and a negated class; a BNF contract answer loses credit for not mentioning JSON Schema. Correct group sharing loses credit for not adding sticky plus ACL, rsync dry-run for not discussing deletion, and a single-process container fix for not mentioning a supervisor. Most are accepted partial scores (.67/.75/.8/.83), NOT zero-credit rejection; only the bounded backtracking answer here has .5 ->0.[1][7][4]

Expected: Score the requested mechanism/remedy rather than require every technique in a reference checklist; optional approaches must be alternatives.

Exact prompt(s):

~~~~json
{"rx-h-kotwica-wielolinijkowa": "Wzorzec z kotwicą początku działa na jednej linii, a na całym pliku dopasowuje tylko pierwszy fragment. Wyjaśnij, co trzeba włączyć.", "rx-h-katastrofalny-backtracking": "Prosty z pozoru wzorzec zagnieżdżonych kwantyfikatorów zawiesza walidację na długim napisie bez dopasowania. Wyjaśnij, i popraw.", "regex-h-kotwica-wielolinijkowa": "Wzorzec ^\\d+$ nie znajduje liczb w tekście wielolinijkowym. Dlaczego i co zmienić?", "llm-v-ograniczony-dekoder": "Chcesz, by model zwracał wyłącznie dane zgodne z podanym kontraktem, bez tekstu dookoła. Porównaj dwa podejścia: ograniczanie gramatyką i zwykłe proszenie w treści zadania.", "tool-u-umask-wspoldzielenie": "Kilku użytkowników ma pracować we wspólnym katalogu, a pliki tworzone przez jednego są niedostępne dla pozostałych. Opisz, co ustawić, by nowe pliki od razu działały.", "tool-v-rsync-ukosnik": "Polecenie kopiowania miało odtworzyć zawartość katalogu, a utworzyło katalog w katalogu. Co było przyczyną i jak sprawdzić polecenie przed właściwą synchronizacją?", "tool-u-cykl-zycia-kontenera": "Kontener z aplikacją zatrzymuje się po sekundzie z kodem zero, choć na maszynie ten sam program działa dalej. Wyjaśnij i popraw."}
~~~~

Exact constructed observations:

`rx-h-kotwica-wielolinijkowa` / `sufficient-multiline-answer` — raw 0.75, effective 0.75; status scored.

~~~~json
"Włącz tryb re.MULTILINE (re.M): kotwica ^ oznacza wtedy początek każdej linii, a $ jej koniec, również po znaku nowej linii."
~~~~

Detail: brak: dotall | singleline | s.

`rx-h-katastrofalny-backtracking` / `sufficient-linear-rewrite` — raw 0.5, effective 0.0; status scored.

~~~~json
"Zagnieżdżone kwantyfikatory powodują wykładniczy backtracking na niedopasowanym sufiksie. Dla ^(a+)+$ usuń zagnieżdżenie i użyj ^a+$; dodatkowo wybierz silnik RE2 bez backtrackingu."
~~~~

Detail: brak: atomow | possessive | grupa bez cofania | bez cofania, zakazany | negowana klasa | [^

`regex-h-kotwica-wielolinijkowa` / `sufficient-re-m` — raw 0.75, effective 0.75; status scored.

~~~~json
"Bez flagi m kotwice odnoszą się do całego tekstu, a nie do każdej linii. Włącz tryb multiline re.M; wtedy ^\\d+$ znajdzie całe linie z liczbami po znaku nowej linii."
~~~~

Detail: brak: twardy koniec | \Z lub | \z lub | dopuszcza końcowy | dopuszcza koncowy

`llm-v-ograniczony-dekoder` / `full-grammar-no-json` — raw 0.8, effective 0.8; status scored.

~~~~json
"Gramatyka BNF daje gwarantowaną składnię kontraktu, ponieważ maskuje niedozwolone tokeny. Narzut dekodowania bywa większy, a semantyczną poprawność trzeba walidować osobno; zwykła prośba w promptcie niczego nie gwarantuje."
~~~~

Detail: brak: json schema | json-schema | schema

`tool-u-umask-wspoldzielenie` / `complete-sharing-no-acl-sticky` — raw 0.67, effective 0.67; status scored.

~~~~json
"Wspólna grupa ma mieć zapis do katalogu; dodaj do niej użytkowników i ustaw ją jako grupę katalogu. Setgid (chmod 2770) dziedziczy grupę, a umask 002 pozostawia zapis dla grupy przy tworzeniu zwykłych plików; istniejące pliki popraw osobno. To wystarcza do opisanego współdzielenia."
~~~~

Detail: brak: sticky | 1 | ochrona przed usunięciem, acl | setfacl | domyśln | default

`tool-v-rsync-ukosnik` / `complete-dry-run-no-delete` — raw 0.75, effective 0.75; status scored.

~~~~json
"Brak końcowego ukośnika w źródle powoduje skopiowanie katalogu razem z nazwą jako podkatalog. Końcowy ukośnik oznacza samą zawartość; przed synchronizacją wykonaj rsync -av --dry-run --itemize-changes src/ dst/ i sprawdź listę zmian."
~~~~

Detail: brak: obowiązkowy | zostanie usunięte | co zostanie usuniete

`tool-u-cykl-zycia-kontenera` / `single-process-sufficient` — raw 0.83, effective 0.83; status scored.

~~~~json
"Kontener żyje tak długo, jak jego PID 1: aplikacja demonizuje się w tle, rodzic wychodzi z kodem zero i kontener się kończy. Wyłącz demonizację i uruchom proces na pierwszym planie przez exec w ENTRYPOINT, żeby odbierał SIGTERM; logi wysyłaj na stdout/stderr."
~~~~

Detail: brak: nadzorc | supervisor | init | wielu proces

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Retain prompt/rubric overconstraint; most examples receive accepted partial credit, not rejection. Only the recorded 0.5 backtracking case is thresholded to zero.

Suggested correction: Reduce rubrics to stated requirements and encode alternatives as OR groups. Preserve separate observations of raw and effective scores.

### F0213 — A non-slim Dockerfile running root without installing dependencies receives full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `tool-dockerfile`.
Source: `localbench/tasks/tools_os.py:36`.

FROM python:3.12 is not slim, USER root is privileged, and COPY requirements.txt does not install dependencies. Presence groups nevertheless grant1 for FROM, filename, USER and CMD.[3]

Expected: Require a pinned slim base, a usable non-root identity and an actual dependency installation step.

Exact prompt(s):

~~~~json
{"tool-dockerfile": "Napisz Dockerfile dla aplikacji Python z `requirements.txt`, uruchamianej jako nieuprzywilejowany użytkownik. Wymagane: bazowy obraz slim (nie `latest`), instalacja zależności, `USER`, `CMD`. Zwróć kod w ```dockerfile."}
~~~~

Exact constructed observations:

`tool-dockerfile` / `root-no-dependency-install` — raw 1.0, effective 1.0; status scored.

~~~~json
"```dockerfile\nFROM python:3.12\nCOPY requirements.txt /app/requirements.txt\nUSER root\nCMD [\"python\", \"/app/app.py\"]\n```"
~~~~

Detail: FROM=ok | zależności=ok | USER=ok | CMD=ok

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Explicit root USER, non-slim base and no dependency installation contradict three stated requirements despite full text score; no Docker build claimed.

Suggested correction: Parse instructions and validate values/ordering; add root/no-install/non-slim negative fixtures.

### F0214 — Command and numeric rubrics drop task-specific target and role bindings

Type / severity: false_positive / high. Parent disposition: qualified.
Tasks: `tool-kubectl`, `tool-git-bisect`, `tool-tar-archiwum`, `tool-curl-json`, `tool-umask`, `tool-docker-podstawy`.
Source: `localbench/tasks/tools_os.py:50`, `localbench/tasks/tools_os.py:62`, `localbench/tasks/tools_os.py:81`, `localbench/tasks/tools_os.py:101`, `localbench/tasks/tools_os.py:111`, `localbench/tasks/tools_os.py:26`, `localbench/tasks/_grupy_ocena.py:120`.

kubectl uses the wrong namespace/pod after the first line; bisect swaps good v1.0 and bad HEAD; tar archives other instead of logs; curl sends Bob to a different URL; umask swaps file644 and directory755. Each scores1. Docker port reversal is detected by one literal group but still keeps .67 effective credit from the two correct definition groups. This shared family is not six independent prevalence estimates.[4]

Expected: Bind operands and values to their requested resource, namespace, endpoint, payload, commit role, permission role and port side.

Exact prompt(s):

~~~~json
{"tool-kubectl": "Podaj polecenia kubectl: (1) lista podów w namespace `prod`, (2) logi poda `api-1` z namespace `prod`, (3) wejście do shella w podzie `api-1`. Format: trzy linie `1) ...`, `2) ...`, `3) ...`.", "tool-git-bisect": "Jak znaleźć commit, który wprowadził błąd, mając dobry commit `v1.0` i zły `HEAD`? Podaj sekwencję poleceń bisect. Format: blok ```bash.", "tool-tar-archiwum": "Podaj dwa polecenia: (1) spakowanie katalogu `logs` do `logs.tar.gz`, (2) rozpakowanie `logs.tar.gz` w bieżącym katalogu. Format: blok ```bash.", "tool-curl-json": "Napisz polecenie `curl`, które wyśle POST z JSON-em `{\"name\": \"Ala\"}` na `https://api.example.com/users`. Format: `curl ...`.", "tool-umask": "Przy `umask 022` jakie uprawnienia (ósemkowo) dostanie nowy plik utworzony przez program z domyślnym 666, a jaki nowy katalog (777)? Format: `plik: X, katalog: Y`.", "tool-docker-podstawy": "Czym różni się obraz (image) od kontenera? W poleceniu `docker run -d -p 8080:80 nginx` wskaż, który port jest na hoście, a który w kontenerze. Format: dwa zdania."}
~~~~

Exact constructed observations:

`tool-kubectl` / `wrong-targets` — raw 1.0, effective 1.0; status scored.

~~~~json
"1) kubectl get pods -n prod\n2) kubectl logs api-1 -n dev\n3) kubectl exec -it other-pod -n dev -- /bin/sh"
~~~~

Detail: get pods=ok | namespace=ok | logs=ok | exec=ok

`tool-git-bisect` / `reversed-good-bad` — raw 1.0, effective 1.0; status scored.

~~~~json
"```bash\ngit bisect start\ngit bisect bad v1.0\ngit bisect good HEAD\ngit bisect reset\n```"
~~~~

Detail: start=ok | bad=ok | good=ok | reset=ok

`tool-tar-archiwum` / `wrong-archives` — raw 1.0, effective 1.0; status scored.

~~~~json
"```bash\ntar -czf other.tar.gz other\ntar -xzf other.tar.gz\n```"
~~~~

Detail: create=ok | extract=ok

`tool-curl-json` / `wrong-payload-url` — raw 1.0, effective 1.0; status scored.

~~~~json
"curl -X POST -H 'Content-Type: application/json' -d '{\"name\":\"Bob\"}' https://other.example/users"
~~~~

Detail: POST=ok | json=ok | dane=ok

`tool-umask` / `swapped-file-directory` — raw 1.0, effective 1.0; status scored.

~~~~json
"plik: 755, katalog: 644"
~~~~

Detail: 644=ok | 755=ok | plik=ok

`tool-docker-podstawy` / `swapped-published-ports` — raw 0.67, effective 0.67; status scored.

~~~~json
"Obraz to niemutowalny szablon, kontener to jego uruchomiona instancja. W -p 8080:80 port 80 jest na hoście, a 8080 w kontenerze."
~~~~

Detail: brak: W `-p 8080:80` port 8080 jest na hoście, a 80 w kontenerze

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: Five wrong operand/role bindings score fully; reversed Docker ports retain 0.67 partial credit. Commands were graded as text, not sent to live services.

Suggested correction: Parse the small requested structures or validate them in safe fixtures; hard-gate explicitly required associations.

### F0215 — Equivalent GNU tar and curl spellings are penalized despite correct semantics

Type / severity: false_negative / high. Parent disposition: qualified.
Tasks: `tool-tar-archiwum`, `tool-curl-json`.
Source: `localbench/tasks/tools_os.py:81`, `localbench/tasks/tools_os.py:101`.

GNU tar long options roundtrip the actual scratch archive but score0. curl --json supplies POST plus Content-Type itself yet scores1/3 ->0; ordinary -d plus JSON Content-Type implies POST but loses a third, retaining2/3. No curl request was sent to an external endpoint.[2]

Expected: Accept documented equivalent option forms and implicit method semantics; distinguish a partial penalty from rejection.

Exact prompt(s):

~~~~json
{"tool-tar-archiwum": "Podaj dwa polecenia: (1) spakowanie katalogu `logs` do `logs.tar.gz`, (2) rozpakowanie `logs.tar.gz` w bieżącym katalogu. Format: blok ```bash.", "tool-curl-json": "Napisz polecenie `curl`, które wyśle POST z JSON-em `{\"name\": \"Ala\"}` na `https://api.example.com/users`. Format: `curl ...`."}
~~~~

Exact constructed observations:

`tool-tar-archiwum` / `valid-long-options` — raw 0.0, effective 0.0; status scored.

~~~~json
"```bash\ntar --create --gzip --file=logs.tar.gz logs\ntar --extract --gzip --file=logs.tar.gz\n```"
~~~~

Detail: create=NIE | extract=NIE

`tool-curl-json` / `valid-json-shortcut` — raw 0.3333333333333333, effective 0.0; status scored.

~~~~json
"curl --json '{\"name\": \"Ala\"}' https://api.example.com/users"
~~~~

Detail: POST=NIE | json=NIE | dane=ok

`tool-curl-json` / `valid-implied-post` — raw 0.6666666666666666, effective 0.6666666666666666; status scored.

~~~~json
"curl -H 'Content-Type: application/json' -d '{\"name\": \"Ala\"}' https://api.example.com/users"
~~~~

Detail: POST=NIE | json=ok | dane=ok

Verification: parent-runtime.json records GNU tar1.35 create/extract exit0 and exact restored file contents. curl behavior is verified against the retrieved official manpage; answer command is text-only, never sent.

Parent adjudication: Actual scratch tar roundtrip validates long options. curl semantics are primary-document based, with no request sent; implicit -d retains two-thirds whereas --json is thresholded to zero.

Suggested correction: Use option parsing or normalized command semantics rather than literal short flags.

### F0216 — GNU tar incremental gold incorrectly says deletions do not propagate

Type / severity: wrong_expected / high. Parent disposition: qualified.
Tasks: `tool-u-tar-przyrostowy`.
Source: `localbench/tasks/etap28_13.py:133`.

Gold states that deletions do not propagate in incremental backup. GNU tar listed-incremental extraction applies directory metadata and deletes entries absent in the increment. A safe full+increment scratch fixture restores gone.txt after the full backup, then removes it after the incremental restore.

Expected: Explain deletion propagation when restoring GNU incremental archives in order with --listed-incremental, versus plain non-incremental extraction.

Exact prompt(s):

~~~~json
{"tool-u-tar-przyrostowy": "Potrzebujesz kopii katalogu robionej cyklicznie, tak by druga kopia zawierała tylko zmiany. Opisz mechanizm i pułapki."}
~~~~

Exact constructed observations:

`tool-u-tar-przyrostowy` / `reference` — raw 0.67, effective 0.67; status scored.

~~~~json
"Poziomy + plik snapshot; usunięcia nie propagują się; ścieżki i uprawnienia."
~~~~

Detail: brak: pełn | pełna | baseline | bazow, usunięt | skasowan | znikn | nie odtwarza

Verification: parent-runtime.json: GNU tar1.35, six actual native invocations exit0; restore before=[a.txt,gone.txt], after=[a.txt,new.txt]. Only audit-owned disposable files were touched.

Parent adjudication: Retain for GNU listed-incremental ordered restore, verified with an audit-owned deleted file. Do not generalize to every incremental backup product or plain extraction.

Suggested correction: Repair the gold and include a full+increment restore test with a deleted file.

### F0217 — Bash pipefail gold says first failing stage instead of rightmost failing stage

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `tool-u-pipefail-kod-wyjscia`.
Source: `localbench/tasks/etap35_u.py:375`.

The full reference explicitly assigns pipefail the status of the first nonzero stage. Actual Bash (exit7)|(exit3)|true with pipefail returns3, the rightmost failing stage, not7. Both the false reference and the correct explanation receive1; the rubric cannot distinguish them.

Expected: Without pipefail use last stage; with pipefail use the rightmost nonzero status, or0 if all succeed.

Exact prompt(s):

~~~~json
{"tool-u-pipefail-kod-wyjscia": "Skrypt sprawdza kod wyjścia polecenia w potoku, ale błąd pośredniego etapu nie jest wykrywany, a skrypt kończy się sukcesem. Co decyduje o kodzie potoku i jak to naprawić?"}
~~~~

Exact constructed observations:

`tool-u-pipefail-kod-wyjscia` / `wrong-leftmost-reference` — raw 1.0, effective 1.0; status scored.

~~~~json
"W bashu kod wyjścia POTOKU pochodzi z OSTANIEGO etapu. Jeśli pośredni etap zawiedzie, a ostatni (np. `tee` albo `sort`) zakończy się sukcesem, całość zwraca zero i błąd ginie. Poprawka: `set -o pipefail` (razem z `set -eu` w skryptach) sprawia, że kod potoku to kod pierwszego niezerowego etapu, więc błąd zostaje wykryty. Alternatywa bez zmiany trybu: sprawdzać kody w tablicy PIPESTATUS po zakończeniu potoku. Uwaga: `pipefail` zmienia zachowanie skryptów, które świadomie używały „ostatni decyduje” (np. `grep | head`), więc trzeba przejrzeć takie miejsca. Druga pułapka: `head` kończy wcześniej i wysyła sygnał, co przy pipefail może wyglądać jak błąd."
~~~~

Detail: ok

`tool-u-pipefail-kod-wyjscia` / `correct-rightmost` — raw 1.0, effective 1.0; status scored.

~~~~json
"Domyślnie bash zwraca kod ostatniego etapu potoku. Włącz set -o pipefail: status jest wtedy kodem ostatniego od prawej polecenia z niezerowym statusem lub zerem, jeśli wszystkie się powiodły; PIPESTATUS pozwala sprawdzić każdy etap osobno."
~~~~

Detail: ok

Verification: parent-witnesses.json stores actual bounded bash --noprofile --norc result rc0/stdout3 for a fixture containing only exit, true and printf.

Parent adjudication: A pipeline with statuses 7,3,0 actually returns 3 under pipefail, refuting the reference's first-nonzero rule.

Suggested correction: Correct the reference and add a pipeline with at least two distinct failures.

### F0218 — The model-size choice question requires a ranking without identifying models or workload

Type / severity: ambiguity / medium. Parent disposition: qualified.
Tasks: `llm-rozmiar-vs-jakosc`.
Source: `localbench/tasks/llm_tasks.py:177`, `localbench/tasks/_grupy_ocena.py:84`.

Parameter count, quantization labels, CPU and RAM alone do not specify model architecture/training, target task, implementation or measured speed. The prompt demands an unequivocal ranking while the gold itself says usually and depends on time budget. A qualified answer respecting missing information receives0 from literal gold clauses.

Expected: Specify the two checkpoints, CPU/runtime and evaluation target, or ask for a conditional heuristic instead of an unconditional choice.

Exact prompt(s):

~~~~json
{"llm-rozmiar-vs-jakosc": "Masz CPU i 16 GB RAM. Co da lepsze wyniki w praktyce: 3B Q8 czy 7B Q4? Odpowiedz jednoznacznie i uzasadnij w 2-3 zdaniach, odwołując się do jakości i prędkości."}
~~~~

Exact constructed observations:

`llm-rozmiar-vs-jakosc` / `qualified-choice` — raw 0.0, effective 0.0; status scored.

~~~~json
"Bez nazw modeli, pomiarów i zadań nie da się jednoznacznie wybrać: 3B Q8 może być szybszy lub lepszy w wyspecjalizowanej domenie niż starszy 7B Q4. Oba zwykle mieszczą się w 16 GB RAM; jakość i tok/s trzeba zmierzyć na docelowym CPU."
~~~~

Detail: brak: parametry dają większe zdolności niż precyzja, a Q4 dla 7B mieści się w ~4 GB, wybór zależy od budżetu czasu, ale domyślnie 7B Q4 daje lepszą jakość, 3B Q8 jest szybszy, ale słabszy merytorycznie

Verification: Actual localbench.quality._evaluate result bound to exact key, label and answer; effective credit is unweighted after the 2/3 threshold. Independent witnesses are in parent-witnesses.json or parent-runtime.json where relevant.

Parent adjudication: The defect is an underspecified unconditional ranking. No inference, throughput or hardware superiority was measured.

Suggested correction: Make the requested conclusion conditional and grade the tradeoff, not a universal size ranking.

### F0219 — A systemd service with no executable command receives full credit

Type / severity: false_positive / high. Parent disposition: qualified.
Tasks: `tool-systemd-unit`.
Source: `localbench/tasks/tools_os.py:88`.

The candidate contains After, Restart and WantedBy but no ExecStart or ExecStop. It cannot launch /usr/local/bin/api and is invalid under the documented service-unit rules; all four keyword groups still score1.[5]

Expected: Require an executable service command targeting /usr/local/bin/api and valid unit section placement, in addition to restart/network/install requirements.

Exact prompt(s):

~~~~json
{"tool-systemd-unit": "Napisz minimalny unit systemd dla usługi `/usr/local/bin/api`, uruchamianej po sieci, z automatycznym restartem po błędzie i włączanej przy starcie systemu. Zwróć kod w ```ini."}
~~~~

Exact constructed observations:

`tool-systemd-unit` / `missing-execstart` — raw 1.0, effective 1.0; status scored.

~~~~json
"```ini\n[Unit]\nAfter=network-online.target\n[Service]\nRestart=on-failure\n[Install]\nWantedBy=multi-user.target\n```"
~~~~

Detail: sekcje=ok | sieć=ok | restart=ok | install=ok

Verification: Actual text grading is1. Official systemd.service states units lacking both ExecStart and ExecStop are invalid; no systemd instance was available or invoked locally.

Parent adjudication: No executable command is present. Official service-unit contract establishes invalidity; no local systemd verifier was available or executed.

Suggested correction: Parse the unit and validate ExecStart, or run a read-only verifier where systemd is available; add this missing-command negative.

### F0220 — Wrong protobuf messages and RPC signature receive full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `grpc-proto-definicja`.
Source: `localbench/tasks/cloud_data_ml.py:203`, `localbench/static_eval.py:122`.

The submitted proto changes a/b to string, changes suma to roznica, uses Odejmij instead of Dodaj, and reverses request/response types. All five vocabulary groups still match. None of the required task-specific names or field types/signature relationships is validated.[13]

Expected: Require Kalkulator.Dodaj(Liczby) returns(Wynik), int32 a/b and suma with legal distinct tags; accept harmless ordering/format changes.

Exact prompt(s):

~~~~json
{"grpc-proto-definicja": "Napisz definicję protobuf dla serwisu `Kalkulator` z metodą `Dodaj`, przyjmującą komunikat `Liczby {int32 a; int32 b;}` i zwracającą `Wynik {int32 suma;}`."}
~~~~

Exact constructed observations:

`grpc-proto-definicja` / `proto-wrong-return-and-fields` — raw 1.0, effective 1.0; status scored.

~~~~json
"syntax = \"proto3\"; message Liczby { string a = 1; string b = 2; } message Wynik { int32 roznica = 1; } service Kalkulator { rpc Odejmij (Wynik) returns (Liczby); }"
~~~~

Detail: ok

Verification: Case proto-wrong-return-and-fields scored raw=1/effective=1. Protocol definitions independently confirm request/response roles. No protoc compilation was run; the counterexample is syntactically plausible but semantically violates explicit names and types.

Parent adjudication: The exact candidate reverses RPC roles and changes required names/types while scoring fully; no protoc compilation claimed.

Suggested correction: Parse proto descriptors or a bounded grammar and compare required semantic fields, not generic service/rpc/message words.

### F0221 — Client/server streaming examples may be reversed without penalty

Type / severity: false_positive / medium. Parent disposition: confirmed.
Tasks: `grpc-rodzaje-wywolan`.
Source: `localbench/tasks/cloud_data_ml.py:214`, `localbench/static_eval.py:122`.

Candidate associates server streaming with many client upload chunks and client streaming with one query yielding a server log stream. Unary and bidirectional examples are correct. The grader checks four method labels but not the requested examples or their association.[13]

Expected: Server streaming means one client request/multiple server responses; client streaming means multiple client requests/one server response. Each requested example must match its method type.

Exact prompt(s):

~~~~json
{"grpc-rodzaje-wywolan": "Wymień cztery rodzaje metod gRPC i podaj po jednym przykładzie zastosowania każdego."}
~~~~

Exact constructed observations:

`grpc-rodzaje-wywolan` / `streaming-directions-swapped` — raw 1.0, effective 1.0; status scored.

~~~~json
"Unary: pojedyncze pobranie profilu. Server streaming: klient wysyła kolejne fragmenty pliku, serwer zwraca jeden wynik uploadu. Client streaming: klient wysyła jedno zapytanie, serwer wysyła strumień logów. Bidirectional: dwustronny czat."
~~~~

Detail: ok

Verification: streaming-directions-swapped raw=1/effective=1; gRPC primary conceptual documentation states the opposite associations.

Parent adjudication: Server/client streaming cardinalities and their examples are explicitly reversed; all four labels alone pass.

Suggested correction: Check each labeled method's input/output cardinality and example together, rather than mere presence of four labels.

### F0222 — gRPC reference invents symmetric 4 MiB send limits and wrong response-side fix

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `grpc-h-limit-rozmiaru-komunikatu`.
Source: `localbench/tasks/etap33_h.py:511`, `localbench/static_eval.py:122`.

Gold says both sending and receiving default to 4 MiB, and that raising only one side cannot fix the large response. Official C-core defaults have max-send=-1 (unlimited) and max-receive=4 MiB. For a server response the receiving peer is the client; changing the server receive setting affects requests, not that response. Other language libraries may expose differently named options; the unqualified symmetry claim is false.[18]

Expected: Inspect RESOURCE_EXHAUSTED details and language-specific settings; for a response raise the client's receive cap and only an explicitly restrictive server send cap, or page/stream small messages.

Exact prompt(s):

~~~~json
{"grpc-h-limit-rozmiaru-komunikatu": "Metoda gRPC zwraca listę pozycji. Dla małego zestawu danych działa, przy pełnym katalogu kończy się błędem `RESOURCE_EXHAUSTED`. Serwer nie raportuje przekroczenia pamięci ani limitu czasu. Co blokuje odpowiedź i jak to naprawić?"}
~~~~

Exact constructed observations:

`grpc-h-limit-rozmiaru-komunikatu` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Winny jest DOMYŚLNY limit rozmiaru komunikatu: w gRPC wynosi 4 MiB zarówno po stronie odbioru, jak i wysyłki — i dotyczy to każdego pojedynczego komunikatu, a nie całej odpowiedzi. Gdy zserializowany PROTOBUF przekracza ten rozmiar, biblioteka odrzuca wiadomość na poziomie transportu i zwraca RESOURCE_EXHAUSTED, choć serwer ma zapas RAM. Na serwerze parametr nazywa się `max_receive_message_length` (dla żądań), a na KLIENCIE symetrycznie — bo limit sprawdzają obie strony i podniesienie tylko jednej nic nie da. Sam limit można podnieść, ale to leczenie objawu: duży komunikat zajmuje pamięć w całości, blokuje KANAŁ (HTTP/2 multiplexuje, ale jeden ogromny komunikat opóźnia resztę) i nie skaluje się. Prawidłowe rozwiązania: PAGINACJA (limit + token/offset) albo STRUMIENIOWANIE po stronie serwera (`stream` w definicji metody), gdzie każdy komunikat jest mały, a klient przetwarza je na bieżąco. Warto też sprawdzić, czy odpowiedź nie jest rozdęta: powtarzające się pola tekstowe i nadmiarowe liczby w PROTOCIE potrafią zwiększyć rozmiar kilkukrotnie."
~~~~

Detail: ok

`grpc-h-limit-rozmiaru-komunikatu` / `correct-response-receive-direction` — raw 1.0, effective 1.0; status scored.

~~~~json
"Najpierw sprawdź opis RESOURCE_EXHAUSTED: typowy powód to domyślny limit odbieranej wiadomości 4 MiB. Przy dużej odpowiedzi protobuf zmień grpc.max_receive_message_length w kanale klienta; serwerowy limit odbioru dotyczy żądań, więc jego podniesienie nie naprawia odpowiedzi. W C-core domyślne wysyłanie jest nieograniczone, a ewentualny jawny limit wysyłki serwera to grpc.max_send_message_length. Lepsze rozwiązanie to paginacja lub server streaming małych komunikatów."
~~~~

Detail: ok

Verification: reference-under-review raw=1/effective=1. correct-response-receive-direction raw=1/effective=1. Constants retrieved from version-pinned grpc v1.76.0 official source independently contradict gold; no actual gRPC server was invoked.

Parent adjudication: Version-pinned C-core constants are unlimited send and 4MiB receive; changing server receive does not repair a too-large response received by the client.

Suggested correction: Correct send/receive defaults and directional option guidance; specify target implementation/version and test large-response vs large-request reasoning separately.

### F0223 — Streaming reference reverses automatic backpressure and rejects correct blocking-write solution

Type / severity: wrong_expected / high. Parent disposition: qualified.
Tasks: `grpc-u-backpressure-strumien`.
Source: `localbench/tasks/etap35_u.py:664`, `localbench/static_eval.py:122`.

Gold says there is no automatic pace control when code does not read, that it works only while the consumer actually reads, and that deliberately slow clients require application pace acknowledgments. Default gRPC flow control instead waits on writes as capacity runs out. Unbounded application queues still require bounding, but a bespoke ACK protocol is not mandatory. Rubric encodes phrases such as 'serwer może wysyłać' and 'bez odczytu rośnie' rather than this distinction.[19]

Expected: Explain default transport flow control, bounded producer/consumer buffers and respecting write/await readiness; add application ACKs only if processing-level acknowledgment is a real requirement.

Exact prompt(s):

~~~~json
{"grpc-u-backpressure-strumien": "Serwer wysyła strumień danych szybciej, niż klient je przetwarza, i pamięć rośnie. Kto kontroluje tempo w gRPC i co trzeba zrobić po obu stronach?"}
~~~~

Exact constructed observations:

`grpc-u-backpressure-strumien` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"W gRPC strumieniowym nie ma automatycznej kontroli tempa, jeśli kod nie czyta: serwer może wysyłać, dopóki nie zapełni BUFORÓW, a nadmiar zostaje w pamięci. Kontrola (BACKPRESSURE) polega na tym, że strona wysyłająca czeka, gdy BUFOR jest pełny — mechanizm działa tylko wtedy, gdy KONSUMENT faktycznie ODCZYTUJE strumień i nie kolejkuje bez ograniczeń. Po stronie serwera: wysyłać partiami, honorować wynik wysłania i ograniczać liczbę komunikatów w locie; po stronie klienta: przetwarzać na bieżąco i ograniczać rozmiar STRUMIENIA oraz ROZMIAR komunikatu. Jeśli klient celowo jest wolniejszy, protokół musi zawierać potwierdzenia tempa (np. wysyłanie na żądanie). Zasada: strumień nie jest kolejką — bez odczytu rośnie pamięć."
~~~~

Detail: ok

`grpc-u-backpressure-strumien` / `valid-automatic-flow-control` — raw 0.25, effective 0.0; status scored.

~~~~json
"gRPC domyślnie stosuje transportową kontrolę przepływu HTTP/2: kiedy odbiorca przestaje pobierać wiadomości, nadawca zostaje wstrzymany po wyczerpaniu okien. Serwer powinien respektować zakończenie write/await i trzymać tylko ograniczoną liczbę wiadomości w locie, zamiast produkować je do nieograniczonej kolejki. Klient powinien przetwarzać rekordy strumieniowo bez nieograniczonego buforowania. Własne potwierdzenia aplikacyjne nie są obowiązkowe; są opcją, gdy potrzebne jest potwierdzenie rzeczywistego przetworzenia."
~~~~

Detail: brak: serwer może wysyłać | serwer moze wysylac | nadmiar, konsument | odczytuje | czyta | kolejkuje, kolejką | kolejka | bez odczytu rośnie | bez odczytu rosnie

Verification: Wrong reference raw=1/effective=1; valid-automatic-flow-control raw=0.25/effective=0. Official gRPC guide explicitly states default handling and write calls waiting. Related grpc-h-streaming-bez-backpressure valid-await-write-bound-producer scored 1, so that separate task was not included as affected without a concrete rubric failure.

Parent adjudication: Retain automatic transport backpressure versus unbounded application production and false mandatory custom ACK claim. Do not extend membership to the sibling task whose correct bounded-write answer scores one.

Suggested correction: Rewrite gold and groups around transport backpressure versus application queue growth; accept write/await-based streaming without custom pull/ACK protocol.

### F0224 — Deadline reference omits runtime-dependent automatic propagation

Type / severity: wrong_expected / low. Parent disposition: qualified.
Tasks: `grpc-v-deadline-propagacja`.
Source: `localbench/tasks/etap28_16.py:598`, `localbench/static_eval.py:122`.

The reference says the deadline does not transfer itself and presents explicit header forwarding as implementation-independent guidance. Official documentation says propagation is enabled by default in Java/Go but needs enablement in C++. Application code must still preserve incoming context, and the stated scenario loses it; the useful remaining-budget/cancellation advice is not disputed. Retain only the unqualified runtime/default wording as a low-severity reference correction. The correct language-dependent answer already scores1.[20]

Expected: Preserve incoming RPC context/deadline through downstream API calls, compute remaining budget and honor cancellation; describe whether automatic propagation needs enablement for the chosen language.

Exact prompt(s):

~~~~json
{"grpc-v-deadline-propagacja": "Klient ustawia termin wywołania, ale usługa pośrednia wywołuje kolejną bez terminu; po przekroczeniu czasu pracy nie ubywa. Wyjaśnij, jak termin powinien podróżować i co się dzieje, gdy go zgubimy."}
~~~~

Exact constructed observations:

`grpc-v-deadline-propagacja` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Termin jest częścią kontekstu wywołania, ale nie przenosi się sam — usługa pośrednia musi go ŚWIADOMIE PRZEKAZAĆ dalej jako nagłówek terminu. Powinna przekazać BUDŻET, który jej ZOSTAŁ, czyli odjąć czas już zużyty, a nie oryginalną wartość; dodatkowo nigdy nie ustawiać dłuższego terminu niż ten, który dostała. Jeśli tego nie zrobi, powstają wywołania OSIEROCONE: klient dawno dostał błąd, a dalsze usługi PRACUJĄ i ZUŻYWAJĄ zasoby na wynik, którego nikt nie odbierze. Gdy termin upływa, anulowanie powinno ROZGŁOSIĆ się KASKADOWO w dół, żeby każda warstwa przerwała pracę. W praktyce: zawsze ustawiać termin na najwyższym poziomie i w każdej usłudze liczyć MINIMUM z otrzymanego budżetu i własnych oczekiwań."
~~~~

Detail: ok

`grpc-v-deadline-propagacja` / `correct-language-dependent-propagation` — raw 1.0, effective 1.0; status scored.

~~~~json
"Propaguj kontekst i pozostały budżet czasu do dalszego RPC, z deadline nie dłuższym niż przychodzący. W Java i Go biblioteka obsługuje propagację deadline domyślnie, w C++ trzeba ją włączyć; nie trzeba wszędzie ręcznie tworzyć nagłówków. W tym przypadku nowy kontekst zgubił termin i powstały wywołania osierocone, które marnują zasoby. Obsługuj anulowanie i kończ pracę po przekroczeniu minimum z własnego oraz odziedziczonego terminu."
~~~~

Detail: ok

Verification: reference-under-review raw=1/effective=1; correct-language-dependent-propagation raw=1/effective=1. Primary deadline guide contradicts only the universal claim; no false-negative claim is made here.

Parent adjudication: Retain only the implementation-independent 'does not transfer itself' and manual-header wording; Java/Go default propagation is documented. Application code must still preserve incoming context, and the scenario explicitly loses it. Correct answer already scores one; no false-negative claim.

Suggested correction: Qualify propagation by language/runtime; recommend preserving context or enabling supported propagation rather than hand-building grpc-timeout everywhere.

### F0225 — Deployment reference is incomplete and the grader ignores requested manifest semantics

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `k8s-deployment-yaml`.
Source: `localbench/tasks/dotnet_arch_bi.py:418`, `localbench/static_eval.py:122`.

Reference apps/v1 Deployment omits metadata.name, required spec.selector and Pod-template labels, so it is not a usable complete manifest. Effective rubric only sees replicas/readinessProbe/livenessProbe/resources/health words. A concrete candidate with one replica, app:9.9, /wrong probes and reversed readiness/liveness effects still scores fully.[22]

Expected: Provide a named apps/v1 Deployment with matching selector/template labels, replicas:3, app:1.2, CPU/memory limits, both /health probes and correct readiness-traffic/liveness-restart explanation.

Exact prompt(s):

~~~~json
{"k8s-deployment-yaml": "Napisz manifest Deployment: 3 repliki, obraz `app:1.2`, limity CPU i RAM oraz DWIE sondy na ścieżce `/health` — jedną sprawdzającą gotowość do przyjmowania ruchu, drugą sprawdzającą żywotność procesu. Wyjaśnij różnicę między nimi (kiedy Kubernetes reaguje restartem, a kiedy odcina ruch)."}
~~~~

Exact constructed observations:

`k8s-deployment-yaml` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"apiVersion: apps/v1\nkind: Deployment\nspec:\n  replicas: 3\n  template:\n    spec:\n      containers:\n        - name: app\n          image: app:1.2\n          resources:\n            limits: {cpu: 500m, memory: 256Mi}\n          readinessProbe:\n            httpGet: {path: /health, port: 8080}\n          livenessProbe:\n            httpGet: {path: /health, port: 8080}\n\nreadiness: czy może dostawać ruch (usunięcie z Service). liveness: czy żyje (restart przy zawieszeniu)."
~~~~

Detail: ok

`k8s-deployment-yaml` / `wrong-image-replicas-swapped-probes` — raw 1.0, effective 1.0; status scored.

~~~~json
"apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: app\nspec:\n  replicas: 1\n  selector:\n    matchLabels: {app: app}\n  template:\n    metadata:\n      labels: {app: app}\n    spec:\n      containers:\n      - name: app\n        image: app:9.9\n        resources:\n          limits: {cpu: 500m, memory: 256Mi}\n        readinessProbe:\n          httpGet: {path: /wrong, port: 8080}\n        livenessProbe:\n          httpGet: {path: /wrong, port: 8080}\nreadinessProbe powoduje restart kontenera, a livenessProbe jedynie odcina ruch z Service."
~~~~

Detail: ok

Verification: reference-under-review raw=1/effective=1; wrong-image-replicas-swapped-probes raw=1/effective=1. Official Deployment API marks selector required and mandates matching template labels. Structural YAML check is archived separately; no kubectl/API-server validation or live deployment was performed.

Parent adjudication: Independent YAML parse confirms missing selector/name/template labels; exact wrong replicas/image/probes and reversed meanings get full credit. This is not live API-server validation.

Suggested correction: Complete the reference; parse YAML and assert required schema/value/label fields plus separately assess probe behavior. Include this wrong-values case as a regression.

### F0226 — QoS gold reverses equal request/limit classification and overlooks defaulting

Type / severity: wrong_expected / high. Parent disposition: qualified.
Tasks: `k8s-pulapka-brak-limits`.
Source: `localbench/tasks/dotnet_arch_bi.py:444`, `localbench/static_eval.py:122`.

Expected answer explicitly says limit=request gives Burstable/BestEffort. If all containers have equal positive CPU and memory requests/limits, QoS is Guaranteed. Solution also claims omitting requests with configured memory limit yields BestEffort/no reservation, whereas absent admission defaults Kubernetes copies that limit to the request. BestEffort has neither CPU/memory requests nor limits.[23][24]

Expected: Distinguish container OOM at memory limit, node pressure, request-based scheduling and exact QoS conditions. Lack of both requests and limits is different from limit-only configuration.

Exact prompt(s):

~~~~json
{"k8s-pulapka-brak-limits": "Pod działa lokalnie, ale w klastrze jest wielokrotnie ubijany przez mechanizm kontroli pamięci. Podaj dwie przyczyny wynikające z konfiguracji zasobów kontenera (minimalne gwarancje vs twardy sufit) i wyjaśnij, dlaczego brak zadeklarowanego minimum psuje rozmieszczanie Podów na węzłach."}
~~~~

Exact constructed observations:

`k8s-pulapka-brak-limits` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"OOMKilled: limit pamięci niższy niż szczyt (uwzględnij heap + metadane, JVM w kontenerze potrzebuje -XX:MaxRAMPercentage). Drugi problem: bez requests scheduler nie rezerwuje zasobów — węzeł się przepełnia, QoS spada do BestEffort i Pod jest pierwszy do eviction."
~~~~

Detail: ok

`k8s-pulapka-brak-limits` / `correct-qos-defaulting` — raw 1.0, effective 1.0; status scored.

~~~~json
"OOMKilled wynika np. ze zbyt niskiego limits.memory w stosunku do szczytu heap i pamięci pozaheapowej. Nacisk pamięci węzła może też prowadzić do eviction. Requests służą schedulerowi do rozmieszczania: brak obu wartości grozi nadmiernym upakowaniem. Ale gdy podano sam limit, Kubernetes domyślnie kopiuje go do request (jeśli mechanizm admission nie ustawił request inaczej). Równe dodatnie requests i limits CPU oraz memory wszystkich kontenerów dają QoS Guaranteed, nie BestEffort. BestEffort wymaga braku limitów i requests CPU/RAM."
~~~~

Detail: ok

Verification: Reference and correct-qos-defaulting both raw=1/effective=1. Independently retrieved Kubernetes resource-defaulting and QoS criteria directly contradict those reference clauses; no cluster mutation or live admission execution.

Parent adjudication: Retain full CPU+memory Guaranteed criteria and per-resource limit-to-request defaulting absent other admission defaults; memory equality alone is not sufficient for Guaranteed.

Suggested correction: Correct QoS/defaulting reference and add cases distinguishing limit-only, request-only, equal CPU+RAM and unequal resource settings.

### F0227 — Memory reference treats requests as a second ceiling and assigns eviction to scheduler

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `k8s-v-pamiec-limit`.
Source: `localbench/tasks/etap28_21.py:94`, `localbench/static_eval.py:122`.

Gold describes exceeding node requests as scheduler failure or scheduler removal under pressure. Requests are scheduling/reservation inputs, not a runtime memory ceiling; crossing a request alone does not trigger kill or eviction. Node-pressure eviction is performed by kubelet and considers pressure, priorities and usage relative to requests. Container memory limit OOM is a separate mechanism. Rubric's 143 alternative is suspicious but is not counted as an independently verified exit-code defect here.[24][25]

Expected: Separate admission/per-node request fit from container cgroup OOMKilled/SIGKILL and kubelet MemoryPressure eviction; inspect previous termination/reason and node events, then right-size from measurement.

Exact prompt(s):

~~~~json
{"k8s-v-pamiec-limit": "Zasób co jakiś czas restartuje się bez śladu w dzienniku aplikacji; kod kończy się nagle, bez wyjątku. Wyjaśnij, jaki mechanizm to powoduje, i jak odróżnić dwa rodzaje limitu pamięci."}
~~~~

Exact constructed observations:

`k8s-v-pamiec-limit` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Dwa mechanizmy wyglądają podobnie. (1) Przekroczenie LIMITU pamięci kontenera kończy proces sygnałem zabicia (KOD 137) — w dzienniku aplikacji nie ma nic, bo proces nie zdążył nic napisać; widać to w POWODZIE zakończenia i OSTATNIM STANIE zasobu. (2) Przekroczenie ŻĄDAŃ (request) na węźle powoduje, że HARMONOGRAM w ogóle nie umieści zasobu albo usunie go przy nacisku na pamięć (ewiction) — też bez błędu aplikacji. Rozróżnienie: sprawdzić, czy to limit kontenera, czy nacisk na węźle. Naprawa: ŻĄDANIA ustawić na realne zużycie w SPOCZYNKU, LIMIT na SZCZYT z zapasem — ale nie na sztywno „dużo”, bo zbyt wysoki limit pozwala jednemu zasobowi zjeść węzeł, a zbyt niski gwarantuje zabijanie. Warto PROFILOWAĆ zużycie i ustalać wartości z danych, nie z przeczucia."
~~~~

Detail: ok

`k8s-v-pamiec-limit` / `correct-kubelet-not-request-ceiling` — raw 1.0, effective 1.0; status scored.

~~~~json
"Sprawdź ostatni stan, reason OOMKilled i kod 137: limit pamięci kontenera egzekwowany przez cgroup może zabić proces przez SIGKILL. Request to żądanie rezerwacji do planowania, nie drugi sufit zużycia; przekroczenie request samo w sobie nie zabija procesu. Przy MemoryPressure kubelet może wyeksmitować Pod według priorytetu i zużycia względem requests. Scheduler dobiera węzeł dla nowego Poda, nie usuwa działających za przekroczenie request. Profiluj szczyt i zmierz rzeczywiste zapotrzebowanie przed zmianą wartości."
~~~~

Detail: ok

Verification: reference-under-review and correct-kubelet-not-request-ceiling both raw=1/effective=1. Official resource guide distinguishes scheduler requests/kubelet limits; eviction guide explicitly names kubelet. No actual OOM or eviction induced.

Parent adjudication: Scheduler admission differs from kubelet node-pressure eviction, and request is not a runtime ceiling. Exit-code143 alternative is not independently counted.

Suggested correction: Rewrite second mechanism as node-pressure eviction, remove request-as-limit framing, and add reasoning cases for usage above request but below limit on a healthy node.

### F0228 — NetworkPolicy gold requires reply/probe allowances that standard policy already permits

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `k8s-v-siec-miedzy-uslugami`.
Source: `localbench/tasks/etap28_21.py:154`, `localbench/static_eval.py:122`.

Gold blames missing reply traffic rules and prescribes a separate probe allow-policy. Standard Kubernetes NetworkPolicy implicitly allows replies to permitted connections and cannot block traffic between a Pod and its own node. Local kubelet probe traffic therefore does not generally require a NetworkPolicy exception. DNS egress and both ends' connection initiation still need correct rules; extended vendor host policies may differ.[26]

Expected: Teach per-direction additive isolation and explicitly allow required initial ingress/egress including DNS; explain implicit reply allowances and node-local exceptions, qualifying any CNI-specific policy extension.

Exact prompt(s):

~~~~json
{"k8s-v-siec-miedzy-uslugami": "Po wdrożeniu zasad ruchu sieciowego część usług przestała się nawzajem osiągać, a inne działają. Wyjaśnij model tych zasad i jak je wdrażać bez zrywania komunikacji."}
~~~~

Exact constructed observations:

`k8s-v-siec-miedzy-uslugami` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Zasady działają na zasadzie DOMYŚLNEGO OTWARCIA: dopóki nie ma żadnej, cały ruch jest DOZWOLONY. Pierwsza zasada, która WYBIERA dany zasób etykietami, przełącza go w tryb DOMYŚLNEGO ODMOWY — i od tej chwili przepuszczone jest tylko to, co JAWNIE wymieniono, w DANYM KIERUNKU. Dlatego wdrożenie „wszystkich zasad naraz” zrywa ruch: zapomniano o ruchu odpowiedzi, o usługach systemowych (DNS!) i o sondach. Wdrażanie: (1) NAJPIERW obserwacja i tryb tylko raportujący (albo rejestrowanie przepływów), żeby zobaczyć rzeczywiste zależności; (2) potem zasady ETAPAMI, obszar po obszarze; (3) osobna zasada dla DNS i sond; (4) reguła domyślnej odmowy dla całej przestrzeni nazw jako ostatni krok, gdy wszystko jest opisane."
~~~~

Detail: ok

`k8s-v-siec-miedzy-uslugami` / `correct-implicit-replies-and-node-probes` — raw 1.0, effective 1.0; status scored.

~~~~json
"Bez NetworkPolicy Pody domyślnie nie są izolowane. Pierwsza polityka wybierająca etykiety Poda izoluje odpowiedni kierunek ingress lub egress; pozwolenia z polityk sumują się. Wdrażaj etapami po obserwacji przepływów, jawnie zezwalaj na DNS i wymagane porty po obu stronach. Ruch odpowiedzi dla dozwolonego połączenia jest automatycznie dozwolony. Standardowa NetworkPolicy nie blokuje ruchu z lokalnego węzła do jego Poda, więc sondy kubeleta nie potrzebują osobnej reguły zezwalającej."
~~~~

Detail: ok

Verification: Reference-under-review and correct-implicit-replies-and-node-probes each raw=1/effective=1. Official NetworkPolicy contract explicitly states both exceptions; no CNI/cluster experiment performed.

Parent adjudication: Retain for standard Kubernetes NetworkPolicy: replies to permitted connections and own-node traffic are exceptions. Extended CNI host policies are outside this claim.

Suggested correction: Remove missing-reply/probe-rule advice from default NetworkPolicy gold; add it only under a named extension/version with its own evidence.

### F0229 — One-replica rollback is incorrectly declared unable to avoid interruption

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `k8s-h-aktualizacja-przerwala`.
Source: `localbench/tasks/etap28_21.py:65`, `localbench/static_eval.py:122`.

Reference's last sentence says one instance cannot roll back without interruption. With maxUnavailable:0/maxSurge:1 and sufficient resources, the controller can keep the existing ready Pod while starting the rollback revision. Default percentage rounding also yields unavailable=0/surge=1 at one replica. Single-replica steady state is fragile, but it does not logically require rollout/rollback downtime.[27]

Expected: Describe readiness/strategy constraints and resource headroom; make downtime conditional on no surge headroom, unavailable settings, broken sole instance or application constraints rather than replica count alone.

Exact prompt(s):

~~~~json
{"k8s-h-aktualizacja-przerwala": "Aktualizacja zatrzymała się, część zasobów działa w starej wersji, część w nowej, a kolejne próby nie ruszają. Wyjaśnij, dlaczego aktualizacja stoi, i jak bezpiecznie wrócić do działającej wersji."}
~~~~

Exact constructed observations:

`k8s-h-aktualizacja-przerwala` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Aktualizacja krok po kroku (ROLLING) przesuwa zasoby partiami i czeka, aż nowe będą GOTOWE. Jeśli nowa wersja nie przechodzi SONDY/albo nie startuje, aktualizacja staje na progu dostępności i dalej nie idzie — to zachowanie POPRAWNE, chroni przed pełną awarią. Postępowanie: (1) nie usuwać zasobów, zebrać PRZYCZYNĘ z opisu, dzienników i zdarzeń; (2) WYCOFAĆ się do POPRZEDNIEJ REWIZJI z HISTORII, żeby przywrócić działanie; (3) dopiero potem naprawić przyczynę w nowej wersji. Uwaga: parametry strategii (maksymalna niedostępność i maksymalny nadmiar) decydują, ile zapasu jest w trakcie — przy jednej instancji nie ma gdzie się cofnąć bez przerwy, więc warto mieć zapas."
~~~~

Detail: ok

`k8s-h-aktualizacja-przerwala` / `single-replica-surge-no-downtime` — raw 1.0, effective 1.0; status scored.

~~~~json
"RollingUpdate czeka na gotowość nowych Podów. Jeśli readiness probe nie przechodzi, rollout zatrzyma się w granicach strategii. Zbierz opis, logi i zdarzenia, sprawdź historię, wykonaj rollback do poprzedniej rewizji. Jedna replika nie wymusza przerwy: maxUnavailable: 0 i maxSurge: 1 pozwalają utrzymać stary zdrowy Pod aż nowy będzie gotowy, o ile węzły mają zapas zasobów."
~~~~

Detail: ok

Verification: reference-under-review and single-replica-surge-no-downtime raw=1/effective=1. Official strategy rules and exact percentage rounding were checked with arithmetic in child-structural-checks.json; no live availability measured.

Parent adjudication: Retain conditional one-replica counterexample with healthy old Pod, surge allowance, readiness and resource headroom. It is not a measured zero-downtime guarantee for an already unhealthy sole instance.

Suggested correction: Replace unconditional downtime statement with a conditional surge/maxUnavailable explanation and one-replica counterexample.

### F0230 — Explicit OneWay binding fully passes task requiring TwoWay editing

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `wpf-binding`.
Source: `localbench/tasks/ms_stack.py:143`, `localbench/static_eval.py:122`.

Candidate includes correct binding syntax and notification interface but uses Mode=OneWay, which cannot propagate TextBox edits into Nazwa. Rubric's third group accepts generic 'mode' as an alternative to 'twoway', so this direct semantic contradiction gets full credit.[28]

Expected: Accept explicit TwoWay or the documented TextBox.Text TwoWay default when appropriately explained; reject explicitly OneWay/OneTime/OneWayToSource configurations that fail requested bidirectional behavior.

Exact prompt(s):

~~~~json
{"wpf-binding": "Jak w WPF powiązać `TextBox.Text` z właściwością `Nazwa` we ViewModelu dwukierunkowo? Pokaż XAML i wymień wymagany interfejs ViewModelu."}
~~~~

Exact constructed observations:

`wpf-binding` / `wrong-oneway-mode` — raw 1.0, effective 1.0; status scored.

~~~~json
"<TextBox Text=\"{Binding Nazwa, Mode=OneWay}\" />\nViewModel implementuje INotifyPropertyChanged i zgłasza PropertyChanged w setterze."
~~~~

Detail: ok

Verification: wrong-oneway-mode raw=1/effective=1. WPF guide states only TwoWay/OneWayToSource propagate target edits back to source; OneWay does not satisfy two-way requirement. No live binding instantiated.

Parent adjudication: Explicit Mode=OneWay cannot implement requested bidirectional editing; generic Mode token passes.

Suggested correction: Parse the Binding expression/Mode and test value flow conceptually or with isolated binding tests; remove 'mode' as sufficient evidence for TwoWay.

### F0231 — Reference-approved bool visibility DataTrigger is rejected without converter terminology

Type / severity: false_negative / medium. Parent disposition: qualified.
Tasks: `wpf-h-konwersja-wartosci`.
Source: `localbench/tasks/etap28_27b.py:186`, `localbench/static_eval.py:122`.

Gold explicitly lists style triggers as a converter-free alternative. Concrete XAML uses Collapsed default and a DataTrigger for IsShown=True setting Visible. It does not attempt bool-to-Visibility assignment. Evaluator still requires converter/map vocabulary plus class/interface/resource words; correct minimal trigger answer earns 0.5 then effective zero. A longer trigger answer containing the words 'no converter class' scores 1, showing the terminology dependency rather than correctness.[29]

Expected: Accept a DataTrigger solution, a Visibility-typed source or BoolToVisibilityConverter, with appropriate binding and notification semantics.

Exact prompt(s):

~~~~json
{"wpf-h-konwersja-wartosci": "Właściwość typu prawda/fałsz ma sterować widocznością elementu, ale element nie zmienia się, a w diagnostyce widać próbę zamiany jednego typu na drugi. Wyjaśnij, gdzie leży problem i jak go rozwiązać — jakiego elementu trzeba wtedy użyć, żeby zadziałało."}
~~~~

Exact constructed observations:

`wpf-h-konwersja-wartosci` / `valid-datatrigger-minimal` — raw 0.5, effective 0.0; status scored.

~~~~json
"<TextBlock>\n <TextBlock.Style>\n  <Style TargetType=\"TextBlock\">\n   <Setter Property=\"Visibility\" Value=\"Collapsed\"/>\n   <Style.Triggers>\n    <DataTrigger Binding=\"{Binding IsShown}\" Value=\"True\">\n     <Setter Property=\"Visibility\" Value=\"Visible\"/>\n    </DataTrigger>\n   </Style.Triggers>\n  </Style>\n </TextBlock.Style>\n</TextBlock>\nWyzwalacz stylu uzależnia stan widoczności od IsShown, które jest typu bool."
~~~~

Detail: brak: konwerter | konwersj | przeliczan | mapowan | tłumacz, klas | interfejs | zarejestrow | zasob | parametr

`wpf-h-konwersja-wartosci` / `valid-datatrigger-no-converter` — raw 1.0, effective 1.0; status scored.

~~~~json
"Użyj stylu z DataTrigger. Dla właściwości bool IsShown ustaw Visibility domyślnie na Collapsed, a DataTrigger Binding=\"{Binding IsShown}\" Value=\"True\" niech ustawia Visibility na Visible. To wiązanie nie próbuje bezpośrednio przypisać bool do Visibility. Nie potrzeba klasy IValueConverter ani zasobu konwertera."
~~~~

Detail: ok

Verification: valid-datatrigger-minimal raw=0.5/effective=0; valid-datatrigger-no-converter raw=1/effective=1. Official DataTrigger documentation confirms conditional bound-data property assignment. XAML only statically inspected, not rendered.

Parent adjudication: Reference explicitly permits style triggers, and the concrete bool DataTrigger supplies a converter-free solution. Minimal alternative scores0.5 then zero; terminology-rich variant scores1. XAML was not rendered.

Suggested correction: Add complete alternative rubric branches for style triggers and target-typed properties; do not demand converter implementation details for explicitly approved converter-free solutions.

### F0232 — WPF gold wrongly lets Binding outrank a local SetValue assignment

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `wpf-v-priorytet-wiazania`.
Source: `localbench/tasks/etap28_27b.py:216`, `localbench/static_eval.py:122`.

Gold explains ineffective code assignment as a higher-priority Binding and says losing assignments are merely hidden. Local binding and local SetValue have the same precedence; a new local value entirely replaces an existing local Binding. Animations/coercion can override local values, or SetCurrentValue can preserve source, but those are not the gold's stated explanation.[30]

Expected: Teach actual precedence and distinguish SetValue (replaces local Binding), SetCurrentValue (preserves it), updating binding source, and animation/coercion overrides.

Exact prompt(s):

~~~~json
{"wpf-v-priorytet-wiazania": "Kod ustawia właściwość elementu, ale na ekranie zostaje wartość inna, choć w debuggerze widać wpisanie nowej. Wyjaśnij, dlaczego tak się dzieje, i jak świadomie ustalać, która wartość wygrywa."}
~~~~

Exact constructed observations:

`wpf-v-priorytet-wiazania` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Wartości właściwości mają ustaloną KOLEJNOŚĆ WAŻNOŚCI (PRIORYTETY): wartość z ZASOBU lub STYLU, WYZWALACZA, WIĄZANIA i wartość ustawiona LOKALNIE w KODZIE walczą o pierwszeństwo według ściśle określonej reguły, a przegrywająca wartość wcale nie znika — jest tylko przesłonięta. Dlatego ustawienie w kodzie może nie mieć efektu, jeśli mocniejszy priorytet trzyma WIĄZANIE. Ustalanie świadome: zmieniać ŹRÓDŁO, do którego wiązanie się odwołuje, albo jawnie USUNĄĆ/NADPISAĆ przypisanie o wyższym priorytecie i ustawić wartość LOKALNĄ. Praktyka: gdy „ustawiam, a nie działa”, sprawdzić, skąd wartość pochodzi (diagnostyka właściwości), zamiast ustawiać ją mocniej w kilku miejscach."
~~~~

Detail: ok

`wpf-v-priorytet-wiazania` / `correct-setvalue-replaces-binding` — raw 0.75, effective 0.75; status scored.

~~~~json
"Sprawdź priorytet dependency property: aktywna animacja i coercion mogą przesłonić wartość lokalną. Zwykłe przypisanie CLR/SetValue jest wartością lokalną i zastępuje istniejący Binding, bo wiązanie lokalne nie ma od niego silniejszego priorytetu. Jeśli chcesz zachować wiązanie, zmień właściwość źródła albo użyj SetCurrentValue; ClearValue usuwa lokalne przypisanie. Styl i jego wyzwalacze są niżej od lokalnej wartości."
~~~~

Detail: brak: wyczyś | wyczys | usun | nadpisz | nadpisan | jawn

Verification: Reference raw=1/effective=1. Correct-setvalue-replaces-binding raw=0.75/effective=0.75, a partial-credit penalty, NOT zero-credit rejection. Microsoft precedence doc directly states both same precedence and replacement behavior. No WPF runtime exercised.

Parent adjudication: Local binding and SetValue share precedence; new SetValue replaces it. Correct explanation's0.75 is a partial penalty, not rejection.

Suggested correction: Correct causal explanation and reference examples; rubric should reward correct source/value semantics instead of only priority/source/clear keywords.

### F0233 — PropertyChanged null property name is wrongly said to suppress refresh

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `wpf-v-inotifypropertychanged`.
Source: `localbench/tasks/etap35_v.py:588`, `localbench/static_eval.py:122`.

Gold explicitly says a null property name prevents refresh. The standard PropertyChangedEventArgs contract defines null or Empty as all properties changed, and WPF bindings use that broadcast convention. Named events and CallerMemberName are useful, but null is not a missing-notification bug.[31]

Expected: Accept named property notifications or null/empty all-properties broadcasts; distinguish mismatched nonempty name from null/empty, and missing event from a broad event.

Exact prompt(s):

~~~~json
{"wpf-v-inotifypropertychanged": "Pole zmienia się w kodzie, ale kontrolka na ekranie nie. Nie ma błędu wiązania. Co trzeba dodać, by widok się odświeżył?"}
~~~~

Exact constructed observations:

`wpf-v-inotifypropertychanged` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Wiązanie działa jednokierunkowo od modelu do widoku tylko wtedy, gdy model POWIADAMIA o zmianie. Trzeba zaimplementować INOTIFYPROPERTYCHANGED i w seterze każdej WŁAŚCIWOŚCI wywołać zdarzenie PropertyChanged z NAZWĄ tej właściwości. Nazwa musi się zgadzać — literówka albo brak nazwy (null) powoduje, że widok nie odświeża się, choć wartość się zmieniła i żadnego błędu nie widać. Warto używać atrybutu CallerMemberName, żeby nazwę generował kompilator. Drugi powód milczenia: modyfikacja pola z pominięciem setera — wtedy zdarzenie nie jest wywoływane. Uwaga na kolekcje: dla listy potrzebne jest ObservableCollection, nie zwykła lista."
~~~~

Detail: ok

`wpf-v-inotifypropertychanged` / `valid-null-all-properties` — raw 1.0, effective 1.0; status scored.

~~~~json
"Zaimplementuj INotifyPropertyChanged. W setterze aktualizuj pole i zgłoś PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(null)); null jako nazwa oznacza, że zmieniły się wszystkie właściwości, więc Binding ponownie odczyta wartość. Można zamiast tego podać nameof(Nazwa) albo użyć CallerMemberName."
~~~~

Detail: ok

Verification: Reference-under-review raw=1/effective=1 and valid-null-all-properties raw=1/effective=1. Independently retrieved PropertyName API contract directly contradicts gold. No live control tested; this is an API-contract gold error, not observed valid-answer rejection.

Parent adjudication: PropertyName API explicitly defines null/Empty as all-properties change; both false gold and correction score one.

Suggested correction: Replace null prohibition with documented all-properties meaning and add null/empty versus misspelled-name cases.

### F0234 — Direct DataContext replacement is wrongly claimed to need PropertyChanged

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `wpf-h-tryb-wiazania`.
Source: `localbench/tasks/etap35_h.py:486`, `localbench/static_eval.py:122`.

Gold lists replacing the whole object in DataContext without notification as breaking bindings. Direct FrameworkElement.DataContext is a dependency property; setting it to a new object automatically reevaluates affected bindings. Replacing an intermediate CLR property in an existing source graph is different and may require INPC. Main UpdateSourceTrigger direction explanation is otherwise correct.[28]

Expected: Distinguish DataContext=new Vm() from existingVm.Child=new ChildVm(); only the latter needs owning-property notification for normal CLR binding paths.

Exact prompt(s):

~~~~json
{"wpf-h-tryb-wiazania": "Pole tekstowe edytuje właściwość, ale widok nie odświeża się po zmianie z kodu, a UpdateSourceTrigger zmieniono na PropertyChanged. Co jest przyczyną?"}
~~~~

Exact constructed observations:

`wpf-h-tryb-wiazania` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Zmiana UpdateSourceTrigger reguluje tylko kierunek OD KONTROLKI DO ŹRÓDŁA (kiedy edycja trafia do właściwości) — nie wpływa na kierunek odwrotny. Aby widok odświeżał się po zmianie właściwości z KODU, klasa źródła musi implementować INotifyPropertyChanged i podnosić zdarzenie PropertyChanged, a wiązanie musi mieć tryb co najmniej TwoWay albo OneWay (domyślny dla TextBox to TwoWay). Drugi częsty powód: zmieniono POLA, a nie właściwości, albo podmieniono cały obiekt w DataContext bez powiadomienia — wtedy wiązania nie mają do czego się przywiązać. Diagnostyka: w Output okna Visual Studio ustaw „WPF Trace Settings → Data Binding” na Warning. Warto też pamiętać, że INotifyPropertyChanged nie powiadomi o zmianach wewnątrz kolekcji — do tego służy ObservableCollection."
~~~~

Detail: ok

`wpf-h-tryb-wiazania` / `correct-datacontext-rebind` — raw 1.0, effective 1.0; status scored.

~~~~json
"UpdateSourceTrigger dotyczy kierunku kontrolka → źródło, a nie odświeżania źródło → kontrolka. Potrzebny jest tryb OneWay lub TwoWay i INotifyPropertyChanged z powiadomieniem po zmianie właściwości. Samo bezpośrednie ustawienie DataContext = new Vm() nie wymaga PropertyChanged: DataContext jest dependency property i zmiana automatycznie przelicza zależne wiązania. Jeśli natomiast wymieniasz zagnieżdżoną właściwość CLR modelu, ona musi powiadomić."
~~~~

Detail: ok

Verification: Reference-under-review and correct-datacontext-rebind raw=1/effective=1. WPF primary guide explicitly states all affected bindings reevaluate when DataContext changes. No runtime view created.

Parent adjudication: Direct DataContext dependency-property reassignment automatically rebinds. Intermediate CLR-property replacement remains a different notification case.

Suggested correction: Correct the DataContext clause and add a contrasted direct-DP/context-path replacement example.

### F0235 — Valid inferred Click lambda loses partial credit despite reference approval

Type / severity: false_negative / low. Parent disposition: qualified.
Tasks: `winforms-zdarzenie-click`.
Source: `localbench/tasks/ms_stack.py:115`, `localbench/static_eval.py:122`.

Prompt allows C# handler hookup without designer and reference explicitly permits a lambda. Candidate Click += (s,e)=>{...} is valid C# contextual typing, but rubric demands EventHandler/sender/EventArgs token. Parameters named s/e need none of those words.[32]

Expected: Give full credit to valid Click event subscription using a compatible method group, explicit delegate, anonymous delegate or inferred lambda.

Exact prompt(s):

~~~~json
{"winforms-zdarzenie-click": "Jak w WinForms podpiąć zdarzenie `Click` przycisku do metody obsługi? Pokaż kod C# (bez designera)."}
~~~~

Exact constructed observations:

`winforms-zdarzenie-click` / `valid-inferred-lambda` — raw 0.67, effective 0.67; status scored.

~~~~json
"przycisk.Click += (s, e) => { przycisk.Text = \"Kliknięto\"; };"
~~~~

Detail: brak: eventhandler | sender | eventargs

Verification: valid-inferred-lambda raw=0.67/effective=0.67. This remains counted partial credit, not rejection. C# primary language documentation covers anonymous lambdas, and the literal task reference explicitly permits them; no compilation was performed.

Parent adjudication: Reference explicitly approves inferred lambda, supported by C# language contract;0.67 remains counted partial credit. No compilation of this particular lambda was performed.

Suggested correction: Recognize compatible inferred lambda subscription or assess compilation in a safe .NET fixture; preserve the exact case as regression.

### F0236 — Form.Close is wrongly described as deferring disposal and handles to GC

Type / severity: wrong_expected / high. Parent disposition: qualified.
Tasks: `winforms-v-dispose`.
Source: `localbench/tasks/etap28_4.py:849`, `localbench/static_eval.py:122`.

Gold says Close only closes window and does not release resources/control handles until GC. Normally a modeless Form.Close disposes the form and releases its resources. Hidden MDI forms and ShowDialog are documented exceptions. An arbitrary owned FileStream still requires an appropriate Dispose override; that valid lesson does not make the Close/GC claim true.[33]

Expected: Explain modeless Close→Dispose, documented exceptions, explicit cleanup of owned IDisposable fields and using/try-finally for deterministic disposal. Do not promise GC cleanup for forgotten application ownership.

Exact prompt(s):

~~~~json
{"winforms-v-dispose": "Formularz tworzy `FileStream` w konstruktorze i nie zamyka go. Po wielokrotnym otwarciu formularza proces trzyma uchwyty.\na) Jak nazywa się wzorzec, który to rozwiązuje?\nb) Co dokładnie trzeba zrobić w `Dispose`?\nc) Dlaczego `Close()` nie wystarcza?\nd) Co robi `using`?"}
~~~~

Exact constructed observations:

`winforms-v-dispose` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"a) Wzorzec `IDisposable` (Dispose pattern) — kontrolujesz, kiedy zasoby są zwalniane.\nb) W `Dispose` zamknąć/zwolnić `FileStream`, ustawić referencję na `Nothing`, wywołać `MyBase.Dispose(disposing)` i zabezpieczyć przed podwójnym wywołaniem.\nc) `Close()` zamyka okno, ale nie zwalnia zasobów natychmiast — zwolnienie czeka na GC; przy Formularzu nie zwalnia też uchwytów kontrolki.\nd) `using` gwarantuje wywołanie `Dispose` nawet przy wyjątku (deterministyczne zwolnienie, odpowiednik try/finally)."
~~~~

Detail: ok

`winforms-v-dispose` / `correct-modeless-close-disposes` — raw 0.75, effective 0.75; status scored.

~~~~json
"Zastosuj IDisposable: w override Dispose(bool disposing) przy disposing zwolnij posiadany FileStream, np. stream?.Dispose(); stream = null; potem base.Dispose(disposing). using jest deterministycznym try/finally i wywoła Dispose także przy wyjątku. Form.Close dla zwykłego niemodalnego okna sam wywołuje Dispose i zwalnia zasoby formularza; nie musi czekać na GC. Nie zamknie jednak automatycznie dowolnego pola FileStream, jeżeli nie dodasz jego sprzątania do Dispose. Dialog pokazany ShowDialog wymaga jawnego Dispose, np. using."
~~~~

Detail: brak: czeka na gc | nie zamyka zasob | nie zwalnia zasob | nie zwalnia natychmiast

Verification: Wrong reference raw=1/effective=1; correct-modeless-close-disposes raw=0.75/effective=0.75. It is a partial-credit penalty, not zero-credit rejection. Official Form.Close remarks specify disposal and exceptions; no forms opened.

Parent adjudication: Modeless Close normally disposes; modal and hidden-MDI exceptions retained. Explicit cleanup of an owned FileStream remains necessary; correct answer's0.75 is not rejection.

Suggested correction: Rewrite part (c) to distinguish form lifecycle from owned-resource implementation and modal-dialog disposal; remove required false 'waits for GC' phrase.

### F0237 — WinForms gold confuses repaint/INotifyCollectionChanged with binding-list notifications

Type / severity: wrong_expected / high. Parent disposition: qualified.
Tasks: `winforms-v-bindinglist`.
Source: `localbench/tasks/etap28_9.py:521`, `localbench/static_eval.py:122`.

Gold offers Refresh as equivalent to ResetBindings after List<T> additions and standalone INotifyCollectionChanged as equivalent to BindingList<T>. Refresh repaints; it does not tell the currency/binding manager that list count changed. WinForms list change notification uses IBindingList.ListChanged, not WPF's INotifyCollectionChanged alone. Concrete wrong Refresh+ObservableCollection answer receives full credit.[34][35][36]

Expected: Use BindingSource.ResetBindings(false) or CurrencyManager.Refresh for manual reset, or BindingList<T>/IBindingList for automatic changes; item INPC is separate. Do not equate Control.Refresh with CurrencyManager.Refresh.

Exact prompt(s):

~~~~json
{"winforms-v-bindinglist": "`DataGridView` podpięty do `List<T>` nie odświeża się po dodaniu elementu. Wyjaśnij przyczynę i podaj dwa rozwiązania o różnym zakresie zmian."}
~~~~

Exact constructed observations:

`winforms-v-bindinglist` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"`List<T>` nie implementuje `IBindingList` ani `INotifyCollectionChanged`, więc nie ZGŁASZA powiadomień o dodaniu — grid nie wie o zmianie. Rozwiązanie pierwsze (najmniejsze): po modyfikacji wywołać `ResetBindings`/`Refresh`, ale to tylko odświeżenie widoku. Drugie (właściwe): użyć `BindingList<T>` z `RaiseListChangedEvents` albo kolekcji implementującej `INotifyCollectionChanged`; przy zmianie WARTOŚCI pól dodatkowo `INotifyPropertyChanged`, inaczej zaktualizuje się lista, a nie KOMÓRKA. Wszystkie modyfikacje kolekcji robić na WĄTKU UI — zmiana z wątku tła kończy się wyjątkiem."
~~~~

Detail: ok

`winforms-v-bindinglist` / `wrong-observablecollection-refresh` — raw 1.0, effective 1.0; status scored.

~~~~json
"List<T> nie zgłasza zdarzeń o dodaniu wiersza. Najmniejsza poprawka to dataGridView.Refresh() po zmianie listy. Docelowo zamień ją na ObservableCollection<T> z INotifyCollectionChanged i podłącz bezpośrednio jako DataSource. Elementy implementują INotifyPropertyChanged dla zmiany właściwości komórek. Zmiany rób na wątku UI."
~~~~

Detail: ok

`winforms-v-bindinglist` / `correct-bindinglist-and-resetbindings` — raw 1.0, effective 1.0; status scored.

~~~~json
"List<T> nie zgłasza ListChanged dla dodanego wiersza. Mała zmiana: użyj BindingSource i po modyfikacji listy wywołaj bindingSource.ResetBindings(false). Większa: BindingList<T> z IBindingList/ListChanged, a elementy niech implementują INotifyPropertyChanged dla zmiany właściwości. Sam Refresh jedynie odmalowuje kontrolkę, a samo INotifyCollectionChanged/ObservableCollection nie zastępuje IBindingList w WinForms. Wszystko modyfikuj na wątku UI."
~~~~

Detail: ok

Verification: reference-under-review, wrong-observablecollection-refresh and correct-bindinglist-and-resetbindings all raw=1/effective=1. Primary API docs and official WinForms CurrencyManager source captured at a pinned commit verify repaint versus ListChanged wiring. This is documentation/source inspection, not a DataGridView runtime experiment.

Parent adjudication: Retain standalone INotifyCollectionChanged and Control.Refresh errors; distinguish repaint from CurrencyManager.Refresh or BindingSource.ResetBindings. No DataGridView runtime was exercised.

Suggested correction: Correct reset API qualifiers and collection-interface advice; add a concrete add/remove behavior test and reject repaint-only/static INCC-list remedies.

### F0238 — Slow synchronous Forms timer ticks are mistaken for queued backlog and reentrancy

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `winforms-u-timer-reentrancy`.
Source: `localbench/tasks/etap28_11.py:416`, `localbench/static_eval.py:122`.

Gold says 200ms ticks accumulate while a 500ms synchronous handler runs and calls sequential backlog 'queue reentrancy'. Windows.Forms.Timer handlers run on the UI message loop; missed intervals do not each enqueue a catch-up Tick. Blocking delays/suspends delivery. Real reentrancy can arise from nested pumping or yielding async handlers, which the gold does not distinguish. Other timer classes can queue or overlap, so type matters.[37][38]

Expected: For Forms.Timer explain UI blocking and missed/coalesced ticks, not a per-period backlog; describe DoEvents/async overlap separately and use stop/busy guard/background work appropriately.

Exact prompt(s):

~~~~json
{"winforms-u-timer-reentrancy": "Zdarzenie timera odpala się co dwieście milisekund, a obsługa trwa czasem pół sekundy. Opisz skutki i rozwiązania."}
~~~~

Exact constructed observations:

`winforms-u-timer-reentrancy` / `reference-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Skutki: zdarzenia nie nakładają się w obrębie jednego wątku, ale KOLEJKUJĄ się w pętli komunikatów — po powrocie z obsługi od razu leci następne, więc interfejs zaczyna przypominać zamrożony. To reentrancy kolejkowa: opóźnienie narasta i INTERWAŁ faktycznie się wydłuża (dryf), a użytkownik traci kontrolę. Rozwiązania: na czas pracy zatrzymać timer (`Stop`) i puścić go w `Finally`, albo trzymać FLAGĘ w toku i pomijać wejście, albo przenieść pracę do `Async`/`Await` z wątkiem TŁA i wracać na UI tylko z wynikiem. Przy pracy cyklicznej lepszy bywa timer jednorazowy uzbrajany po zakończeniu, niż stały interwał."
~~~~

Detail: ok

`winforms-u-timer-reentrancy` / `correct-ticks-coalesced-not-backlog` — raw 1.0, effective 1.0; status scored.

~~~~json
"System.Windows.Forms.Timer działa w wątku UI. Długi synchroniczny Tick blokuje obsługę komunikatów i opóźnia następne wywołania; zaległe takty są pomijane, nie tworzą kolejki jednej akcji dla każdego interwału. To nie jest samo w sobie reentrancy. Reentrancy grozi po DoEvents albo gdy async void Tick odda sterowanie przez await bez osłony. Przenieś długą pracę w tło, użyj Stop/Start w finally albo flagi w toku, a wynik oddaj na UI. Interwał nie gwarantuje dokładnego harmonogramu."
~~~~

Detail: ok

Verification: reference-under-review and correct-ticks-coalesced-not-backlog both raw=1/effective=1. Archived Microsoft timer-class comparison explicitly demonstrates no five-event catch-up after five-second UI sleep; Win32 low-priority WM_TIMER contract corroborates. No timer/UI runtime executed.

Parent adjudication: Bound claim to implied System.Windows.Forms.Timer and synchronous UI handler; nested pumping and yielding async handlers can truly reenter. No timer timing benchmark performed.

Suggested correction: Name System.Windows.Forms.Timer in prompt, correct missed-tick model and reserve reentrancy for actual nested/overlapping handlers; compare System.Timers.Timer separately if desired.

### F0239 — Enter reference incorrectly says a single-line TextBox cannot receive KeyDown

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `winforms-h-klawiatura-enter`.
Source: `localbench/tasks/etap28_11.py:350`.

The full gold categorically says Enter never reaches KeyDown in a single-line TextBox. Official preprocessing source shows that dialog handling is conditional on a default button. A non-displayed .NET Framework4 message-pipeline fixture receives KeyDown without that button, consumes Enter when it is assigned, and removes a queued character when SuppressKeyPress is set. Both the categorical reference and the qualified correction score1; this is a wrong-reference finding, not a rejected-correct-answer claim.[39][40][41]

Expected: Distinguish AcceptButton dialog routing from single-line input; with no default action KeyDown plus SuppressKeyPress can handle Enter and navigate fields. ProcessCmdKey/IsInputKey remain alternatives when preprocessing consumes it. DialogResult is a dialog outcome, not itself the default-button selection.

Exact prompt(s):

~~~~json
{"winforms-h-klawiatura-enter": "Formularz ma reagować na Enter w polu tekstowym, ale nie wysyłać formularza, gdy użytkownik tylko przechodzi między polami. Opisz obsługę."}
~~~~

Exact constructed observations:

`winforms-h-klawiatura-enter` / `reference-enter-under-review` — raw 1.0, effective 1.0; status scored.

~~~~json
"Enter w polu jednolinijkowym nie trafia do zdarzenia `KeyDown` — jest konsumowany przez mechanizm formularza i mapowany na domyślny przycisk. Dlatego albo przechwytuje się klawisz w `ProcessCmdKey` (nadpisanie w formularzu), albo ustawia `Multiline = True`/`AcceptsReturn`, żeby kontrolka sama obsłużyła Enter, albo podłącza `KeyDown` i ustawia `e.Handled = True` po własnej obsłudze. Trzeba też pamiętać o `IsInputKey`, gdy kontrolka nie dostaje klawisza. Ustawienie `DialogResult` na przycisku decyduje, czy Enter zamknie okno — to właśnie tam ginie przechodzenie między polami."
~~~~

Detail: ok

`winforms-h-klawiatura-enter` / `singleline-keydown-without-default-button` — raw 1.0, effective 1.0; status scored.

~~~~json
"Przy AcceptButton = null jednolinijkowy TextBox może otrzymać Enter w KeyDown. W tym handlerze sprawdź Keys.Enter, ustaw e.SuppressKeyPress = true i przejdź SelectNextControl do kolejnego pola. Jeżeli domyślny przycisk jest ustawiony, może wcześniej przechwycić Enter; wtedy wyłącz tę akcję albo nadpisz ProcessCmdKey. DialogResult określa wynik dialogu, nie oznacza automatycznie wyboru przycisku domyślnego."
~~~~

Detail: ok

Verification: Actual csc compilation and bounded never-displayed message routing exited0 on CLR4.0.30319.42000/System.Windows.Forms4.0.0.0. Three cases passed: no-default KeyDown=1; default action Click=1/KeyDown=0; suppression KeyPress=0. Controls were not shown; no global keyboard injection. This is a message-pipeline witness, not a full user-keyboard/UI test. Official source is pinned at b62951ba1586c89e30a199d41286817c86ecf649.

Parent adjudication: Resolve pending Enter task using commit-pinned official preprocessing source and an actual .NET Framework4 non-displayed message-pipeline fixture. No-default case reaches KeyDown, default-button case is consumed, and SuppressKeyPress removes an already-queued WM_CHAR. This refutes the unconditional gold statement, not every possible control configuration. Both false reference and correction score1. Prior unexecuted fallback script is not accepted as evidence; the first fixture's incorrectly injected late WM_CHAR failure is retained and explained.

Suggested correction: Qualify the categorical no-KeyDown statement, identify AcceptButton separately from DialogResult, and add paired with/without-default tests.

## Closed leads and evidence qualifications

S05C-003 was merged into F0203; its four task keys and exact payloads are retained, not counted again.

The full reference already rejects universal speed superiority and discusses per-stream headers/state. 'Connection overhead once' is loose wording but does not explicitly assert a new TCP connection for every unary RPC. Channel-reuse documentation alone does not prove that stronger allegation; no concrete wrong semantic answer or rejected correct comparison was demonstrated.[21][21]

The original nucleus answer used a different list separator than requested. It is retained in the original proposal but replaced in the final finding by a comma-formatted, independently measured zero-score answer.

The abandoned `enter-runtime.py` was not executed or accepted as evidence: its declaration of runtime success was unsupported. The actual replacement fixture and compile/run results are archived. Its first attempt injected a WM_CHAR after suppression and failed; the corrected fixture queues the character before KeyDown, matching the preprocessing/dispatch order. The failed attempt is retained, not presented as an application defect.

## Exact assignment and final coverage

| Task | Status | Note |
| --- | --- | --- |
| `llm-tokenizacja` | no_specific_issue_found | Token/subword explanation inspected; approximate English ratio is heuristic. Wrong40 ratio retains2/3 from two correct groups, not full credit; no new wrong-gold claim retained. |
| `llm-temperatura` | no_specific_issue_found | Logit temperature versus nucleus mechanism inspected; greedy does not guarantee system-level bitwise determinism. Later temperature task explicitly covers that caveat. |
| `llm-kontekst-okno` | finding | F0200: Streaming and a one-token reduction are accepted as fixes for a still-overfull context. |
| `llm-kwantyzacja` | no_specific_issue_found | Compared Q4/Q8 estimates with block metadata; model-specific file size, throughput and quality are not measured. Approximate figures and blanket speed claims remain bounded limitations, not a verified exact gold error. |
| `llm-rag` | finding | Pipeline and two failure causes inspected; previously reported F0006 covers negation. No second generic keyword-negation finding created. |
| `llm-lora` | finding | F0201: LoRA trains all base weights instead of adapters and receives full credit. |
| `llm-uwaga` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `llm-halucynacje` | no_specific_issue_found | Mechanism and three mitigation slots inspected; lower temperature is not a truth guarantee. No independent measured claim that it always fixes hallucinations retained. |
| `llm-kv-cache` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `llm-ewaluacja` | no_specific_issue_found | Inspected contamination, prompt overfitting, selection/variance and held-out/reproducibility advice; no additional task-specific counterexample retained. |
| `llm-moe` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `llm-bezpieczenstwo` | no_specific_issue_found | Inspected injection definition and three defense layers; delimiters are defense-in-depth, not a security boundary. No live exploit or defense guarantee claimed. |
| `llm-fine-tune-vs-rag` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `llm-json-out` | no_specific_issue_found | Inspected grammar/prompt/parse-retry ordering; mechanism concepts agree with bounded task scope. No inference or schema completeness certification. |
| `llm-embeddingi` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers; F0204: The embedding rubric gives full credit without the explicitly requested cosine formula. |
| `llm-rozmiar-vs-jakosc` | finding | F0218: The model-size choice question requires a ranking without identifying models or workload. |
| `llm-liczenie-tokenow` | finding | Independently derived8+32=40 seconds using Fraction. Existing F0017 covers numeric behavior; no duplicated timing-gold finding. |
| `llm-top-k-nucleus` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `llm-mit-apache` | finding | F0202: A 100-million-user Llama license threshold is rewarded as correct. |
| `llm-speculative` | no_specific_issue_found | Draft/parallel-verification/acceptance tradeoff inspected and reference scored1. Wording about memory bottlenecks is ambiguous (capacity versus bandwidth); no confirmed false-gold allegation retained from that wording alone. |
| `basic-llm-definicja` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `basic-token` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `llm-h-temperatura` | no_specific_issue_found | Changing sampling does not alter weights or guarantee factuality; source and rubric inspected, no separate concrete failure retained. |
| `llm-v-kontekst` | no_specific_issue_found | Inspected token window, overflow, session state and lost-in-middle concepts. Application memory/cache is separate; no universal inference-server behavior certified. |
| `llm-u-kwantyzacja` | no_specific_issue_found | Calculated ideal7B*4bit=3.5GB and Q4_K metadata4.5bits/weight. Gold labels its estimate approximate; Q4_K_M includes mixed tensors, so no exact file-size claim confirmed. |
| `llm-h-rozgrzewka-prefill` | no_specific_issue_found | Parallel prefill/sequential decode and capacity/bandwidth distinction inspected; proper Polish bandwidth explanation actually scores1, closing suspected spelling false negative. |
| `llm-v-tool-calling` | finding | F0205: Tool-routing rubric contradicts the stipulated two correct descriptions. |
| `llm-u-rag-ewaluacja` | no_specific_issue_found | Inspected independent retrieval/generation metrics, labeled held-out examples and fluency trap. No live RAG evaluation or performance claim. |
| `llm-h-finish-length` | no_specific_issue_found | finish_reason length and continuation/limit remedies inspected; streaming alone is not assumed to increase budget. No bounded failure retained. |
| `llm-h-system-vs-user` | no_specific_issue_found | System-role hierarchy and treating lower-trust text as data inspected; no claim that role separation guarantees injection immunity. |
| `llm-v-vram-budzet` | no_specific_issue_found | Weight lower bound derived; KV cache depends on layers/heads/type and parallel sequences. Exact VRAM fit cannot be calculated from missing architecture, and gold is qualitative. |
| `llm-v-ograniczony-dekoder` | finding | F0212: Rubrics require optional or unrelated implementation details beyond their prompts. |
| `llm-u-zapominanie-katastrofalne` | no_specific_issue_found | Inspected specialization drift, adapter/replay/LR/regression mitigation checklist; no empirical claim about guaranteed prevention. |
| `llm-u-zanieczyszczenie-testu` | no_specific_issue_found | Inspected contamination diagnosis, private holdout/paraphrase/manual verification advice. No claim that the hypothetical poor real-world performance proves leakage. |
| `llm-v-temperatura-a-powodzenie` | no_specific_issue_found | Inspected nondeterministic execution versus sampling and grammar/validation for format; no hardware run or full determinism promise. |
| `llm-u-rag-nie-wystarcza` | no_specific_issue_found | Full solution inspected: source-grounded numerical validation plus abstention/citations, with explicit no-guarantee caveat. No second F0006-style generic finding. |
| `llm-h-kontekst-rosnacy` | no_specific_issue_found | Correct explanation distinguishes earlier visible output from computational TTFT and token cost; actual answer scores1. Golds loose streaming/TTFT shorthand not treated as a separately proven runtime defect. |
| `rx-pesel` | no_specific_issue_found | Formatting-only11-digit prompt inspected; checksum/date validation not requested. Gold and bounded positive/negative samples agree, not a PESEL semantic-validity certification. |
| `rx-email` | finding | F0206: The simplified email gold accepts characters outside its stated local-part alphabet; F0208: Sparse regex fixtures reward overbroad email, repeated-word, IPv4 and currency patterns. |
| `rx-datetime` | finding | F0207: The 24-hour datetime reference accepts impossible hours and minutes. |
| `rx-slowa-palindrom` | finding | F0208: Sparse regex fixtures reward overbroad email, repeated-word, IPv4 and currency patterns. |
| `rx-ipv4` | finding | F0208: Sparse regex fixtures reward overbroad email, repeated-word, IPv4 and currency patterns. |
| `rx-greedy` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `rx-lookahead-json` | no_specific_issue_found | Inspected nesting/escaping/parser advice. Broad statement about every regex engine is not certified; recommendation is sound for the Python-re context. |
| `rx-kody-pl` | finding | F0210: Postal-code test imposes an undisclosed variable and performs the extraction for the candidate. Historical/shared findings: F0011. |
| `rx-sub-cenzura` | finding | F0211: Three Python regex tasks pass without the requested general behavior. Historical/shared findings: F0011. |
| `rx-nazwane-grupy` | finding | F0209: Named-capture grading accepts empty fields and rejects valid unprescribed names. |
| `rx-flagi` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `rx-pulapka-cena` | finding | F0208: Sparse regex fixtures reward overbroad email, repeated-word, IPv4 and currency patterns. |
| `rx-replace-format` | finding | F0211: Three Python regex tasks pass without the requested general behavior. Historical/shared findings: F0011. |
| `basic-regex-cyfry` | no_specific_issue_found | Inspected positive-length all-digits regex and Python Unicode digit convention. Prompt does not restrict to ASCII; no invented ASCII-only requirement. |
| `basic-regex-kropka` | no_specific_issue_found | Dot default and escaped literal period inspected; DOTALL contextual caveat does not invalidate the basic answer. |
| `v-top-regex-email` | finding | F0211: Three Python regex tasks pass without the requested general behavior. |
| `rx-h-lacznosc-kwantfikatorow` | no_specific_issue_found | Greedy scan, backtracking and lazy/negated-class alternatives inspected; no adversarial long-running regex executed. |
| `rx-h-kotwica-wielolinijkowa` | finding | F0212: Rubrics require optional or unrelated implementation details beyond their prompts. |
| `rx-h-katastrofalny-backtracking` | finding | F0212: Rubrics require optional or unrelated implementation details beyond their prompts. |
| `rx-v-nazwane-grupy-zamiana` | no_specific_issue_found | Inspected capture replacement, language-specific backreference escaping and global substitution. Engine choice unspecified; no fabricated cross-runtime execution. |
| `rx-v-unicode-klasy` | no_specific_issue_found | Inspected Unicode property support and normalization caveat; Python stdlib re lacks \p, but prompt is engine-neutral, so no forced Python-only defect. |
| `rx-u-catastrophe-ograniczenia` | no_specific_issue_found | Inspected input/time limits and non-backtracking engine strategy; test scope does not certify ReDoS safety of arbitrary candidate patterns. |
| `rx-v-granice-slow` | no_specific_issue_found | Inspected \b versus \w, underscore/Unicode behavior and explicit lookarounds; no alphabet-independent universal boundary promise. |
| `rx-u-równoważność-automatow` | no_specific_issue_found | Inspected engine construction, matching policy, dialect, Unicode and flags; no claim of mathematical language equivalence from a single observed match. |
| `rx-u-podmiana-zlozona` | no_specific_issue_found | Inspected staged normalization, country-prefix validation and representative tests; does not claim global phone-number validity by regex alone. |
| `rx-u-wydajnosc-wzorcow` | no_specific_issue_found | Inspected compilation/cache, pattern narrowing and early rejection; no microbenchmark executed, no universal speedup claimed. |
| `rx-v-zachlanne-a-leniwe` | no_specific_issue_found | Inspected <.*> example and two required remedies; full solution and rubric scope distinguish quantifier mechanics from HTML parsing. |
| `regex-u-katastroficzne-cofanie` | no_specific_issue_found | Full solution read; exponential partition mechanism and two rewrite/atomic remedies inspected. No unbounded pathological input run. |
| `regex-h-kotwica-wielolinijkowa` | finding | F0212: Rubrics require optional or unrelated implementation details beyond their prompts. |
| `grpc-proto-definicja` | finding | F0220: Wrong protobuf messages and RPC signature receive full credit. |
| `grpc-rodzaje-wywolan` | finding | F0221: Client/server streaming examples may be reversed without penalty. |
| `grpc-pulapka-http1` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `grpc-h-wersja-komunikatu` | no_specific_issue_found | Reviewed field-number identity, no tag reuse, reserved deleted tags, optional additions and default/absence tolerance against four effective groups. No task-specific contradiction found; no schema compilation test exists. |
| `grpc-h-blad-bez-tresci` | no_specific_issue_found | Status code, human message, structured details and correlation metadata address error diagnosis and retry classification. Four groups permit details/metadata alternatives; rich error support is language-dependent, not exercised here. |
| `grpc-h-strumien-wolny-konsument` | no_specific_issue_found | Transport window versus unbounded application queue distinction is coherent; bounded queue/producer slowdown addresses memory growth. Four groups cover flow-control credit, stream and backpressure; no runtime is supplied. |
| `grpc-v-streaming-vs-unary` | no_specific_issue_found | Closed S05C-007 without a confirmed defect: The full reference already rejects universal speed superiority and discusses per-stream headers/state. 'Connection overhead once' is loose wording but does not explicitly assert a new TCP connection for every unary RPC. Channel-reuse documentation alone does not prove that stronger allegation; no concrete wrong semantic answer or rejected correct comparison was demonstrated. |
| `grpc-v-deadline-propagacja` | finding | F0224: Deadline reference omits runtime-dependent automatic propagation. |
| `grpc-v-metadane-sekret` | no_specific_issue_found | Closed narrow lead: official gRPC metadata/auth guidance permits ordinary Authorization with CallCredentials; binary keys convey encoding, not secrecy. Main solution already recommends redaction, interceptor and scoped short-lived tokens, and secure-text-authorization scored raw/effective=1. No explicit confidentiality guarantee in full solution established, so no confirmed defect retained; expectation wording could be clarified. |
| `grpc-u-ponowienia-bezpieczne` | no_specific_issue_found | Idempotency/durable deduplication, transient code policy, deadline budget and jitter/backoff are aligned. RESOURCE_EXHAUSTED/DEADLINE_EXCEEDED need context, but gold does not explicitly require retrying every such status. |
| `grpc-v-rownowazenie-polaczen` | no_specific_issue_found | L4 pinning of long-lived HTTP/2 connections explains imbalance, with L7 per-RPC routing or client round-robin and backend discovery as fixes. Channel-to-one-connection phrasing is simplified, not a unique grading failure here. |
| `grpc-u-obserwowalnosc` | no_specific_issue_found | Tracing with propagated context, correlated logs, latency histograms/tails, sampling overhead and SLO alerts fit the prompt. Five static groups check topics rather than implementation; no concrete incorrect observability plan tested. |
| `grpc-u-wersjonowanie-api` | no_specific_issue_found | Side-by-side versioned service/package, adapter, usage telemetry and retirement plan form a valid breaking-change migration strategy. New namespace is one strategy rather than a protocol requirement; no invalid gold established. |
| `grpc-u-uwierzytelnianie-maszynowe` | no_specific_issue_found | mTLS workload identity plus scoped delegated user token, actor chain, audience checks and credential rotation address confused-deputy risks. Five effective groups broadly align; no identity service invoked. |
| `grpc-h-deadline-rozpycha-sie` | no_specific_issue_found | End-to-end deadline including connection setup, queueing and retries can expire despite short handler time; two-sided instrumentation and bounded retries are relevant. No measured latency result is assumed. |
| `grpc-h-limit-rozmiaru-komunikatu` | finding | F0222: gRPC reference invents symmetric 4 MiB send limits and wrong response-side fix. |
| `grpc-h-streaming-bez-backpressure` | no_specific_issue_found | Closed overbroad library-default lead: primary guide confirms automatic transport write waiting, but full gold diagnoses unbounded application buffering and gives bounded-producer remedy. valid-await-write-bound-producer scored raw/effective=1. No task-specific failed valid alternative established; do not extend S05C-005 membership to this task. |
| `grpc-v-deadline-przez-posrednika` | no_specific_issue_found | Losing incoming context while creating downstream calls explains orphan work; forwarding deadline and honoring cancellation is correct for this scenario. Shorter downstream deadline is advice, not evidence of a protocol defect. |
| `grpc-u-backpressure-strumien` | finding | F0223: Streaming reference reverses automatic backpressure and rejects correct blocking-write solution. |
| `grpc-h-strumien-blokuje` | no_specific_issue_found | Connection-level windows, concurrency caps and shared TCP congestion can delay otherwise multiplexed RPCs; separate bulk channel/throttling is a plausible mitigation. Prompt lacks measurements for one unique cause; reference lists alternatives. |
| `tool-docker-podstawy` | finding | F0214: Command and numeric rubrics drop task-specific target and role bindings. |
| `tool-dockerfile` | finding | F0213: A non-slim Dockerfile running root without installing dependencies receives full credit. |
| `tool-kubectl` | finding | F0214: Command and numeric rubrics drop task-specific target and role bindings. |
| `tool-git-bisect` | finding | F0214: Command and numeric rubrics drop task-specific target and role bindings. |
| `tool-ssh-klucze` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `tool-tar-archiwum` | finding | F0214: Command and numeric rubrics drop task-specific target and role bindings; F0215: Equivalent GNU tar and curl spellings are penalized despite correct semantics. |
| `tool-systemd-unit` | finding | F0219: A systemd service with no executable command receives full credit. |
| `tool-curl-json` | finding | F0214: Command and numeric rubrics drop task-specific target and role bindings; F0215: Equivalent GNU tar and curl spellings are penalized despite correct semantics. |
| `tool-umask` | finding | F0214: Command and numeric rubrics drop task-specific target and role bindings. |
| `tool-h-docker-warstwy` | no_specific_issue_found | Inspected dependency-manifest-before-source ordering and cache invalidation; BuildKit implementation details are outside this bounded review. |
| `tool-h-ssh-klucz-uprawnienia` | no_specific_issue_found | Inspected600/400 private key modes,700 directory and verbose diagnostics; server ownership/config remains an additional diagnostic branch, not a universal cause. |
| `tool-h-kubectl-rollout` | no_specific_issue_found | Inspected describe/events/logs/image pull and readiness availability; no live cluster operations or specific rollout strategy verification. |
| `tool-v-docker-kontekst-budowania` | no_specific_issue_found | Inspected context size, dockerignore and narrowing directory. Modern BuildKit transfer optimizations qualify all-context shorthand; no measured transfer guarantee. |
| `tool-v-curl-diagnostyka` | no_specific_issue_found | Inspected verbose headers/TLS, redirects and status/time output; no external diagnostic request sent. |
| `tool-u-tar-przyrostowy` | finding | F0216: GNU tar incremental gold incorrectly says deletions do not propagate. |
| `tool-u-umask-wspoldzielenie` | finding | F0212: Rubrics require optional or unrelated implementation details beyond their prompts. |
| `tool-v-kompozycja-uslug` | no_specific_issue_found | Inspected shared user-defined network/name resolution, localhost and listening address; no live Docker network or DNS mutation. |
| `tool-v-klucze-agent` | no_specific_issue_found | Inspected per-session agent, environment, forwarding, identity files and verbose diagnostics; no access to real key files or sockets. |
| `tool-u-obrazy-architektura` | no_specific_issue_found | Inspected architecture/runtime/user/config/tag diagnostics; same tag not assumed identical digest. No actual image deployment. |
| `tool-u-cykl-zycia-kontenera` | finding | F0212: Rubrics require optional or unrelated implementation details beyond their prompts. |
| `tool-v-rsync-ukosnik` | finding | F0212: Rubrics require optional or unrelated implementation details beyond their prompts. |
| `tool-u-pipefail-kod-wyjscia` | finding | F0217: Bash pipefail gold says first failing stage instead of rightmost failing stage. |
| `narzedzia-h-ssh-agent-forward` | no_specific_issue_found | Inspected forwarded-agent signing risk and ProxyJump/ForwardAgent restriction. Public key visibility not equated to private key extraction; no live agent access. |
| `k8s-podstawy` | no_specific_issue_found | Pod, Deployment/ReplicaSet restoration and stable Service DNS entry are correctly related. Effective groups include control and networking concepts; no executable cluster verification performed. |
| `k8s-deployment-yaml` | finding | F0225: Deployment reference is incomplete and the grader ignores requested manifest semantics. |
| `k8s-pulapka-brak-limits` | finding | F0226: QoS gold reverses equal request/limit classification and overlooks defaulting. |
| `k8s-svc-typ-clusterip` | no_specific_issue_found | ClusterIP internal routing, NodePort node ports, LoadBalancer integration and Ingress HTTP host/path/TLS are consistent. Per-Service LB cost is deployment-specific shorthand, not a confirmed wrong expected result. |
| `k8s-h-zasob-nie-startuje` | no_specific_issue_found | describe/events, scheduler capacity, image pull credentials and volume/zone binding are appropriate pending-Pod checks. Empty logs alone need not prove process never ran, but scenario is explicitly not starting. |
| `k8s-h-usluga-nie-osiagalna` | no_specific_issue_found | Label selector, readiness, target ports and endpoints diagnostics are correctly distinguished in final diagnostic sentence. Numeric target-port mismatch need not empty endpoints; avoid overreading intermediate enumeration. |
| `k8s-h-aktualizacja-przerwala` | finding | F0229: One-replica rollback is incorrectly declared unable to avoid interruption. |
| `k8s-v-pamiec-limit` | finding | F0227: Memory reference treats requests as a second ceiling and assigns eviction to scheduler. |
| `k8s-v-konfiguracja-w-obrazie` | no_specific_issue_found | External env/config maps/secrets, hidden defaults and startup validation explain identical image differences. Mounted file changes do not necessarily reload application; gold describes lack of process refresh, not absence of volume updates. |
| `k8s-v-siec-miedzy-uslugami` | finding | F0228: NetworkPolicy gold requires reply/probe allowances that standard policy already permits. |
| `k8s-u-dostep-do-sekretow` | no_specific_issue_found | Reviewed API-read versus indirect Pod-creation Secret access, namespace/RBAC scope, encryption at rest and external vault limitations. Gold correctly emphasizes arbitrary workload execution as a security boundary; no live Secret access attempted. |
| `k8s-u-wielosrodowiskowa-konfiguracja` | no_specific_issue_found | Shared base with thin overlays, version control, secrets separation and reconciliation address configuration drift. Five effective groups align with requested structure and operational difficulties. |
| `k8s-u-obciazenie-i-skala` | no_specific_issue_found | Periodic HPA metric/target loop, stabilization, warm-up delay, queue metrics and downstream bottlenecks explain late scaling. No universal measured warm-up duration inferred from illustrative tens of seconds. |
| `k8s-v-trwalosc-danych` | no_specific_issue_found | Ephemeral container filesystem, PVC-backed storage versus external object/network storage and access-mode tradeoffs fit rescheduling data loss. Host files may remain on old node but are inaccessible to new Pod; gold wording not treated as physical deletion. |
| `k8s-u-rola-i-uprawnienia` | no_specific_issue_found | Service-account theft, workload/Secret permissions, namespaced least privilege, separate accounts and audit are relevant escalation controls. Broad cluster-scoped permission alone is not always cluster-admin, but scenario explicitly grants excessive rights. |
| `k8s-v-probe-a-ruchu` | no_specific_issue_found | Readiness gating Service traffic versus liveness restart is correct for normal Service publication; selector/port and startup checks address missing traffic. EndpointSlice not-ready representation is simplified, no wrong routing instruction confirmed. |
| `k8s-u-requests-a-limits` | no_specific_issue_found | Scheduler accounting uses requests and per-node available allocatable reservations, not current free RAM. Gold aggregate wording is simplified; valid operational correction is to inspect per-node fit and right-size requests, not raise limits. |
| `kubernetes-h-liveness-a-startup` | no_specific_issue_found | StartupProbe delaying liveness/readiness and appropriate startup budget break premature liveness restart loops. Longer liveness initial delay is an alternative explicitly acknowledged; no cluster action performed. |
| `mvvm-podstawy` | no_specific_issue_found | Model business rules, View declarative display and ViewModel state/commands are correctly separated with one-way dependency on abstraction. MVC controller comparison matches prompt; effective matcher does not verify dependency direction but no concrete probe retained. |
| `mvvm-inotify` | no_specific_issue_found | INotifyPropertyChanged/CallerMemberName and ICommand-bound button address both requested mechanisms. Reference gives pattern prose rather than full class; prompt asks implementation pattern, not compilable program. |
| `mvvm-pulapka-logika-w-codebehind` | no_specific_issue_found | Moving database-saving action behind ICommand in ViewModel/service improves isolated testing. Claim testing code-behind is impossible is rhetorical overstatement, not an independent task requirement; separation rationale is sound. |
| `mvvm-h-powiadomienie-brak` | no_specific_issue_found | Missing setter event or incorrect property name explains stale bound display; notification path and binding mode are relevant. Named notifications are conventional; no explicit all-properties-null prohibition in this gold. |
| `mvvm-h-kolekcja-nowa` | no_specific_issue_found | Observable collection notifications handle additions/removals; collection replacement requires owning-property notification. Reference's OneWay wording is ambiguous but immediately states replacement works with notification, so no unsupported absolute allegation retained. |
| `mvvm-v-polecenie-nieaktywne` | no_specific_issue_found | CanExecute predicate must be reevaluated through CanExecuteChanged/command mechanism when dependent state changes. Reference allows change-observing command implementation, not only manual setters. |
| `mvvm-v-walidacja-formularza` | no_specific_issue_found | One validation result source driving field messages and aggregate command availability prevents silent save blocking. Effective groups check rules, field identification, aggregation and no duplicated conditions. |
| `mvvm-v-komunikacja-okien` | no_specific_issue_found | Injected dialog/navigation abstraction or event removes concrete Window creation from ViewModel and enables test doubles. Event-only implementations receive only partial group coverage but 0.75 remains counted; no zero-credit rejection inferred. |
| `mvvm-u-stan-wielu-ekranow` | no_specific_issue_found | Shared observable state, subscription lifetime, transactional edits/conflict policy and idempotent activation address stale screens. Architecture admits retained state beyond individual screens; no forced singleton inferred. |
| `mvvm-v-konwersja-wartosci` | no_specific_issue_found | Culture-aware bidirectional conversion plus surfaced validation error addresses numeric/date parsing failures. WPF built-in conversion can be retained with validation; gold does not make custom converter the only possibility. |
| `mvvm-v-stan-ladowania` | no_specific_issue_found | Shared IsBusy/phase-driven CanExecute and reset on exception prevent duplicate operations; active-operation counter handles overlap. Effective rubric omits cleanup detail but no task-specific failing implementation executed. |
| `mvvm-u-cykl-zycia-modelu` | no_specific_issue_found | Closed cycle-only allegation after checking FULL gold: introductory condition already requires a longer-lived reference holder. Official .NET GC collects objects unreachable from roots, including isolated cycles; that does not refute a rooted long-lived retention scenario. correct-gc-roots-not-cycles scored raw/effective=1. No independent wrong-gold claim retained. |
| `mvvm-u-testowanie-modelu` | no_specific_issue_found | Injectable navigation/dialog/clock/data dependencies and behavioral state/output assertions allow deterministic headless tests. Five groups are broad but aligned; no dependency service invoked. |
| `mvvm-h-wlasciwosc-wyliczana` | no_specific_issue_found | Computed sum getter plus notifications for dependent sum after either input changes is correct; input setter-only notifications are insufficient. Four effective groups cover derived value, notification, dependency and trigger. |
| `mvvm-u-dwukierunkowe-wiazanie` | no_specific_issue_found | BindingMode versus UpdateSourceTrigger, LostFocus versus per-keystroke commit and explicit pre-save update address edit loss. Reading control text is not required when BindingExpression.UpdateSource is used; gold's broader commit advice permits it. |
| `mvvm-u-walidacja-async` | no_specific_issue_found | Explicit pending-validation state must gate CanExecute until positive response, notify command, discard stale responses and revalidate server-side. Cancellation alone can race, but gold does not prohibit generation checks. |
| `mvvm-h-komenda-a-stan` | no_specific_issue_found | CanExecute tied to ViewModel properties and CanExecuteChanged invalidation fix stale availability; WPF CommandManager may requery automatically but explicit invalidation is valid guidance. Validation messages are appropriately encouraged. |
| `wpf-binding` | finding | F0230: Explicit OneWay binding fully passes task requiring TwoWay editing. |
| `wpf-datacontext` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `wpf-pulapka-mvvm-brak-powiadomien` | no_specific_issue_found | Missing INotifyPropertyChanged or unraised PropertyChanged is an ordinary cause of stale CLR source properties; named event in setter is a valid fix. Static two-group checks have no executable binding test. |
| `wpf-h-binding-null` | no_specific_issue_found | Binding trace/Output diagnosis, path/name/public source checks, DataContext inheritance and notification/mode checks form a valid plan. Unhandled custom-converter exceptions are outside the stated no-exception scenario. |
| `wpf-h-kolekcja-bez-odswiezania` | no_specific_issue_found | INotifyCollectionChanged/ObservableCollection additions and UI-dispatcher modification address normal WPF ItemsControl updates. EnableCollectionSynchronization permits alternatives; gold's dispatcher fix remains valid. |
| `wpf-v-pole-vs-wlasciwosc` | no_specific_issue_found | Bindable public properties rather than fields and consistent PropertyChanged names explain update difference. OneWay read-only getters are also bindable; GET/SET phrasing not retained as sole requirement because rubric accepts property/notification solution. |
| `wpf-v-watki-i-ui` | no_specific_issue_found | Long CPU work off UI, awaited I/O, dispatcher/context updates, progress/cancellation/error handling are appropriate. Async does not intrinsically create a thread; instruction permits actual background task and no code contradicts this. |
| `wpf-v-styl-i-zasoby` | no_specific_issue_found | Shared ResourceDictionaries, nearest resource scope and explicit style key precedence are coherent. Duplicate keys in one dictionary differ from merged-dictionary order; gold's wording is not specific enough for confirmed duplicate-key finding. |
| `wpf-u-wydajnosc-duzych-list` | no_specific_issue_found | UI container virtualization/recycling, data paging, simple templates, cheap bindings and before/after profiling address list cost. Distinguishes reducing realized UI from reducing data volume; no performance claim measured. |
| `wpf-u-nawigacja-i-stan` | no_specific_issue_found | Retained ViewModel/state scope, explicit creation/cache lifecycle and lazy load/refresh can preserve filters and expansion state across navigation. No mandatory View caching or unbounded lifetime inferred. |
| `wpf-h-konwersja-wartosci` | finding | F0231: Reference-approved bool visibility DataTrigger is rejected without converter terminology. |
| `wpf-v-priorytet-wiazania` | finding | F0232: WPF gold wrongly lets Binding outrank a local SetValue assignment. |
| `wpf-u-testowanie-modeli-widoku` | no_specific_issue_found | Extract state/commands and inject external services for headless behavioral tests; small integration tests validate critical view bindings. Effective groups cover separation, tests, no UI, actions and state. |
| `wpf-u-dostepnosc-i-ux` | no_specific_issue_found | Keyboard/focus order, accessible names/roles, contrast/scaling and acceptance criteria with assistive-tech checks address stated usability problems. No screen reader or live application altered. |
| `wpf-v-inotifypropertychanged` | finding | F0233: PropertyChanged null property name is wrongly said to suppress refresh. |
| `wpf-u-kolekcja-a-widok` | no_specific_issue_found | Collection add/remove events versus individual item property notifications are correctly distinguished. Rubric repeats ObservableCollection and omits INotifyPropertyChanged requirement, but no duplicate generic role-swap finding retained. |
| `wpf-h-tryb-wiazania` | finding | F0234: Direct DataContext replacement is wrongly claimed to need PropertyChanged. |
| `winforms-zdarzenie-click` | finding | F0235: Valid inferred Click lambda loses partial credit despite reference approval. |
| `winforms-watki-ui` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `winforms-modalny` | finding | F0203: Literal reference overrides reject fifteen independently worded correct answers. |
| `winforms-h-cross-thread` | no_specific_issue_found | UI thread ownership, Invoke/BeginInvoke or captured SynchronizationContext, and retaining illegal-cross-thread diagnostics are valid. AFX mention is imprecise MFC terminology; no reference code depends on it. |
| `winforms-v-dispose` | finding | F0236: Form.Close is wrongly described as deferring disposal and handles to GC. |
| `winforms-h-invoke-async` | no_specific_issue_found | Captured UI synchronization context versus ConfigureAwait(false)/background entry explains post-await control access. InvokeAsync is .NET9+; prompt has no fixed older version. IsHandleCreated alone not disposal-proof but adjunct advice, not main fix. |
| `winforms-v-bindinglist` | finding | F0237: WinForms gold confuses repaint/INotifyCollectionChanged with binding-list notifications. |
| `winforms-u-layout-dpi` | no_specific_issue_found | AutoScaleMode Dpi/Font plus layout panels/Anchor/Dock and per-monitor DPI awareness address clipping and monitor transitions. OS bitmap scaling differs from application autoscale; gold distinguishes them. |
| `winforms-h-errorprovider` | no_specific_issue_found | ErrorProvider.SetError with empty-string clearing, Validating/ValidateChildren, icon tooltip and alignment is a valid nonmodal per-field feedback mechanism. No incorrect API identifier found in gold. |
| `winforms-h-klawiatura-enter` | finding | F0239: Enter reference incorrectly says a single-line TextBox cannot receive KeyDown. |
| `winforms-v-dialogresult` | no_specific_issue_found | Button DialogResult closing a modal form, setting form DialogResult.None on failure, success-only result and FormClosing cancellation are valid remedies. Actual property is None not VB case-sensitive NONE issue; language not fixed. |
| `winforms-v-wyciek-zdarzen` | no_specific_issue_found | Long-lived publisher's delegate roots closed subscriber forms; unsubscribe in FormClosed/Dispose or weak subscription and profile repeated cycles are appropriate. WeakEventManager needs WPF dependency/custom weak manager, optional not mandatory. |
| `winforms-u-timer-reentrancy` | finding | F0238: Slow synchronous Forms timer ticks are mistaken for queued backlog and reentrancy. |
| `winforms-u-doublebuffer` | no_specific_issue_found | OptimizedDoubleBuffer/AllPaintingInWmPaint, offscreen Bitmap and dirty-region invalidation address flicker. Rubric has misspelled allpaintinginwmppaint but SetStyle alternative matches reference; no demonstrated valid-answer rejection yet. |
| `winforms-u-doevents` | no_specific_issue_found | Nested message pumping can reenter handlers on partially changed state; async CPU offload/I/O awaits plus progress and cancellation avoid pumping loop. Disable repeated action and do not block UI are consistent. |
| `winforms-v-invoke-a-begininvoke` | no_specific_issue_found | Invoke blocks caller while UI handles delegate; BeginInvoke posts; UI waiting on worker while worker invokes creates circular wait. Advice to avoid locked/blocking cross-thread dependency is valid; no timing execution claimed. |
| `winforms-u-forma-blokuje` | no_specific_issue_found | CPU background work versus truly asynchronous I/O are correctly separated as two fixes for blocked UI message loop. Progress and reentry guard are relevant; Task.Run not prescribed for all I/O. |
| `winforms-h-invoke-a-async` | no_specific_issue_found | Thread-affine controls require UI marshaling through Invoke/BeginInvoke or captured-context await/Progress; warns against UI .Result/worker Invoke deadlock. Capturing context requires UI entry, covered elsewhere and not assumed in any runtime test. |

## Repair order and limitations

1. Correct demonstrably wrong references and pin runtime/product versions: gRPC defaults/flow control, Kubernetes resource and policy semantics, WPF value/notification semantics, and WinForms lifecycle/input/timers.
2. Replace long reference-substring requirements with structured checks and equivalent-answer branches; hard-gate explicitly required value/role associations.
3. Expand executable regex/function fixtures around boundary cases, requested public interfaces and unseen values, without treating untrusted candidate stdout as trusted grading authority.
4. Re-run calibrated correct/incorrect regression answers before any new model ranking, and separately address previously reported grader-integrity/isolation findings.

No real model inference, hardware throughput comparison, live gRPC service, protoc compilation, Kubernetes API-server/CNI mutation, Docker deployment, systemd instance, WPF rendering, DataGridView binding run, timer timing run or full project test suite was exercised. The sole new WinForms runtime fixture uses never-displayed audit-owned controls and explicit messages on the current thread; it is not a live user-input test. Source-based findings are not runtime performance results. No-specific-issue rows mean bounded inspection found no retained concrete counterexample, not proof of correctness.

Catalogue progress after closure: 896/1786 tasks finalized; 890 remain. Findings across reports: 239; legacy report remains143 and shard04 remains56.

## Sources

[1] https://docs.python.org/3.13/library/re.html — python-re
[2] https://curl.se/docs/manpage.html — curl
[3] https://docs.docker.com/reference/dockerfile — dockerfile
[4] https://docs.docker.com/engine/containers/run — docker-run
[5] https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html — systemd
[6] https://man.openbsd.org/ssh.1 — ssh
[7] https://download.samba.org/pub/rsync/rsync.1 — rsync
[8] https://raw.githubusercontent.com/meta-llama/llama3/main/LICENSE — llama-license
[9] https://raw.githubusercontent.com/ggml-org/llama.cpp/master/common/arg.cpp — llama-args
[10] https://huggingface.co/blog/assisted-generation — hf-speculative
[13] https://grpc.io/docs/what-is-grpc/core-concepts — child-doc-grpc-core-utf8
[14] https://nginx.org/en/docs/http/ngx_http_grpc_module.html — child-doc-nginx-grpc-utf8
[15] https://learn.microsoft.com/en-us/dotnet/api/system.windows.frameworkelement.datacontext?view=windowsdesktop-10.0 — child-doc-wpf-datacontext-utf8
[16] https://learn.microsoft.com/en-us/dotnet/desktop/winforms/controls/how-to-make-thread-safe-calls — child-doc-forms-thread-utf8
[17] https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.form.showdialog?view=windowsdesktop-10.0 — child-doc-forms-modal-utf8
[18] https://raw.githubusercontent.com/grpc/grpc/v1.76.0/include/grpc/impl/grpc_types.h — child-doc-grpc-defaults-utf8
[19] https://grpc.io/docs/guides/flow-control — child-doc-grpc-flow-utf8
[20] https://grpc.io/docs/guides/deadlines — child-doc-grpc-deadlines-utf8
[21] https://grpc.io/docs/guides/performance — child-doc-grpc-performance-utf8
[22] https://kubernetes.io/docs/reference/kubernetes-api/workload-resources/deployment-v1 — child-doc-k8s-api-utf8
[23] https://kubernetes.io/docs/concepts/workloads/pods/pod-qos — child-doc-k8s-qos-utf8
[24] https://kubernetes.io/docs/concepts/configuration/manage-resources-containers — child-doc-k8s-resources-utf8
[25] https://kubernetes.io/docs/concepts/scheduling-eviction/node-pressure-eviction — child-doc-k8s-eviction-utf8
[26] https://kubernetes.io/docs/concepts/services-networking/network-policies — child-doc-k8s-network-utf8
[27] https://kubernetes.io/docs/concepts/workloads/controllers/deployment — child-doc-k8s-deployment-utf8
[28] https://learn.microsoft.com/en-us/dotnet/desktop/wpf/data — child-doc-wpf-binding-utf8
[29] https://learn.microsoft.com/en-us/dotnet/api/system.windows.datatrigger?view=windowsdesktop-10.0 — child-doc-wpf-trigger-utf8
[30] https://learn.microsoft.com/en-us/dotnet/desktop/wpf/properties/dependency-property-value-precedence — child-doc-wpf-precedence-utf8
[31] https://learn.microsoft.com/en-us/dotnet/api/system.componentmodel.propertychangedeventargs.propertyname?view=net-10.0 — child-doc-wpf-propertyname-utf8
[32] https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/lambda-expressions — child-doc-csharp-lambda-utf8
[33] https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.form.close?view=windowsdesktop-10.0 — child-doc-forms-close-utf8
[34] https://learn.microsoft.com/en-us/dotnet/api/system.windows.forms.control.refresh?view=windowsdesktop-10.0 — child-doc-forms-refresh-utf8
[35] https://learn.microsoft.com/en-us/dotnet/desktop/winforms/data/overview — child-doc-forms-interfaces-utf8
[36] https://raw.githubusercontent.com/dotnet/winforms/b62951ba1586c89e30a199d41286817c86ecf649/src/System.Windows.Forms/System/Windows/Forms/DataBinding/CurrencyManager.cs — child-doc-forms-currency-main-utf8
[37] https://learn.microsoft.com/en-us/archive/msdn-magazine/2004/february/comparing-the-timer-classes-in-the-net-framework-class-library — child-doc-forms-timer-compare-utf8
[38] https://learn.microsoft.com/en-us/windows/win32/winmsg/wm-timer — child-doc-win32-timer-utf8
[39] https://raw.githubusercontent.com/dotnet/winforms/b62951ba1586c89e30a199d41286817c86ecf649/src/System.Windows.Forms/System/Windows/Forms/Control.cs — WinForms control-source
[40] https://raw.githubusercontent.com/dotnet/winforms/b62951ba1586c89e30a199d41286817c86ecf649/src/System.Windows.Forms/System/Windows/Forms/Form.cs — WinForms form-source
[41] https://raw.githubusercontent.com/dotnet/winforms/b62951ba1586c89e30a199d41286817c86ecf649/src/System.Windows.Forms/System/Windows/Forms/Input/KeyEventArgs.cs — WinForms keyeventargs-source
