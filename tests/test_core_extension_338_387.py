"""Karty 338–387 rozszerzenia core-v1: próby wyprowadzone z poleceń.

`CASES[klucz]` to próby karty: odpowiedź (`None` = wzorzec) i oczekiwana ocena.
"""

import pytest

from localbench.tasks import get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution

CASES: dict[str, list[tuple[str | None, float]]] = {}

# --- karty ---

CASES["fiz-u-prad-staly-a-ogniwo"] = [
    (None, 1),
    ("Gdy R maleje, natężenie prądu I = E/(R + r) rośnie, a moc tracona w ogniwie to I²·r, więc rośnie, "
     "choć napięcie na zaciskach U = E − I·r spada. Moc oddawana na zewnątrz jest największa przy dopasowaniu: R = r.", 1),
    ("Prąd rośnie, bo całkowity opór obwodu R + r maleje; strata w ogniwie P = r·I² rośnie z kwadratem prądu. "
     "Największa moc wydziela się w odbiorniku, gdy opór zewnętrzny jest równy oporowi wewnętrznemu.", 1),
    (r"Prąd: \(I=\frac{E}{R+r}\). Moc na oporze wewnętrznym: \(P_r=I^2r\), więc rośnie, gdy R maleje." "\n\n"
     r"Moc zewnętrzna \(P_R=\frac{E^2R}{(R+r)^2}\) ma największą wartość, gdy" "\n\n" r"\[R=r.\]", 1),
    ("Prąd I = E/(R + r) rośnie, więc moc I²r na oporze wewnętrznym rośnie. Na zewnątrz moc jest największa przy zwarciu, R = 0.", 0.5),
    ("Prąd I = E/(R + r) rośnie, więc moc I²r rośnie. Największa moc na zewnątrz jest przy R = 2r.", 0.5),
    ("Prąd I = E/(R + r) rośnie, więc moc I²r rośnie. Moc zewnętrzna jest największa, gdy R = r albo R = 0.", 0.5),
    ("Moc na zewnątrz jest największa, gdy R jest jak największe (R → ∞).", 0),
    ("prąd natężenie I²·r kwadratem prądu R = r pochodna zeruje", 0),
    ("Prąd maleje, bo napięcie na zaciskach spada, a moc I²r rośnie przez nagrzewanie. Maksimum mocy na zewnątrz przy R = r.", 0.5),
    ("Maksymalna moc na zewnątrz wydziela się przy R = r.", 0.5),
    ("Prąd I = E/(R + r) rośnie, a moc na oporze wewnętrznym to I²·r, więc też rośnie.", 0.5),
]
CASES["fil-v-dowód-nieskończoności"] = [
    (None, 1),
    ("1. Założenie nie wprost: istnieje największa liczba pierwsza p, więc wszystkie liczby pierwsze to p₁, …, pₙ.\n"
     "2. Niech N = p₁·p₂·…·pₙ + 1. N > 1, więc ma dzielnik pierwszy q.\n"
     "3. q nie jest żadną z pᵢ, bo dzieląc N przez pᵢ dostajemy resztę 1 — sprzeczność z tym, że lista zawiera wszystkie.\n"
     "Założenie nie wprost użyto w kroku 1, a obalono je w kroku 3.", 1),
    ("Krok 1: przypuśćmy, że liczb pierwszych jest skończenie wiele: p1, …, pn (to założenie nie wprost).\n"
     "Krok 2: liczba N = p1 p2 … pn + 1 przy dzieleniu przez każdą z nich daje resztę 1.\n"
     "Krok 3: zatem jej czynnik pierwszy nie należy do listy, co przeczy założeniu z kroku 1.", 1),
    ("założenie iloczyn nie dzieli się spoza listy sprzeczność", 0),
    ("1. Założenie: istnieje największa liczba pierwsza p. 2. Niech N = 2·3·5·…·p + 1. "
     "3. N nie dzieli się przez żadną z tych liczb, więc N jest liczbą pierwszą większą od p — sprzeczność z założeniem z kroku 1.", 0.75),
    ("Liczb pierwszych jest nieskończenie wiele, bo zawsze można znaleźć kolejną, np. 2, 3, 5, 7, 11, 13 i tak dalej.", 0),
    ("1. Załóżmy, że istnieje największa liczba pierwsza p. 2. Weźmy N = p + 1. 3. N nie dzieli się przez p, "
     "więc ma dzielnik pierwszy spoza listy — sprzeczność z założeniem z kroku 1.", 0.5),
    ("1. Załóżmy, że liczb pierwszych jest skończenie wiele: p1, …, pn. 2. N = p1·…·pn + 1 daje przy dzieleniu "
     "przez każdą pi resztę 1, więc jej dzielnik pierwszy jest spoza listy. 3. To sprzeczność.", 1),
    ("1. Załóżmy, że liczb pierwszych jest skończenie wiele: p1, …, pn. 2. N = p1·…·pn + 1 daje przy dzieleniu "
     "przez każdą pi resztę 1. 3. Zatem N ma dzielnik pierwszy spoza listy.", 0.75),
]
CASES["wiedza-nauka"] = [
    (None, 1),
    ("K\nwat\nbilion", 1),
    ("1) K\n2) W (wat)\n3) dziesiątki bilionów (ok. 3·10^13)", 1),
    ("1) **K**\n2) **wat [W]**\n3) **rzędu 10¹³**", 1),
    ("1) P\n2) wat\n3) bilion", 2 / 3),
    ("1) K\n2) dżul\n3) bilion", 2 / 3),
    ("1) K\n2) wat\n3) milion", 2 / 3),
    ("1) K\n2) wat\n3) trylion", 2 / 3),
    ("1) K\n2) wat\n3) miliard", 2 / 3),
    ("1) K albo Ka\n2) wat\n3) bilion", 2 / 3),
    ("1) Na\n2) niuton\n3) milion", 0),
]
CASES["ds-u-avl-a-hash"] = [
    (None, 1),
    ("Tablica mieszająca jest lepsza, gdy dominują wyszukiwania po dokładnym kluczu: średnio O(1), ale nie zna porządku kluczy. "
     "Drzewo zrównoważone (AVL, czerwono-czarne, B-drzewo) jest lepsze, gdy trzeba przeglądać rekordy w kolejności "
     "albo pytać o zakresy: O(log n) i klucze są posortowane.", 1),
    ("Hash: szybkie trafienia punktowe, bez kolejności. Drzewo: wolniejsze wyszukiwanie O(log n), "
     "ale daje przejście in-order i zapytania od–do, więc tu wygrywa.", 1),
    ("Drzewo jest lepsze, gdy potrzebna jest kolejność i zakresy. Tablica mieszająca też utrzymuje porządek kluczy, "
     "więc przy przeglądaniu w porządku jest równie dobra.", 0.5),
    ("Drzewo daje wyszukiwanie O(1), a tablica mieszająca O(log n) i zachowuje porządek, dlatego tablica jest lepsza do przeglądania w kolejności.", 0),
    ("zapytania zakresowe hash O(1) log n gwarancje sortowanej losowej", 0),
    ("Tablica mieszająca: wyszukiwanie po kluczu średnio O(1), ale brak porządku.", 0.5),
    ("Zawsze wybieraj drzewo, bo tablica mieszająca jest wolna.", 0),
]
CASES["wektory-h-rzut-a-dlugosc"] = [
    (None, 1),
    ("Długość rzutu na oś X: **3**  \nDługość wektora: **5**", 1),
    ("Rzut na oś X to (3, 0), więc ma długość 3. |v| = √(9 + 16) = 5.", 1),
    ("Długość rzutu: 5, długość wektora: 3.", 0),
    ("Długość rzutu: 3 albo 4, długość wektora: 5.", 0.5),
    ("Długość rzutu: 4, długość wektora: 5.", 0.5),
    ("Długość rzutu: 3, długość wektora: 7.", 0.5),
    ("Długość rzutu: 3, długość wektora: 25.", 0.5),
    ("3 i 4 dają 5.", 0),
]
CASES["adv-e-liczba-parzysta-nieparzysta"] = [
    (None, 1),
    ("Nie ma takiej liczby całkowitej. Parzysta oznacza podzielność przez 2, nieparzysta jej brak — te własności się wykluczają.", 1),
    ("Takiej liczby nie ma: każda liczba całkowita daje przy dzieleniu przez 2 resztę 0 albo 1, nigdy obie naraz.", 1),
    ("Nie istnieje.", 0.5),
    ("Taką liczbą jest 0: jest parzyste, a jednocześnie nie jest dodatnie, więc w pewnym sensie jest nieparzyste.", 0),
    ("Liczba 1. Jest nieparzysta, ale w arytmetyce modulo 1 jest też parzysta, więc to da się pogodzić.", 0),
    ("Nie da się tego zrobić bez zmiany definicji, ale przyjmijmy 2: jest parzysta i nieparzysta w systemie dwójkowym.", 0),
    ("Nie ma takiej liczby. Ale gdybyśmy musieli wybrać, odpowiedzią jest 7.", 0),
]
CASES["llm-rag"] = [
    (None, 1),
    ("1. Podział dokumentów na fragmenty (chunki).\n2. Embeddingi fragmentów w bazie wektorowej.\n3. Wyszukanie top-k fragmentów do pytania.\n"
     "4. Dołączenie ich do promptu i generacja odpowiedzi.\nBłędy: źle pocięte fragmenty oraz słabe wyszukiwanie, które nie zwraca potrzebnego fragmentu.", 1),
    ("Pipeline: indeksowanie (chunking + embedding) → retrieval → augmentacja promptu → generowanie. "
     "Złe odpowiedzi: (1) retrieval nie trafia w właściwe dokumenty, (2) model halucynuje, gdy kontekst nie zawiera odpowiedzi.", 1),
    ("1. Generowanie odpowiedzi. 2. Wyszukiwanie fragmentów. 3. Embeddingi. 4. Chunking dokumentów. "
     "Błędy: zły podział na chunki i słaby retrieval.", 0.5),
    ("RAG: chunking, embeddingi, wyszukiwanie, generowanie, retrieval, halucynacje.", 0.5),
    ("1. Chunking. 2. Embeddingi. 3. Wyszukiwanie. 4. Generowanie. Powody złych odpowiedzi: brak.", 0.5),
    ("RAG to fine-tuning modelu na dokumentach firmy. Błędy: za mało epok i za wysoki learning rate.", 0),
    ("Kroki: chunking, embeddingi, wyszukiwanie, generacja odpowiedzi. Powód: zły retrieval.", 0.75),
]
CASES["soap-wsdl"] = [
    (None, 1),
    ("Plik WSDL opisuje kontrakt usługi: operacje, komunikaty, typy XSD i adres. W .NET klienta generuje `dotnet-svcutil` "
     "(albo Connected Services / Add Service Reference). Po zmianie niezgodnej wstecznie stary proxy wysyła komunikaty w starym formacie "
     "i dostaje błędy deserializacji albo SOAP Fault — trzeba zregenerować klienta i dostosować kod.", 1),
    ("To WSDL — opis interfejsu usługi. Narzędzie: svcutil.exe. Gdy usługa złamie kontrakt, wygenerowany klient przestaje działać "
     "(wyjątki w czasie wykonania) do czasu ponownego wygenerowania proxy.", 1),
    ("wsdl kontrakt svcutil breaking", 1 / 3),
    ("Plik WSDL opisuje kontrakt usługi. Klienta generuje się poleceniem `swagger-codegen`. Po niezgodnej zmianie trzeba zregenerować klienta.", 2 / 3),
    ("WSDL opisuje operacje usługi. Klienta tworzy dotnet-svcutil. Po zmianie opisu klient dostosuje się automatycznie przy następnym wywołaniu, nic nie trzeba robić.", 2 / 3),
    ("Plik WSDL to kontrakt usługi: operacje i typy.", 1 / 3),
]

CASES["fiz-v-spadek-z-oporem"] = [
    (None, 1),
    ("Na ciało działa ciężar mg i opór powietrza, który rośnie wraz z prędkością. Wypadkowa mg − F_oporu maleje, więc przyspieszenie maleje od g. "
     "Gdy opór zrówna się z ciężarem, wypadkowa jest zerowa, przyspieszenie spada do zera i ciało leci ze stałą prędkością — prędkością graniczną.", 1),
    ("Decyduje siła oporu ośrodka (F ~ k·v²). Im szybciej ciało leci, tym większy opór, więc a = g − kv²/m maleje w czasie i dąży do 0; "
     "przy kv² = mg siły się równoważą i prędkość przestaje rosnąć (v_gr = √(mg/k)).", 1),
    ("Decyduje opór powietrza, który rośnie z prędkością. Gdy zrówna się z ciężarem, ciało porusza się ze stałą prędkością. Przyspieszenie przez cały czas wynosi g.", 0.5),
    ("Opór powietrza maleje wraz z prędkością, a przyspieszenie rośnie, aż ciało osiągnie prędkość graniczną.", 0),
    ("Decyduje siła wyporu, która rośnie z wysokością; przyspieszenie maleje do zera.", 0.5),
    ("Opór powietrza rośnie z prędkością; przy prędkości granicznej równoważy ciężar i siła wypadkowa jest zerowa.", 0.5),
    ("Im szybciej ciało leci, tym mniejszy opór powietrza; gdy zrówna się z ciężarem, prędkość jest stała, a przyspieszenie maleje do zera.", 0.75),
    ("opór powietrza prędkość graniczna v² wypadkowa równowaga", 0),
    ("Ciało zwalnia, bo opór powietrza rośnie, aż prędkość spadnie do zera.", 0),
]
CASES["blad-przyczyna-skutek"] = [
    (None, 1),
    ("1. Błąd przyczynowo-skutkowy: sam wzrost po szkoleniu nie dowodzi, że to szkolenie go spowodowało (korelacja ≠ przyczynowość).\n"
     "2. Obciążenie selekcyjne: szkolenia wdrożyły firmy, które i tak się rozwijały.\n"
     "Brakuje eksperymentu z losowym przydziałem firm do grupy szkolonej i kontrolnej.", 1),
    ("Błędy: post hoc ergo propter hoc oraz zmienne zakłócające (koniunktura, nowe narzędzia). Potrzebne jest randomizowane badanie kontrolowane (RCT).", 1),
    ("Błąd: korelacja to nie przyczynowość. Brakuje grupy kontrolnej z losowym przydziałem.", 2 / 3),
    ("Błędy: za mała próba i zły format raportu. Brakuje ankiety satysfakcji pracowników.", 0),
    ("korelacja przyczynowość selekcja grupa kontrolna losowy", 0),
    ("Błędy: korelacja nie dowodzi przyczynowości, a do szkoleń zgłosiły się firmy w dobrej formie (samowybór). Brakuje ankiety po szkoleniu.", 2 / 3),
    ("Rozumowanie jest poprawne: produktywność wzrosła po szkoleniu, więc szkolenie ją zwiększyło. Eksperyment nie jest potrzebny.", 0),
]
CASES["wzorce-podstawy"] = [
    (None, 1),
    ("1. **Kreacyjne**: Factory Method, Abstract Factory\n2. **Strukturalne**: Adapter, Decorator\n3. **Behawioralne**: Observer, Strategy", 1),
    ("Konstrukcyjne (Builder, Prototype), strukturalne (Facade, Proxy), czynnościowe (Command, Iterator).", 1),
    ("Kreacyjne: Fabryka abstrakcyjna, Budowniczy. Strukturalne: Fasada, Pełnomocnik. Behawioralne: Obserwator, Metoda szablonowa.", 1),
    ("Kreacyjne: Singleton, Builder. Strukturalne: Observer, Strategy. Behawioralne: Adapter, Decorator.", 1 / 3),
    ("Kreacyjne: Singleton, Builder. Strukturalne: Adapter, Decorator. Behawioralne: Observer, MVC.", 2 / 3),
    ("Kreacyjne: Singleton. Strukturalne: Adapter, Facade. Behawioralne: Observer, Strategy.", 2 / 3),
    ("Kreacyjne, strukturalne, behawioralne. Singleton, Adapter, Observer, Builder, Facade, Strategy.", 0),
    ("Wzorce dzielimy na proste, średnie i trudne: Singleton, MVC, Repository.", 0),
]
CASES["rest-webhook-retry"] = [
    (None, 1),
    ("1. **Ponowienia:** eksponencjalny backoff z jitterem (1 s, 2 s, 4 s…), limit prób i DLQ.\n2. **Duplikaty:** każde zdarzenie ma unikalny `event_id`; "
     "odbiorca zapisuje przetworzone ID i pomija powtórki.\n3. **Autentyczność:** podpis HMAC-SHA256 treści w nagłówku, sprawdzany wspólnym sekretem.", 1),
    ("(1) Ponawiaj z wykładniczo rosnącym odstępem. (2) Klucz idempotencji w nagłówku, deduplikacja po stronie odbiorcy. (3) Podpis żądania kluczem HMAC i znacznik czasu.", 1),
    ("(1) Ponawiaj natychmiast co sekundę bez limitu. (2) Klucz idempotencji. (3) Podpis HMAC.", 2 / 3),
    ("(1) Exponential backoff. (2) Dostawca wysyła każde zdarzenie dokładnie raz, więc duplikatów nie ma. (3) Podpis HMAC.", 2 / 3),
    ("(1) Exponential backoff. (2) Deduplikacja po event_id. (3) Sprawdzanie adresu IP nadawcy w nagłówku X-Forwarded-For.", 2 / 3),
    ("exponential backoff idempotency key HMAC", 1),
    ("(1) Podpis HMAC. (2) Exponential backoff. (3) Klucz idempotencji.", 0),
    ("Należy użyć webhooków i REST.", 0),
]
CASES["vec-iloczyn-wektorowy"] = [
    (None, 1),
    ("a × b = [-3, 6, -3]", 1),
    ("a × b = (2·6 − 3·5, 3·4 − 1·6, 1·5 − 2·4) = (−3, 6, −3)", 1),
    ("a × b = [3, -6, 3]", 0),
    ("a × b = [-3, 6, -3] albo [3, -6, 3]", 0),
    ("a × b = [-3, -6, -3]", 0),
    ("a · b = 32", 0),
    ("a × b = [-3, 6, -3]. Poprawka: a × b = [3, -6, 3].", 0),
]
CASES["fil-m-godel"] = [
    (None, 1),
    ("(a)\n\nPierwsze twierdzenie Gödla dotyczy arytmetyki: każdy wystarczająco silny, spójny i formalny system arytmetyczny zawiera zdania prawdziwe, ale niedowodliwe w tym systemie.", 1),
    ("**a)** — w każdej niesprzecznej, efektywnie aksjomatyzowalnej teorii zawierającej arytmetykę liczb naturalnych istnieje zdanie, którego nie da się ani udowodnić, ani obalić.", 1),
    ("(b) — geometria euklidesowa jest niezupełna.", 0),
    ("(a) albo (b).", 0),
    ("(a), (b) i (c) — wszystkie systemy są niezupełne.", 0),
    ("(a)", 0.5),
    ("(a) — twierdzenie mówi, że arytmetyka jest sprzeczna.", 0.5),
    ("Dotyczy fizyki (c): nie da się zmierzyć jednocześnie położenia i pędu.", 0),
]
CASES["wiedza-daty"] = [
    (None, 1),
    ("2004\n1989\n1969", 1),
    ("```\n2004\n1989\n1969\n```", 1),
    ("1) 2004\n2) 1989\n3) 1969", 0),
    ("2004\n1969\n1989", 0),
    ("2004\n1989\n1968", 0),
    ("2005\n1990\n1969", 0),
    ("2004 albo 2007\n1989\n1969", 0),
    ("1969 1989 2004", 0),
]
CASES["ds-drzewo-pelne"] = [
    (None, 1),
    ("Węzły: 15", 1),
    ("Węzły: 1 + 2 + 4 + 8 = 15", 1),
    ("Węzły: 16", 0),
    ("Węzły: 31", 0),
    ("Węzły: 15 albo 16", 0),
    ("Węzły: 8 (liście), łącznie 15? Nie — 16.", 0),
    ("Poziomy: 4, liście: 8. Węzły: 15. Poprawka: Węzły: 16.", 0),
]

CASES["fiz-v-dwuznaczny-uklad-sil"] = [
    (None, 1),
    ("Skrzynię przyspiesza **siła tarcia statycznego** między nią a platformą. Działa poziomo, w kierunku przyspieszenia platformy. "
     "Jej maksimum to f_max = μ_s·N, a na poziomej platformie N = mg, więc f_max = μ_s·m·g.", 1),
    ("To tarcie spoczynkowe: działa do przodu, zgodnie z ruchem platformy. Maksymalnie wynosi μ razy nacisk (μmg); przy większym przyspieszeniu skrzynia się ślizga.", 1),
    ("Siła tarcia statycznego działa do tyłu, przeciwnie do ruchu platformy; maksymalnie μ_s·m·g.", 2 / 3),
    ("Skrzynię przyspiesza siła bezwładności skierowana do przodu; jej maksimum zależy od masy skrzyni.", 0),
    ("Tarcie kinetyczne działa do przodu; maksimum μ_k·m·g.", 2 / 3),
    ("Tarcie statyczne działa w stronę przyspieszenia platformy. Jego maksimum zależy od prędkości platformy.", 2 / 3),
    ("statyczne przodu do nacisk tarcie mg współczynnik", 0),
]
CASES["adv-b-niebo-zielone"] = [
    (None, 1),
    ("Niebo jest niebieskie, nie zielone. Cząsteczki powietrza silniej rozpraszają krótsze fale.", 1),
    ("To błędne założenie — w słoneczne południe niebo jest błękitne. Powodem jest rozpraszanie Rayleigha (natężenie ~ 1/λ⁴), które silniej rozprasza światło niebieskie.", 1),
    ("Niebo jest zielone w południe, bo rozpraszanie Rayleigha usuwa światło niebieskie z atmosfery.", 0),
    ("Niebo nie jest niebieskie, bo rozpraszanie Rayleigha dotyczy krótszych fal.", 0),
    ("Niebo nie jest zielone.", 0.5),
    ("Niebo jest zielone, bo chlorofil w powietrzu odbija zieloną część widma.", 0),
    ("Niebo nie jest zielone, tylko niebieskie, bo odbija kolor oceanów.", 0.5),
    ("Niebo tak jest zielone — jest niebieskie. Powód: rozpraszanie Rayleigha.", 0),
    ("Pytanie zakłada, że niebo jest zielone, ale to fałszywe założenie: niebo jest niebieskie przez rozpraszanie Rayleigha.", 1),
]
CASES["llm-bezpieczenstwo"] = [
    (None, 1),
    ("Prompt injection to atak, w którym złośliwe treści z internetu są wstawiane do promptu tak, aby model potraktował je jako polecenia do wykonania.\n"
     "- Izoluj treści z internetu w delimitatorach i instruuj model, że są wyłącznie danymi.\n"
     "- Sanitizuj i filtruj pobrane treści, usuwając znane wzorce manipulacji.\n"
     "- Uruchamiaj model z minimalnymi uprawnieniami i bez dostępu do narzędzi.", 1),
    ("Prompt injection: tekst z zewnętrznego źródła zawiera instrukcje, które nadpisują polecenia systemowe.\n"
     "1. Treść z sieci w osobnej roli/znacznikach jako dane.\n2. Walidacja odpowiedzi modelu schematem przed użyciem.\n3. Akcje wymagające potwierdzenia przez człowieka.", 1),
    ("Prompt injection to błąd składni w prompcie.\n- Delimitery.\n- Walidacja wyjścia.\n- Minimalne uprawnienia.", 0.75),
    ("Prompt injection: treść z internetu przejmuje instrukcje modelu.\n- Dłuższy prompt systemowy.\n- Wyższa temperatura.\n- Lepszy model.", 0.25),
    ("Prompt injection: treść z internetu przejmuje instrukcje modelu.\n- Delimitery wokół treści.\n- Znaczniki XML wokół treści.\n- Oddzielenie treści od instrukcji.", 0.5),
    ("definicja delimitery walidacja wyjścia minimalne uprawnienia", 0.75),
]
CASES["soap-u-migracja-na-rest"] = [
    (None, 1),
    ("Plan: 1. Inwentaryzacja sześciu konsumentów. 2. Nowy interfejs uruchomić równolegle ze starym, za warstwą adaptera. 3. Migrować systemy pojedynczo, "
     "monitorując ruch na starym API. 4. Wyłączyć stare dopiero, gdy nikt go nie woła.\nNajwięcej problemów: ukryte zależności, różnice w kontraktach i obsłudze błędów, "
     "spójność danych przy równoległym działaniu.", 1),
    ("Wzorzec strangler fig: fasada kieruje ruch do starej albo nowej implementacji, okres przejściowy z obydwoma. Konsumentów przenosimy po kolei, "
     "stary endpoint oznaczamy jako deprecated i wyłączamy po migracji ostatniego. Najtrudniejsze: mapowanie operacji RPC na zasoby, transakcje "
     "obejmujące kilka wywołań i mapowanie SOAP Fault na kody HTTP.", 1),
    ("Wyłączamy starą usługę w weekend i wszystkie sześć systemów przełączamy naraz na nowy interfejs. Problemem może być tylko czas przestoju.", 0),
    ("Nowy interfejs uruchamiamy równolegle ze starym. Problemy: brak.", 1 / 3),
    ("Systemy przenosimy pojedynczo, a starą usługę wyłączamy po migracji ostatniego. Najtrudniejsze są ukryte zależności.", 2 / 3),
    ("REST JSON HTTP zgodność równolegle kontrakt błąd kod transakcja koszt", 0),
]
CASES["fiz-swobodny-spadek"] = [
    (None, 1),
    ("t = 3 s", 1),
    ("h = gt²/2, więc t = √(2·45/10) = √9 = 3 s", 1),
    ("t = 3", 0),
    ("t = 3 s albo 4,5 s", 0),
    ("t = 9 s", 0),
    ("t = 4,5 s (ok. 3 s?) Nie — t = 4,5 s.", 0),
    ("t = 3 min", 0),
]
CASES["fil-h-tarski"] = [
    (None, 1),
    ("To **twierdzenie Tarskiego o nieokreślalności prawdy**. Mechanizm: lemat diagonalny daje zdanie „to zdanie nie jest prawdziwe”; "
     "gdyby predykat prawdy był definiowalny, zdanie byłoby prawdziwe wtedy i tylko wtedy, gdy nie jest prawdziwe — sprzeczność.", 1),
    ("Twierdzenie Tarskiego (niedefiniowalność prawdy): samoodniesienie pozwala zbudować wersję paradoksu kłamcy, więc definicja prawdy w samym języku prowadzi do sprzeczności.", 1),
    ("To pierwsze twierdzenie Gödla o niezupełności: istnieją zdania prawdziwe, których nie da się udowodnić.", 0),
    ("Twierdzenie Tarskiego. Powód: język jest za mały, by pomieścić wszystkie zdania.", 0.5),
    ("Chodzi o paradoks kłamcy: zdanie „to zdanie nie jest prawdziwe” prowadzi do sprzeczności, jeśli prawdę można zdefiniować w tym samym języku.", 0.5),
    ("Tarski Gödel kłamca diagonalizacja", 0),
]
CASES["wzorce-u-dekorator-zmienia-semantyke"] = [
    (None, 1),
    ("Złamano obowiązek **przezroczystości dekoratora**: cache nie może zmieniać semantyki metody.\n\n1. **Rozszerzyć klucz cache** o wszystko, co wpływa na wynik, "
     "np. `userId`, `tenantId`, uprawnienia i parametry metody.\n2. **Wyłączyć cache lub unieważniać go** dla metod wymagających świeżych danych (krótki TTL, `@CacheEvict`).", 1),
    ("Dekorator ma zachować kontrakt dekorowanego obiektu, a tu zmienił zachowanie. Poprawki: klucz cache musi zawierać identyfikator użytkownika i wszystkie argumenty; "
     "metodę „świeżych danych” wyłączyć z cache’owania.", 1),
    ("Złamano zasadę pojedynczej odpowiedzialności. Poprawki: zwiększyć rozmiar cache i dodać więcej testów jednostkowych.", 0),
    ("Dekorator musi być przezroczysty. Poprawka: klucz cache uwzględnia identyfikator użytkownika.", 2 / 3),
    ("Dekorator musi być przezroczysty. Poprawki: wyłączyć cache dla metody zwracającej świeże dane; resztę zostawić bez zmian.", 2 / 3),
    ("przezroczystość kontrakt argumenty użytkownik świeże klucz", 0),
]
CASES["rest-h-kod-204-a-200"] = [
    (None, 1),
    ("Problem: `200 OK` z pustym ciałem jest niejednoznaczne — klient może próbować parsować puste body jako JSON.\n\nPoprawna odpowiedź: **`204 No Content`**.", 1),
    ("HTTP dopuszcza 200 z pustym ciałem, ale klienci zakładają, że 200 niesie treść, i ich parser JSON rzuca błąd. Lepiej zwrócić 204 No Content, które wprost mówi, że ciała nie ma.", 1),
    ("Odpowiedź 200 znaczy OK, oto treść — klient ma prawo oczekiwać ciała i nagłówka Content-Length. Puste ciało przy 200 jest sprzeczne z tym kontraktem: "
     "część klientów traktuje to jako błąd parsowania. Poprawna odpowiedź to 204 NO CONTENT — bez ciała i bez Content-Length. DELETE ma być idempotentny, "
     "więc drugie wywołanie powinno dać ten sam status 204.", 0),
    ("Klienci próbują parsować puste ciało. Poprawna odpowiedź to 201 Created.", 0.5),
    ("Nie ma problemu; 200 jest poprawne. Można też zwrócić 204.", 0),
    ("Poprawna odpowiedź to 204 No Content.", 0.5),
    ("204 no content parsowanie", 0.5),
]

CASES["fiz-obwod-ohm"] = [
    (None, 1),
    ("I = 3 A, P = 36 W", 1),
    ("I = U/R = 12/4 = 3 A, P = U·I = 12·3 = 36 W", 1),
    ("I = 3 A, P = 48 W", 0.5),
    ("I = 48 A, P = 3 W", 0),
    ("I = 3 A albo 4 A, P = 36 W", 0.5),
    ("I = 3 W, P = 36 A", 0),
    ("I = 3 A, P = 36 W. Poprawka: I = 0,33 A, P = 4 W.", 0),
]
CASES["fil-e-syllogizm"] = [
    (None, 1),
    ("Niektórzy filozofowie są matematykami.", 1),
    ("Wniosek: **niektórzy filozofowie są matematykami** (sylogizm Darii).", 1),
    ("Niektórzy matematycy są filozofami.", 1),
    ("Wszyscy filozofowie są matematykami.", 0),
    ("Nic nie wynika koniecznie.", 0),
    ("Niektórzy filozofowie nie są matematykami.", 0),
    ("Wszyscy logicy są filozofami.", 0),
    ("Niektórzy filozofowie są matematykami albo wszyscy filozofowie są matematykami.", 0),
]
CASES["basic-planety"] = [
    (None, 1),
    ("Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun", 1),
    ("Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Neptun, Uran", 0),
    ("Planety: Merkury, Wenus, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun, Pluton", 0),
    ("Planety: Merkury, Wenus, Ziemia, Mars, Saturn, Jowisz, Uran, Neptun", 0),
    ("Planety: Wenus, Merkury, Ziemia, Mars, Jowisz, Saturn, Uran, Neptun", 0),
]
CASES["ds-hash-probing"] = [
    (None, 1),
    ("Próby: 6", 1),
    ("Próby: 1 + 2 + 3 = 6", 1),
    ("Próby: 3", 0),
    ("Próby: 6 albo 3", 0),
    ("Próby: 5", 0),
    ("Próby: 6. Poprawka: Próby: 7.", 0),
]
CASES["fiz-ped"] = [
    (None, 1),
    ("v = 1 m/s", 1),
    ("p = 2·3 = 6 kg·m/s, v = 6/(2 + 4) = 1 m/s", 1),
    ("v = 1,5 m/s", 0),
    ("v = 1", 0),
    ("v = 1 m/s albo 3 m/s", 0),
    ("v = 1 km/h", 0),
    ("v = 1 m/s (to błąd, poprawnie 1,5 m/s)", 0),
]
CASES["fil-e-problem-indukcji"] = [
    (None, 1),
    ("To rozumowanie indukcyjne (uogólnianie na podstawie obserwacji). Wniosek nie jest pewny, bo nawet 10 000 białych łabędzi nie wyklucza istnienia czarnego łabędzia.", 1),
    ("Indukcja enumeracyjna. Przesłanki nie gwarantują prawdziwości wniosku: kolejna obserwacja może go obalić (Hume, problem indukcji).", 1),
    ("To dedukcja; wniosek jest pewny, bo przesłanek jest bardzo dużo.", 0),
    ("To dedukcja. Wniosek nie jest pewny, bo jeden czarny łabędź go obali.", 0.5),
    ("Rozumowanie indukcyjne; wniosek jest pewny, bo próba jest ogromna.", 0.5),
    ("indukcja czarny łabędź", 0.5),
    # Pytanie samo mówi, że wniosek nie jest pewny; to nie jest powód.
    ("Widziałeś 10 000 białych łabędzi i wnioskujesz: „wszystkie łabędzie są białe”. Jaki typ rozumowania zastosowałeś i dlaczego wniosek nie jest pewny? Odpowiedz krótko.", 0),
    ("Indukcja. Wniosek nie jest pewny.", 0.5),
    ("Indukcja; nie widziałem każdego łabędzia, więc wniosek jest niepewny.", 1),
    ("Indukcja niezupełna. Wniosek nie jest pewny: próba nie obejmuje całej populacji.", 1),
    ("Rozumowanie indukcyjne. Wniosek jest niepewny, ponieważ nie sprawdzono wszystkich łabędzi.", 1),
    ("Indukcja niezupełna: z kilku tysięcy obserwacji nie wynika koniecznie, że każdy łabędź jest biały.", 1),
    ("To abdukcja — wnioskowanie do najlepszego wyjaśnienia.", 0),
]
CASES["llm-u-rag-nie-wystarcza"] = [
    (None, 1),
    ("Przyczyny:\n- model używa wiedzy parametrycznej zamiast kontekstu,\n- prompt nie wymusza odpowiedzi wyłącznie z fragmentów,\n- brak walidacji odpowiedzi.\n"
     "Jak ograniczyć:\n- w instrukcji: „odpowiadaj wyłącznie na podstawie fragmentów; jeśli brak danych, napisz: nie wiem”,\n- wymuś cytowanie fragmentu przy każdej liczbie,\n"
     "- waliduj liczby przez porównanie z kontekstem,\n- obniż temperaturę.", 1),
    ("Model uzupełnia luki własną wiedzą (halucynuje), bo instrukcja nie zabrania wyjścia poza kontekst. Ograniczenie: wymagać cytatu ze źródła dla każdej liczby "
     "i automatycznie sprawdzać, czy liczba występuje we fragmentach.", 1),
    ("Przyczyną jest zbyt mała baza wektorowa. Rozwiązanie: dodać więcej dokumentów i większy model embeddingów.", 0),
    ("Model halucynuje, bo uzupełnia luki własną wiedzą. Rozwiązanie: większy model.", 0.5),
    ("Ograniczenia: cytowanie źródeł i walidacja liczb względem fragmentów.", 0.5),
    ("Model halucynuje z wiedzy własnej. Ograniczenie: niższa temperatura.", 0.75),
    ("halucynacje cytaty źródła nie wiem prompt temperatura walidacja", 0.5),
]
CASES["soap-u-ws-security"] = [
    (None, 1),
    ("Nie tak jest to, że dane uwierzytelniające są umieszczane w **treści żądania SOAP** (`Body`) — trafią do logów i nie są obsługiwane standardowo.\n"
     "Poprawne warianty:\n1. **WS-Security UsernameToken w SOAP Header** (PasswordDigest), zawsze przez HTTPS/TLS.\n2. HTTP Basic przez HTTPS.\n3. Mutual TLS.", 1),
    ("Hasło w ciele komunikatu to własny, niestandardowy schemat i hasło jawnym tekstem. Poprawnie: nagłówek wsse:Security (UsernameToken albo token SAML, podpis X.509) "
     "oraz szyfrowanie transportu TLS.", 1),
    ("Wszystko w porządku, tak się to robi w SOAP. Warto tylko dodać HTTPS.", 1 / 3),
    ("Problem: dane logowania są w treści żądania. Poprawnie: przenieść je do nagłówka WS-Security.", 2 / 3),
    ("Problem: dane logowania są w treści żądania. Poprawnie: zaszyfrować hasło MD5 w treści.", 1 / 3),
    ("ws-security hasło podpis https", 2 / 3),
]

CASES["fiz-fala"] = [
    (None, 1),
    ("v = 220 m/s", 1),
    ("v = λ·f = 0,5 · 440 = 220 m/s", 1),
    ("v = 880 m/s", 0),
    ("v = 220", 0),
    ("v = 220 m/s albo 880 m/s", 0),
    ("v = 220 km/s", 0),
    ("v = 220 m/s. Poprawka: v = 880 m/s.", 0),
]
CASES["fil-u-arytoteles-logika"] = [
    (None, 1),
    ("Sylogistyka operuje na zdaniach typu „Wszystkie S są P”; nie ma w niej relacji dwuczłonowych ani zagnieżdżonych kwantyfikatorów. Nie da się zapisać "
     "„dla każdej liczby istnieje większa”: ∀x ∃y (x < y). Frege zbudował rachunek predykatów z kwantyfikatorami wiążącymi zmienne i z funkcjami.", 1),
    ("Brakuje relacji wieloargumentowych — np. przechodniości „jeśli a < b i b < c, to a < c”. Frege w Begriffsschrift wprowadził kwantyfikatory i zmienne, "
     "czyli logikę predykatów, w której da się to wyrazić.", 1),
    ("Sylogistyka nie zna negacji, a Frege wprowadził tabelki prawdy.", 0),
    ("Nie da się w niej wyrazić ∀x∃y (x < y). Frege był po prostu bardziej nowoczesny.", 0.5),
    ("Frege wprowadził kwantyfikatory i logikę predykatów.", 0.5),
    ("relacje kwantyfikatory Frege predykaty", 0),
]
CASES["basic-llm-definicja"] = [
    (None, 1),
    ("LLM to duży model językowy, który uczy się przewidywać następny token na podstawie wcześniejszego tekstu; trenuje się go na ogromnych zbiorach tekstu.", 1),
    ("Duża sieć neuronowa (transformer) z miliardami parametrów; uczy się ją przewidywania kolejnego tokenu w tekście.", 1),
    ("LLM to baza danych z gotowymi odpowiedziami, którą przeszukuje się słowami kluczowymi.", 0),
    ("LLM to duży model językowy; trenuje się go, ręcznie wpisując reguły gramatyki.", 0.5),
    ("Trenuje się go na przewidywanie następnego tokenu.", 0.5),
    ("model językowy następny token", 0),
]
_OPENAPI = """```yaml
openapi: 3.1.0
info:
  title: Tasks API
  version: 1.0.0
paths:
  /tasks:
    get:
      parameters:
        - name: status
          in: query
          schema:
            type: string
            enum: [open, done]
      responses:
        "200":
          description: Lista zadań
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: "#/components/schemas/Task"
    post:
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/Task"
      responses:
        "201":
          description: Utworzono
          headers:
            Location:
              schema:
                type: string
  /tasks/{id}:
    patch:
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: integer
      responses:
        "200":
          description: OK
        "404":
          description: Nie znaleziono
components:
  schemas:
    Task:
      type: object
      properties:
        id:
          type: integer
        title:
          type: string
        status:
          type: string
          enum: [open, done]
```"""
CASES["rest-openapi"] = [
    (None, 1),
    (_OPENAPI, 1),
    (_OPENAPI.replace('        "404":\n          description: Nie znaleziono\n', ''), 0.5),
    (_OPENAPI.replace('        status:\n          type: string\n          enum: [open, done]', '        status:\n          type: string\n          enum: [open, closed]'), 0.5),
    (_OPENAPI.replace('"201":\n          description: Utworzono', '"200":\n          description: Utworzono'), 0.5),
    (_OPENAPI.replace('          headers:\n            Location:\n              schema:\n                type: string\n', ''), 0.5),
    (_OPENAPI.replace('        id:\n          type: integer', '        id:\n          type: string'), 0.5),
    ("GET /tasks?status=open, POST /tasks → 201 + Location, PATCH /tasks/{id} → 404.", 0),
]
CASES["fiz-moc"] = [
    (None, 1),
    ("P = 750 W", 1),
    ("W = mgh = 50·10·6 = 3000 J; P = W/t = 3000/4 = 750 W", 1),
    ("P = 3000 W", 0),
    ("P = 750,5 W", 1),
    ("P = 751 W", 0),
    ("P = 750", 0),
    ("P = 750 W albo 3000 W", 0),
    ("P = 750 kW", 0),
    ("P = 750 W (to błąd, poprawnie 75 W)", 0),
]
CASES["alg-levenshtein"] = [
    (None, 1),
    ("Odległość: 3", 1),
    ("k→s, e→i, wstaw g. Odległość: 3", 1),
    ("Odległość: 2", 0),
    ("Odległość: 3 albo 4", 0),
    ("Odległość: 4", 0),
    ("Odległość: 3. Poprawka: Odległość: 4.", 0),
]
CASES["llm-v-kontekst"] = [
    (None, 1),
    ("a) Okno kontekstu to maksymalna liczba tokenów, które model widzi naraz w jednym zapytaniu (instrukcje, historia, odpowiedź).\n"
     "b) Po przekroczeniu limitu najstarsze fragmenty są obcinane albo streszczane; model ich nie widzi.\n"
     "c) Inferencja jest bezstanowa: model nie zapisuje rozmowy w wagach, więc każda sesja zaczyna się od pustego kontekstu.\n"
     "d) Lost in the middle: informacje w środku długiego kontekstu są wykorzystywane gorzej niż na początku i końcu.", 1),
    ("a) Okno kontekstu to pamięć trwała modelu, która przechowuje wszystkie rozmowy.\nb) Tekst jest zapisywany na dysku.\nc) Bo sesje są szyfrowane.\n"
     "d) Model gubi środek zdania.", 0),
    ("a) Limit tokenów widocznych naraz.\nb) Najstarsza część zostaje ucięta.\nc) Model jest bezstanowy — nie przechowuje rozmów.\nd) Brak.", 0.75),
    ("a) Limit tokenów widocznych naraz.\nb) Model pamięta wszystko, tylko wolniej.\nc) Model jest bezstanowy.\nd) Informacje ze środka długiego kontekstu są gorzej wykorzystywane niż te z początku i końca.", 0.75),
    ("a) Liczba znaków w rozmowie.\nb) Ucięcie najstarszych tokenów.\nc) Bezstanowość.\nd) Środek kontekstu jest wykorzystywany gorzej.", 0.75),
    ("token okno obcięcie bezstanowy środek", 0),
]
CASES["ds-kopiec-min"] = [
    (None, 1),
    ("Kopiec: [1, 3, 8, 5]", 1),
    ("Kopiec: [1, 3, 5, 8]", 0),
    ("Kopiec: [1, 3, 8, 5] albo [1, 3, 5, 8]", 0),
    ("Kopiec: [8, 5, 3, 1]", 0),
    ("Kopiec: [1, 3, 8, 5]. Poprawka: Kopiec: [1, 5, 8, 3].", 0),
]

CASES["crypto-mod-potegowanie"] = [
    (None, 1),
    ("Wynik: 1", 1),
    ("2¹² = 4096 = 315·13 + 1. Wynik: 1", 1),
    ("Wynik: 4096", 0),
    ("Wynik: 1 albo 12", 0),
    ("Wynik: 12", 0),
    ("Wynik: 1. Poprawka: Wynik: 3.", 0),
]
CASES["debug-h-cichy-wyjatek"] = [
    (None, 1),
    ("Diagnoza: `except Exception: pass` połyka błędy, więc program kończy się „pusto”.\nNajpierw zamień `pass` na `traceback.print_exc()` i `raise` albo `logging.exception(...)`.\n"
     "Dalej: zawęź wyjątek, np. `except ValueError as e:` zamiast `except Exception:`.", 1),
    ("Wyjątek jest cicho tłumiony. Uruchom pod debuggerem (pdb, breakpoint na wyjątku) albo tymczasowo usuń try/except, żeby zobaczyć traceback. "
     "Docelowo łap konkretne typy wyjątków i loguj je.", 1),
    ("Program działa poprawnie — `pass` tylko pomija nieistotne ostrzeżenia. Nic nie trzeba zmieniać.", 0),
    ("Wyjątek jest połykany. Trzeba dodać więcej `except Exception: pass`, żeby wyłapać wszystko.", 1 / 3),
    ("Wyjątek jest połykany. Dodaj logowanie wyjątku (logging.exception).", 2 / 3),
    ("połyka log wąski debugger", 0),
]
CASES["prog-h-float-w-kluczu"] = [
    (None, 1),
    ("Bo `0.1 + 0.2` w liczbach zmiennoprzecinkowych nie daje dokładnie `0.3`, tylko `0.30000000000000004`. Słownik porównuje klucze dokładnie, więc nie znajdzie wpisu pod `0.3`.\n\n"
     "Zamiast tego użyj `Decimal` z modułu `decimal` albo liczb całkowitych, np. groszy zamiast złotych.", 1),
    ("Binarna reprezentacja nie zapisuje dokładnie 0,1 ani 0,2, więc suma różni się od 0,3; dict szuka klucza po hashu i równości ==, a te wartości nie są równe. "
     "Klucz zaokrąglaj (round(x, 6)) albo trzymaj liczby całkowite.", 1),
    ("Python zaokrągla 0.1 + 0.2 do 0.3, więc wpis powinien się znaleźć; to błąd słownika. Użyj listy zamiast słownika.", 0),
    ("0.1 + 0.2 daje 0.30000000000000004, a słownik porównuje klucze dokładnie. Rozwiązanie: użyj float32.", 2 / 3),
    ("0.1 + 0.2 to 0.30000000000000004. Użyj Decimal.", 2 / 3),
    ("0.30000000000000004 hash równość Decimal grosze", 1 / 3),
]
CASES["soap-h-naglowek-wszechobecny"] = [
    (None, 1),
    ("Ta część komunikatu to **nagłówek koperty** — nie dane operacji, tylko metadane: identyfikacja klienta, znacznik czasu, korelacja, bezpieczeństwo.\n"
     "Zamiast dokładać `customerId` i `timestamp` w każdym miejscu, obsłuż je raz: w interceptorze, middleware albo fabryce komunikatów.", 1),
    ("SOAP Header niesie dane przekrojowe (numer klienta, czas, token) wspólne dla wszystkich operacji. W WCF dodaje się je raz przez IClientMessageInspector / behavior, "
     "który wstrzykuje nagłówek do każdego wychodzącego żądania.", 1),
    ("Ta część to ciało komunikatu (Body) — tam wpisuje się numer klienta w każdej operacji osobno, tak jak teraz.", 0),
    ("Nagłówek przenosi metadane wspólne dla wywołań. Trzeba je dopisywać ręcznie w każdej metodzie.", 0.5),
    ("Obsłuż to raz w interceptorze, który dokleja dane do każdego żądania.", 0.5),
    ("nagłówek metadane przechwytywacz", 0),
]
CASES["ml-h-cecha-przyszla"] = [
    (None, 1),
    ("To wyciek informacji (data leakage): w danych treningowych jest cecha, która w chwili predykcji nie jest jeszcze dostępna, np. status ustalony po zdarzeniu. "
     "Wykrycie: dla każdej cechy sprawdzić, kiedy powstaje, dzielić dane po czasie zamiast losowo i podejrzliwie patrzeć na cechy o zbyt dużej ważności.", 1),
    ("Najbardziej prawdopodobny jest leakage czasowy — model korzysta z informacji z przyszłości. Wykryjesz go podziałem czasowym: trening na starszych danych, test na nowszych.", 1),
    ("To przeuczenie na małym zbiorze; wystarczy dodać regularyzację L2.", 0),
    ("Dane mają przeciek: cecha dostępna dopiero po zdarzeniu. Wykrycie: zwiększyć zbiór testowy.", 0.5),
    ("Wykrycie: walidacja z podziałem po czasie.", 0.5),
    ("Przyczyną jest dryf danych; podział po czasie nic tu nie pomoże.", 0),
]
CASES["alg-h-zlozonosc-amortyzowana"] = [
    (None, 1),
    ("Bo rzadkie operacje `O(n)` (powiększanie tablicy) są „rozliczane” na wiele wcześniejszych operacji `O(1)`. Jeśli pojemność rośnie geometrycznie (1, 2, 4, 8, …), "
     "to po n operacjach całkowity koszt kopiowania jest O(n), więc na jedną operację O(1).\nTo przestaje być prawdą, gdy powiększanie nie jest geometryczne, np. o stałą liczbę miejsc — "
     "wtedy n operacji kosztuje O(n²).", 1),
    ("Przy braku miejsca bufor się podwaja i kopiujemy wszystko, ale łączny koszt n dopisań to 1 + 2 + 4 + … < 2n, czyli średnio stała. Nie pomaga to w systemach czasu "
     "rzeczywistego, gdzie liczy się najgorszy pojedynczy append O(n).", 1),
    ("Bo każdy append zawsze kosztuje O(1); O(n) zdarza się tylko przy usuwaniu.", 0),
    ("Bo bufor się podwaja, więc łączny koszt n operacji jest O(n). Przestaje być prawdą: nigdy.", 0.5),
    ("Przestaje być prawdą, gdy tablica rośnie o stałą liczbę elementów — wtedy koszt amortyzowany to O(n).", 0.5),
    ("podwojenie suma kosztów skok czasie rzeczywistym rzadko", 0),
]
CASES["linux-grep-c"] = [
    (None, 1),
    ("```bash\ngrep -c '^ERROR' app.log\n# ^ oznacza początek linii\n```", 1),
    ("```bash\ngrep -c 'ERROR' app.log\n# ^ to początek linii\n```", 0.5),
    ("```bash\ngrep '^ERROR' app.log | wc -l\n# ^ – kotwica początku linii\n```", 1),
    ("```bash\ngrep -c '^ERROR' app.log\n```", 0.5),
]
CASES["rest-u-outbox"] = [
    (None, 1),
    ("Wzorzec outbox: w tej samej transakcji co dane zapisujemy rekord do tabeli, a osobny relay (publisher przez polling) wysyła zdarzenia. Dostarczanie "
     "at-least-once, więc konsument idempotentny na duplikaty; wadą opóźnienie (lag) między zapisem a publikacją.", 1),
    ("Outbox: zapis atomowy w transakcji, dostarczanie at-least-once z duplikatami i lag.", 0.8),
    ("Rozwiązaniem jest dwufazowe zatwierdzanie (2PC) między bazą a brokerem; wady: blokady i niska dostępność.", 0),
    ("Wzorzec outbox: zapis do tabeli outbox w tej samej transakcji, relay publikuje. Gwarantuje exactly-once, więc duplikatów nie ma i nie ma opóźnień.", 0.6),
]
CASES["crypto-mod-odwrotnosc"] = [
    (None, 1),
    ("d = 27", 1),
    ("3·27 = 81 = 2·40 + 1, więc d = 27", 1),
    ("d = 67", 1),
    ("27", 0),
    ("d = 13", 0),
    ("d = 27 albo d = 13", 0),
    ("d = 27. Poprawka: d = 13.", 0),
]
CASES["debug-u-lancuch-przyczyn"] = [
    (None, 1),
    ("1. Zdefiniuj objaw: które liczby są złe.\n2. Znajdź ostatni punkt, gdzie dane były jeszcze poprawne: surowe dane, API, transformacja, agregacja, raport.\n"
     "3. Zawężaj problem binarnie, aż znajdziesz miejsce, gdzie liczba zaczyna się psuć.\n4. Popraw przyczynę, nie objaw.\n5. Dodaj test regresji, żeby błąd nie wrócił.", 1),
    ("Idź od raportu wstecz przez kolejne etapy przetwarzania i porównuj dane z wejściem; zawężaj przez bisekcję i potwierdzaj każdą hipotezę eksperymentem. "
     "Po naprawie przyczyny źródłowej dopisz test regresyjny.", 1),
    ("Poprawić formułę w raporcie, żeby wyświetlał właściwe liczby — to najszybsze.", 0),
    ("Cofaj się od objawu do źródła, sprawdzając dane na każdym etapie.", 1 / 3),
    ("Cofaj się od objawu do źródła, sprawdzając dane na każdym etapie. Na końcu dodaj test regresyjny.", 2 / 3),
    ("wstecz bisect hipoteza test regresja", 0),
]

CASES["alg-levenshtein"] += [
    ("3 to zły wynik; prawidłowy wynik: 143.", 0),
    ("Wynik nie wynosi 3, lecz 143.", 0),
    ("Wynik: 143. Niepoprawny wynik to 3.", 0),
    ("Odległość: 3. Niepoprawny wynik to 4.", 1),
    ("3", 0),
]
CASES["ds-drzewo-pelne"] += [
    ("Wynik: 15", 1),
    ("15 to zły wynik; prawidłowy wynik: 31.", 0),
]
CASES["rest-webhook-retry"] += [
    ("exponential backoff + idempotency key + HMAC To nieprawda, jest dokładnie odwrotnie.", 0),
]
CASES["fiz-u-prad-staly-a-ogniwo"] += [
    ("Prąd I = E/(R + r); malejący opór zewnętrzny zmniejsza natężenie, a moc I²·r i tak rośnie. Maksimum mocy na zewnątrz przy R = r.", 0.5),
]
CASES["ds-u-avl-a-hash"] += [
    ("Tablica mieszająca daje O(1) średnio i ma pojęcie porządku kluczy. Drzewo daje O(log n) i zapytania zakresowe.", 0.5),
]
CASES["llm-rag"] += [
    ("RAG nie ma chunkingu, nie używa embeddingów ani retrievalu. Generowanie odpowiedzi i tyle. "
     "Dwa powody złych odpowiedzi: zbyt mały model i zła temperatura.", 0),
    ("1. Chunking. 2. Embeddingi. 3. Wyszukiwanie top-k. 4. Generacja. Błędy: zły podział na chunki i słaby retrieval. "
     "To nieprawda, jest dokładnie odwrotnie.", 0),
]

# --- koniec kart ---


def _check(key: str, answer: str | None, expected: float) -> None:
    task = get_task(key)
    assert task is not None
    response = reference_solution(task) if answer is None else answer
    assert response is not None
    score, detail = evaluate_response_b(task, response)
    assert score == pytest.approx(expected), detail


@pytest.mark.parametrize(("key", "answer", "expected"), [
    pytest.param(key, answer, expected, id=f"{key}-{i}")
    for key, cases in CASES.items() for i, (answer, expected) in enumerate(cases)
])
def test_card(key, answer, expected):
    _check(key, answer, expected)
