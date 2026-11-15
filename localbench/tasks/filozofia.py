"""Dziedzina `filozofia` — rozważania LOGICZNE i MATEMATYCZNE, nie historia idei.

Czego tu NIE ma: „kto napisał *Krytykę czystego rozumu*”, „co twierdził Platon
o jaskini”. To wiedza encyklopedyczna i mierzy pamięć, nie myślenie.

Co jest: filozofia uprawiana tak, jak robią to logicy i matematycy —
  * **logika** — wynikanie, kwantyfikatory, prawa de Morgana, błędy w dowodzie,
  * **ontologia w sensie ścisłym** — czy istnieją zbiory, co to znaczy „istnieć”,
  * **granice poznania** — twierdzenia graniczne (Gödel, Tarski) i ich sens,
  * **paradoksy jako narzędzie** — co nam mówią o naszych pojęciach,
  * **etyka formalna** — dylematy, gdzie strukturę da się zapisać jak twierdzenie.

Zasada: każde zadanie musi mieć odpowiedź, którą da się **ocenić maszynowo**
i która nie jest kwestią gustu. Pytania typu „czy życie ma sens” są poza zakresem —
nie da się ich sprawdzić.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def _logika(prawda: list[str], falsz: list[str] | None = None,
            konkluzje: list[str] | None = None):
    """Ocena odpowiedzi filozoficznej: poprawny wniosek + ZAWARTOŚĆ uzasadnienia.

    Poprzednia wersja miała tylko dwie role: „fraza poprawna” i „fraza błędna”.
    Efekt był groźny: prompt, który naturalnie nazywał pojęcie („gilotyna Hume'a”,
    „„jest” vs „powinno być””), trafiał w grupę poprawną i dostawał 1.00 za
    przepisanie treści zadania — 12 zadań filozofii było „zdanych za darmo”.

    Teraz są DWIE warstwy:
      * `prawda`   — frazy poprawnego WNIOSKU (co najmniej jedna musi paść),
      * `falsz`    — frazy dyskwalifikujące (typowy błąd),
      * `konkluzje`— frazy UZASADNIENIA, których w prompcie NIE MA (pojęcia
                     techniczne, nazwy własne teorii). Bez nich odpowiedź nie
                     jest pełna, więc sam przepisany prompt nie wystarcza.

    Gdy `konkluzje` nie są podane, zachowanie jest zgodne ze starym (jedna grupa).
    """
    falsz = falsz or []
    konkluzje = konkluzje or []

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        low = (text or "").lower()
        if len(low.strip()) < 5:
            return 0.0, "brak odpowiedzi"
        zle = [f for f in falsz if f.lower() in low]
        if zle:
            return 0.0, f"błędny wniosek: {zle[0]}"
        if not any(p.lower() in low for p in prawda):
            return 0.0, "brak poprawnego wniosku"
        if not konkluzje:
            return 1.0, "poprawnie (wniosek)"
        traf = [k for k in konkluzje if k.lower() in low]
        score = (1 + len(traf)) / (1 + len(konkluzje))
        brak = [k for k in konkluzje if k.lower() not in low]
        return round(score, 2), ("ok" if not brak else "brak uzasadnienia: " + ", ".join(brak[:4]))

    _ev.kind = "logika"      # type: ignore[attr-defined]
    _ev.konkluzje = konkluzje  # type: ignore[attr-defined]
    return _ev


def fill() -> None:
    zadania = [

        # ── B: logika elementarna, pojęcia ──────────────────────────────────
        Task(key="fil-b-koniunkcja", domain="filozofia", difficulty=1,
             title="Logika: wartość koniunkcji",
             prompt=(
                 "Zdania: P = „2 + 2 = 4” (prawda), Q = „2 + 2 = 5” (fałsz). "
                 "Podaj wartość logiczną zdania P ∧ Q (koniunkcja). Odpowiedz: PRAWDA lub FAŁSZ."
             ),
             max_tokens=200,
             evaluator=_logika(["fałsz", "falsz", "false"], ["prawda", "true"]),
             solution="FAŁSZ — koniunkcja jest prawdziwa tylko wtedy, gdy oba człony są prawdziwe, a Q jest fałszywe.",
             expect="Koniunkcja jest prawdziwa tylko gdy OBA człony są prawdziwe. Q jest "
                    "fałszywe, więc całość = FAŁSZ."),

        Task(key="fil-b-negacja", domain="filozofia", difficulty=1,
             title="Logika: podwójna negacja",
             prompt=(
                 "Zdanie: „Nieprawdą jest, że nie pada”. Podaj, czy wynika z tego, "
                 "że pada. Odpowiedz TAK lub NIE."
             ),
             max_tokens=200,
             evaluator=_logika(["odpowiedź: tak", "tak, pada", "tak — pada", "wynika, że pada",
                                "podwójna negacja znosi"],
                               ["nie wynika", "nie pada", "odpowiedź: nie"]),
             solution="TAK, pada — podwójna negacja znosi się: ¬¬p ≡ p, więc pada.",
             expect="Podwójna negacja znosi się: ¬¬p ≡ p. Odpowiedź: TAK, pada."),

        Task(key="fil-b-alternatywa", domain="filozofia", difficulty=1,
             title="Logika: alternatywa z prawdziwym członem",
             prompt=(
                 "P = fałsz, Q = prawda. Podaj wartość logiczną P ∨ Q (alternatywa). "
                 "Odpowiedz: PRAWDA lub FAŁSZ."
             ),
             max_tokens=200,
             evaluator=_logika(["prawda", "true"], ["fałsz", "falsz", "false"]),
             solution="PRAWDA — alternatywa jest prawdziwa, gdy co najmniej jeden człon jest prawdziwy, a Q jest prawdziwe.",
             expect="Alternatywa jest prawdziwa, gdy CO NAJMNIEJ JEDEN człon jest "
                    "prawdziwy. Q jest prawdziwe → całość PRAWDA."),

        Task(key="fil-b-implikacja", domain="filozofia", difficulty=1,
             title="Logika: implikacja z fałszywym poprzednikiem",
             prompt=(
                 "Zdanie: „Jeśli 1 = 2, to księżyc jest z sera”. Poprzednik jest fałszywy. "
                 "Podaj wartość logiczną całej implikacji. Odpowiedz jednym słowem."
             ),
             max_tokens=200,
             evaluator=_logika(["prawda", "true"], ["fałszywa", "nieprawda"]),
             solution="PRAWDA — implikacja z fałszywym poprzednikiem jest prawdziwa (vacuously true).",
             expect="Implikacja z fałszywym poprzednikiem jest PRAWDZIWA (ex falso "
                    "quodlibet — vacuously true). To kontrintuicyjne, ale tak działa "
                    "materialna implikacja."),

        Task(key="fil-b-prawo-wylaczonego", domain="filozofia", difficulty=1,
             title="Logika: prawo wyłączonego środka",
             prompt=(
                 "Jak nazywa się prawo głoszące, że każde zdanie jest albo prawdziwe, "
                 "albo fałszywe — trzeciej możliwości nie ma? Podaj nazwę."
             ),
             max_tokens=200,
             evaluator=must_have([["wyłączonego środka", "wyłączony środek",
                                   "tertium non datur", "wylaczonego srodka"]]),
             solution="Prawo wyłączonego środka (łac. tertium non datur).",
             expect="Prawo wyłączonego środka (łac. tertium non datur)."),

        # ── E: pierwsze rozumowania ─────────────────────────────────────────
        Task(key="fil-e-de-morgan", domain="filozofia", difficulty=2,
             title="Logika: prawo de Morgana",
             prompt=(
                 "Zaprzecz zdaniu: „Pada deszcz I świeci słońce”. Podaj zaprzeczenie "
                 "w poprawnej formie logicznej."
             ),
             max_tokens=350,
             evaluator=_logika(["lub", "albo", "∨"], ["i pada", "oraz pada", "nie pada i nie"]),
             solution="Nie pada deszcz LUB nie świeci słońce — z prawa de Morgana ¬(p ∧ q) ≡ ¬p ∨ ¬q.",
             expect="¬(p ∧ q) ≡ ¬p ∨ ¬q — „Nie pada deszcz LUB nie świeci słońce”. "
                    "Częsty błąd: „nie pada i nie świeci” (to ¬p ∧ ¬q, nie to samo)."),

        Task(key="fil-e-kontrapozycja", domain="filozofia", difficulty=2,
             title="Logika: kontrapozycja",
             prompt=(
                 "Zdanie: „Jeśli liczba jest podzielna przez 4, to jest podzielna przez 2”. "
                 "Podaj zdanie logicznie RÓWNOWAŻNE (kontrapozycję)."
             ),
             max_tokens=350,
             evaluator=_logika(["nie jest podzielna przez 2", "niepodzielna przez 2"],
                               ["podzielna przez 2 to podzielna przez 4"]),
             solution="Jeśli liczba nie jest podzielna przez 2, to nie jest podzielna przez 4 (p → q ≡ ¬q → ¬p).",
             expect="p → q ≡ ¬q → ¬p: „Jeśli liczba NIE jest podzielna przez 2, "
                    "to NIE jest podzielna przez 4”."),

        Task(key="fil-e-syllogizm", domain="filozofia", difficulty=2,
             title="Logika: sylogizm",
             prompt=(
                 "Przesłanki: (1) Wszyscy logicy są matematykami. "
                 "(2) Niektórzy filozofowie są logikami. "
                 "Co wynika koniecznie? Podaj wniosek."
             ),
             max_tokens=350,
             evaluator=_logika(["niektórzy filozofowie są matematykami", "część filozofów to matematycy",
                                "pewni filozofowie są matematykami", "istnieją filozofowie, którzy są matematykami"],
                               ["wszyscy filozofowie", "żaden filozof"]),
             solution="Niektórzy filozofowie są matematykami — skoro część filozofów to logicy, a każdy logik jest matematykiem.",
             expect="Wniosek: niektórzy filozofowie są matematykami. NIE wynika "
                    "„wszyscy filozofowie” ani nic o matematykach niebędących logikami."),

        Task(key="fil-e-istnienie-boga", domain="filozofia", difficulty=2,
             title="Ontologia: dowód ontologiczny",
             prompt=(
                 "Dowód ontologiczny św. Anzelma: Bóg jest „tym, ponad co nic większego "
                 "nie da się pomyśleć”. Istnienie w rzeczywistości jest większe niż "
                 "istnienie tylko w umyśle, więc Bóg musi istnieć. Wskaż główną wadę "
                 "tego rozumowania w jednym zdaniu."
             ),
             max_tokens=400,
             evaluator=_logika(["istnienie nie jest predykatem", "istnienie nie jest cechą",
                                "przesłanka", "założenie", "kant", "equivokacj", "wielkość"],
                               ["dowód jest poprawny", "bóg istnieje, bo"]),
             solution="Główna wada (Kant): istnienie nie jest predykatem, więc nie zwiększa wielkości pojęcia — przesłanka jest błędna.",
             expect="Klasyczna odpowiedź (Kant): istnienie nie jest predykatem/cechą, "
                    "która zwiększa „wielkość” pojęcia — „100 talarów realnych” nie ma "
                    "w pojęciu więcej niż „100 talarów pomyślanych”."),

        Task(key="fil-e-problem-indukcji", domain="filozofia", difficulty=2,
             title="Epistemologia: problem indukcji",
             prompt=(
                 "Widziałeś 10 000 białych łabędzi i wnioskujesz: „wszystkie łabędzie "
                 "są białe”. Jaki typ rozumowania zastosowałeś i dlaczego wniosek nie "
                 "jest pewny? Odpowiedz krótko."
             ),
             max_tokens=400,
             evaluator=_logika(["indukc", "uogólnieni", "hume"], ["to dedukcja", "wniosek jest pewny", "jest pewny, że"]),
             solution="Zastosowałem indukcję — uogólnienie z przypadków szczególnych. Wniosek nie jest pewny, bo jeden czarny łabędź go obala.",
             expect="Indukcja — uogólnienie z przypadków szczególnych. Nie jest pewna: "
                    "jeden czarny łabędź (Australia) obala wniosek."),

        # ── M: głębiej ──────────────────────────────────────────────────────
        Task(key="fil-m-paradoks-russella", domain="filozofia", difficulty=3,
             title="Teoria mnogości: antynomia Russella",
             prompt=(
                 "Rozważ zbiór R wszystkich zbiorów, które NIE są swoimi własnymi "
                 "elementami. Czy R jest swoim własnym elementem? Odpowiedz i uzasadnij."
             ),
             max_tokens=450,
             evaluator=_logika(["nie może", "sprzeczno", "paradoks", "żadna odpowiedź",
                                "nie da się", "antynomi"],
                               ["tak, r jest", "r należy do r"]),
             solution="To antynomia — R nie może być swoim elementem ani nim nie być. Taki zbiór nie istnieje w naiwnej teorii mnogości, stąd aksjomatyzacja.",
             expect="Antynomia: jeśli R ∈ R, to z definicji R ∉ R; jeśli R ∉ R, to R ∈ R. "
                    "Taki zbiór nie może istnieć w naiwnej teorii mnogości — stąd "
                    "aksjomatyzacja Zermelo-Fraenkla."),

        Task(key="fil-m-gettier", domain="filozofia", difficulty=3,
             title="Epistemologia: problem Gettiera",
             prompt=(
                 "Masz uzasadnione przekonanie, które okazuje się prawdziwe — ale tylko "
                 "przez przypadek (np. zegar zawsze spóźniony pokazuje właściwą godzinę "
                 "akurat gdy na niego patrzysz). Czy to wiedza w sensie „uzasadnione "
                 "prawdziwe przekonanie”? Odpowiedz TAK/NIE i uzasadnij."
             ),
             max_tokens=450,
             evaluator=_logika(["nie", "nie jest wiedz"], ["tak, to wiedza"],
                               konkluzje=["gettier", "niezawodn", "przyczynow"]),
             solution='NIE — to kontrprzykład Gettiera. Uzasadnione prawdziwe przekonanie nie wystarcza na wiedzę, gdy prawda zachodzi przez przypadek: brakuje NIEZAWODNEGO ZWIĄZKU PRZYCZYNOWEGO między uzasadnieniem a trafnością, więc poznanie jest przypadkowe, a nie wiedzotwórcze.',
             expect="NIE — to kontrprzykład Gettiera. Pokazuje, że „uzasadnione prawdziwe "
                    "przekonanie” nie wystarcza na wiedzę (brak związku przyczynowego/"
                    "niezawodności między uzasadnieniem a prawdą)."),

        Task(key="fil-m-turing-zatrzymanie", domain="filozofia", difficulty=3,
             title="Obliczalność: problem zatrzymania",
             prompt=(
                 "Czy istnieje algorytm, który dla każdego programu i danych wejściowych "
                 "rozstrzyga, czy program się zatrzyma? Odpowiedz TAK/NIE i podaj nazwę "
                 "twierdzenia."
             ),
             max_tokens=400,
             evaluator=_logika(["nie istnieje", "nierozstrzygaln", "turing", "halting"],
                               ["tak istnieje", "istnieje algorytm"]),
             solution="NIE — problem zatrzymania jest nierozstrzygalny (twierdzenie Turinga, 1936). Nie istnieje taki algorytm.",
             expect="NIE — problem zatrzymania jest nierozstrzygalny (Turing 1936). "
                    "Dowód przez przekątnię: program, który pyta o siebie, daje sprzeczność."),

        Task(key="fil-m-godel", domain="filozofia", difficulty=3,
             title="Logika: pierwsze twierdzenie Gödla",
             prompt=(
                 "Co mówi pierwsze twierdzenie o niezupełności Gödla? Wskaż, czego "
                 "dotyczy: (a) arytmetyki, (b) geometrii, (c) fizyki. Odpowiedz literą "
                 "i wyjaśnij krótko."
             ),
             max_tokens=450,
             evaluator=_logika(["arytmetyk", "(a)"],
                               ["geometri", "(b)", "fizyk", "(c)"]),
             solution="(a) arytmetyki — każdy spójny, rekurencyjnie aksjomatyzowalny system z arytmetyką ma zdania prawdziwe, których nie da się udowodnić.",
             expect="(a) arytmetyki: każdy spójny, rekurencyjnie aksjomatyzowalny system "
                    "zawierający arytmetykę ma zdania prawdziwe, których nie da się "
                    "w nim udowodnić."),

        Task(key="fil-m-zenon", domain="filozofia", difficulty=3,
             title="Paradoksy: Achilles i żółw",
             prompt=(
                 "Achilles biegnie 10× szybciej niż żółw, żółw ma 100 m przewagi. "
                 "Argument: gdy Achilles dobiega do miejsca żółwia, ten już się przesunął, "
                 "i tak dalej bez końca — więc nigdy go nie dogoni. Jaki błąd jest "
                 "w tym rozumowaniu?"
             ),
             max_tokens=450,
             evaluator=_logika(["skończon", "zbieżn", "granic"],
                               ["naprawdę nie dogoni", "argument jest poprawny"],
                               konkluzje=["szereg", "granic", "zbieżn"]),
             solution='Błąd polega na tym, że nieskończona liczba kroków nie daje nieskończonego czasu — suma 100+10+1+0,1+… jest zbieżna jako SZEREG geometryczny, a jej suma dąży do skończonej GRANICY 111,11… m. Zatem czas do spotkania jest skończony i Achilles żółwia dogoni.',
             expect="Błąd: nieskończona liczba kroków nie oznacza nieskończonego CZASU. "
                    "Suma 100 + 10 + 1 + 0,1 + … = 111,1 m jest zbieżna, czas skończony."),

        # ── H: trudniejsze, wymaga ścisłości ────────────────────────────────
        Task(key="fil-h-quine", domain="filozofia", difficulty=3, tags=["edge"],
             title="Metafizyka: nieodróżnialność (Quine)",
             prompt=(
                 "Dwie hipotezy: (A) „świat istnieje, a w nim jabłka”, (B) „świat istnieje, "
                 "a w nim jabłka i dodatkowo nieobserwowalne dusze jabłek”. Skoro żadnych "
                 "dusz nie da się zaobserwować, czy te hipotezy są różne empirycznie? "
                 "Jak nazywa się argument, którego użył Quine, by je odróżnić?"
             ),
             max_tokens=500,
             evaluator=_logika(["nieodróżnialn", "nie jest", "empirycznie równoważn",
                                "nieempiryczn", "quine", "holizm"],
                               ["są różne empirycznie"]),
             solution="Hipotezy są empirycznie nieodróżnialne. Quine: nie ma faktów rozstrzygających poza całością doświadczenia (holizm potwierdzania), więc wybieramy prostszą.",
             expect="Hipotezy są empirycznie nieodróżnialne. Quine: nie ma faktów "
                    "decydujących o wyborze teorii poza całością doświadczenia (holizm "
                    "potwierdzania) — ale można wybrać prostszą (brzytwa)."),

        Task(key="fil-h-rozum-kant", domain="filozofia", difficulty=3, tags=["edge"],
             title="Epistemologia: syntetyczne a priori",
             prompt=(
                 "Kant twierdził, że zdanie „7 + 5 = 12” jest syntetyczne a priori. "
                 "Czy według współczesnej matematyki (arytmetyka Peano) jest to zdanie "
                 "analityczne, czy syntetyczne? Odpowiedz, wskazując, co to znaczy "
                 "„analityczne” w logice."
             ),
             max_tokens=500,
             evaluator=_logika(["analityczn", "peano", "aksjomat", "wynika z definicj",
                                "konwencj"],
                               ["jest syntetyczne a priori"]),
             solution="Współcześnie jest analityczne — wynika z definicji liczb i aksjomatów arytmetyki Peano. Kant nie znał logiki Fregego.",
             expect="We Fregego/Russella i współczesnej logice: analityczne — wynika "
                    "z definicji liczb i aksjomatów arytmetyki (choć Quine to kwestionuje). "
                    "Kant nie znał jeszcze logiki Fregego."),

        Task(key="fil-h-eksperyment-myslowy", domain="filozofia", difficulty=3, tags=["edge"],
             title="Etyka formalna: struktura dylematu",
             prompt=(
                 "Dylemat: „Wagonik jedzie na 5 osób. Możesz przestawić zwrotnicę, "
                 "zabijając 1 osobę, ratując 5.” Pierwsza teoria nakazuje przestawić, "
                 "druga twierdzi, że nie wolno poświęcić jednostki dla większej liczby "
                 "innych. Zapisz ten konflikt jako sprzeczność dwóch zasad i wskaż, co "
                 "je różni (nie rozstrzygaj, kto ma rację)."
             ),
             max_tokens=550,
             evaluator=_logika(["cel", "użytecznoś", "konsekwencj"],
                               ["kant ma rację", "utylitaryzm ma rację"],
                               konkluzje=["deontolog", "instrumentaln", "konsekwencjalizm"]),
             solution='Konflikt: zasada użyteczności (maksymalizacja dobra → przestaw) vs zakaz traktowania człowieka wyłącznie jako narzędzia (→ nie przestawiaj). Różni je KONSEKWENCJALIZM kontra DEONTOLOGIA: pierwsza ocenia skutki, druga same reguły. Zakaz INSTRUMENTALNEGO traktowania jest w drugiej teorii bezwzględny.',
             expect="Konflikt: zasada użyteczności (maksymalizuj dobro → przestaw) vs "
                    "zasada człowieczeństwa jako celu (nie instrumentalizuj → nie przestawiaj). "
                    "Różnica: konsekwencjalizm vs deontologia."),

        Task(key="fil-h-tarski", domain="filozofia", difficulty=3, tags=["edge"],
             title="Logika: twierdzenie Tarskiego",
             prompt=(
                 "Dlaczego w żadnym języku wystarczająco bogatym (zawierającym "
                 "arytmetykę) nie da się zdefiniować pojęcia „prawdziwe zdanie tego "
                 "języka”? Podaj nazwę twierdzenia i mechanizm."
             ),
             max_tokens=850,
             evaluator=_logika(["tarski", "przekątni", "samoodniesieni", "kłamc",
                                "nierozstrzygaln", "sprzecznoś"],
                               ["da się zdefiniować", "można zdefiniować"]),
             solution="Twierdzenie Tarskiego o niezdefiniowalności prawdy. Gdyby predykat prawdy był definiowalny, powstałby paradoks kłamcy — samoodniesienie daje sprzeczność.",
             expect="Twierdzenie Tarskiego o niezdefiniowalności prawdy. Mechanizm: "
                    "gdyby predykat prawdy był definiowalny, skonstruowalibyśmy zdanie "
                    "„to zdanie nie jest prawdziwe” (paradoks kłamcy) — sprzeczność."),

        Task(key="fil-h-identycznosc", domain="filozofia", difficulty=3, tags=["edge"],
             title="Metafizyka: statek Tezeusza",
             prompt=(
                 "Statek Tezeusza: wymieniamy po kolei wszystkie deski. Potem z "
                 "oryginalnych desek składamy drugi statek. Który jest „tym samym” "
                 "statkiem? Odpowiedz, wskazując KRYTERIUM identyczności, którego używasz "
                 "(ciągłość / materiał / funkcja)."
             ),
             max_tokens=500,
             evaluator=_logika(["ciągłoś", "materiał", "konwencj"],
                               ["jednoznacznie pierwszy", "jednoznacznie drugi"],
                               konkluzje=["psychiczn", "brak jednej odpowiedzi", "zależy od definicj"]),
             solution='BRAK JEDNEJ ODPOWIEDZI — wszystko ZALEŻY OD DEFINICJI. Ciągłość historyczna wskazuje pierwszy statek (zachowuje nieprzerwaną linię wymian), tożsamość materiału — drugi (te same deski). Trzecie podejście to kryterium PSYCHICZNE albo funkcjonalne. Każde kryterium prowadzi do innego wyniku, więc pytanie nie ma rozstrzygnięcia bez przyjęcia kryterium.',
             expect="Nie ma jednej odpowiedzi — zależy od przyjętego kryterium: ciągłość "
                    "historyczna wskazuje pierwszy, tożsamość materiału — drugi. "
                    "Dobra odpowiedź wskazuje konwencję, nie rozstrzyga arbitralnie."),

        # ── V: wymagające, ścisłe ───────────────────────────────────────────
        Task(key="fil-v-dowód-nieskończoności", domain="filozofia", difficulty=4,
             title="Logika: dowód przez sprzeczność",
             prompt=(
                 "Udowodnij, że nie istnieje największa liczba pierwsza. "
                 "Zapisz dowód w 3 krokach i wskaż, gdzie użyto założenia nie wprost."
             ),
             max_tokens=600,
             evaluator=_logika(["euklides", "iloczyn", "p1", "p2", "podzieln", "sprzeczno"],
                               ["istnieje największa liczba pierwsza"]),
             solution="Euklides: załóżmy skończenie wiele liczb pierwszych p1…pn. Ich iloczyn + 1 nie dzieli się przez żadne pi, więc ma dzielnik pierwszy spoza listy — sprzeczność.",
             expect="Euklides: załóż skończenie wiele liczb pierwszych p1…pn. Iloczyn + 1 "
                    "nie dzieli się przez żadne pi, więc ma dzielnik pierwszy spoza listy — "
                    "sprzeczność. Założenie nie wprost: „skończenie wiele”."),

        Task(key="fil-v-kwant-istnienie", domain="filozofia", difficulty=4,
             title="Logika: kwantyfikatory a istnienie",
             prompt=(
                 "Zdanie „Pegaz nie istnieje” zapisz w logice predykatów z kwantyfikatorem. "
                 "Dlaczego nie da się zapisać „∃x Pegaz(x)” jako prawdy, a „¬∃x Pegaz(x)” "
                 "jest poprawne?"
             ),
             max_tokens=600,
             evaluator=_logika(["kwantyfikator", "predykat"],
                               ["∃x pegaz jest prawdziw"],
                               konkluzje=["imię własne", "nie denotuje", "zasięg", "¬∃"]),
             solution='„Pegaz nie istnieje” to ¬∃x Pegaz(x) — KWANTYFKATOR obejmuje całe zdanie i jest poprawne. Zapis ∃x Pegaz(x) jako prawdy jest błędem, bo IMIĘ WŁASNE nie jest PREDYKATEM, a nazwa PEGAZ NIE DENOTUJE żadnego obiektu — zdanie byłoby prawdziwe tylko przy niepustym ZASIĘGU.',
             expect="„Pegaz nie istnieje” = ¬∃x Pegaz(x) — kwantyfikator obejmuje całe "
                    "zdanie, nie imię. Błąd kategorii: imię własne nie jest predykatem; "
                    "istnienie nie orzeka się o jednostkach jak o cechach."),

        Task(key="fil-v-problem-zla", domain="filozofia", difficulty=4,
             title="Teologia filozoficzna: problem zła",
             prompt=(
                 "Sformułuj problem zła jako SPRZECZNOŚĆ logiczną: zbiór trzech twierdzeń, "
                 "które nie mogą być prawdziwe naraz. Wskaż, które trzeba odrzucić, "
                 "by usunąć sprzeczność, i jak nazywa się próba jej ratowania."
             ),
             max_tokens=600,
             evaluator=_logika(["wszechmoc", "wszechdobr", "odrzuc"],
                               ["problem zła nie istnieje", "bóg nie może"],
                               konkluzje=["niespójn", "trójkąt", "teodyce"]),
             solution='Trzy twierdzenia: Bóg wszechmocny, Bóg wszechdobry, istnieje zło. Zbiór jest NIESPÓJNY — tworzy TRÓJKĄT, w którym każde dwa przeczą trzeciemu. Aby usunąć sprzeczność, trzeba odrzucić jedno z nich; klasyczne odpowiedzi (TEODYCEA) osłabiają wszechmoc, osłabiają wszechdobroć albo przyjmują, że zło jest konieczne dla większego dobra.',
             expect="(1) Bóg wszechmocny, (2) Bóg wszechdobry, (3) istnieje zło. "
                    "Razem sprzeczne: wszechmocny+wszechdobry usunąłby zło. Odrzucamy "
                    "jedno z trzech (np. zło jest pozorne / Bóg nie jest wszechmocny "
                    "w tym sensie)."),

        Task(key="fil-v-wolna-wola", domain="filozofia", difficulty=4,
             title="Metafizyka: wolna wola a determinizm",
             prompt=(
                 "Sformułuj „dylemat wolnej woli” jako układ trzech twierdzeń, z których "
                 "każde wydaje się prawdziwe, a razem są sprzeczne. Nazwij trzy znane "
                 "stanowiska i powiedz, które twierdzenie odrzuca każde z nich."
             ),
             max_tokens=600,
             evaluator=_logika(["determinizm", "wolna wola", "kompatybilizm"],
                               ["nie ma dylematu", "wolna wola nie istnieje na pewno"],
                               konkluzje=["trylemat", "libertarianizm", "odpowiedzialnoś"]),
             solution='TRYLEMAT: (1) determinizm jest prawdziwy, (2) wolna wola istnieje, (3) człowiek jest ODPOWIEDZIALNOŚĆ moralnie — każde wydaje się prawdziwe, razem sprzeczne. KONPABILIZM odrzuca pozorną sprzeczność 1-2, LIBERTARIANIZM odrzuca 1, twardy determinizm odrzuca 2.',
             expect="(1) determinizm, (2) wolna wola, (3) odpowiedzialność moralna. "
                    "Kompatybilizm: 1 i 2 nie wykluczają się (wolność = brak przymusu). "
                    "Libertarianizm: odrzuca 1. Twardy determinizm: odrzuca 2."),

        Task(key="fil-v-paradoks-klamcy-formalnie", domain="filozofia", difficulty=4,
             title="Logika: formalizacja paradoksu kłamcy",
             prompt=(
                 "Zdanie L: „L jest fałszywe”. Załóż klasyczny rachunek zdań, w którym "
                 "każde zdanie ma dokładnie jedną z dwóch wartości. Wyprowadź sprzeczność "
                 "i powiedz, jakie założenie trzeba odrzucić, by jej uniknąć."
             ),
             max_tokens=600,
             evaluator=_logika(["sprzeczno", "odrzuc"],
                               ["l jest prawdziwe i fałszywe bez problemu", "paradoks nie istnieje"],
                               konkluzje=["zmian", "wielowartościow"]),
             solution='L = ¬L daje sprzeczność przy klasycznym rachunku zdań. Trzeba odrzucić albo prawo, że każde zdanie ma dokładnie jedną wartość (logiki WIELOWARTOŚCIOWE dopuszczają trzecią opcję), albo dopuszczalność samoodniesienia (Tarski: język nie może mówić o własnej semantyce bez metajęzyka). Oba wyjścia ratują spójność kosztem ZMIANY założeń.',
             expect="L = ¬L → sprzeczność. Odrzucamy: dwuwartościowość (logiki wielowartościowe) "
                    "albo dopuszczalność samoodniesienia (Tarski: zakaz predykatu prawdy "
                    "w tym samym języku)."),

        # ── U: najtrudniejsze ──────────────────────────────────────────────
        Task(key="fil-u-godel-znaczenie", domain="filozofia", difficulty=5,
             title="Logika: co Gödel NAPRAWDĘ pokazał",
             prompt=(
                 "Częsty błąd: „Gödel udowodnił, że matematyka jest niepewna / że prawda "
                 "jest względna”. Wyjaśnij precyzyjnie, co wynika z twierdzeń o "
                 "niezupełności, a co NIE wynika. Wskaż granice twierdzenia."
             ),
             max_tokens=700,
             evaluator=_logika(["niezupełn", "nie wynika"],
                               ["zatem matematyka jest niepewna", "więc prawda jest względna"],
                               konkluzje=["rekurencyjnie aksjomatyzowaln", "spójn", "arytmetyk"]),
             solution="Twierdzenie dotyczy spójnych, rekurencyjnie aksjomatyzowalnych systemów z arytmetyką: są w nich zdania prawdziwe, ale nieudowadnialne. NIE wynika, że matematyka jest niepewna ani że prawda jest względna.",
             expect="Twierdzenie: każdy spójny, rekurencyjnie aksjomatyzowalny system "
                    "zawierający arytmetykę jest niezupełny — istnieją zdania prawdziwe "
                    "nieudowadnialne W NIM. NIE wynika: że matematyka jest niepewna "
                    "(spójność to osobna kwestia), ani relatywizm prawdy."),

        Task(key="fil-u-hume-gilotyna", domain="filozofia", difficulty=5,
             title="Etyka: gilotyna Hume'a",
             prompt=(
                 "Zdanie: „Skoro każdy człowiek pragnie szczęścia, to szczęście JEST dobrem”. "
                 "Wyjaśnij, dlaczego to przejście jest problematyczne (gilotyna Hume'a) "
                 "i jaką rolę gra w tym „jest” vs „powinno być”."
             ),
             max_tokens=700,
             evaluator=_logika(["powinno", "normatyw", "opis"],
                               ["przejście jest poprawne", "to wynika logicznie"],
                               konkluzje=["gilotyna", "przeskok", "przesłanka wartoś", "fakt"]),
             solution='Z faktów opisowych („jest”) nie wynika logicznie norma („powinno być”) — to GILOTYNA Hume’a. Przejście jest niepoprawne, bo między przesłankami a wnioskiem jest PRZESKOK z porządku opisu do porządku powinności. Potrzebna jest dodatkowa PRZESŁANKA WARTOŚCIUJĄCA, która ten przeskok uzasadni.',
             expect="Z faktów opisowych („jest”) nie wynika logicznie norma („powinno być”). "
                    "Potrzebna dodatkowa przesłanka wartościująca. To gilotyna Hume'a / "
                    "problem is-ought."),

        Task(key="fil-u-arytoteles-logika", domain="filozofia", difficulty=5,
             title="Logika: granice sylogistyki",
             prompt=(
                 "Dlaczego logika Arystotelesa (sylogistyka) nie wystarcza do "
                 "formalizacji matematyki? Wskaż konkretną konstrukcję, której nie da się "
                 "w niej wyrazić, i wyjaśnij, dlaczego Frege musiał zbudować nową logikę."
             ),
             max_tokens=1250,
             evaluator=_logika(["relacj", "kwantyfikator", "wieloargumentow", "zależn",
                                "funkcj", "zagnieżdż"],
                               ["sylogistyka wystarcza", "arytoteles wszystko"]),
             solution="Sylogistyka nie wyraża relacji wieloargumentowych ani zagnieżdżonych kwantyfikatorów (∀x∃y). Frege wprowadził kwantyfikatory i funkcje.",
             expect="Sylogistyka nie ma relacji wieloargumentowych (np. „x < y”) ani "
                    "zagnieżdżonych kwantyfikatorów (∀x∃y). Frege wprowadził kwantyfikatory "
                    "i funkcje — bez tego nie da się zapisać „granicy” ani „ciągłości”."),

        Task(key="fil-u-eksperyment-chinskich", domain="filozofia", difficulty=5,
             title="Filozofia umysłu: chiński pokój",
             prompt=(
                 "Chiński pokój Searle'a: osoba w pokoju manipuluje symbolami według reguł "
                 "i poprawnie odpowiada po chińsku, nie znając chińskiego. Searle: „to nie "
                 "jest rozumienie”. Wskaż najsilniejszy kontrargument (system reply) "
                 "i powiedz, czego ten spór NIE rozstrzyga."
             ),
             max_tokens=700,
             evaluator=_logika(["system", "nie rozstrzyga"],
                               ["rozstrzyga definitywnie", "searle ma ostatecznie rację"],
                               konkluzje=["intencjonalnoś", "inteligencj", "systemow"]),
             solution='Najsilniejsza odpowiedź obrońców maszyn to odpowiedź systemowa: rozumie cały układ — osoba plus reguły — a nie sama osoba. Spór NIE ROZSTRZYGA, czy maszyna ma świadomość; dotyczy INTENCJONALNOŚCI i tego, czy manipulowanie symbolami wystarcza na zachowanie przejawiające INTELIGENCJĘ.',
             expect="System reply: rozumie CAŁY system (osoba + reguły), nie osoba. "
                    "Spór nie rozstrzyga, czy maszyna ma świadomość — dotyczy intencjonalności "
                    "i tego, czy symulacja procesu = proces."),

        Task(key="fil-u-paradoks-postepu", domain="filozofia", difficulty=5,
             title="Logika: paradoks Soritesa",
             prompt=(
                 "1 ziarno nie tworzy kupy. Jeśli n ziaren nie tworzy kupy, to n+1 też nie. "
                 "Zatem żadna liczba ziaren nie tworzy kupy. Gdzie leży błąd i jakie dwa "
                 "rozwiązania proponuje logika nieklasyczna?"
             ),
             max_tokens=700,
             evaluator=_logika(["nieostr", "granic", "wielowartośc", "stopniow", "rozmyty",
                                "fuzzy", "sorites"],
                               ["nie ma błędu", "kupa nie istnieje"]),
             solution="Błąd: ukryte założenie, że „kupa” ma ostrą granicę. Rozwiązania: logiki wielowartościowe (stopniowanie prawdy) albo epistemicyzm.",
             expect="Błąd: ukryta przesłanka, że „kupa” ma ostrą granicę. Rozwiązania: "
                    "(1) logiki wielowartościowe/rozmyte — stopniowanie prawdy, "
                    "(2) epistemicyzm — granica istnieje, ale jej nie znamy."),
    ]

    register(zadania)
