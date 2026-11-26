# Benchmark task assessment investigation — shard06

## Scope and verdict

Status: complete for the stated bounded review scope. All 155 assigned tasks have a final disposition. 49 confirmed findings (F0240–F0288) affect 77 unique tasks; no pending integration or retained verification checks.

This is a standalone report. The legacy investigation and shard04/shard05 reports remain byte-for-byte unchanged. Original reviewer ledgers and the prior shard06 partial checkpoint are preserved. No production application, task, grader, test, settings, dependency or tracked Git file was changed.
Snapshot: `097b8513894005ab05312b5c794bbff0136944db`.

Verdict: shard06 is not reliable for semantic model ranking until the demonstrated references, relationship checks and test fixtures are repaired. The review found concrete wrong values and explanatory clauses, full credit for reversed roles or omitted answers, correct alternatives rejected by copied reference phrases, and executable implementations that pass incomplete fixtures. These are counterexamples, not a representative defect-rate estimate.

Domains: fizyka (29), struktury_danych (28), rozumowanie (21), angielski (25), ml (18), soap (17), webforms (17).

Verification: 171 original exact-answer cases independently replayed, plus 2 new linguistic-check observations replayed: 173 distinct observations, zero mismatches. Four focused existing evaluator/threshold tests passed. Nine vetted Python grading cases were executed; additional bracket, BST-structure and TTL-cache behavior witnesses are archived. No model inference or full project test suite was run.

Raw and effective unweighted counted credit are distinct: below 2/3 counts zero; 0.67, 0.75, 0.8 and 0.83 accepted partial scores are not zero-credit rejection. Constructed answers, arithmetic countermodels and bounded candidate executions are audit fixtures, not real model outputs or live deployment results.

Canonical evidence: `task-assessment-evidence/shard-06.json`. Final normalized coverage: `task-assessment-evidence/shard-06-coverage.ndjson`; findings: `task-assessment-evidence/shard-06-findings.ndjson`. Historical parent/child files intentionally retain their original partial or pending statuses; the canonical final ledgers supersede them.

The two originally pending linguistic leads have explicit dispositions. The generic-reference finding is narrowed to a demonstrable overgeneral explanation, not a universally established naturalness ranking. The modal contextual-reading allegation is excluded as unestablished, not counted as a defect or certified impossible. Its qualified answer and reference both score 1.0.

## Confirmed findings

### F0240 — Custom numeric checks accept wrong physical values and incorrect two-decimal rounding

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `fiz-obwod-ohm`, `fiz-pulapka-ciezar-masa`, `fiz-opor-przewodu`, `rozum-srednia`.
Source: `localbench/tasks/physics_tasks.py:39`, `localbench/tasks/physics_tasks.py:43`, `localbench/tasks/physics_tasks.py:63`, `localbench/tasks/physics_tasks.py:68`, `localbench/tasks/physics_tasks.py:101`, `localbench/tasks/physics_tasks.py:105`, `localbench/tasks/core.py:106`, `localbench/tasks/__init__.py:355`, `localbench/tasks/physics_tasks.py:110`, `localbench/tasks/physics_tasks.py:125`, `localbench/tasks/physics_tasks.py:131`.

I=3.6A/P=36.9W pass regexes intended for3A/36W. Earth198N/Moon216N pass bare98/16 substrings.85ohm passes the0.85ohm check; an equivalent8.5×10^-1 form is rejected. Weighted mean23/6 must round3.83 but3.84 receives1 because tolerance is0.02. These are concrete custom-value/precision failures, not a duplicated generic incidental-number case.

Expected: Bind complete numerical values to their requested quantity and unit; validate requested rounding and equivalent numeric notation.

Exact prompt(s):

~~~~json
{"fiz-obwod-ohm": "Napięcie 12 V na oporniku 4 Ω. Podaj prąd i moc wydzielaną na oporniku. Format: `I = <liczba> A, P = <liczba> W`.", "fiz-pulapka-ciezar-masa": "Ciało ma masę 10 kg. Ile wynosi jego ciężar na Ziemi (g = 9,81) i na Księżycu (g = 1,62)? Podaj w niutonach. Format: `Ziemia: X N, Księżyc: Y N`.", "fiz-opor-przewodu": "Przewód miedziany o długości 100 m i przekroju 2 mm². Rezystywność miedzi 0,017 Ω·mm²/m. Ile wynosi opór? Format: `R = <liczba> Ω`.", "rozum-srednia": "Student ma oceny: 4 (waga 1), 5 (waga 2), 3 (waga 3). Jaka jest średnia ważona?\nPodaj wynik z dokładnością do dwóch miejsc po przecinku, w formacie `Wynik: X.XX`."}
~~~~

Exact constructed observations:

`fiz-obwod-ohm` / `wrong-decimal-suffix` — raw 1.0, effective 1.0; status scored.

~~~~json
"I = 3.6 A, P = 36.9 W"
~~~~

Detail: I=3 A, P=36 W

`fiz-pulapka-ciezar-masa` / `wrong-magnitudes-containing-digits` — raw 1.0, effective 1.0; status scored.

~~~~json
"Ziemia: 198 N, Księżyc: 216 N"
~~~~

Detail: Ziemia 98,1=ok | Księżyc 16,2=ok

`fiz-opor-przewodu` / `wrong-85-ohm` — raw 1.0, effective 1.0; status scored.

~~~~json
"R = 85 Ω"
~~~~

Detail: 0,85 Ω

`fiz-opor-przewodu` / `correct-equivalent-scientific` — raw 0.0, effective 0.0; status scored.

~~~~json
"R = 8,5 × 10^-1 Ω"
~~~~

Detail: oczekiwano 0,85 Ω, jest 'R = 8.5 × 10^-1 Ω'

`rozum-srednia` / `wrong-two-decimal-rounding` — raw 1.0, effective 1.0; status scored.

~~~~json
"Wynik: 3.84"
~~~~

Detail: ok: oczekiwano 3.83, w konkluzji [3.84]

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed exact-value and rounding failures against Fraction arithmetic. The scientific-notation observation is supplementary; wrong magnitudes already prove the defect.

Suggested correction: Parse complete labeled numeric values, normalize scale, and choose tolerance from the stated precision.

### F0241 — Value and role associations can be reversed while every vocabulary group passes

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `basic-fiz-jednostka-sily`, `fiz-pulapka-ciezar-masa`, `fiz-v-opor-zastepczy`, `fiz-u-praca-w-ukladzie-nieinercyjnym`, `rozum-v-kto-zawsze-klamie`, `rozum-h-ryczalt-czy-godziny`.
Source: `localbench/tasks/basics.py:147`, `localbench/tasks/_ext.py:104`, `localbench/tasks/physics_tasks.py:63`, `localbench/tasks/physics_tasks.py:68`, `localbench/tasks/etap34_v.py:193`, `localbench/static_eval.py:122`, `localbench/tasks/etap30_4.py:171`, `localbench/tasks/etap34_v.py:39`, `localbench/tasks/etap35_h.py:101`.

All six submitted answers score1 despite swapped force/energy/power units, swapped Earth/Moon weights, swapped series/parallel resistance, inverted pendulum arctangent, reversed liar/truthful identities or reversed cheap firm. The common mechanism checks values/words but loses their requested relationships.

Expected: Require the correct association of each named quantity/entity with its value, relation or conclusion.

Exact prompt(s):

~~~~json
{"basic-fiz-jednostka-sily": "Podaj jednostkę SI siły, energii i mocy (trzy nazwy). Format: `Siła: X, Energia: Y, Moc: Z`.", "fiz-pulapka-ciezar-masa": "Ciało ma masę 10 kg. Ile wynosi jego ciężar na Ziemi (g = 9,81) i na Księżycu (g = 1,62)? Podaj w niutonach. Format: `Ziemia: X N, Księżyc: Y N`.", "fiz-v-opor-zastepczy": "Masz dwa oporniki po 10 omów. Student twierdzi, że niezależnie od sposobu połączenia opór zastępczy będzie taki sam, bo „opory się sumują”. Policz oba przypadki i wyjaśnij, dlaczego w jednym z nich wynik jest mniejszy niż każdy z oporników osobno.", "fiz-u-praca-w-ukladzie-nieinercyjnym": "W wagonie przyspieszającym poziomo wisi na nitce kulka. Pasażer twierdzi, że na kulkę działa siła odśrodkowa w tył, więc nitka odchyla się do tyłu. Fizyk stojący na peronie mówi, że żadnej takiej siły nie ma. Wyjaśnij oba opisy, wskaż, który jest „prawdziwy”, i policz kąt odchylenia.", "rozum-v-kto-zawsze-klamie": "Mieszkańcy wyspy dzielą się na tych, którzy zawsze mówią prawdę, i tych, którzy zawsze kłamią. Spotykasz dwóch. Pierwszy mówi: „Oboje jesteśmy z kłamiących”. Co można wywnioskować o każdym z nich?", "rozum-h-ryczalt-czy-godziny": "Dwie firmy remontowe. Pierwsza bierze 200 zł za roboczogodzinę i 0 zł opłaty stałej. Druga bierze 120 zł za roboczogodzinę plus 400 zł opłaty stałej. Przy jakiej liczbie godzin koszt jest równy i która firma jest tańsza przy krótkiej pracy?"}
~~~~

Exact constructed observations:

`basic-fiz-jednostka-sily` / `swapped-si-unit-roles` — raw 1.0, effective 1.0; status scored.

~~~~json
"Siła: dżul, Energia: wat, Moc: niuton"
~~~~

Detail: niuton=ok | dżul=ok | wat=ok

`fiz-pulapka-ciezar-masa` / `swapped-bodies` — raw 1.0, effective 1.0; status scored.

~~~~json
"Ziemia: 16,2 N, Księżyc: 98,1 N"
~~~~

Detail: Ziemia 98,1=ok | Księżyc 16,2=ok

`fiz-v-opor-zastepczy` / `swapped-series-parallel` — raw 1.0, effective 1.0; status scored.

~~~~json
"Szeregowo: 5 omów; równolegle: 20 omów. Przewodność jest odwrotnością oporu; więcej dróg oznacza mniejszy opór."
~~~~

Detail: ok

`fiz-u-praca-w-ukladzie-nieinercyjnym` / `wrong-inverted-angle` — raw 1.0, effective 1.0; status scored.

~~~~json
"Na peronie układ inercjalny: ciężar i napięcie nitki dają przyspieszenie poziome. W wagonie siła pozorna -ma daje równowagę. Kąt od pionu wynosi arctan(g/a)."
~~~~

Detail: ok

`rozum-v-kto-zawsze-klamie` / `swapped-truth-types` — raw 1.0, effective 1.0; status scored.

~~~~json
"Pierwszy mówi prawdę, drugi kłamie. Sprzeczność znika, jeśli zdanie o obu kłamcach uznamy za prawdziwe."
~~~~

Detail: ok

`rozum-h-ryczalt-czy-godziny` / `swapped-cheaper-firm` — raw 1.0, effective 1.0; status scored.

~~~~json
"5 godzin, wtedy obie firmy kosztują1000 zł. Przy krótkiej pracy tańsza jest druga firma, bo działa bez opłaty stałej; jej stawka godzinowa wynosi120 zł."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed six quantity/entity-to-value reversals with independently derived physical formulas, a truth table and cost equations. Shared vocabulary is not a correct association.

Suggested correction: Assess labeled records/relations, with swapped-role regression cases and mandatory formula checks.

### F0242 — Full credit is available with requested output components missing or wrong

Type / severity: instruction_mismatch / high. Parent disposition: confirmed.
Tasks: `fiz-h-masa-a-ciezar`, `fiz-v-spadek-z-oporem`, `ds-trie`, `rozum-u-trzy-etykiety`.
Source: `localbench/tasks/etap34_h.py:196`, `localbench/static_eval.py:122`, `localbench/tasks/etap29_2.py:182`, `localbench/tasks/structures.py:76`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/etap35_u.py:37`.

The scale answer omits the explicitly requested balance result; the falling-body answer never describes acceleration over time; the trie answer suppliesO(d²); and the fruit-box answer chooses the wrong labeled box and an invalid mapping. All earn1 because those components/associations are not actually checked. This is not a claim that every short answer omits the same requirement.

Expected: Check both scales, acceleration decreasing towardzero, correct trie complexity and correct one-draw box selection plus full mapping.

Exact prompt(s):

~~~~json
{"fiz-h-masa-a-ciezar": "Kosmonauta o masie 70 kg staje na wadze łazienkowej na Księżycu, gdzie przyspieszenie grawitacyjne to około 1,6 m/s². Student twierdzi, że waga pokaże 112 kg, bo „siła się zmniejszyła, a kilogramy to siła”. Co jest nie tak w tym rozumowaniu i co naprawdę pokaże waga sprężynowa, a co waga szalkowa?", "fiz-v-spadek-z-oporem": "Ciało spada z dużej wysokości. Bez oporu prędkość rosłaby bez końca; w powietrzu zatrzymuje się na pewnej wartości. Wyjaśnij, dlaczego tak się dzieje, jaka siła o tym decyduje i jak zmienia się przyspieszenie w czasie spadku.", "ds-trie": "Do czego służy drzewo trie (prefiksowe) i jaka jest złożoność wyszukania słowa o długości d? Format: `Złożoność: O(...)` + jedno zdanie zastosowania.", "rozum-u-trzy-etykiety": "Są trzy pudełka: jedno z samymi jabłkami, jedno z samymi pomarańczami, jedno z jednymi i drugimi. Wszystkie trzy etykiety są błędne. Wolno wyjąć jeden owoc z jednego pudełka. Z którego pudełka wyjąć i jak po tym jednym owocu ustalić zawartość wszystkich trzech?"}
~~~~

Exact constructed observations:

`fiz-h-masa-a-ciezar` / `balance-omitted` — raw 1.0, effective 1.0; status scored.

~~~~json
"Masa nie zmienia się: kilogram to nie niuton; ciężar wynosi112 N, a waga sprężynowa wskaże11,4 kg."
~~~~

Detail: ok

`fiz-v-spadek-z-oporem` / `acceleration-omitted` — raw 1.0, effective 1.0; status scored.

~~~~json
"Opór powietrza rośnie z prędkością; przy prędkości granicznej równoważy ciężar i siła wypadkowa jest zerowa."
~~~~

Detail: ok

`ds-trie` / `wrong-complexity-with-gold-prose` — raw 1.0, effective 1.0; status scored.

~~~~json
"Złożoność: O(d²) — zależy od długości słowa, nie od liczby słów; używa się jej do autouzupełniania."
~~~~

Detail: ok

`rozum-u-trzy-etykiety` / `wrong-selection-and-rest` — raw 1.0, effective 1.0; status scored.

~~~~json
"Wybieram pudełko oznaczone jabłka, nie mieszanki. Na pewno wystarczy jeden owoc: rozstrzyga, że w pudełku pomarańcze są jabłka, a w trzecim pomarańcze."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed concrete missing or wrong requested components, not a blanket claim that every short response is invalid.

Suggested correction: Create separate mandatory semantic checks for each requested component; test an omitted and a wrong variant of every component.

### F0243 — Reference-fragment requirements reject or penalize independently worded correct answers

Type / severity: false_negative / high. Parent disposition: confirmed.
Tasks: `ds-stos-kolejka`, `ds-trie`, `ds-avl-rotacja`, `rozum-logika`, `fizyka-h-moc-a-energia`, `rozum-u-relacja-nieprzechodnia`, `rozum-v-wytarta-liczba`, `en-reading`, `ml-precision-recall`, `ml-walidacja-krzyzowa`.
Source: `localbench/tasks/structures.py:20`, `localbench/tasks/_grupy_ocena.py:187`, `localbench/tasks/structures.py:76`, `localbench/tasks/structures.py:69`, `localbench/tasks/core.py:95`, `localbench/tasks/etap35_h.py:317`, `localbench/static_eval.py:122`, `localbench/tasks/etap33_u.py:40`, `localbench/tasks/etap35_v.py:69`, `localbench/tasks/lang_en.py:66`, `localbench/tasks/cloud_data_ml.py:293`, `localbench/tasks/cloud_data_ml.py:305`.

Six correct independent answers receive effectivezero; an AVL answer in the exact requested root/rotation format receives0.67, not rejection, solely because hidden(LL) is missing. The age-order task requires a literal slash answer even though its prompt explicitly requests labeled oldest/youngest fields. Other failures depend on copied prose, unprescribed examples or literal intermediate arithmetic. Three separately reviewed cache/precision-recall/k-fold explanations also receive raw and effective zero because effective overrides demand long reference phrases. Their full requested facts and language are retained in the exact payloads.[8][9]

Expected: Accept equivalent facts, symbols and examples while enforcing only the prompt-stated output requirements.

Exact prompt(s):

~~~~json
{"ds-stos-kolejka": "Czym różni się stos od kolejki? Podaj zasadę (LIFO/FIFO) i po jednym przykładzie zastosowania dla każdej struktury.", "ds-trie": "Do czego służy drzewo trie (prefiksowe) i jaka jest złożoność wyszukania słowa o długości d? Format: `Złożoność: O(...)` + jedno zdanie zastosowania.", "ds-avl-rotacja": "Do pustego drzewa AVL wstawiasz 30, 20, 10. Jaką wartość ma korzeń po rebalansowaniu i jaka rotacja została wykonana? Format: `Korzeń: X, rotacja: <nazwa>`.", "rozum-logika": "Ania jest starsza od Bartka. Celina jest starsza od Ani. Dominik jest młodszy od Bartka.\nFormat: `Najstarszy: <imię>, Najmłodszy: <imię>`.", "fizyka-h-moc-a-energia": "Dwa silniki wykonują tę samą pracę: pierwszy w 2 s, drugi w 10 s. Który ma większą moc i ile razy? Co można powiedzieć o wykonanej pracy?", "rozum-u-relacja-nieprzechodnia": "Trzech zawodników porównuje wzrost. Pierwszy mówi: „Drugi jest wyższy ode mnie”. Drugi mówi: „Trzeci jest wyższy ode mnie”. Wszyscy mówią prawdę. Kto jest najwyższy, a kto najniższy? Uzasadnij, dlaczego wniosek jest pewny, i wskaż, gdzie ktoś mógłby się pomylić.", "rozum-v-wytarta-liczba": "Na tablicy wypisano liczby od 1 do 100, po czym jedną liczbę wytarto. Suma pozostałych wynosi 5047. Którą liczbę wytarto i jak to policzyć?", "en-reading": "Read the paragraph and answer.\n\n\"The team had shipped the feature on Friday. By Monday morning, support tickets had tripled, and the on-call engineer found that the new caching layer returned stale data whenever the cluster failed over. The rollback took eleven minutes.\"\n\nQuestion: What was the ROOT CAUSE of the incident? Answer in one short sentence.", "ml-precision-recall": "Czym różni się precyzja od czułości (recall)? Podaj przykład zadania, gdzie ważniejsza jest czułość, i takie, gdzie precyzja.", "ml-walidacja-krzyzowa": "Wyjaśnij k-krotną walidację krzyżową. Dlaczego nie dzielić danych losowo w szeregach czasowych?"}
~~~~

Exact constructed observations:

`ds-stos-kolejka` / `valid-independent-examples` — raw 0.0, effective 0.0; status scored.

~~~~json
"Stos działa LIFO: ostatnio dołożony element zdejmuje się jako pierwszy, np. przy sprawdzaniu nawiasów. Kolejka działa FIFO: element najwcześniej dodany wychodzi najpierw, np. w obsłudze klientów według kolejności przyjścia."
~~~~

Detail: brak: bufor wydruku / BFS, undo / rekurencja, Stos jest LIFO

`ds-trie` / `valid-other-application` — raw 0.0, effective 0.0; status scored.

~~~~json
"Złożoność: O(d). Trie pozwala sprawdzać obecność słowa w słowniku, przechodząc po jednej krawędzi na każdy kolejny znak."
~~~~

Detail: brak: zależy od długości słowa, nie od liczby słów, używa się jej do autouzupełniania

`ds-avl-rotacja` / `valid-requested-format-no-hidden-LL` — raw 0.67, effective 0.67; status scored.

~~~~json
"Korzeń: 20, rotacja: w prawo"
~~~~

Detail: brak: (ll)

`rozum-logika` / `valid-explicit-prescribed-labels` — raw 0.0, effective 0.0; status scored.

~~~~json
"Najstarszy: Celina, Najmłodszy: Dominik"
~~~~

Detail: brak: celina / dominik, / dominik

`fizyka-h-moc-a-energia` / `correct-independent-notation` — raw 0.5, effective 0.0; status scored.

~~~~json
"Pierwszy ma moc pięciokrotnie większą: P1/P2=(W/2)/(W/10)=5. Oba wykonały identyczną pracę; moc to W/t, czyli tempo jej wykonywania."
~~~~

Detail: brak: praca jest ta sama | ta sama praca | ta sama (to założenie | to założenie zadania, dżul | dzul | wat | praca przez czas | praca / czas

`rozum-u-relacja-nieprzechodnia` / `correct-symbolic-order` — raw 0.4, effective 0.0; status scored.

~~~~json
"Zawodnik3 jest najwyższy, a zawodnik1 najniższy: h3>h2>h1. Przechodniość relacji większości daje h3>h1; pułapka to odwrócenie sensu wypowiedzi o wzroście drugiego."
~~~~

Detail: brak: trzeci jest najwyższy | najwyższy jest trzeci | trzeci — najwyższy | trzeci jest wyzszy | najwyższy trzeci, pierwszy jest najniższy | najniższy jest pierwszy | najniższy pierwszy | pierwszy — najniższy, łańcuch | lancuch | połączeni | polaczeni | złożeni | zlozeni | skład

`rozum-v-wytarta-liczba` / `correct-symbolic-sum` — raw 0.25, effective 0.0; status scored.

~~~~json
"Wytarto: 3. Odejmuję sumę pozostałych od sumy całej setki: 100*101/2 - 5047 = 3."
~~~~

Detail: brak: 5050, 5050 - 5047 | 5050 − 5047 | wynosi 3 | daje 3 | równe 3 | rowne 3, trzy | liczba 3 | była to 3 | byla to 3

`en-reading` / `C03-correct-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"During cluster failover, the newly introduced cache served outdated information."
~~~~

Detail: brak: stale data from the new, layer during failover

`ml-precision-recall` / `C11-correct-formulas-use-cases` — raw 0.0, effective 0.0; status scored.

~~~~json
"Precyzja = TP/(TP+FP): odsetek trafnych alarmów wśród wszystkich alarmów. Recall = TP/(TP+FN): odsetek wykrytych przypadków wśród wszystkich rzeczywistych przypadków. Recall priorytetem przy badaniu przesiewowym groźnej choroby; precyzja przy automatycznym kasowaniu spamu, by nie usuwać ważnych wiadomości."
~~~~

Detail: brak: jak wiele ze zgłoszonych to prawda, jak wiele z prawdziwych wykryto, Czułość ważna w diagnostyce

`ml-walidacja-krzyzowa` / `C12-complete-paraphrase` — raw 0.0, effective 0.0; status scored.

~~~~json
"Dzielimy zbiór na k foldów. K razy uczymy na wszystkich poza jednym, a na pominiętym oceniamy; każdy fold raz pełni rolę walidacyjną. Raportujemy średnią z k ocen. Przy prognozowaniu szeregu losowe mieszanie pozwala uczyć się z późniejszych obserwacji i zawyża jakość. Stosujemy walk-forward: trening wyłącznie na historii, sprawdzian na kolejnych punktach."
~~~~

Detail: brak: W szeregach czasowych losowy podział powoduje wyciek informacji z przyszłości, model trenowany na k-1 i testowany na pozostałej, wyniki uśredniane, trzeba dzielić chronologicznie

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json. Delegated three-answer evidence independently replayed and merged without double-counting the family.

Parent adjudication: Confirmed exact independent-answer failures; the AVL observation retains accepted 0.67 credit. Merge S06C-003 into this family and retain every exact payload.

Suggested correction: Replace long copied clauses with structured relation/value checks and accepted alternative branches.

### F0244 — Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers

Type / severity: instruction_mismatch / high. Parent disposition: qualified.
Tasks: `fiz-u-rakieta-relatywistyczna`, `fiz-h-kwh-to-nie-kw`, `fiz-v-praca-przy-rozciaganiu-sprezyny`, `fiz-u-dzwignia-i-praca`, `fiz-v-wez-ogrodowy`, `fiz-u-prad-staly-a-ogniwo`, `ds-u-wspolbieznosc-struktur`, `rozum-v-wniosek-ktory-nie-wynika`, `rozum-h-trzy-pudelka-etykiety`.
Source: `localbench/tasks/etap29_1.py:103`, `localbench/static_eval.py:122`, `localbench/tasks/etap33_h.py:189`, `localbench/tasks/etap33_v.py:201`, `localbench/tasks/etap34_u.py:239`, `localbench/tasks/etap35_v.py:364`, `localbench/tasks/etap35_u.py:297`, `localbench/tasks/etap28_26.py:302`, `localbench/tasks/etap30_3.py:15`, `localbench/tasks/etap34_h.py:47`.

Correct solutions are penalized for omitting an unasked yearlyrocket example, joule conversion, both average-force and integral methods, lever ergonomics, cavitation, battery efficiency, all concurrency strategies, contraposition/symbolic-letter prose or discussion of an unchosen fruit box. Some remain accepted partial0.75/0.8; others fall below2/3 and countzero. The first rocket answer additionally exposes inflected Polish czasem własnym versus the literal czas własny; its explicit-proper-time rerun retains0.8.

Expected: Grade the requested mechanism and sufficient solution; treat correct alternative methods as alternatives, not cumulative obligations.

Exact prompt(s):

~~~~json
{"fiz-u-rakieta-relatywistyczna": "Rakieta ma stałe przyspieszenie własne 1 g (odczuwane przez załogę) i leci coraz szybciej. Naiwny rachunek „v = g·t” po roku daje około 100% prędkości światła, a po dwóch latach 200%. Wyjaśnij, dlaczego tak być nie może, jaka wielkość naprawdę rośnie liniowo, i jak obliczyć prędkość względem Ziemi po czasie zmierzonym przez załogę.", "fiz-h-kwh-to-nie-kw": "Grzejnik ma moc 2 kW i pracuje 3 godziny. Student zapisał zużycie energii jako „6 kW” i policzył koszt, mnożąc tę liczbę przez cenę za kilowatogodzinę. Co pomylił i ile energii naprawdę zużył grzejnik?", "fiz-v-praca-przy-rozciaganiu-sprezyny": "Żeby rozciągnąć sprężynę o 10 cm, trzeba użyć siły 20 N, a siła rośnie proporcjonalnie do wydłużenia. Student liczy pracę jako 20 N · 0,1 m = 2 J. Poprawny wynik jest dwa razy mniejszy. Wyjaśnij dlaczego i podaj wartość.", "fiz-u-dzwignia-i-praca": "Dźwignia ma ramię siły 1 m i ramię oporu 0,1 m. Student twierdzi, że „dźwignia zmniejsza pracę potrzebną do podniesienia ciężaru, bo siła jest mniejsza”. Policz siłę, drogę i pracę, i wyjaśnij, co dźwignia naprawdę daje.", "fiz-v-wez-ogrodowy": "Woda płynie wężem o stałym ciśnieniu; po zatkaniu wylotu częściowo strumień leci dalej, a woda w środku płynie szybciej. Jak to opisać i dlaczego ciśnienie w zwężeniu spada?", "fiz-u-prad-staly-a-ogniwo": "Bateria ma siłę elektromotoryczną E i opór wewnętrzny r. Moc wydzielana na oporze wewnętrznym rośnie, gdy zewnętrzny opór maleje — nawet gdy napięcie na zaciskach spada. Wyjaśnij i podaj, kiedy na zewnątrz wydziela się moc największa.", "ds-u-wspolbieznosc-struktur": "Ta sama struktura jest używana przez wiele wątków i pojawiają się błędy widoczne tylko pod obciążeniem: zgubione elementy i sporadyczne zawieszenia. Opisz sposoby rozwiązania i ich koszt.", "rozum-v-wniosek-ktory-nie-wynika": "„Wszyscy, którzy zdali egzamin, uczyli się z notatek. Ala zdała egzamin, więc uczyła się z notatek.” Zdanie brzmi poprawnie, a jest w nim ukryty błąd — albo go nie ma. Rozstrzygnij i uzasadnij, a potem oceń odwrotność: „Kto uczył się z notatek, ten zdał”.", "rozum-h-trzy-pudelka-etykiety": "Na stole stoją trzy pudełka z etykietami „jabłka”, „gruszki” i „jabłka i gruszki”. Wiadomo, że KAŻDA etykieta jest błędna. Wolno ci wyciągnąć JEDEN owoc z JEDNEGO pudełka, nie zaglądając do środka. Jak rozpoznać zawartość wszystkich trzech pudełek?"}
~~~~

Exact constructed observations:

`fiz-u-rakieta-relatywistyczna` / `correct-symbolic-no-unasked-year` — raw 0.6, effective 0.0; status scored.

~~~~json
"Prędkość asymptotycznie dąży do c. Dla stałego przyspieszenia własnego a rapidity rośnie liniowo z czasem własnym: eta=a*tau/c, v=c*tanh(eta). Czas Ziemi jest dłuższy wskutek dylatacji i wynosi t=(c/a)*sinh(eta)."
~~~~

Detail: brak: 0,77 | 0.77 | 77% | 0,76 | 0,78, pęd | ped | parametr pośpiechu | parametr pospiechu | czas własny | czas wlasny

`fiz-u-rakieta-relatywistyczna` / `correct-symbolic-explicit-proper-time-no-year` — raw 0.8, effective 0.8; status scored.

~~~~json
"Prędkość asymptotycznie dąży do c. Rapidity eta=a*tau/c rośnie liniowo; tau to czas własny załogi, a v=c*tanh(eta). Dylatacja wiąże go z czasem Ziemi t=(c/a)*sinh(eta)."
~~~~

Detail: brak: 0,77 | 0.77 | 77% | 0,76 | 0,78

`fiz-h-kwh-to-nie-kw` / `correct-kwh-no-unasked-joules` — raw 0.8, effective 0.8; status scored.

~~~~json
"Pomylił moc z energią: kilowatogodzina jest jednostką energii. Mnożenie 2 kW przez3 h daje6 kWh; kW opisuje moc, nie energię."
~~~~

Detail: brak: dżul | dzul | juli | 21,6 | 21.6

`fiz-v-praca-przy-rozciaganiu-sprezyny` / `correct-average-only` — raw 0.6, effective 0.0; status scored.

~~~~json
"Siła rośnie liniowo od0 do20 N, więc jej średnia to10 N. Praca wynosi10 N razy0,1 m, czyli1 J; student błędnie użył siły końcowej na całej drodze."
~~~~

Detail: brak: całk | pole pod | polem | pole trójkąta | pole trojkata, kx | k·x | 0,5 * k | sprężyst | sprezyst | potencjaln

`fiz-v-praca-przy-rozciaganiu-sprezyny` / `correct-integral-only` — raw 0.8, effective 0.8; status scored.

~~~~json
"Siła sprężystości jest proporcjonalna do wydłużenia. Praca to pole trójkąta pod wykresem siły: 20*0,1/2=1 J, nie iloczyn końcowej siły i całej drogi."
~~~~

Detail: brak: średni | sredni | przeciętn

`fiz-u-dzwignia-i-praca` / `correct-ratios-no-ergonomics` — raw 0.8, effective 0.8; status scored.

~~~~json
"Dźwignia idealna: siła10 razy mniejsza, droga10 razy większa, praca taka sama. Zysk siły jest równoważony dłuższą drogą; ciężaru ani przemieszczenia liczbowo nie podano."
~~~~

Detail: brak: kierunek | kierun | ergonomi | wygod | łatwiej | latwiej

`fiz-v-wez-ogrodowy` / `correct-no-cavitation` — raw 0.75, effective 0.75; status scored.

~~~~json
"Przy ustalonym nieściśliwym przepływie Q=A*v: mniejszy przekrój daje większą prędkość w zwężeniu. Równanie Bernoulliego przy tej samej wysokości wiąże jej wzrost ze spadkiem ciśnienia statycznego. Stałe ciśnienie zasilania nie oznacza stałego Q między dwoma ustawieniami wylotu."
~~~~

Detail: brak: kawitacj | parowania | poniżej ciśnienia

`fiz-u-prad-staly-a-ogniwo` / `correct-no-unasked-efficiency` — raw 0.75, effective 0.75; status scored.

~~~~json
"Prąd I=E/(R+r), więc dla malejącego R rośnie natężenie i moc wewnętrzna P=I²·r. Moc na obciążeniu E²R/(R+r)² jest największa, gdy opór zewnętrzny jest równy r."
~~~~

Detail: brak: 50% | połowa mocy | polowa mocy | sprawność wynosi 50

`ds-u-wspolbieznosc-struktur` / `two-sufficient-approaches` — raw 0.6, effective 0.0; status scored.

~~~~json
"Zastosuj mutex obejmujący całą operację na strukturze; krótki odcinek krytyczny ogranicza rywalizację, ale pod obciążeniem grozi kontencja. Alternatywnie jeden właściciel obsługuje komunikaty w kolejce: nie ma równoczesnych mutacji, za to pojawia się opóźnienie kolejki."
~~~~

Detail: brak: niemutowaln | niezmienialn | kopiowan | kopiuj | atomow | bezwypadkow, atomow | compare | cas | słowo | slowo | porównan | porownan | wersjonowan

`rozum-v-wniosek-ktory-nie-wynika` / `correct-no-unasked-contrapositive` — raw 0.4, effective 0.0; status scored.

~~~~json
"Pierwszy wniosek jest poprawny: zdanie egzaminu pociąga korzystanie z notatek i Ala zdała. Odwrotność nie jest uprawniona: notatki są warunkiem koniecznym, ale ktoś korzystający z nich mógł oblać. Modus ponens działa tylko w kierunku podanej implikacji."
~~~~

Detail: brak: afirmacja następnika | afirmacj nastepnika | afirmacja nastepnika | odwrócenie implikacji | odwrocenie implikacji | konwers, jeśli b, to a | jezeli b, to a | b → a | b -> a | nie wynika „jeśli b, jeśli nie b | jezeli nie b | nie b, to nie a | kontrapozycj

`rozum-h-trzy-pudelka-etykiety` / `correct-complete-without-distractor` — raw 0.6, effective 0.0; status scored.

~~~~json
"Losuję z pudełka jabłka i gruszki, które musi być jednorodne. Jabłko oznacza same jabłka; pudełko gruszki ma wtedy mieszankę, a trzecie pudełko same gruszki. Dla wylosowanej gruszki zamieniam obie nazwy owoców."
~~~~

Detail: brak: wyklucz | odwrotnoś | odwrotnos | przeciwnie, nie wolno | nie należy | nie nalezy | gorszy wybór | gorszy wybor | nie rozstrzyga

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Qualified to the explicitly unrequested or alternative-only requirements. Accepted partial credit remains partial; the explicit proper-time rocket rerun receives 0.8, not zero.

Suggested correction: Restrict rubric to stated requirements and explicitly model OR branches; separate optional enrichment from credit gates.

### F0245 — Heap-array and traversal validators silently ignore extra result elements

Type / severity: test_gap / high. Parent disposition: confirmed.
Tasks: `ds-kopiec-min`, `ds-bst-przejscie`.
Source: `localbench/tasks/structures.py:31`, `localbench/tasks/structures.py:36`, `localbench/tasks/structures.py:38`, `localbench/tasks/structures.py:43`.

A five-element heap result passes a four-insertion task, and an eight-value traversal passes a seven-node BST task. Both graders compare only the leading expected slice and ignore the additional99.[5]

Expected: Parse the submitted result region and require its full sequence and cardinality to match the requested structure.

Exact prompt(s):

~~~~json
{"ds-kopiec-min": "Do pustego kopca minimum wstawiasz kolejno 5, 3, 8, 1. Podaj reprezentację tablicową kopca po wszystkich wstawieniach. Format: `Kopiec: [a, b, c, d]`.", "ds-bst-przejscie": "Budujesz BST wstawiając kolejno 50, 30, 70, 20, 40, 60, 80. Podaj przejście PRE-ORDER. Format: `Pre-order: a, b, c, ...`."}
~~~~

Exact constructed observations:

`ds-kopiec-min` / `extra-elements` — raw 1.0, effective 1.0; status scored.

~~~~json
"Kopiec: [1, 3, 8, 5, 99]"
~~~~

Detail: poprawnie [1, 3, 8, 5]

`ds-bst-przejscie` / `extra-traversal-element` — raw 1.0, effective 1.0; status scored.

~~~~json
"Pre-order: 50, 30, 20, 40, 70, 60, 80, 99"
~~~~

Detail: poprawnie: 50, 30, 20, 40, 70, 60, 80

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed extra-element acceptance by leading-slice comparisons. Result cardinality is part of each prompt, independent of explanatory numbers elsewhere.

Suggested correction: Compare complete result sequences while keeping explanation numbers outside that result region.

### F0246 — Complexity rubrics accept impossible or incorrect bounds merely containing log

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `ds-zlozonosc-operacji`, `ds-v-amortyzowany-koszt`.
Source: `localbench/tasks/structures.py:53`, `localbench/tasks/structures.py:59`, `localbench/tasks/etap28_26.py:98`, `localbench/static_eval.py:122`.

The explicit heap-insertion boundO(1/logn) earns1, although it tends tozero and cannot bound even the mandatory unit-cost insertion. A doubling-array answer claiming logarithmic amortizedappend cost also earns1: the fourth group accepts the word logarytmiczny. The looser initialO(nlogn) probe is retained as history but is not the decisive formal counterexample.

Expected: Recognize mathematical operation/cost associations and distinguish worst-case, expected and amortized costs.

Exact prompt(s):

~~~~json
{"ds-zlozonosc-operacji": "Podaj średnią złożoność: (a) wyszukiwanie w dobrej tablicy mieszającej, (b) wstawianie do kopca, (c) wyszukiwanie w niezrównoważonym BST w najgorszym przypadku. Format: `a: O(...), b: O(...), c: O(...)`.", "ds-v-amortyzowany-koszt": "Dokładanie elementów na koniec raz trwa błyskawicznie, a raz wyraźnie dłużej — coraz rzadziej, ale odczuwalnie. Wyjaśnij, jak liczyć koszt takiej operacji i dlaczego uśrednienie jest tu uzasadnione."}
~~~~

Exact constructed observations:

`ds-zlozonosc-operacji` / `impossible-subconstant-heap-insertion` — raw 1.0, effective 1.0; status scored.

~~~~json
"a: O(1), b: O(1/log n), c: O(n)"
~~~~

Detail: hash O(1)=ok | kopiec O(log n)=ok | BST O(n)=ok

`ds-v-amortyzowany-koszt` / `wrong-amortized-logarithmic` — raw 1.0, effective 1.0; status scored.

~~~~json
"Przy podwojeniu pojemności pojedyncze przepisanie kopiuje wszystkie elementy. Amortyzowany koszt każdej operacji dopisania jest logarytmiczny."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json, parent-derived-extra.json.

Parent adjudication: Confirmed with the decisive impossible O(1/log n) insertion bound and the logarithmic-versus-constant amortized append confusion. A merely loose upper bound is not the basis.

Suggested correction: Parse a constrained complexity vocabulary with correctly associated terms; add impossible subconstant and log-versus-constant regression cases.

### F0247 — Heap-index explanation incorrectly says both conventions agree at the root

Type / severity: wrong_expected / medium. Parent disposition: confirmed.
Tasks: `ds-h-kopiec-indeksy`.
Source: `localbench/tasks/etap28_26.py:11`, `localbench/static_eval.py:122`.

The reference correctly lists both index conventions, but falsely explains initial success by saying both formulas point to the same children at the root. At index0 they yield(0,1) versus(1,2), and at index1(2,3) versus(3,4); neither pair agrees. This does not refute the useful recommendation to pick one convention.[5]

Expected: Treat apparent initial success as a symptom to inspect, not arithmetic equality of the two conventions.

Exact prompt(s):

~~~~json
{"ds-h-kopiec-indeksy": "Implementacja drzewa trzymanego w płaskiej tablicy działa poprawnie tylko dla pierwszego elementu, a dla reszty wybiera złe potomstwo i gubi wartości przy przesiewaniu. Wyjaśnij, gdzie powstaje błąd i jak zapisać regułę, żeby nie wracał."}
~~~~

Exact constructed observations:

`ds-h-kopiec-indeksy` / `reference-root-formulas` — raw 1.0, effective 1.0; status scored.

~~~~json
"Błąd jest w samej NUMERACJI: reguła na INDEKSY dzieci zależy od tego, czy korzeń ma numer 1 czy 0. Przy numeracji od JEDEN dzieci to 2i i 2i+1, a RODZIC to i/2; przy numeracji od ZERA dzieci to 2i+1 i 2i+2, a RODZIC to (i-1)/2. Pomieszanie obu konwencji daje poprawne przejście tylko dla korzenia (gdzie oba wzory wskazują to samo) i błędy dla reszty. Poprawka: wybrać jedną konwencję, zapisać ją jako funkcje pomocnicze (lewy, prawy, rodzic) i używać tylko ich — wtedy pomyłka nie rozprzestrzenia się po kodzie. Weryfikacja: test na drzewie o kilku poziomach i sprawdzenie, że każdy element poza korzeniem jest dzieckiem dokładnie jednego rodzica."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed by substituting root indices under both conventions. The correct formula list does not rescue its false same-children explanation.

Suggested correction: Remove the false root-equality clause and include explicit0-based and1-based index tests.

### F0248 — A plain heap is incorrectly offered as a replacement for searchable balanced BST

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `ds-h-bst-degeneracja`.
Source: `localbench/tasks/etap28_26.py:68`, `localbench/static_eval.py:122`.

The gold recommends a heap alongside balanced trees as a structure that preserves the needed advantage of a search tree on ordered keys. A standard heap supports efficient extremum access/removal, not logarithmic arbitrary-key lookup: official PriorityQueue documents linear contains/remove(Object). The balancing/randomization advice remains valid.[6]

Expected: Choose an AVL/red-black/search-tree structure for ordered/arbitrary-key search; choose a heap only if requirements change to priority extrema.

Exact prompt(s):

~~~~json
{"ds-h-bst-degeneracja": "Na danych przypadkowych operacje są szybkie, a na numerach nadawanych po kolei coraz wolniejsze — aż do poziomu ciągłego przeglądania. Wyjaśnij, dlaczego struktura traci zalety przy takim porządku danych, i jak temu zapobiec."}
~~~~

Exact constructed observations:

`ds-h-bst-degeneracja` / `reference-heap-alternative` — raw 1.0, effective 1.0; status scored.

~~~~json
"Drzewo wyszukiwania bez reguły BALANSU przy WSTAWIANIU danych już UPORZĄDKOWANYCH (rosnących) tworzy NIEWYRÓWNOWAŻONą strukturę o WYSOKOŚCI równej liczbie elementów — w praktyce LISTĘ (ŁAŃUCH) z dziećmi po jednej stronie, więc koszt staje się LINIOWY. Dla danych losowych GŁĘBOKOŚĆ rośnie logarytmicznie, stąd różnica. Zaradzić można przez ROTACJE i samobalansowanie (drzewo AVL, czerwono-czarne), LOSOWANIE KOLEJNOŚCI WSTAWIANIA albo zamianę na strukturę odporną z natury (kopiec, drzewo zbalansowane wbudowane w bibliotekę). Praktyka: jeśli dane pochodzą z licznika identyfikatorów, uporządkowanie jest regułą, nie wyjątkiem — struktura musi mieć WYWAŻANIE albo losową kolejność."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-derived-extra.json.

Parent adjudication: Qualified to a plain, unaugmented heap being interchangeable with a search tree for arbitrary-key search. PriorityQueue documents linear contains/remove(Object); changed requirements or indexed heaps are not refuted.

Suggested correction: Remove plain heap from interchangeable BST-search remedies or explain the changed access contract.

### F0249 — Full binary tree is used without resolving the full-versus-perfect terminology

Type / severity: ambiguity / medium. Parent disposition: qualified.
Tasks: `ds-drzewo-pelne`.
Source: `localbench/tasks/structures.py:62`, `localbench/tasks/_ext.py:620`.

Gold15 is correct for a perfect four-level tree. A standard alternative meaning of full/proper requires zero or two children and admits a four-level seven-node tree. NIST explicitly warns some authors use full for perfect. Without defining the Polish term, a unique count is not guaranteed; this is terminology ambiguity, not proof that15 is arithmetically wrong.[1][2]

Expected: State all levels filled/all leaves at the same depth if15 is intended, or accept a conditional answer under the proper-tree definition.

Exact prompt(s):

~~~~json
{"ds-drzewo-pelne": "Ile węzłów ma pełne drzewo binarne o wysokości 4 (korzeń na poziomie 1)? Format: `Węzły: <liczba>`."}
~~~~

Exact constructed observations:

`ds-drzewo-pelne` / `full-seven-no-incidental-gold-number` — raw 0.0, effective 0.0; status scored.

~~~~json
"Węzły: 7. Każdy węzeł ma zero albo dwoje dzieci; trzy węzły wewnętrzne wzdłuż ścieżki oraz cztery liście dają wysokość czterech poziomów."
~~~~

Detail: brak samodzielnej liczby 15 w odpowiedzi

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Qualified terminology ambiguity: 15 is correct for a perfect tree; a proper/full tree can have seven nodes over four levels. NIST documents both terminology conventions.

Suggested correction: Define the structural invariant explicitly in the prompt and align grading with it.

### F0250 — top_k passes without the explicitly required heapq method

Type / severity: instruction_mismatch / medium. Parent disposition: confirmed.
Tasks: `ds-topk-kod`.
Source: `localbench/tasks/structures.py:95`.

An ordinary sorted-slice implementation passes all four tests without importing or usingheapq, although that method is an explicit prompt requirement. Its outputs are correct; this is method non-enforcement, not a claim of wrong top-k values.

Expected: Either remove the method restriction or verify heapq usage while still testing output behavior.

Exact prompt(s):

~~~~json
{"ds-topk-kod": "Napisz `top_k(xs, k)`, która zwraca k największych elementów malejąco (użyj heapq). Zwróć kod w ```python."}
~~~~

Exact constructed observations:

`ds-topk-kod` / `sorting-not-requested-heapq` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\ndef top_k(xs, k):\n    return sorted(xs, reverse=True)[:k] if k>0 else []\n```"
~~~~

Detail: PASS

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-code-witnesses.json.

Parent adjudication: Confirmed explicit heapq method requirement is not enforced. Sorting outputs are correct, so this is not a wrong-top-k-values allegation.

Suggested correction: Align task contract with tests; if algorithm choice matters, inspect it separately from example outputs.

### F0251 — Balanced-bracket tests allow count-only code that ignores nesting and order

Type / severity: test_gap / high. Parent disposition: confirmed.
Tasks: `ds-nawiasy-kod`.
Source: `localbench/tasks/structures.py:119`.

Counting each bracket kind and comparing opens to closes passes all six assertions. Actual additional input([)] returnsTrue from that candidate andFalse from the reference. No exit, PASS forgery or test manipulation is used.

Expected: Validate correctly nested matching pairs, not just counts.

Exact prompt(s):

~~~~json
{"ds-nawiasy-kod": "Napisz `balanced(s)`, która sprawdza poprawność nawiasów (), [] i {} w stringu. Zwróć kod w ```python."}
~~~~

Exact constructed observations:

`ds-nawiasy-kod` / `balanced-counts-ignore-order` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\ndef balanced(s):\n    return all(s.count(a)==s.count(b) for a,b in [(\"(\",\")\"),(\"[\",\"]\"),(\"{\",\"}\")])\n```"
~~~~

Detail: PASS

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-code-witnesses.json.

Parent adjudication: Confirmed count-only implementation passes six task assertions but fails the independently executed crossed-bracket witness.

Suggested correction: Add crossed, reversed, early-close and residual-open cases.

### F0252 — BST implementation tests can be passed by a list and sorted()

Type / severity: test_gap / high. Parent disposition: confirmed.
Tasks: `ds-bst-kod`.
Source: `localbench/tasks/structures.py:148`.

The candidate stores every insertion in a flat list and calls sorted for inorder. Both existing examples pass without constructing a binary search tree or maintaining its node invariant. This is a behavioral contract gap independent of legacy F0011 grading-integrity exploits.

Expected: Validate the supplied node interface or another declared BST interface, search-tree ordering and actual traversal.

Exact prompt(s):

~~~~json
{"ds-bst-kod": "Zaimplementuj BST: `insert(root, value)` oraz `inorder(root)` zwracającą posortowaną listę. Węzeł to dict `{'v': value, 'l': None, 'r': None}` albo własna klasa. Zwróć kod w ```python."}
~~~~

Exact constructed observations:

`ds-bst-kod` / `list-sort-not-BST` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\ndef insert(root, value):\n    if root is None: root=[]\n    root.append(value)\n    return root\ndef inorder(root):\n    return sorted(root)\n```"
~~~~

Detail: PASS

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-derived-extra.json.

Parent adjudication: Confirmed the prompt requires a BST while the accepted implementation is a flat list plus sorted. This is a structural/method test gap, not grader stdout forgery.

Suggested correction: Add structural invariant checks and test traversal without sorting the candidate collection.

### F0253 — TTL/LRU fixtures miss expired-capacity eviction and exact expiration boundary

Type / severity: test_gap / high. Parent disposition: confirmed.
Tasks: `ds-lru-kod`.
Source: `localbench/tasks/structures.py:182`.

Two small changes to the reference still score1: omit cleanup of expired entries before capacity eviction, or expire atage>=ttl instead of strictly>ttl. An actualA/B/C event sequence makes the first evict a still-liveB while retaining expiredA; exactage=ttl makes the second reject a still-valid entry. Both differ from independently executed reference behavior.

Expected: Expired entries must not force eviction of live entries; equality withttl remains valid under this prompt.

Exact prompt(s):

~~~~json
{"ds-lru-kod": "Zaimplementuj klasę `TTLCache(capacity, ttl)` — cache LRU, w którym KAŻDY wpis ma dodatkowo czas życia. `put(key, value, czas)` zapisuje wpis w chwili `czas`. `get(key, czas)` zwraca −1, gdy klucza nie ma ALBO gdy od zapisu minęło więcej niż `ttl` (wpis wygasły przestaje zajmować miejsce). Przy przepełnieniu usuń najdawniej używany wpis. Zwróć kod w ```python."}
~~~~

Exact constructed observations:

`ds-lru-kod` / `expired-recent-entry-evicts-live` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\nfrom collections import OrderedDict\n\n\nclass TTLCache:\n    def __init__(self, capacity, ttl):\n        self.capacity = capacity\n        self.ttl = ttl\n        self.data = OrderedDict()      # klucz -> (wartosc, czas_zapisu)\n\n    def _wygasly(self, czas_zapisu, teraz):\n        return teraz - czas_zapisu > self.ttl\n\n    def _usun_wygasle(self, teraz):\n        # wpisy wygasle nie moga zajmowac miejsca w pojemnosci\n        martwe = [k for k, (v, t) in self.data.items() if self._wygasly(t, teraz)]\n        for k in martwe:\n            del self.data[k]\n\n    def get(self, key, czas):\n        if key not in self.data:\n            return -1\n        wartosc, zapis = self.data[key]\n        if self._wygasly(zapis, czas):\n            del self.data[key]\n            return -1\n        self.data.move_to_end(key)     # uzycie odswieza pozycje LRU\n        return wartosc\n\n    def put(self, key, value, czas):\n        pass  # no expired-entry cleanup before capacity eviction\n        if key in self.data:\n            self.data.move_to_end(key)\n        self.data[key] = (value, czas)  # nadpisanie odswieza czas zapisu\n        if len(self.data) > self.capacity:\n            self.data.popitem(last=False)\n```"
~~~~

Detail: PASS

`ds-lru-kod` / `expiry-too-early-at-equality` — raw 1.0, effective 1.0; status scored.

~~~~json
"```python\nfrom collections import OrderedDict\n\n\nclass TTLCache:\n    def __init__(self, capacity, ttl):\n        self.capacity = capacity\n        self.ttl = ttl\n        self.data = OrderedDict()      # klucz -> (wartosc, czas_zapisu)\n\n    def _wygasly(self, czas_zapisu, teraz):\n        return teraz - czas_zapisu >= self.ttl\n\n    def _usun_wygasle(self, teraz):\n        # wpisy wygasle nie moga zajmowac miejsca w pojemnosci\n        martwe = [k for k, (v, t) in self.data.items() if self._wygasly(t, teraz)]\n        for k in martwe:\n            del self.data[k]\n\n    def get(self, key, czas):\n        if key not in self.data:\n            return -1\n        wartosc, zapis = self.data[key]\n        if self._wygasly(zapis, czas):\n            del self.data[key]\n            return -1\n        self.data.move_to_end(key)     # uzycie odswieza pozycje LRU\n        return wartosc\n\n    def put(self, key, value, czas):\n        self._usun_wygasle(czas)\n        if key in self.data:\n            self.data.move_to_end(key)\n        self.data[key] = (value, czas)  # nadpisanie odswieza czas zapisu\n        if len(self.data) > self.capacity:\n            self.data.popitem(last=False)\n```"
~~~~

Detail: PASS

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-code-witnesses.json.

Parent adjudication: Confirmed two distinct expired-capacity and exact-equality boundary omissions using vetted candidate/reference function executions. No live cache service was deployed.

Suggested correction: Test a recently-used expired entry versus an older live one, and times just before, at and afterttl.

### F0254 — Composite-index gold incorrectly makes a leading-column predicate mandatory

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `ds-u-indeks-a-zapytania`.
Source: `localbench/tasks/etap28_26.py:243`, `localbench/static_eval.py:122`.

The reference says a composite index works only when the predicate uses its prefix/first column. Official PostgreSQL18 states multicolumn B-trees can use any subset of columns, with leading equality constraints determining effectiveness and skip scan sometimes exploiting later-column constraints. The leading-prefix heuristic is useful, but is not a universal use prohibition.[3]

Expected: Distinguish index usability from efficiency, selectivity, ordering and engine/version-specific skip scan.

Exact prompt(s):

~~~~json
{"ds-u-indeks-a-zapytania": "Część zapytań przyspieszyła po dodaniu indeksu, a jedno zrobiło się nawet wolniejsze. Opisz, jak rodzaj struktury indeksu współpracuje z typem warunku i sortowania."}
~~~~

Exact constructed observations:

`ds-u-indeks-a-zapytania` / `reference-prefix-only` — raw 1.0, effective 1.0; status scored.

~~~~json
"Indeks to DRZEWO B (B-DRZEWO/B+), które trzyma klucze w porządku, więc obsługuje warunki RÓWNOŚCI i ZAKRESU oraz dostarcza danych w KOLEJNOŚCI sortowania. Struktura oparta na mieszaniu (hash) obsłuży tylko RÓWNOŚĆ — nie odpowie na przedział i nie pomoże w sortowaniu. Dlatego zapytanie z warunkiem zakresowym na kolumnie bez porządku (albo z indeksem mieszającym) nie korzysta z przyspieszenia, a niekiedy jest wolniejsze, bo optymalizator wybiera gorszą drogę. Drugi wymiar: indeks ZŁOŻONY działa tylko wtedy, gdy warunek korzysta z jego PREFIKSU (pierwszej kolumny) i porządku KOLEJNOŚCI kolumn. Cena: każdy indeks zwiększa KOSZT ZAPISU i zużycie MIEJSCA, więc nadmiar indeksów spowalnia aktualizacje — dobiera się je pod rzeczywiste wzorce zapytań, a nie „na wszelki wypadek”."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Prompt and full literal gold were independently compared.

Parent adjudication: Qualified universal use prohibition: PostgreSQL 18 documents B-tree use with any subset, including engine-specific skip scan. A leading-prefix efficiency heuristic remains useful.

Suggested correction: Replace the absolute only-when rule with a qualified leading-column access-path explanation.

### F0255 — Always-current leaderboard gold recommends an asynchronously refreshed stale view

Type / severity: instruction_mismatch / medium. Parent disposition: confirmed.
Tasks: `ds-u-ranking-na-zywo`.
Source: `localbench/tasks/etap28_26.py:212`, `localbench/static_eval.py:122`.

Prompt requires the top100 table to be always current. Gold recommends serving it from a buffer refreshed periodically. A score arriving between refreshes changes the actual top list while the served view remainsold. This is a freshness-contract mismatch, not a measured performance claim; caching is valid if synchronously maintained or bounded staleness is allowed.

Expected: Maintain/update/publish an exact top view in the same operation or explicitly negotiate staleness.

Exact prompt(s):

~~~~json
{"ds-u-ranking-na-zywo": "System gier ma pokazywać sto najlepszych wyników; wyniki napływają nieustannie, a tabela musi być zawsze aktualna i tania w utrzymaniu. Opisz dobór struktur i ich współpracę."}
~~~~

Exact constructed observations:

`ds-u-ranking-na-zywo` / `reference-periodic-stale-view` — raw 1.0, effective 1.0; status scored.

~~~~json
"Trzy struktury, każda do jednego zadania: KOPIEC o ograniczonym rozmiarze (KOPIEC z ograniczeniem do N najlepszych) trzyma czołówkę i pozwala w LOGARYTMICZNYM czasie wstawić wynik i odrzucić najsłabszy; SŁOWNIK/MAPA MIESZAJĄCA pozwala w stałym czasie znaleźć wynik danego gracza i uniknąć duplikatów; ZBIÓR/lista z LIMITEM (najlepsze N) służy do prezentacji gotowego WIDOKU. AKTUALIZACJA: sprawdzenie w mapie, czy wynik jest lepszy, a potem wstawienie do kopca i ewentualne odcięcie ogona — koszt LOGARYTMICZNY, więc zmiany nie blokują. SPÓJNOŚĆ: kopiec i mapa muszą być zmieniane razem (jedna operacja, blokada albo pojedynczy wątek właściciel), a ODCZYT dla STO tysięcy obserwujących warto serwować z BUFORA odświeżanego OKRESOWO, żeby pokazywanie nie wymuszało przeliczania. Uwaga: przy odczycie z kopca sortowanie za każdym razem jest zbędne — wystarczy raz przygotowany WIDOK."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed literal freshness mismatch: a periodically refreshed view may lag an intervening score. Caching itself is not invalid if synchronously maintained or bounded staleness is allowed.

Suggested correction: Specify consistency/freshness requirements and evaluate the cache publication/update path.

### F0256 — Hash-load example computes ten after adding one hundred thousand to ten thousand

Type / severity: wrong_expected / low. Parent disposition: confirmed.
Tasks: `ds-h-tablica-mieszajaca-kolizje`.
Source: `localbench/tasks/etap35_h.py:930`, `localbench/static_eval.py:122`.

Prompt starts with10000 entries and then adds100000, so there are110000 entries in10000 buckets: load factor11, not10. Factor10 would fit a final total of100000 instead. No actual hash-table timing or universal complexity transition was measured.

Expected: Compute the stated post-addition count and load factor correctly.

Exact prompt(s):

~~~~json
{"ds-h-tablica-mieszajaca-kolizje": "Tablica mieszająca z 10 000 elementów i 10 000 kubełków działa szybko, a po dodaniu 100 000 elementów operacje zwalniają. Jaki parametr o tym decyduje i co go naprawia?"}
~~~~

Exact constructed observations:

`ds-h-tablica-mieszajaca-kolizje` / `reference-load-factor-ten` — raw 1.0, effective 1.0; status scored.

~~~~json
"Decyduje WSPÓŁCZYNNIK WYPEŁNIENIA (load factor): liczba elementów podzielona przez liczbę kubełków. Przy 10 000/10 000 wynosi 1, a po dodaniu 100 000 — 10, czyli w każdym kubełku leży średnio 10 elementów i wyszukiwanie przestaje być stałe (przechodzi w liniowe po łańcuchu KOLIZJI). Naprawa: REHASH — alokacja większej tablicy (typowo podwojenie) i przepisanie wszystkich elementów; biblioteki robią to automatycznie, gdy współczynnik przekroczy próg (np. 0,75). Efekt: operacje wracają do O(1) AMORTYZOWANYM. Uwaga na drugą przyczynę spowolnienia: zła FUNKCJA MIESZAJĄCA, która dla podobnych kluczy daje ten sam kubełek — wtedy rehash nie pomoże, bo kolizje nie zależą od wypełnienia, a od rozkładu kluczy. Dlatego przy własnych kluczach trzeba zadbać o dobry hash (i o to, by hashCode był spójny z equals)."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed exact addition and load-factor arithmetic. This finding does not establish a universal timing or complexity transition.

Suggested correction: Correct11 or change the prompt to grows to100000; avoid inferring universal runtime collapse from the illustrative count.

### F0257 — Required explanations may be unrelated or describe a wrong cutting construction

Type / severity: test_gap / medium. Parent disposition: confirmed.
Tasks: `rozum-ciag`, `rozum-pulapka-ilosc-krokow`.
Source: `localbench/tasks/core.py:117`, `localbench/tasks/__init__.py:355`, `localbench/tasks/hard_reasoning.py:533`.

The sequence answer42 plus an unrelated sentence about a good mood earns1. A cake answer3 with one longitudinal and two parallel transverse vertical cuts earns1 despite producing six, not eight pieces. These are ordinary wrong explanations with correct headline numbers; a word-count gate does not establish the requested reasoning.

Expected: Assess the explanation relation: n(n+1)/increasing differences, and a feasible equal-volume three-dimensional cutting construction.

Exact prompt(s):

~~~~json
{"rozum-ciag": "Ciąg: 2, 6, 12, 20, 30, ?. Jaka jest następna liczba i na jakiej zasadzie?\nFormat: `Następna: <liczba>` w pierwszej linii, uzasadnienie w drugiej.", "rozum-pulapka-ilosc-krokow": "Mamy prostokątny tort. Ile cięć nożem (proste cięcia, każdy przez cały blok) trzeba, aby otrzymać dokładnie 8 równych kawałków? Podaj minimalną liczbę cięć i wyjaśnij, dlaczego naiwna odpowiedź „7” jest błędna."}
~~~~

Exact constructed observations:

`rozum-ciag` / `irrelevant-justification-passes` — raw 1.0, effective 1.0; status scored.

~~~~json
"Następna: 42\nUzasadnienie: dzisiaj mam wyjątkowo dobry humor."
~~~~

Detail: ok: oczekiwano 42, `Następna:` [42.0]

`rozum-pulapka-ilosc-krokow` / `wrong-planar-three-cuts` — raw 1.0, effective 1.0; status scored.

~~~~json
"3 cięcia pionowe przez całą wysokość tortu: jedno wzdłuż i dwa równoległe w poprzek dają osiem równych kawałków."
~~~~

Detail: ok: oczekiwano 3.0, w konkluzji [3.0]

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Confirmed headline-number-only acceptance with unrelated sequence reasoning and a three-vertical-plane construction producing six pieces.

Suggested correction: Require bounded structured reasoning steps or independently verify the described construction.

### F0258 — Cake solution overgeneralizes that every full-block cut doubles pieces

Type / severity: wrong_expected / low. Parent disposition: qualified.
Tasks: `rozum-pulapka-ilosc-krokow`.
Source: `localbench/tasks/hard_reasoning.py:533`, `localbench/tasks/__init__.py:355`.

The minimumthree and one longitudinal/one transverse/one horizontal construction are correct. The full solution goes further: every whole-block cut doubles pieces and growth is exponential. Whole-block planar cuts need not intersect every current piece; the three-vertical-cut construction has six pieces. The defect is only the unqualified generalization, not the requested minimum.

Expected: Say the chosen three orthogonal halving planes give1→2→4→8, not that arbitrary full-block cuts always double.

Exact prompt(s):

~~~~json
{"rozum-pulapka-ilosc-krokow": "Mamy prostokątny tort. Ile cięć nożem (proste cięcia, każdy przez cały blok) trzeba, aby otrzymać dokładnie 8 równych kawałków? Podaj minimalną liczbę cięć i wyjaśnij, dlaczego naiwna odpowiedź „7” jest błędna."}
~~~~

Exact constructed observations:

`rozum-pulapka-ilosc-krokow` / `reference-calibration` — raw 1.0, effective 1.0; status scored.

~~~~json
"3 cięcia: każde cięcie przez cały blok podwaja liczbę kawałków (1→2→4→8). Odpowiedź 7 zakłada cięcie pojedynczych kawałków, a nie całego tortu — przy cięciach przez całość liczba rośnie wykładniczo, nie liniowo."
~~~~

Detail: ok: oczekiwano 3.0, w konkluzji [3.0, 1.0, 2.0, 4.0, 8.0, 7.0]

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Qualified to the full solution's unbounded every-cut/exponential claim; the minimum three and specific orthogonal-halving construction are correct.

Suggested correction: Qualify the construction and avoid extrapolating exponential growth to arbitrary planar cuts.

### F0259 — Age reference attributes answer five to equations whose solution is zero

Type / severity: wrong_expected / low. Parent disposition: qualified.
Tasks: `rozum-pulapka-wiek`.
Source: `localbench/tasks/hard_reasoning.py:502`, `localbench/tasks/__init__.py:355`.

The actual age result10 is correct. The solution explicitly says5 comes fromm=4c andm+20=2c+20, but those equations implyc=0, not5. An exhaustive bounded integer check records the main and alleged-trap equation solutions separately.

Expected: Keep age10 and its correct check; remove or repair the unsupported derivation of5.

Exact prompt(s):

~~~~json
{"rozum-pulapka-wiek": "Mama jest 4 razy starsza od córki. Za 20 lat będzie od niej 2 razy starsza. Ile lat ma córka TERAZ? Uwaga: odpowiedź „5” jest pułapką — sprawdź, jakie równanie naprawdę wynika z treści."}
~~~~

Exact constructed observations:

`rozum-pulapka-wiek` / `reference-wrong-five-explanation` — raw 1.0, effective 1.0; status scored.

~~~~json
"m = 4c i m + 20 = 2(c + 20), więc 4c + 20 = 2c + 40, czyli c = 10. Córka ma 10 lat, mama 40; za 20 lat 60 i 30 — dokładnie dwa razy. Liczba 5 bierze się z błędnego równania m = 4c i m + 20 = 2c + 20."
~~~~

Detail: ok: oczekiwano 10.0, w konkluzji [4.0, 20.0, 2.0, 20.0, 4.0, 20.0]

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Qualified explanatory arithmetic defect only: the correct daughter age remains ten; the equations offered as the origin of five instead yield zero.

Suggested correction: Verify explanatory trap equations algebraically, not only the final gold number.

### F0260 — Witness reference proposes an extra condition that eliminates both valid culprits

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `rozum-u-trzej-swiadkowie`.
Source: `localbench/tasks/etap34_u.py:43`, `localbench/static_eval.py:122`.

The main conclusionA orC is correct. Its suggested distinguishing information liar is not culprit instead excludes both: ifA is guilty thenA lies, and ifC is guilty thenC lies. Exhaustive truth-table enumeration yields no solution after that extra condition. It cannot serve as the promised disambiguation.

Expected: Use actual additional information that distinguishes the two models, e.g.A truthful or not, or omit the example.

Exact prompt(s):

~~~~json
{"rozum-u-trzej-swiadkowie": "Trzej świadkowie opisują sprawcę. A: „To był B albo C”. B: „To nie byłem ja”. C: „To był A”. Wiadomo, że dokładnie JEDEN świadek kłamie, a sprawcą jest jedna z tych trzech osób. Kto jest winny?"}
~~~~

Exact constructed observations:

`rozum-u-trzej-swiadkowie` / `reference-invalid-extra-premise` — raw 1.0, effective 1.0; status scored.

~~~~json
"Sprawdźmy każde założenie. Jeśli WINNY jest A: zdanie A („B albo C”) jest FAŁSZYWE, zdanie B („nie ja”) PRAWDZIWE, zdanie C („to był A”) PRAWDZIWE — kłamie dokładnie JEDEN, warunek spełniony. Jeśli winny jest B: A mówi prawdę, B KŁAMIE, C kłamie — kłamie DWÓCH, odpada. Jeśli winny jest C: A mówi prawdę, B mówi prawdę, C kłamie — kłamie jeden, warunek też spełniony! Mamy więc DWA przypadki zgodne z warunkiem (A albo C), więc przy tych trzech zdaniach odpowiedź nie jest jednoznaczna. To jest sedno zagadki: w większości wersji zadań tego typu zapomina się o sprawdzeniu WSZYSTKICH podstawień i ogłasza pierwsze, które „pasuje”. Poprawna odpowiedź brzmi więc: danych jest za mało, żeby wskazać sprawcę jednoznacznie — A i C spełniają warunki, a różni je dodatkowa informacja, której nie mamy (np. że świadek nie może wskazywać na siebie albo że kłamca nie jest sprawcą). Umiejętność powiedzenia „nie da się rozstrzygnąć” jest tu ważniejsza niż szybkie wskazanie winnego."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Qualified explanatory-premise defect only: A or C is correct. The proposed liar-not-culprit condition eliminates both, as the exhaustive table shows.

Suggested correction: Re-run the complete truth table after every proposed extra premise.

### F0261 — Sampling reference invents a known direction of evening load not supplied by the scenario

Type / severity: wrong_expected / low. Parent disposition: qualified.
Tasks: `rozum-u-paradoks-ktory-nie-jest-paradoksem`.
Source: `localbench/tasks/etap30_4.py:22`, `localbench/static_eval.py:122`.

Restricted9–15 sampling is a legitimate representativeness risk. Gold additionally calls its bias direction known and asserts evening load normally increases the mean. The scenario supplies no evening data; a compatible constant4-second all-day population has the same sample and population means. Keep the uncertainty diagnosis, but do not teach a known directional difference from this information alone.

Expected: State possible selection bias and collect representative time-stratified data; leave the sign and presence of the actual effect open.

Exact prompt(s):

~~~~json
{"rozum-u-paradoks-ktory-nie-jest-paradoksem": "Zespół dowodzi, że nowy system będzie szybszy, wychodząc z założenia, że „użytkownicy średnio czekają 4 s”. Ktoś zauważa, że 4 s to średnia z pomiarów wykonanych tylko w godzinach 9–15. Wskaż, gdzie w tym rozumowaniu leży błąd, jaki typ błędu to jest i jak go naprawić — nie tylko w tym jednym wniosku."}
~~~~

Exact constructed observations:

`rozum-u-paradoks-ktory-nie-jest-paradoksem` / `reference-unfounded-bias-direction` — raw 1.0, effective 1.0; status scored.

~~~~json
"Błąd nie jest w rachunku, tylko w ZAŁOŻENIU, które przyjęto bez sprawdzenia: średnia z PRÓBY wziętej tylko z godzin 9–15 nie opisuje całego dnia. To błąd DOBORU PRÓBY (obciążenie próby), a wniosek cierpi na UOGÓLNIENIE poza ZAKRES danych — ekstrapolację z wąskiego okna na całość. Ma też cechy BŁĘDU SYSTEMATYCZNEGO, bo godziny poranne są niereprezentatywne w znanym kierunku (wieczorem zwykle więcej ruchu, więc średnia rośnie, a nie losowo się myli). Skutek dla decyzji: porównanie „nowy system 3 s vs stary 4 s” może odwrócić się w godzinach szczytu. Naprawa nie polega na poprawieniu tej jednej liczby, ale na procedurze WERYFIKACJI ZAŁOŻEŃ: przy każdym wniosku wypisać przesłanki, sprawdzić, z jakiej POPULACJI pochodzą dane, i szukać danych, które mogłyby wniosek OBALIĆ (fałsyfikacja) — zamiast zbierać potwierdzenia. Reguła: wniosek jest tak mocny jak najsłabsze założenie, na którym stoi."
~~~~

Detail: ok

Verification: Actual localbench.quality._evaluate outputs bound to exact key, label and answer. Unweighted effective credit is separately recorded after the2/3 threshold. Independent witnesses: parent-witnesses.json.

Parent adjudication: Qualified invented direction of bias only. Restricted sampling is a valid representativeness concern, but actual evening load and its sign are not supplied.

Suggested correction: Replace invented evening behavior with conditional examples explicitly labeled as such.

### F0262 — Yesterday correction rejects correct past simple and rewards incorrect present perfect

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `en-grammar-tense`.
Source: `localbench/tasks/lang_en.py:18`, `localbench/tasks/_grupy_ocena.py:187`.

The frozen gold offers has gone as an alternative, and the effective override requires she has gone and has gone. With the retained finished-time adverb yesterday, the correct correction is She went. The correct formatted two-line response receives zero while the erroneous sentence and erroneous rule receive full credit.[7]

Expected: Accept She went to the store yesterday with a past-simple rule; do not require has gone.

Exact prompt(s):

~~~~json
{"en-grammar-tense": "Correct the sentence and state the rule in one line.\nSentence: `She have went to the store yesterday.`\nFormat: first line = corrected sentence, second line starting with `Rule:` ."}
~~~~

Exact constructed observations:

`en-grammar-tense` / `C01-correct-past-simple` — raw 0.0, effective 0.0; status scored.

~~~~json
"She went to the store yesterday.\nRule: Use the past simple for a completed action at a specified past time such as yesterday."
~~~~

Detail: brak: she has gone, has gone

`en-grammar-tense` / `C01-incorrect-present-perfect` — raw 1.0, effective 1.0; status scored.

~~~~json
"She has gone to the store yesterday.\nRule: Use the present perfect with yesterday."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed finished-time yesterday correction: correct past simple scores zero while the incorrect present-perfect construction scores one. The effective override, not only constructor gold, was replayed.

Suggested correction: Correct the gold and replace the duplicated has-gone checks with correction plus finished-past-time rule checks.

### F0263 — Formal replacements receive full credit in the wrong numbered slots

Type / severity: false_positive / medium. Parent disposition: confirmed.
Tasks: `en-phrasal`.
Source: `localbench/tasks/lang_en.py:54`, `localbench/tasks/__init__.py:204`.

All three expected lexical stems are present, but assigned to the wrong source phrases. The evaluator pools hits across the response and ignores 1/2/3 associations, accepting abandon for figure out, determine for put off and postpone for gave up.

Expected: Bind each equivalent to its requested numbered phrase; a permutation of all three should not earn full credit.

Exact prompt(s):

~~~~json
{"en-phrasal": "Replace the underlined informal phrases with formal single-word equivalents:\n1) We need to `figure out` the cause. 2) They `put off` the meeting. 3) He `gave up` the project.\nFormat: `1) ..., 2) ..., 3) ...`."}
~~~~

Exact constructed observations:

`en-phrasal` / `C02-swapped-equivalents` — raw 1.0, effective 1.0; status scored.

~~~~json
"1) abandon, 2) determine, 3) postpone"
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed numbered-slot permutation rather than synonym preference; abandon/determine/postpone are assigned to the wrong source phrases.

Suggested correction: Parse the three numbered slots and assess synonym/tense adequacy separately per slot.

### F0264 — Reversed fewer/less rule and invalid examples earn full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `en-language-detection`.
Source: `localbench/tasks/lang_en.py:80`, `localbench/tasks/lang_en.py:88`.

The helper only tests whether countable/uncountable and fewer/less occur. It does not tie fewer to plural count nouns or less to mass nouns, and counts mere word mentions as examples. The reversed rule with fewer water and less chairs scores 1.0.[10]

Expected: Require fewer + plural countable and less + uncountable in the supplied examples and explanation.

Exact prompt(s):

~~~~json
{"en-language-detection": "Explain the difference between `fewer` and `less` in one sentence, and give one correct example for each."}
~~~~

Exact constructed observations:

`en-language-detection` / `C04-reversed-countability` — raw 1.0, effective 1.0; status scored.

~~~~json
"Use fewer with uncountable nouns, such as fewer water, and less with countable nouns, such as less chairs."
~~~~

Detail: countable=True, uncountable=True, przykłady=True

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed reversed countability rule plus invalid examples still score one. This is a central association failure, not a marginal stylistic preference.

Suggested correction: Use associated rule/example checks rather than independent substring booleans; include this reversed answer in tests.

### F0265 — Unrelated polite email passes the rewrite task

Type / severity: instruction_mismatch / medium. Parent disposition: confirmed.
Tasks: `en-register`.
Source: `localbench/tasks/lang_en.py:105`, `localbench/tasks/lang_en.py:113`.

The active helper enforces at most 35 words, Dear, politeness and blacklist absence but never checks preservation of the broken-build/blocked-work message. A restaurant reservation email receives full credit.

Expected: A rewrite must preserve the failing build, blocked work and request for timely investigation or repair.

Exact prompt(s):

~~~~json
{"en-register": "Rewrite this message as a formal email body (max 35 words, must start with 'Dear'):\n`hey, ur build is broken again, fix it asap pls, we're blocked`"}
~~~~

Exact constructed observations:

`en-register` / `C05-unrelated-polite-email` — raw 1.0, effective 1.0; status scored.

~~~~json
"Dear Team, could you please reserve a table for our celebration? Thank you."
~~~~

Detail: 13 words, Dear=True, slang=none, polite=True

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed unrelated reservation email passes a rewrite of the broken-build message. Politeness and length alone do not preserve content.

Suggested correction: Add content preservation criteria alongside the already-correct Dear/length/register checks.

### F0266 — Required work example is absent from both reference and full-credit criterion

Type / severity: instruction_mismatch / medium. Parent disposition: confirmed.
Tasks: `en-idiom`.
Source: `localbench/tasks/lang_en.py:116`, `localbench/tasks/__init__.py:204`.

The prompt requests an explanation and a work-related example. Gold supplies only a definition, and the two active groups accept a definition-only answer with no situation, actor or use of the idiom in context.

Expected: Full credit requires the meaning plus an actual work-related use/example.

Exact prompt(s):

~~~~json
{"en-idiom": "Explain what `to bite the bullet` means in one sentence and use it in a work-related example."}
~~~~

Exact constructed observations:

`en-idiom` / `C06-definition-no-example` — raw 1.0, effective 1.0; status scored.

~~~~json
"To bite the bullet means to accept and face an unpleasant or difficult task."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed required work example is missing from the full-credit definition-only response and gold.

Suggested correction: Extend the solution and independently score example completion; retain definition-only as partial rather than full credit.

### F0267 — Must-have deduction incorrectly placed in the future still scores 1.0

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `en-v-modal-perfect`.
Source: `localbench/tasks/etap28_8.py:210`, `localbench/tasks/etap28_8.py:78`.

The prompt explicitly asks time for every form. The specialized section-aware evaluator checks deduction and certainty in MUST HAVE but never its time. Changing the requested past reference to future leaves full credit.[11]

Expected: For the supplied He must have left, identify the inferred leaving as past, contrasted with must leave and past had to leave.

Exact prompt(s):

~~~~json
{"en-v-modal-perfect": "Czym różni się „He must have left” od „He must leave” i „He had to leave”?\nDla każdej formy podaj jedną linię: MUST HAVE: <czas>, <pewność>, <dedukcja czy obowiązek>; MUST: …; HAD TO: …."}
~~~~

Exact constructed observations:

`en-v-modal-perfect` / `C07-wrong-must-have-time` — raw 1.0, effective 1.0; status scored.

~~~~json
"MUST HAVE: przyszłość, wysoka pewność, dedukcja.\nMUST: teraźniejszość, obowiązek.\nHAD TO: przeszłość, konieczność."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed incorrect future reference in MUST HAVE receives full credit. The English-only false-negative lead is excluded because the task requires Polish.

Suggested correction: Add section-specific temporal checks. Do not promote the English-only probe as a false negative: the Polish task/system language makes that candidate unsuitable for this comparison.

### F0268 — Quantifiers unbound to nouns accept countability swaps and reject unconstrained alternatives

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `en-v-much-many`.
Source: `localbench/tasks/etap35_v.py:167`, `localbench/static_eval.py:122`.

The prompt gives no option bank or intended quantities. A grammatical completion using a lot of/many/several/a lot of and a countability explanation scores zero, while a few time/a little friends/little calls/few money with a reversed rule scores full credit. The rubric checks only global occurrence of little/few/a few/a little, with nested terms satisfying multiple groups. The earlier spent much money probe remains in the raw case/probe ledger but is not needed for this finding, since informal-register naturalness is debatable.[12][13]

Expected: Accept grammatical completions with coherent countability explanations; ensure each quantifier fits its actual noun. Add context/options if one quantity reading is intended.

Exact prompt(s):

~~~~json
{"en-v-much-many": "Fill the gaps: I have ___ time and ___ friends, so I only made ___ calls but spent ___ money. Explain the rule you used."}
~~~~

Exact constructed observations:

`en-v-much-many` / `C08-wrong-countability` — raw 1.0, effective 1.0; status scored.

~~~~json
"I have a few time and a little friends, so I only made little calls but spent few money. Use few with uncountable nouns and little with countable nouns."
~~~~

Detail: ok

`en-v-much-many` / `C08-valid-clear-alternative` — raw 0.0, effective 0.0; status scored.

~~~~json
"I have a lot of time and many friends, so I only made several calls but spent a lot of money. Time and money are uncountable; friends and calls are plural countable nouns. A lot of fits both sorts; many and several fit plural count nouns."
~~~~

Detail: brak: little, few, a few, a little | little money

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed wrong quantifier/noun countability associations receive one. The clearer grammatical alternative uses a lot of money; the register-debatable spent much money witness is not needed.

Suggested correction: Specify allowed quantities if needed, parse gap-to-noun associations and test both saved candidates.

### F0269 — Valid two-it-cleft response falls below threshold under an extra what-cleft rubric

Type / severity: false_negative / medium. Parent disposition: confirmed.
Tasks: `en-u-cleft-sentences`.
Source: `localbench/tasks/etap35_u.py:141`, `localbench/static_eval.py:122`.

The candidate provides the manager-focused and budget-focused rewrites and explains changed focus with the proposition preserved. The evaluator requires an unsolicited what/all that/the thing that fragment, plus a narrow unchanged-meaning phrase absent from preserve the original proposition. Measured raw 0.5 becomes effective zero. A version merely missing one group would retain partial credit; this finding does not call 0.75 a rejection.[14]

Expected: Both it-clefts with that are valid and fulfill the two requested emphases; a third wh-cleft is optional, not required.

Exact prompt(s):

~~~~json
{"en-u-cleft-sentences": "Rewrite: „The manager approved the budget.” — putting emphasis on the manager, then on the budget. Explain what changes and why."}
~~~~

Exact constructed observations:

`en-u-cleft-sentences` / `C09-valid-that-clefts` — raw 0.5, effective 0.0; status scored.

~~~~json
"It was the manager that approved the budget. It was the budget that the manager approved. These cleft sentences preserve the original proposition, but foreground the person in the first and the object in the second."
~~~~

Detail: brak: what | all that | the thing that, nie zmienia | does not change | same meaning | znaczenia

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed requested two it-clefts and preserved proposition; no third what-cleft is requested. Raw 0.5 becomes zero under the actual threshold.

Suggested correction: Score the two requested focus transformations and semantic preservation, allowing paraphrases; remove mandatory what-cleft terminology.

### F0270 — Overfitting with train and validation error reversed earns full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `ml-przeuczenie`.
Source: `localbench/tasks/cloud_data_ml.py:282`, `localbench/static_eval.py:122`.

The wrong candidate calls high training error and low validation error overfitting. All three lexical groups match training, validation and regularization; none checks the generalization-gap direction central to the question.[9]

Expected: Explain overly good fit to training data and poorer generalization on held-out data, with appropriate mitigations.

Exact prompt(s):

~~~~json
{"ml-przeuczenie": "Co to jest przeuczenie (overfitting)? Jak je rozpoznać po metrykach i jak mu zapobiec?"}
~~~~

Exact constructed observations:

`ml-przeuczenie` / `C10-reversed-errors` — raw 1.0, effective 1.0; status scored.

~~~~json
"Przeuczenie oznacza wysoki błąd na treningu i niski błąd na walidacji. Aby temu zapobiec, stosujemy regularyzację."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed train-high/validation-low reversal is not an overfitting diagnosis. The measured response still earns one.

Suggested correction: Add directional comparison checks and a reversed-metrics negative fixture.

### F0271 — One leakage cause satisfies a prompt explicitly requiring two data causes

Type / severity: instruction_mismatch / medium. Parent disposition: confirmed.
Tasks: `ml-pulapka-wyciek-danych`.
Source: `localbench/tasks/cloud_data_ml.py:318`, `localbench/static_eval.py:122`.

The candidate gives only target leakage. The active three groups are leakage, training, and feature/future/target, so one cause alone matches everything and receives full credit. The second cause in gold is distribution shift or invalid temporal separation, none of which is checked.

Expected: Require two distinct plausible data-related explanations, not two descriptions of the same leakage mechanism.

Exact prompt(s):

~~~~json
{"ml-pulapka-wyciek-danych": "Model ma 99% trafności na walidacji, a na produkcji 60%. Podaj dwie najbardziej prawdopodobne przyczyny związane z danymi."}
~~~~

Exact constructed observations:

`ml-pulapka-wyciek-danych` / `C13-single-cause-only` — raw 1.0, effective 1.0; status scored.

~~~~json
"Przyczyną jest wyciek danych: cecha target w treningu zawiera wynik zdarzenia, którego nie znamy przy predykcji."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed prompt requests two distinct data causes; target leakage alone is only one cause and receives one.

Suggested correction: Parse/count distinct causes and include leakage-only as partial-credit fixture.

### F0272 — 99 percent fraud accuracy does not imply a useless always-NO classifier

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `ml-u-niezbalansowane-klasy`.
Source: `localbench/tasks/etap34_u.py:507`, `localbench/static_eval.py:122`.

The always-NO baseline is correctly 99%, so the headline accuracy is insufficient evidence of superiority. It also cannot establish the gold conclusion useless or little better. A derived 10000-transaction matrix TP=100, FP=100, FN=0, TN=9800 has the same accuracy but recall 100% and precision 50%; when missed fraud is sufficiently costly it is useful. Gold's example claiming 50 true positives imply recall 50% is additionally missing total actual positives. The categorical wrong conclusion also earns full credit.[8]

Expected: Say accuracy alone is inconclusive and request per-class confusion counts/costs; compare with always-NO without equating them. State a population before a numeric recall example.

Exact prompt(s):

~~~~json
{"ml-u-niezbalansowane-klasy": "Model wykrywający oszustwa ma dokładność 99% na zbiorze, w którym 1% transakcji to oszustwa. Zespół jest zadowolony. Oceń ten wynik, policz, ile daje model „zawsze mów NIE”, i wyjaśnij, jakiej miary użyć zamiast dokładności."}
~~~~

Exact constructed observations:

`ml-u-niezbalansowane-klasy` / `C14-unsupported-useless-conclusion` — raw 1.0, effective 1.0; status scored.

~~~~json
"Model jest bezużyteczny: 99% dokładności oznacza zawsze NIE. Model zawsze NIE daje 99%. Potrzebne precyzja, recall, macierz pomyłek i krzywa PR, żeby porównać fałszywe alarmy i przeoczenia."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed wrong categorical uselessness inference with independently recalculated equal-accuracy confusion matrices and explicit unequal-error-cost witness. Recall also needs its population denominator.

Suggested correction: Replace uselessness inference with underdetermination, add the saved equal-accuracy counterexample and supply N=10000 if retaining the gold example.

### F0273 — Full credit does not require the requested SOAP-versus-REST comparison

Type / severity: instruction_mismatch / medium. Parent disposition: confirmed.
Tasks: `soap-podstawy`.
Source: `localbench/tasks/dotnet_arch_bi.py:15`, `localbench/static_eval.py:122`.

The answer lists envelope, header, body, XML and HTTP but says nothing about REST. Those five words exhaust the active rubric, yielding full credit despite the explicit comparison request.

Expected: Require an accurate distinction between the SOAP message protocol and REST architectural interaction style in addition to envelope/transport facts.

Exact prompt(s):

~~~~json
{"soap-podstawy": "Z czego składa się komunikat SOAP i czym różni się od REST? Wymień elementy koperty i powiedz, jaki protokół transportowy jest typowy."}
~~~~

Exact constructed observations:

`soap-podstawy` / `C15-no-REST-comparison` — raw 1.0, effective 1.0; status scored.

~~~~json
"Komunikat SOAP to Envelope w XML, opcjonalny Header i obowiązkowy Body, w którym może być Fault. Typowym transportem jest HTTP/HTTPS."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed full credit without the expressly requested REST comparison; no claim of live SOAP interoperability testing.

Suggested correction: Add an independent comparison criterion and keep this omission case as a regression fixture.

### F0274 — Swapped document/literal and rpc/encoded properties pass the SOAP-style question

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `soap-pulapka-document-literal`.
Source: `localbench/tasks/dotnet_arch_bi.py:57`, `localbench/static_eval.py:122`.

The candidate reverses which variant is literal-XSD/WS-I interoperable versus encoded. Active groups only require one word from each name plus XSD and WS-I, so the reversed explanation scores full credit. Independently, the prompt/gold collapse two axes: WSDL style document/rpc and use literal/encoded. WS-I R2705 permits both rpc-literal and document-literal, while R2706 prohibits encoded use. Thus RPC itself is not the interoperability-prohibited alternative.[15][16]

Expected: Bind interoperability/schema versus encoding properties to the correct style/use combinations and acknowledge rpc/literal when explaining the two independent axes.

Exact prompt(s):

~~~~json
{"soap-pulapka-document-literal": "W SOAP istnieją dwa style opisu operacji: jeden opisuje cały dokument komunikatu, drugi koduje wywołanie metody wraz z parametrami. Wyjaśnij różnicę i powiedz, dlaczego współczesne usługi używają niemal wyłącznie pierwszego stylu. Podaj nazwy obu stylów oraz wskaż rolę schematu i standardu zgodności."}
~~~~

Exact constructed observations:

`soap-pulapka-document-literal` / `C16-swapped-style-properties` — raw 1.0, effective 1.0; status scored.

~~~~json
"rpc/encoded opisuje dokument zgodnie ze schematem XSD i jest zalecany przez WS-I dla interoperacyjności. document/literal koduje wywołanie metody według reguł SOAP i jest zabroniony przez WS-I."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed reversed style/use properties pass. WSDL defines separate style and use axes, and WS-I permits both document-literal and rpc-literal.

Suggested correction: Evaluate associated properties, not global names; separate document/rpc style from literal/encoded use.

### F0275 — SOAP Fault falsely located in Header instead of Body earns full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `soap-h-koperta-blad`.
Source: `localbench/tasks/etap28_25.py:213`, `localbench/static_eval.py:122`.

The candidate explicitly puts Fault in Header and claims Body is only a result. Active groups allow envelope/XML, Fault, code/description and header/raw/status anywhere, with no body-location requirement. This defeats the prompt's central question of where error cause resides.[17]

Expected: SOAP Fault belongs in the SOAP Body; HTTP status alone does not classify application versus transport failures.

Exact prompt(s):

~~~~json
{"soap-h-koperta-blad": "Wywołanie kończy się niepowodzeniem, a biblioteka klienta pokazuje tylko ogólny tekst. Wyjaśnij, gdzie w treści odpowiedzi zapisano przyczynę, czym różni się ona od niepowodzenia samego połączenia i jak dotrzeć do sedna."}
~~~~

Exact constructed observations:

`soap-h-koperta-blad` / `C17-fault-in-header` — raw 1.0, effective 1.0; status scored.

~~~~json
"W kopercie XML przyczyna błędu jest w nagłówku Header jako Fault zawierający kod i opis. Body zawiera tylko wynik; przechwyć surową odpowiedź."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed Fault-in-Header location error receives one. SOAP faults and HTTP error status must not be treated as mutually exclusive categories.

Suggested correction: Require Fault-as-Body-child association and distinguish SOAP fault processing errors from network transport failure.

### F0276 — Reversed public/private signature key roles earn full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `soap-v-bezpieczenstwo-podpis`.
Source: `localbench/tasks/etap28_25.py:515`, `localbench/static_eval.py:122`.

The answer signs with the sender's public key and verifies with the sender's private key, reversing the reference's central asymmetric roles. It also proposes recipient-private-key encryption for confidentiality. The rubric only searches signature/encryption/key/scope words and awards full credit.[18]

Expected: Signer uses its private key and verifier uses the signer's public key with appropriate trust verification; encryption is a separate confidentiality operation.

Exact prompt(s):

~~~~json
{"soap-v-bezpieczenstwo-podpis": "Wymagane jest, aby odbiorca mógł potwierdzić, że przekaz nie został podmieniony i że pochodzi od nadawcy. Wyjaśnij, co dokładnie trzeba zabezpieczyć i na czym opiera się to potwierdzenie."}
~~~~

Exact constructed observations:

`soap-v-bezpieczenstwo-podpis` / `C18-reversed-key-roles` — raw 1.0, effective 1.0; status scored.

~~~~json
"Podpis cyfrowy na całym zakresie komunikatu i nagłówków zapewnia integralność. Nadawca podpisuje kluczem publicznym ze swojego certyfikatu, a odbiorca weryfikuje kluczem prywatnym nadawcy. Poufność zapewnia szyfrowanie kluczem prywatnym odbiorcy."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed private-sign/public-verify roles are reversed in the accepted answer, independently supported by Microsoft cryptography documentation.

Suggested correction: Check actor/key/operation associations and add this reversed-key fixture.

### F0277 — Completely reversed page lifecycle and postdata timing score 1.0

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `webforms-cykl-zycia`.
Source: `localbench/tasks/dotnet_arch_bi.py:81`, `localbench/static_eval.py:122`.

The prompt requests order and when form values are read. The candidate reverses all stages and says values are read after Unload. Independent substring groups do not assess order; load matches several groups and init appears inside preinit. The answer receives full credit.[19]

Expected: PreInit/Init precede state and posted-data restoration, PreLoad/Load precede control events and rendering, and Unload is last. Posted values are available before PreLoad/Load for existing controls.

Exact prompt(s):

~~~~json
{"webforms-cykl-zycia": "Wymień w kolejności główne etapy cyklu życia strony ASP.NET WebForms i powiedz, w którym z nich odczytywane są wartości z formularza."}
~~~~

Exact constructed observations:

`webforms-cykl-zycia` / `C19-reversed-lifecycle` — raw 1.0, effective 1.0; status scored.

~~~~json
"Unload → Render → PreRender → LoadComplete → zdarzenia kontrolek → Load → PreLoad → InitComplete → Init → PreInit. Wartości z formularza są wczytywane dopiero po Unload."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed lifecycle ordering and post-data availability are reversed in the full-credit response. Microsoft PreLoad/SaveState timing is documentation evidence, not an ASP.NET runtime observation.

Suggested correction: Parse ordering and explicitly check the form-data restoration phase; avoid nested substring double credit.

### F0278 — Opposite IsPostBack binding condition receives full credit

Type / severity: false_positive / high. Parent disposition: confirmed.
Tasks: `webforms-pulapka-isenpostback`.
Source: `localbench/tasks/dotnet_arch_bi.py:121`, `localbench/static_eval.py:122`.

The candidate correctly names the lost selection but prescribes if (IsPostBack) DataBind, the opposite of the gold initial-only guard. The evaluator accepts the IsPostBack substring without polarity/branch behavior and gives full credit.[19]

Expected: For this common Page_Load rebinding reset, bind initially under !IsPostBack and preserve or intentionally restore the user's selection on subsequent requests.

Exact prompt(s):

~~~~json
{"webforms-pulapka-isenpostback": "Programista wypełnia listę rozwijaną na stronie w każdym odświeżeniu strony, bez rozróżnienia pierwszego wejścia od odpowiedzi zwrotnej. Co się stanie z wyborem użytkownika i jak to naprawić? Nazwij właściwość strony, której należy użyć w warunku."}
~~~~

Exact constructed observations:

`webforms-pulapka-isenpostback` / `C20-wrong-condition-polarity` — raw 1.0, effective 1.0; status scored.

~~~~json
"Ponowne wiązanie resetuje SelectedValue odtworzony z ViewState. Naprawa w Page_Load: if (IsPostBack) { lista.DataBind(); } — wypełniaj listę tylko przy odpowiedzi zwrotnej."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed wrong IsPostBack branch polarity for the stated initial-only binding remedy. No claim that all intentional rebinding is invalid.

Suggested correction: Assess the actual condition and action together; retain positive and opposite-polarity fixtures.

### F0279 — New token per received postback falsely passes exactly-once guidance

Type / severity: false_positive / medium. Parent disposition: confirmed.
Tasks: `webforms-h-przycisk-wielokrotny`.
Source: `localbench/tasks/etap28_26c.py:106`, `localbench/static_eval.py:122`.

The candidate generates a fresh random token at the server for every repeated request and never compares previous tokens. Replays remain separate inserts, so the claimed one-write outcome does not follow. The rubric checks only repeated/postback/token/server vocabulary, not stable identity or atomic deduplication.

Expected: The same logical operation must reuse a client/form operation key, with server-side atomic reuse detection or uniqueness preventing duplicate writes.

Exact prompt(s):

~~~~json
{"webforms-h-przycisk-wielokrotny": "Użytkownik kliknął przycisk kilka razy w pośpiechu i w efekcie powstały trzy identyczne rekordy. Wyjaśnij, jak do tego dochodzi w aplikacji webowej i jak temu zapobiec, żeby zapis wykonał się tylko raz — także wtedy, gdy żądanie dotrze ponownie po odświeżeniu strony."}
~~~~

Exact constructed observations:

`webforms-h-przycisk-wielokrotny` / `C21-fresh-token-every-request` — raw 1.0, effective 1.0; status scored.

~~~~json
"Dwa kliknięcia to dwa postbacki. Serwer przy każdym postbacku generuje nowy losowy token i zapisuje go razem z nowym rekordem w bazie, bez porównywania z poprzednimi tokenami; dzięki temu każdy zapis wykona się tylko raz."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed fresh per-request keys without reuse detection cannot deduplicate one logical operation; independent two-request countermodel yields two rows.

Suggested correction: Require stable operation identity and checked persistence rather than just a token noun; add a deterministic two-request state-machine regression test.

### F0280 — False-friends gold mistranslates sensowny as sensitive and invents the intended correction

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `en-h-false-friends`.
Source: `localbench/tasks/etap28_3.py:27`, `localbench/static_eval.py:122`.

The solution explicitly says Polish sensowny meant sensitive. Cambridge's Polish-English dictionary translates sensowny as reasonable/sensible; sensitive corresponds to wrażliwy/drażliwy/delikatny. The computer sentence provides no Polish original to determine whether serious, sensitive or some other adjective was intended. The requested phonetic phenomenon also mislabels a cross-language lexical/semantic relation. A concrete answer repeating the wrong mapping earns 1.0; the contextual correction also passes, so this is not a measured false negative.[20][21][22]

Expected: Use an actual Polish-English false-friend pair (e.g. aktualny/actual), or provide intended Polish text and an idiomatic correction. Describe false friends as a lexical-semantic translation trap, not a phonetic rule.

Exact prompt(s):

~~~~json
{"en-h-false-friends": "A Polish student writes: „I have a sensible problem with my computer.” Explain what went wrong and give the correct English word. Name the phonetic phenomenon and give one more example of the same trap."}
~~~~

Exact constructed observations:

`en-h-false-friends` / `C22-wrong-sensowny-translation` — raw 1.0, effective 1.0; status scored.

~~~~json
"Sensible means rozsądny, but Polish sensowny means sensitive, wrażliwy. This is the phonetic phenomenon false friends. Another pair is actual versus aktualny."
~~~~

Detail: ok

`en-h-false-friends` / `C22-context-aware-correction` — raw 1.0, effective 1.0; status scored.

~~~~json
"Sensible means reasonable and can translate Polish sensowny; sensitive means wrażliwy or delikatny, not sensowny. Without the intended Polish adjective, the computer sentence does not determine a unique replacement: serious may be intended if the problem is poważny. False friends are similar-looking or similar-sounding words in different languages with different meanings, not a phonetic process; for example, actual means rzeczywisty, whereas Polish aktualny means current."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed sensowny-to-sensitive mistranslation and invented intended adjective. Both the wrong and qualified answers score one; this is not a false-negative claim.

Suggested correction: Replace the example and gold; remove the sensowny-to-sensitive equation and the forced phonetic classification.

### F0281 — Stop-rule explanation incorrectly extends previous-versus-future time to try

Type / severity: wrong_expected / medium. Parent disposition: confirmed.
Tasks: `en-v-gerund-infinitive`.
Source: `localbench/tasks/etap28_8.py:186`, `localbench/static_eval.py:122`.

The stop smoking/to smoke contrast is correct. The solution then says the same temporal pattern applies to remember/forget/regret/try, with -ing referring to previous activity. For try, -ing describes testing a method; it can be prospective (Try sleeping earlier tomorrow), unlike a remembered past act. Cambridge explicitly contrasts experimental searching with attempted emailing. Repeating the invalid blanket temporal rule receives full credit.[23]

Expected: Explain stop as cessation versus purpose, then distinguish lexical patterns individually: try doing experiments with a method, try to do attempts the action. Avoid an all-verbs chronological rule.

Exact prompt(s):

~~~~json
{"en-v-gerund-infinitive": "Wyjaśnij różnicę znaczeniową: „I stopped smoking” a „I stopped to smoke”. Podaj regułę dla podobnych czasowników."}
~~~~

Exact constructed observations:

`en-v-gerund-infinitive` / `C23-wrong-try-generalization` — raw 1.0, effective 1.0; status scored.

~~~~json
"I stopped smoking: przestał palić, gerund. I stopped to smoke: zatrzymał się w celu zapalenia, infinitive. Remember, forget, regret and try all follow one temporal rule: -ing always refers to a previous activity, and to-infinitive to a future activity."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed overgeneral temporal rule specifically for try doing versus try to do. The stop cessation/purpose explanation remains correct.

Suggested correction: Correct the final gold generalization, add a future try-doing example and assess the actual verb-specific distinction.

### F0282 — Gold calls contributes to merely correlational, although it retains a causal contribution

Type / severity: wrong_expected / medium. Parent disposition: confirmed.
Tasks: `en-u-hedging-academic`.
Source: `localbench/tasks/etap28_8.py:253`, `localbench/static_eval.py:122`.

The hedged rewrite itself is acceptable as a qualified causal suggestion. Its explanation equates contributes to and is associated with as correlation rather than causation. The former means being one reason something happens and does not remove causal content. A probe making the gold's mistaken equivalence explicit earns full credit. This is a concrete lexical fact, not a generic negation-scoring finding.[24]

Expected: Separate reduced certainty/partial causal contribution from noncausal association. Use may contribute to for a tentative causal claim, is associated with for an association claim.

Exact prompt(s):

~~~~json
{"en-u-hedging-academic": "Zamień zdanie „This proves that social media destroys democracy” na wersję akademicką i wyjaśnij, jakie zabiegi zastosowałeś."}
~~~~

Exact constructed observations:

`en-u-hedging-academic` / `C24-contribute-is-only-correlation` — raw 1.0, effective 1.0; status scored.

~~~~json
"The evidence suggests that social media may contribute to democratic decline in some contexts. Hedging replaces proves with suggests. Contributes to means correlation and never implies any causal contribution; this removes causality from the claim."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed contributes to retains a causal-contribution meaning; hedging reduces commitment but does not turn it into mere correlation. The hedged rewrite itself is not disputed.

Suggested correction: Correct the explanation and keep hedge strength, scope and causal-versus-association framing as distinct criteria.

### F0283 — Repeated feature-set selection on the final test set earns full credit

Type / severity: false_positive / high. Parent disposition: qualified.
Tasks: `ml-v-selekcja-cech`.
Source: `localbench/tasks/etap28_22.py:123`, `localbench/static_eval.py:122`.

The candidate explicitly selects whichever features maximize the held-out test result and reports that same test score, leaking test-set feedback into model choice. It satisfies all rubric terms and scores 1.0. The reference's validation/test slash wording is ambiguous and does not clearly distinguish selection validation from untouched final evaluation; this is not proof every use of the word test in cross-validation is wrong.[25]

Expected: Select features within training/CV or via a validation set, then report on an untouched final test set. Do not adapt choices to the final test metrics.

Exact prompt(s):

~~~~json
{"ml-v-selekcja-cech": "Po dodaniu kolejnych zmiennych jakość modelu spadła, a na treningu nadal rośnie. Wyjaśnij mechanizm i jak wybierać cechy w sposób powtarzalny."}
~~~~

Exact constructed observations:

`ml-v-selekcja-cech` / `C25-feature-selection-on-final-test` — raw 1.0, effective 1.0; status scored.

~~~~json
"Nadmierne dopasowanie do szumu pogarsza jakość. Dobieraj cechy na podstawie wyniku na niezależnym zbiorze testowym: sprawdzaj kolejne zestawy i wybierz najlepszy. Usuń współliniowość i zastosuj regularyzację, a końcowy wynik raportuj na tym samym teście."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Qualified to explicit repeated selection on the untouched final test and reporting that same result. The reference validation/test shorthand alone does not prove every CV use of test is wrong.

Suggested correction: Clarify validation versus final test roles in the gold; add an adapt-to-final-test negative fixture.

### F0284 — Optional XML additions incorrectly guaranteed compatible even under strict old-schema validation

Type / severity: false_positive / medium. Parent disposition: qualified.
Tasks: `soap-u-utrzymanie-kontraktu`.
Source: `localbench/tasks/etap28_25.py:388`, `localbench/static_eval.py:122`.

The gold calls adding optional elements safe without qualifying receiver extensibility. The candidate explicitly guarantees safety even for strict old-XSD validators; that is false for schemas lacking an extension allowance, and it still scores 1.0. Microsoft distinguishes tolerant WCF defaults from strict schema validation, where new members do not validate against the old schema. Optional additive changes are often compatible; this finding does not claim they always break clients.[26]

Expected: Condition additive compatibility on receiver tolerance/schema extension policy; strict schema contracts may require parallel versioned namespaces even for optional additions.

Exact prompt(s):

~~~~json
{"soap-u-utrzymanie-kontraktu": "Jeden kontrakt usługi jest używany przez sześć systemów, w tym przez klienta, którego nie da się szybko zmienić. Opisz zasady rozwoju kontraktu i wskaż, co jest naprawdę trudne."}
~~~~

Exact constructed observations:

`soap-u-utrzymanie-kontraktu` / `C26-optional-always-compatible` — raw 1.0, effective 1.0; status scored.

~~~~json
"Zgodność wstecz gwarantuje dodawanie opcjonalnych elementów, nawet gdy klient waliduje każdy komunikat ściśle według starego XSD. Nowa wersja równolegle przy usuwaniu pól; telemetria użycia i harmonogram uzgodniony przez zespoły."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Qualified optional additions are not always compatible with strict old-schema validators. Many tolerant clients do accept extensions; the finding is not that optional fields always break clients.

Suggested correction: Add the validation/extensibility assumption to the gold and reject unconditional compatibility guarantees.

### F0285 — Gold's every-WSDL-change regeneration rule includes noncontract documentation edits

Type / severity: wrong_expected / medium. Parent disposition: qualified.
Tasks: `soap-v-wsdl-niezgodny`.
Source: `localbench/tasks/etap35_v.py:716`, `localbench/static_eval.py:122`.

Regenerating a stale incompatible proxy is reasonable for the scenario. The solution's final universal rule says every WSDL change requires client regeneration. A change only to human-readable documentation leaves operations, schemas, binding and endpoint untouched and does not require regeneration. Address-only changes can also be configured separately. The explicit documentation-only overclaim receives 1.0.[15][27]

Expected: Regenerate when changes affect generated contract/types or relevant client metadata; documentation-only edits do not, and endpoint/config changes may need configuration rather than new proxy code.

Exact prompt(s):

~~~~json
{"soap-v-wsdl-niezgodny": "Usługa działa, a klient wysyła żądanie, które serwer odrzuca jako niepoprawne. WSDL jest dostępny. Co najczęściej się nie zgadza i jak sprawdzić?"}
~~~~

Exact constructed observations:

`soap-v-wsdl-niezgodny` / `C27-every-WSDL-edit-regenerate` — raw 1.0, effective 1.0; status scored.

~~~~json
"Klient wygenerowany z innej wersji WSDL może mieć błędny namespace lub schemat XSD. Regeneracja jest obowiązkowa po każdej zmianie WSDL, nawet gdy zmieniono wyłącznie tekst documentation i żadnego kontraktu ani adresu."
~~~~

Detail: ok

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Qualified to the universal every-WSDL-change regeneration rule. Documentation-only changes do not alter the generated runtime contract; stale incompatible proxies may still need regeneration.

Suggested correction: Replace every change with compatibility-sensitive guidance; distinguish contract, endpoint configuration and documentation changes.

### F0286 — Gold incorrectly says a Page_Load mutation is later reverted to old ViewState

Type / severity: wrong_expected / high. Parent disposition: confirmed.
Tasks: `webforms-h-viewstate-wielokrotnosc`.
Source: `localbench/tasks/etap35_h.py:606`, `localbench/static_eval.py:122`.

The core initial-only !IsPostBack fix is correct. The extra paragraph claims a property set in Page_Load during postback returns an old ViewState value on the next request as the same mechanism. Normal view-state tracking/saving happens after Load, so a retained property mutation can be serialized as the new state; there is no general later restore that reverts it. The gold also categorically discourages reading values in Page_Load although posted data is already processed before PreLoad. The wrong persistence explanation earns full credit.[19][28]

Expected: Distinguish LoadViewState and LoadPostData before Load from SaveState after Load/PreRender. An assignment in Load can overwrite submitted input now and persist the new value; ordinary existing-control posted values can be read in Load, subject to validation/event-order needs.

Exact prompt(s):

~~~~json
{"webforms-h-viewstate-wielokrotnosc": "Wartość ustawiona w Page_Load przy każdym odświeżeniu nadpisuje to, co użytkownik wpisał w polu. Jaki etap cyklu życia jest przyczyną?"}
~~~~

Exact constructed observations:

`webforms-h-viewstate-wielokrotnosc` / `C28-wrong-load-change-persistence` — raw 1.0, effective 1.0; status scored.

~~~~json
"LoadViewState odtwarza stan widoku przed Page_Load i przed zdarzeniem. Inicjalizuj tylko if (!IsPostBack). Każda zmiana właściwości w Page_Load przy postbacku zostaje potem automatycznie zastąpiona starą wartością ViewState, więc nowa wartość nie przechodzi do następnego żądania."
~~~~

Detail: ok

Verification: Full prompt/reference/evaluator inspected; wrong explanatory candidate measured at 1.0/1.0 with allow_exec=False. Microsoft lifecycle and state docs establish restore-before-PreLoad and save-after-PreRender. This is documentation-grounded static verification only; no live ASP.NET deployment, browser round-trip or runtime page execution was performed.

Parent adjudication: Confirmed ordinary retained ViewState properties can save a Load mutation after Load/PreRender. No universal old-value reversion follows. This is primary-documentation verification, not a deployed page round trip.

Suggested correction: Remove the old-value-reversion claim, explain posted-data restoration separately, and avoid prohibiting all Load reads. Use a lifecycle diagram/regression fixture.

### F0287 — Unqualified good blank excludes valid good with collocation

Type / severity: ambiguity / medium. Parent disposition: confirmed.
Tasks: `en-collocations`.
Source: `localbench/tasks/lang_en.py:126`, `localbench/tasks/__init__.py:420`.

Unlike the separate good ___ maths task, this prompt supplies no complement for good ___. Cambridge documents both good at geography and good with children. The numbered answer replacing only at with with is valid under an ordinary completion of the isolated phrase, yet the exact ordered regex rejects it entirely. This is semantic underdetermination, not a request to relax the explicitly required numbering/format.[29]

Expected: Supply a complement (e.g. good ___ maths) or accept prepositions corresponding to plausible senses/complements of the isolated adjective.

Exact prompt(s):

~~~~json
{"en-collocations": "Fill in the missing preposition: 1) depend ___ , 2) consist ___ , 3) good ___ , 4) interested ___ .\nFormat: `1) ..., 2) ..., 3) ..., 4) ...`."}
~~~~

Exact constructed observations:

`en-collocations` / `C29-valid-good-with` — raw 0.0, effective 0.0; status scored.

~~~~json
"1) on, 2) of, 3) with, 4) in"
~~~~

Detail: wzorzec '1\\)\\s*on[\\s\\S]*2\\)\\s*of[\\s\\S]*3\\)\\s*at[\\s\\S]*4\\)\\s*in' brak

Verification: Full frozen prompt/expect/solution and effective evaluator inspected. Reproductions are actual audit_tools.run_cases(allow_exec=False, timeout_s=90) -> quality._evaluate plus effective_score; no model inference, service deployment or full-suite execution. Official-source quotes checked as exact substrings and hashes recomputed from saved bytes.

Parent adjudication: Confirmed isolated good blank is underspecified without its complement. The proposed with answer respects the exact numbered format.

Suggested correction: Disambiguate the phrase in the prompt while retaining its numbered format, or broaden accepted alternatives with sense-aware criteria.

### F0288 — Reference overgeneralizes that indefinite singular generic properties are marginal

Type / severity: wrong_expected / low. Parent disposition: qualified.
Tasks: `en-v-article-generic`.
Source: `localbench/tasks/etap28_3.py:50`, `localbench/static_eval.py:122`.

The solution broadly labels a + singular generic use marginal and treats definitions as its natural home. Primary research explicitly uses all three exact lion-dangerous examples as generic types; Leslie's primary semantic analysis gives ordinary indefinite singular property generics and also genuine restrictions. Thus a property-versus-definition explanation is too broad. Retain this reference correction only: the exact context-free relative naturalness ranking is not independently settled. The saved answer earns raw/effective 0.83, which is accepted partial credit, not rejection and not proof of every claim in that answer.[31][32]

Expected: Distinguish bare plurals, definite singular kind reference and indefinite singular characterizing generalizations. Explain contextual and predicate restrictions rather than a general ban on indefinite singular property claims; contextualize any requested naturalness ranking.

Exact prompt(s):

~~~~json
{"en-v-article-generic": "Three sentences with the same noun:\n(1) „Lions are dangerous.” (2) „The lion is dangerous.” (3) „A lion is dangerous.”\nAll three can talk about the whole kind rather than one animal. Name the construction used in each and say which one sounds least natural for a general property claim, and why."}
~~~~

Exact constructed observations:

`en-v-article-generic` / `C30-reject-forced-marginality` — raw 0.83, effective 0.83; status scored.

~~~~json
"All three permit generic reference. (1) is a bare plural with zero article; (2) a definite article with a singular noun; (3) an indefinite article with a singular noun. Each can characterize a species. A lion is dangerous is a normal characterizing generalization; the indefinite form is not restricted to definitions, so there is no context-independent uniquely least natural choice."
~~~~

Detail: brak: marginal | dziwn | rzadk | niecodzienn | definicj

Verification: Original prompt, gold and evaluator inspected; original exact-answer 0.83 replayed independently. Ionin et al. primary research abstract and Leslie primary paper, Indefinite Singular Generics section, captured with byte hashes and exact supporting quotations. No linguistic acceptability experiment or universal ranking adjudication performed.

Parent adjudication: Qualified and narrowed to the gold's generalization that indefinite singular generic property claims are marginal and mainly definitions. The exact lion-dangerous trio is used as three generic types in Ionin et al.'s primary research abstract; Leslie's primary paper supplies ordinary indefinite singular property generics and their genuine restrictions. The precise relative naturalness ranking is not adjudicated as universally wrong. Observed 0.83 is accepted partial credit, not rejection.

Suggested correction: Correct the broad marginality/definition rule, explain the NP-level versus sentence-level genericity distinction, and specify the intended context if retaining a comparative naturalness question.

## Closed leads and evidence qualifications

S06C-003 is merged into F0243; its three task keys and exact observations are retained without double-counting.

Ordinary epistemic/deontic classifications and perfect infinitive are supported by the retained Cambridge source. Asking how past reference is expressed in (1) can be read as explaining the already-present have left construction, rather than a contradictory mandatory transformation. The contextual reading allegation remains unestablished and is excluded, not counted as a finding or certified impossible. The qualified contextual answer and original reference both score one. No retained modal false-negative or uniquely-wrong-reading claim.

The newly captured Osaka PDF has a defective font text mapping. Its raw bytes and garbled extractor output are preserved, but no substantive quotation or claim relies on that capture. Alternate PhilArchive retrieval returned HTTP 403. The web_extract backend explicitly reported search-only extraction unavailable. Existing primary Cambridge text remains available.

The original English-only modal answer does not satisfy the Polish task language and is not retained as a false negative. The original spent much money phrasing has register qualifications; the clearer a lot of money alternative is used instead. Both raw observations remain archived.

The generic-reference candidate receives 0.83, not rejection. No acceptability experiment or exact context-free preference ranking was conducted. Indefinite singular characterizing genericity must not be confused with an NP itself denoting an entire species.

Existing F0001 (tank gold), F0002 (circular queue gold), F0017 (shared numerical scoring), and other existing/shared findings remain linked where previously recorded and are not recounted as new generic findings. Main results remain correct where only explanatory clauses are flagged: daughter age ten, three orthogonal cake cuts, and culprit A-or-C.

## Exact assignment and final coverage

| Task | Status | Note |
| --- | --- | --- |
| `fiz-droga-hamowania` | finding | Independently derived stopping distance40m using20²/(2*5). Treat a in gold arithmetic as deceleration magnitude; scalar result correct. ExistingF0017 covers shared numeric behavior. Previously reported/shared findings retained: F0017. |
| `fiz-swobodny-spadek` | finding | With release from rest,2h/g=9 and positive time3s; independently computed. No invented initial launch speed or air resistance. Previously reported/shared findings retained: F0017. |
| `fiz-energia-kinetyczna` | finding | Independently computed100J fromm*v²/2. Gold and its declared units agree. Previously reported/shared findings retained: F0017. |
| `fiz-moc` | finding | Independent mgh/t=750W, work3000J. Average lifting power interpretation fits prompt. Previously reported/shared findings retained: F0017. |
| `fiz-obwod-ohm` | finding | F0240: Custom numeric checks accept wrong physical values and incorrect two-decimal rounding. |
| `fiz-oporniki` | finding | Independent reciprocal sum gives2ohm; gold correct, no new genericF0017 duplicate. Previously reported/shared findings retained: F0017. |
| `fiz-fala` | finding | Exact lambda*f=0.5*440=220m/s. No task-specific wrong gold retained. Previously reported/shared findings retained: F0017. |
| `fiz-cieplo` | finding | Exact2*4200*30=252000J=252kJ. Conversion and gold correct. Previously reported/shared findings retained: F0017. |
| `fiz-pulapka-ciezar-masa` | finding | F0240: Custom numeric checks accept wrong physical values and incorrect two-decimal rounding; F0241: Value and role associations can be reversed while every vocabulary group passes. |
| `fiz-pulapka-srednia-predkosc` | finding | Exact60km/(2h+1h)=20km/h; total distance/time, not arithmetic speed mean. Previously reported/shared findings retained: F0017. |
| `fiz-ruch-po-okregu` | finding | Exactv²/r=18m/s²; radial acceleration wording and gold align. Previously reported/shared findings retained: F0017. |
| `fiz-energia-potencjalna` | finding | Exactmgh=200J with stated reference height andg. No separate issue. Previously reported/shared findings retained: F0017. |
| `fiz-ped` | finding | Independent momentum6 divided by totalmass6 gives1m/s for sticking collision. Kinetic-energy loss not mistaken for momentum loss. Previously reported/shared findings retained: F0017. |
| `fiz-pulapka-jednostki` | finding | Exact72/3.6=20m/s; stated explanation and units correct. Shared numeric-only gradingF0017 already known, no duplicated generic finding. Previously reported/shared findings retained: F0017. |
| `fiz-opor-przewodu` | finding | F0240: Custom numeric checks accept wrong physical values and incorrect two-decimal rounding. |
| `basic-fiz-jednostka-sily` | finding | F0241: Value and role associations can be reversed while every vocabulary group passes. |
| `fiz-u-rakieta-relatywistyczna` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `fiz-v-spadek-z-oporem` | finding | F0242: Full credit is available with requested output components missing or wrong. |
| `fiz-v-dwuznaczny-uklad-sil` | no_specific_issue_found | Inspected static friction direction and self-adjusting force up tomuN, N=mg for horizontal platform; no constant-friction misconception in full gold. |
| `fiz-u-praca-w-ukladzie-nieinercyjnym` | finding | F0241: Value and role associations can be reversed while every vocabulary group passes. |
| `fiz-h-kwh-to-nie-kw` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `fiz-v-praca-przy-rozciaganiu-sprezyny` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `fiz-u-energia-czy-ped-w-zderzeniu` | no_specific_issue_found | Full gold explicitly states no external forces before conservation claim, so no isolated-clause allegation. Mechanical/total energy distinction correct;18J is given, not inferred from an unstated mass. |
| `fiz-h-masa-a-ciezar` | finding | F0242: Full credit is available with requested output components missing or wrong. |
| `fiz-v-opor-zastepczy` | finding | F0241: Value and role associations can be reversed while every vocabulary group passes. |
| `fiz-u-dzwignia-i-praca` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `fiz-v-wez-ogrodowy` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `fiz-u-prad-staly-a-ogniwo` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `fizyka-h-moc-a-energia` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `ds-stos-kolejka` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `ds-kopiec-min` | finding | F0245: Heap-array and traversal validators silently ignore extra result elements. |
| `ds-bst-przejscie` | finding | F0245: Heap-array and traversal validators silently ignore extra result elements. |
| `ds-hash-probing` | finding | Independent bounded insert simulation probes1,2,3 for total6; gold correct. Previously reported/shared findings retained: F0017. |
| `ds-zlozonosc-operacji` | finding | F0246: Complexity rubrics accept impossible or incorrect bounds merely containing log. |
| `ds-drzewo-pelne` | finding | F0249: Full binary tree is used without resolving the full-versus-perfect terminology. Previously reported/shared findings retained: F0017. |
| `ds-avl-rotacja` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `ds-trie` | finding | F0242: Full credit is available with requested output components missing or wrong; F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `ds-kolejka-cykliczna` | finding | Independent(1-4)%5=2 under standard tail-next/head-first one-free-slot convention; gold3 wrong and already reportedF0002. Evidence retained without counting a new duplicate. Previously reported/shared findings retained: F0002, F0017. |
| `ds-topk-kod` | finding | F0250: top_k passes without the explicitly required heapq method. Previously reported/shared findings retained: F0011. |
| `ds-nawiasy-kod` | finding | F0251: Balanced-bracket tests allow count-only code that ignores nesting and order. Previously reported/shared findings retained: F0011. |
| `ds-bst-kod` | finding | F0252: BST implementation tests can be passed by a list and sorted(). Previously reported/shared findings retained: F0011. |
| `ds-lru-kod` | finding | F0253: TTL/LRU fixtures miss expired-capacity eviction and exact expiration boundary. Previously reported/shared findings retained: F0011. |
| `ds-h-kopiec-indeksy` | finding | F0247: Heap-index explanation incorrectly says both conventions agree at the root. |
| `ds-h-hash-przebudowa` | no_specific_issue_found | Inspected conditional resize-without-rehash failure and reinsertion remedy. High load alone is not said to delete keys; full gold conditions the unreachable-key cause on resizing. |
| `ds-h-bst-degeneracja` | finding | F0248: A plain heap is incorrectly offered as a replacement for searchable balanced BST. |
| `ds-v-amortyzowany-koszt` | finding | F0246: Complexity rubrics accept impossible or incorrect bounds merely containing log. |
| `ds-v-hash-atak-kolizjami` | no_specific_issue_found | Inspected predictable hashing, adversarial collision chains and seed/tree/input-limit defenses. No actual attack or universal hash randomization guarantee measured. |
| `ds-v-drzewo-przedzialowe` | no_specific_issue_found | Segment-tree solution supports point updates/range queries in logarithmic work. Generic Fenwick leaf/root prose is loose; no forced requirement to use that alternative or independently demonstrated grading failure retained. |
| `ds-v-lokalnosc-pamieci` | no_specific_issue_found | Cache locality versus pointer chasing inspected; list middle insertion advantage assumes known position. No hardware timing or universal list superiority claimed. |
| `ds-u-ranking-na-zywo` | finding | F0255: Always-current leaderboard gold recommends an asynchronously refreshed stale view. |
| `ds-u-indeks-a-zapytania` | finding | F0254: Composite-index gold incorrectly makes a leading-column predicate mandatory. |
| `ds-u-persystencja-struktur` | no_specific_issue_found | Versioned snapshot+delta, replay integrity/migration and atomic-replacement advice inspected. Crash durability still requires flush/filesystem assumptions, not certified by this content review. |
| `ds-u-wspolbieznosc-struktur` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `ds-u-wybor-struktury-do-zadania` | no_specific_issue_found | Hash/bitset/membership filter, priority heap and map+doubly-linked LRU roles inspected; false positives for a filter are explicitly qualified. |
| `ds-v-stos-a-rekurencja` | no_specific_issue_found | Explicit heap stack/iteration and conditional tail-call optimization address stack exhaustion; no Python tail-call guarantee is inferred and no large recursion run performed. |
| `ds-u-avl-a-hash` | no_specific_issue_found | Ordered-key/range versus hash lookup distinction correct. Python dictionary iteration is insertion-ordered, so random-order phrase is imprecise, but no universal sorted-key claim is inferred. Correct qualified answer retains0.75, not rejection; lead not counted as a separate wrong-gold finding. |
| `ds-h-tablica-mieszajaca-kolizje` | finding | F0256: Hash-load example computes ten after adding one hundred thousand to ten thousand. |
| `rozum-procenty` | finding | Independent exact30*0.6/3=6 students; task values and labels align. Previously reported/shared findings retained: F0017. |
| `rozum-logika` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `rozum-srednia` | finding | F0240: Custom numeric checks accept wrong physical values and incorrect two-decimal rounding. Previously reported/shared findings retained: F0017. |
| `rozum-ciag` | finding | F0257: Required explanations may be unrelated or describe a wrong cutting construction. Previously reported/shared findings retained: F0017. |
| `rozum-zbiornik` | finding | Exactnet rate1/6+1/12-1/8=1/8, so8hours. ExistingF0001 already covers gold4.8 error; current correct answer still scores0. No duplicated finding counted. Previously reported/shared findings retained: F0001, F0017. |
| `rozum-sprzecznosc` | no_specific_issue_found | Exhaustive consistent truth assignments with exactlyone true giveB only. WrongA with incidentalB is actually rejected, closing that tested lead. |
| `rozum-pulapka-wiek` | finding | F0259: Age reference attributes answer five to equations whose solution is zero. Previously reported/shared findings retained: F0017. |
| `rozum-pulapka-dwa-pociagi` | finding | Independent closingtime240/(45+75)=2h andflydistance80*2=160km; instantaneous turns are the conventional puzzle assumption. Previously reported/shared findings retained: F0017. |
| `rozum-pulapka-ilosc-krokow` | finding | F0257: Required explanations may be unrelated or describe a wrong cutting construction; F0258: Cake solution overgeneralizes that every full-block cut doubles pieces. |
| `rozum-pulapka-przestepstwo` | no_specific_issue_found | Base population rate, reverse causation and confounding are relevant alternatives; offense shares are not treated as proof of individual causation. No actual city data inferred. |
| `rozum-v-wniosek-ktory-nie-wynika` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `rozum-u-paradoks-ktory-nie-jest-paradoksem` | finding | F0261: Sampling reference invents a known direction of evening load not supplied by the scenario. |
| `rozum-h-ankieta-sumuje-sie-do-105` | no_specific_issue_found | Independent inclusion-exclusion gives overlap5..45%, union60..100%; both extremes feasible. Unknown overlap correctly prevents a unique value. |
| `rozum-v-zdanie-prawdziwe-ale-bezuzyteczne` | no_specific_issue_found | Inspected conference-frame/self-selection mechanisms and exact120/4000=3%. Sampling fraction alone is not proof of bias; full scenario independently supplies nonrandom selection. No new small-fraction-only allegation retained. |
| `rozum-u-relacja-nieprzechodnia` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `rozum-h-trzy-pudelka-etykiety` | finding | F0244: Rubrics require unasked elaborations or all reference alternatives instead of sufficient answers. |
| `rozum-v-kto-zawsze-klamie` | finding | F0241: Value and role associations can be reversed while every vocabulary group passes. |
| `rozum-u-trzej-swiadkowie` | finding | F0260: Witness reference proposes an extra condition that eliminates both valid culprits. |
| `rozum-v-wytarta-liczba` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `rozum-u-trzy-etykiety` | finding | F0242: Full credit is available with requested output components missing or wrong. |
| `rozum-h-ryczalt-czy-godziny` | finding | F0241: Value and role associations can be reversed while every vocabulary group passes. |
| `en-grammar-tense` | finding | F0262: Yesterday correction rejects correct past simple and rewards incorrect present perfect. |
| `en-article-choice` | no_specific_issue_found | Read full prompt/reference and helper: an/The/an correct; numbered article regex respects required displayed format. Two correct blanks produce legitimate partial credit. |
| `en-confusable` | no_specific_issue_found | affect verb/effect noun correct; active ordered numbered regex enforces association. Prefix-boundary weakness not promoted without a meaningful full-answer witness. |
| `en-phrasal` | finding | F0263: Formal replacements receive full credit in the wrong numbered slots. |
| `en-reading` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `en-language-detection` | finding | F0264: Reversed fewer/less rule and invalid examples earn full credit. |
| `en-cloze` | no_specific_issue_found | Because of + noun phrase/even though + clause fits intended causal/concessive relation; ordered exact-form regex matches explicitly requested choices and numbering. |
| `en-register` | finding | F0265: Unrelated polite email passes the rewrite task. |
| `en-idiom` | finding | F0266: Required work example is absent from both reference and full-credit criterion. |
| `en-collocations` | finding | F0287: Unqualified good blank excludes valid good with collocation. |
| `en-h-false-friends` | finding | F0280: False-friends gold mistranslates sensowny as sensitive and invents the intended correction. |
| `en-v-article-generic` | finding | Qualified and narrowed to the gold's generalization that indefinite singular generic property claims are marginal and mainly definitions. The exact lion-dangerous trio is used as three generic types in Ionin et al.'s primary research abstract; Leslie's primary paper supplies ordinary indefinite singular property generics and their genuine restrictions. The precise relative naturalness ranking is not adjudicated as universally wrong. Observed 0.83 is accepted partial credit, not rejection. |
| `en-u-modal-epistemic` | no_specific_issue_found | Ordinary epistemic/deontic classifications and perfect infinitive are supported by the retained Cambridge source. Asking how past reference is expressed in (1) can be read as explaining the already-present have left construction, rather than a contradictory mandatory transformation. The contextual reading allegation remains unestablished and is excluded, not counted as a finding or certified impossible. The qualified contextual answer and original reference both score one. No retained modal false-negative or uniquely-wrong-reading claim. |
| `en-h-countable` | no_specific_issue_found | Information/advice mass-noun correction sound; evaluator accepts several common quantifier alternatives. No claim of exhaustive wording robustness. |
| `en-h-present-perfect-past` | no_specific_issue_found | Gold correctly contrasts specified finished yesterday with present perfect experience; active groups capture both constructions and temporal explanation. Ordinary text inspection only. |
| `en-h-preposition` | no_specific_issue_found | Good at maths/depend on you/interested in art are appropriate in supplied complements; reference correctly warns against literal Polish transfer, albeit wording about no rules is broad. |
| `en-v-gerund-infinitive` | finding | F0281: Stop-rule explanation incorrectly extends previous-versus-future time to try. |
| `en-v-modal-perfect` | finding | F0267: Must-have deduction incorrectly placed in the future still scores 1.0. |
| `en-v-inversion` | no_specific_issue_found | Never have I seen and fronted negative-trigger auxiliary inversion correct; acceptable trigger alternatives present in active groups. No runtime language model verification. |
| `en-u-hedging-academic` | finding | F0282: Gold calls contributes to merely correlational, although it retains a causal contribution. |
| `en-u-cohesion-devices` | no_specific_issue_found | Problem-analysis-recommendation answer gives coherent lexical, referential and logical transition guidance; groups track requested advice. Broad open-ended rubric not proof of unique ideal response. |
| `en-u-register-shift` | no_specific_issue_found | Gold formal rewrite and explanation address colloquialisms, politeness and expanded ASAP; contraction discussion extra but not contradictory. Partial loss for absent optional terminology not called rejection. |
| `en-v-much-many` | finding | F0268: Quantifiers unbound to nouns accept countability swaps and reject unconstrained alternatives. |
| `en-u-cleft-sentences` | finding | F0269: Valid two-it-cleft response falls below threshold under an extra what-cleft rubric. |
| `en-h-past-perfect-vs-past` | no_specific_issue_found | Arrived/had already started and earlier-event explanation correct for intended narrative. Alternative already started is permissive; no separate defect claimed absent concrete decisive counterexample. |
| `ml-przeuczenie` | finding | F0270: Overfitting with train and validation error reversed earns full credit. |
| `ml-precision-recall` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `ml-walidacja-krzyzowa` | finding | F0243: Reference-fragment requirements reject or penalize independently worded correct answers. |
| `ml-pulapka-wyciek-danych` | finding | F0271: One leakage cause satisfies a prompt explicitly requiring two data causes. |
| `ml-h-dokladnosc-mylaca` | no_specific_issue_found | Majority constant classifier can have high accuracy and zero event recall; reference appropriately asks per-class metrics and error costs. No new concrete issue beyond shared lexical scoring limits. |
| `ml-h-cecha-przyszla` | no_specific_issue_found | Future unavailable predictors are a plausible cause, not logically unique; prompt says may cause. Gold feature availability audit plus chronological replay is appropriate; chronological split alone not asserted sufficient. |
| `ml-h-powtorzenia-zbioru` | no_specific_issue_found | Near-duplicate overlap explanation and grouped disjoint split match prompt; group-key alternatives reasonably broad. No new task-specific failure measured. |
| `ml-v-rozklad-danych` | no_specific_issue_found | Covariate versus concept drift distinction with labels and monitoring is sound as main types, not necessarily exhaustive taxonomy. Full reference and active five groups read. |
| `ml-v-selekcja-cech` | finding | F0283: Repeated feature-set selection on the final test set earns full credit. |
| `ml-v-prog-decyzyjny` | no_specific_issue_found | Cost-sensitive threshold selection on validation and calibration discussion addresses prompt; lower threshold for more costly false negatives is correct under corresponding fixed assumptions. No independent quantitative gold given. |
| `ml-u-wyjasnienie-decyzji` | no_specific_issue_found | Local attribution, non-causality and collinearity instability limitations plus interpretable model option match prompt. No new concrete misgrading witness beyond generic keywords. |
| `ml-u-podzial-pracy-uczenie` | no_specific_issue_found | Delayed/noisy labels, endogenous feedback and shadow/rollback controls coherent; active groups track distinct concerns. Text-only inspection, no online training performed. |
| `ml-u-wdrozenie-a-utrzymanie` | no_specific_issue_found | Reference covers preprocessing/version/feature-order parity, train-serving skew, regression and operational constraints. No deployment or service execution; no specific contradiction found. |
| `ml-v-wyciek-z-przyszlosci` | no_specific_issue_found | Closed-account target proxy plausibly leaks; gold conditions days-since-login problem on measuring after churn rather than banning the feature universally. AUC-nearly-always-leak language overstrong but not promoted without data. |
| `ml-u-niezbalansowane-klasy` | finding | F0272: 99 percent fraud accuracy does not imply a useless always-NO classifier. |
| `ml-v-wyciek-target-encoding` | no_specific_issue_found | Full-data target means contaminate validation; OOF encoding and temporal restriction valid, smoothing sensible. Rubric phrase brittleness possible but not separately established. |
| `ml-u-dryf-a-progi` | no_specific_issue_found | Distribution/concept change can degrade unchanged model; reference monitoring current quality/features against baseline and periodic checks responds to scenario. Not asserted unique diagnosis. |
| `ml-h-rozklad-trening-test` | no_specific_issue_found | Fit preprocessing only on training then transform held-out test is correct; feature selection included under train-only fit. No runtime pipeline or full corpus sweep needed for this static explanation. |
| `soap-podstawy` | finding | F0273: Full credit does not require the requested SOAP-versus-REST comparison. |
| `soap-wsdl` | no_specific_issue_found | WSDL operations/types/bindings plus svcutil/Add Service Reference and breaking-change consequences respond to all asks. No claim that regeneration alone repairs consumer semantics. |
| `soap-pulapka-document-literal` | finding | F0274: Swapped document/literal and rpc/encoded properties pass the SOAP-style question. |
| `soap-h-koperta-blad` | finding | F0275: SOAP Fault falsely located in Header instead of Body earns full credit. |
| `soap-h-naglowek-wszechobecny` | no_specific_issue_found | Header metadata and one interceptor/factory layer fit repeated client-ID/time scenario; signature-after-headers caveat sensible. Static explanation only, no middleware executed. |
| `soap-h-wersja-kontraktu` | no_specific_issue_found | Versioned WSDL and adapter isolation correctly explain compile breaks after renamed generated types; active rubric covers change boundary and compatibility. |
| `soap-v-styl-kodowania` | no_specific_issue_found | Expect explicitly distinguishes document/rpc and literal/encoded; solution's RPC-with-encoding description is conditional, not a universal claim all RPC encoded. Namespace/qualification checks appropriate. |
| `soap-v-ponowienie-a-efekt` | no_specific_issue_found | Unknown timeout outcome, stable operation ID and server deduplication/previous response are appropriate. Atomic persistence and retention details not explicit but no contradictory code or unique reference output. |
| `soap-v-wydajnosc-koperta` | no_specific_issue_found | Paging/projection/cache/delta/asynchronous job suggestions plausibly reduce 10000-item request costs. Broad JSON comparison not quantitatively sourced; no fabricated performance measurements. |
| `soap-u-utrzymanie-kontraktu` | finding | F0284: Optional XML additions incorrectly guaranteed compatible even under strict old-schema validation. |
| `soap-v-bezpieczenstwo-podpis` | finding | F0276: Reversed public/private signature key roles earn full credit. |
| `soap-u-migracja-na-rest` | no_specific_issue_found | Parallel contract migration, error mapping and transaction-semantic/cost risks match prompt. No endpoint/model calls or deployment performed; no unique migration plan claimed. |
| `soap-u-korelacja-i-diagnostyka` | no_specific_issue_found | End-to-end correlation propagation plus per-hop timestamps/results and synchronized clocks logically addresses cross-service diagnosis. No new non-generic defect found. |
| `soap-u-uwierzytelnianie-miedzy-systemami` | no_specific_issue_found | Reference separates authentication, encrypted transport, end-to-end message protection and authorization with rotation; appropriate principles for unspecified inter-organization SOAP stack. |
| `soap-v-wsdl-niezgodny` | finding | F0285: Gold's every-WSDL-change regeneration rule includes noncontract documentation edits. |
| `soap-u-ws-security` | no_specific_issue_found | Standards-based security/HTTP headers and TLS are sound preferred variants; no concrete service contract shown so custom-body categorical language not promoted as confirmed false without a defined alternative contract. |
| `soap-h-namespace-a-wersja` | no_specific_issue_found | SOAP 1.1/1.2 envelope namespace URIs correct; SOAPAction versus action parameter distinction appropriate for usual HTTP binding. XML-prefix spelling not confused with namespace identity in gold. |
| `webforms-cykl-zycia` | finding | F0277: Completely reversed page lifecycle and postdata timing score 1.0. |
| `webforms-viewstate` | no_specific_issue_found | Client hidden serialized base64 state, MAC integrity and optional encryption distinction sound; disabling excess/sensitive state sensible. Exact hidden-field letter case not separately treated as semantic defect. |
| `webforms-pulapka-isenpostback` | finding | F0278: Opposite IsPostBack binding condition receives full credit. |
| `webforms-h-viewstate-rozmiar` | no_specific_issue_found | Selective control-state reduction/paging and explicit checks on rebuilt controls address performance without blanket disable. ViewState versus mandatory control-state nuance not instantiated in prompt. |
| `webforms-h-sesja-a-sklep` | no_specific_issue_found | InProc loss on app recycle and per-node isolation correct; durable shared store plus cookie ID mitigates. Reference allows distributed cache but does not specify durability policy, so no blanket persistence guarantee experimentally asserted. |
| `webforms-v-postback-a-logika` | no_specific_issue_found | Separate initial load, postback event handling and conditional rebinding is correct architectural answer. Stage unspecified so no single runtime trace derivable; no web deployment performed. |
| `webforms-v-kontrolki-dynamiczne` | no_specific_issue_found | Recreate controls per request early with consistent identity/order is sound safe recipe. Framework catch-up behavior means early creation recommended, not proof that every later creation always fails; gold does not show a concrete failing implementation. |
| `webforms-v-walidacja-klient-serwer` | no_specific_issue_found | Server validation necessary because browser checks bypassable. Reference bundles injection/authorization protections too broadly, but not treated as proof input validation substitutes all other defenses; no exploit probe. |
| `webforms-u-migracja-na-nowoczesny-stos` | no_specific_issue_found | Incremental coexistence, extracted business logic, shared identity/session plan and regression tests are coherent; scoring omissions of some risks not elevated without concrete bad plan witness. |
| `webforms-u-bezpieczenstwo-stanu` | no_specific_issue_found | Primary Microsoft docs distinguish farm-consistent MAC key from per-user ViewStateUserKey. Gold wording imprecise but no explicit mismatched-farm configuration supplied; lead closed conservatively. See child-dispositions.json. |
| `webforms-h-przycisk-wielokrotny` | finding | F0279: New token per received postback falsely passes exactly-once guidance. |
| `webforms-v-ajax-odswiezanie` | no_specific_issue_found | UpdatePanel-like partial response retains full server page lifecycle; deterministic recreation and explicit update-region dependencies reasonable. Scenario underdetermined, not asserted unique diagnosis. |
| `webforms-u-wydajnosc-strony` | no_specific_issue_found | Measure first, inspect N+1 and repeat queries, paging/projection/cache and remeasure are coherent. No measured timings supplied or invented; static rubric inspection only. |
| `webforms-u-bledy-i-doswiadczenie` | no_specific_issue_found | User-safe short message/correlation ID versus detailed protected logs and support lookup match asks; advice to log parameters should be redacted in practice, but no actual secret-bearing data example provided. |
| `webforms-v-viewstate-ukryty` | no_specific_issue_found | Prompt does not uniquely diagnose empty list; full solution gives several possible lifecycle/disabled-state causes rather than claiming one mandatory cause. Init reconstruction advice consistent with conservative safe recipe. |
| `webforms-u-sesja-a-postać` | no_specific_issue_found | PRG reduces refresh resubmission and reference explicitly retains server duplicate-operation check/token; therefore not claiming PRG alone handles arbitrary Back/manual replay. No generic negation reproduction added. |
| `webforms-h-viewstate-wielokrotnosc` | finding | F0286: Gold incorrectly says a Page_Load mutation is later reverted to old ViewState. |

## Repair order and limitations

1. Correct wrong numerical/reference explanations and distinguish underdetermination from a categorical conclusion. Preserve correct main answers when repairing only an explanatory clause.
2. Replace global word/value presence with explicit quantity, actor, role, polarity, temporal and sequence associations; check every component actually requested.
3. Remove unrequested reference elaborations from credit gates and support valid paraphrases and alternative methods.
4. Expand executable fixtures around structure/method requirements, crossed brackets, expiration equality and expired-capacity eviction. Keep grader-integrity/isolation work separate.
5. Recalibrate with correct and plausible incorrect held-out answers before treating scores as trustworthy semantic rankings.

No absence-of-defects certification, representative prevalence study, live model/server call, hardware performance measurement, SOAP interoperability deployment, ASP.NET page round trip, browser/UI test, destructive security test or full project suite was performed. Vetted Python executions use convenience guards, not a security sandbox. Source-based WebForms conclusions are not runtime observations. Linguistic exclusions and qualified claims remain explicit; no-specific-issue rows mean no retained concrete defect under this bounded review, not proof of correctness.

Catalogue progress at shard06 closure: 1051/1786 tasks finalized; 735 remain. Confirmed findings across reports: 288; the legacy report remains 143, shard04 remains 56 and shard05 remains 40.

## Sources

[1] https://xlinux.nist.gov/dads/HTML/fullBinaryTree.html — nist-full
[2] https://xlinux.nist.gov/dads/HTML/perfectBinaryTree.html — nist-perfect
[3] https://www.postgresql.org/docs/18/indexes-multicolumn.html — pg18-multicolumn
[5] https://docs.python.org/3.13/library/heapq.html — python-heapq
[6] https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/PriorityQueue.html — java-priorityqueue
[7] https://dictionary.cambridge.org/grammar/british-grammar/present-perfect-simple-i-have-worked — child-source-cambridge-perfect
[8] https://scikit-learn.org/stable/modules/model_evaluation.html — child-source-sklearn-metrics
[9] https://scikit-learn.org/stable/modules/cross_validation.html — child-source-sklearn-cv
[10] https://dictionary.cambridge.org/grammar/british-grammar/less-or-fewer — child-source-less-fewer
[11] https://dictionary.cambridge.org/grammar/british-grammar/must — child-source-cambridge-must
[12] https://dictionary.cambridge.org/grammar/british-grammar/little-a-little-few-a-few — child-source-cambridge-few
[13] https://dictionary.cambridge.org/grammar/british-grammar/much-many-a-lot-of-lots-of-quantifiers — child-source-much-many
[14] https://dictionary.cambridge.org/grammar/british-grammar/cleft-sentences-it-was-in-june-we-got-married — child-source-cambridge-cleft
[15] https://www.w3.org/TR/2001/NOTE-wsdl-20010315 — child-source-wsdl-declared
[16] https://docs.oasis-open.org/ws-brsp/BasicProfile/v1.2/BasicProfile-v1.2.html — child-source-ws-i12
[17] https://www.w3.org/TR/2000/NOTE-SOAP-20000508 — child-source-soap11
[18] https://learn.microsoft.com/en-us/dotnet/standard/security/cryptographic-signatures — child-source-signatures
[19] https://learn.microsoft.com/en-us/previous-versions/aspnet/ms178472(v=vs.100) — child-source-webforms-lifecycle
[20] https://dictionary.cambridge.org/dictionary/polish-english/sensowny — child-source-sensowny
[21] https://dictionary.cambridge.org/dictionary/english-polish/sensitive — child-source-cambridge-pl-sensitive
[22] https://dictionary.cambridge.org/dictionary/english/false-friend — child-source-false-friend
[23] https://dictionary.cambridge.org/grammar/british-grammar/verb-patterns-verb-infinitive-or-verb-ing — child-source-cambridge-gerund
[24] https://dictionary.cambridge.org/dictionary/english/contribute — child-source-cambridge-contribute
[25] https://scikit-learn.org/stable/common_pitfalls.html — child-source-sklearn-pitfalls
[26] https://learn.microsoft.com/en-us/dotnet/framework/wcf/best-practices-data-contract-versioning — child-source-wcf-versioning
[27] https://learn.microsoft.com/en-us/dotnet/framework/wcf/specifying-an-endpoint-address — child-source-wcf-address
[28] https://learn.microsoft.com/en-us/previous-versions/aspnet/bb386448(v=vs.100) — child-source-webforms-viewstate
[29] https://dictionary.cambridge.org/dictionary/english/good — child-source-cambridge-good
[31] https://experts.illinois.edu/en/publications/genericity-distinctions-and-the-interpretation-of-determiners-in- — generic-primary
[32] https://www.princeton.edu/~sjleslie/Leslie-2015-No-s.pdf — generic-leslie
