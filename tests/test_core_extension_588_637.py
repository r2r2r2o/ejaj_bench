"""Karty 588–637: próby na publicznej ścieżce oceny kanału B."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


EXECUTED = {'js-flatten', 'edge-falsy-zero'}

FLATTEN_REDUCE = '''```js
export function flatten(arr, depth = 1) {
  return arr.reduce((acc, x) => Array.isArray(x) && depth > 0
    ? acc.concat(flatten(x, depth - 1)) : acc.concat([x]), []);
}
```'''

DEPLOYMENT = '''```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: app
spec:
  replicas: 3
  selector:
    matchLabels: {app: app}
  template:
    metadata:
      labels: {app: app}
    spec:
      containers:
        - name: app
          image: app:1.2
          resources:
            limits: {cpu: 500m, memory: 256Mi}
          readinessProbe:
            httpGet: {path: /health, port: 8080}
          livenessProbe:
            httpGet: {path: /health, port: 8080}
```
'''

# Warianty poprawne, odpowiedź błędna i przypadek częściowy albo niejednoznaczny.
CASES = {
    'gcp-h-zwrotny-adres': (
        'To był efemeryczny (ephemeral) zewnętrzny adres IP — GCP zwalnia go przy zatrzymaniu maszyny i przy starcie przydziela nowy. '
        'Rozwiązanie: zarezerwuj statyczny adres (`gcloud compute addresses create`) albo awansuj obecny adres na statyczny i przypisz go do instancji.',
        '**Typ:** adres tymczasowy (ephemeral). **Naprawa:** promuj go do adresu statycznego (reserved static external IP) w VPC → IP addresses i podepnij do VM.',
        ('Adres był statyczny zarezerwowany. Rozwiązanie: zamień go na efemeryczny, który przetrwa restart.', 0),
        ('To był adres efemeryczny, który zmienia się po zatrzymaniu i uruchomieniu maszyny.', .5),
    ),
    'c-h-znak-ze-signed-char': (
        'Znakowość typu char zależy od implementacji: na x86 char jest zwykle signed (−128…127), na ARM unsigned (0…255). '
        'Bajt 200 w signed char staje się −56, więc `c == 200` jest fałszywe; na platformie z unsigned char działa.',
        'Bo to, czy `char` ma znak, nie jest ustalone przez standard. Tam, gdzie jest ze znakiem, 200 nie mieści się w zakresie i po '
        'promocji do int porównujesz ujemną wartość z 200.',
        ('To błąd kompilatora na drugiej platformie — char zawsze jest unsigned w standardzie C, więc porównanie powinno działać wszędzie.', 0),
        ('Bo char jest signed na jednej platformie i unsigned na drugiej. Na tej z unsigned char 200 staje się -56 i porównanie zawodzi.', .5),
    ),
    'js-flatten': (
        '```js\nexport function flatten(arr, depth = 1) {\n  return arr.flat(depth);\n}\n```',
        FLATTEN_REDUCE,
        ('```js\nexport function flatten(arr, depth = 1) {\n  const out = [];\n  for (const el of arr) {\n'
         '    if (el && typeof el !== "number" && el.length !== undefined && depth > 0) out.push(...flatten(Array.from(el), depth - 1));\n'
         '    else out.push(el);\n  }\n  return out;\n}\n```', 0),
        ('```js\nexport function flatten(arr, depth = 1) {\n  const out = [];\n  for (const el of arr) {\n    if (el == null) continue;\n'
         '    if (Array.isArray(el) && depth > 0) out.push(...flatten(el, depth - 1));\n'
         '    else if (!(Array.isArray(el) && el.length === 0)) out.push(el);\n  }\n  return out;\n}\n```', 0),
    ),
    'docker-v-arg-a-env': (
        '`ARG` jest zmienną czasu budowania — widzą ją instrukcje Dockerfile, ale nie zapisuje się w obrazie jako zmienna środowiskowa. '
        '`ENV` trafia do konfiguracji obrazu i jest widoczne w kontenerze. Przeniesienie: `ARG APP_VER` i potem `ENV APP_VER=$APP_VER`.',
        'Różnica: build arg żyje tylko podczas `docker build`, a zmienne ENV są częścią obrazu i dziedziczy je proces w kontenerze.\n'
        '```dockerfile\nARG VERSION\nENV VERSION=${VERSION}\n```',
        ('ARG i ENV działają tak samo, różnica jest tylko w nazwie. Wartość znika, bo kontener czyści zmienne — trzeba podać `--build-arg` przy `docker run`.', 0),
        ('ARG jest dostępny tylko przy budowaniu. Żeby go mieć w kontenerze, dodaj drugi `ARG` na końcu Dockerfile.', .5),
    ),
    'azure-u-managed-identity': (
        'Włącz tożsamość zarządzaną (system-assigned) dla aplikacji, w kodzie użyj DefaultAzureCredential — aplikacja pobiera token Entra ID '
        'zamiast hasła, które usuwasz z konfiguracji. Uprawnienia nadajesz tej tożsamości przypisaniem roli RBAC na docelowym zasobie, '
        'np. Storage Blob Data Reader, z zasadą najmniejszych uprawnień.',
        '1) Utwórz user-assigned managed identity i przypisz ją do App Service. 2) Kod łączy się przez token wystawiony dla tożsamości, '
        'hasło znika. Uprawnienia: zamiast znajomości sekretu decyduje przypisanie roli (role assignment) dla tożsamości aplikacji na zasobie.',
        ('Tożsamość zarządzana automatycznie dostaje rolę Owner na całej subskrypcji, więc nie trzeba nic przypisywać. '
         'Hasło zostaw w konfiguracji jako zapas.', 0),
        ('Włącz managed identity i usuń hasło z konfiguracji; aplikacja pobiera token zamiast hasła.', .5),
    ),
    'ts-h-wyczerpujaca-unia': (
        'W `switch (s.kind)` obsłuż trzy przypadki, a w `default` napisz `const _check: never = s;`. Po obsłużeniu wszystkich wariantów '
        'typ `s` zawęża się do `never`; gdy dojdzie czwarty, w default zostaje ten wariant i przypisanie do `never` daje błąd kompilacji.',
        'Technika exhaustiveness checking: funkcja `function assertNever(x: never): never { throw new Error(); }` wywołana w gałęzi default. '
        'Nowy wariant unii nie zawęzi się do never, więc tsc zgłosi błąd typu przy wywołaniu assertNever.',
        ('Użyj `function assertNever(x: any): never { throw new Error(); }` w default — dzięki temu nowy wariant da błąd kompilacji, bo typ nie jest never.', 0),
        ('W default przypisz zmienną do typu never: `const x: never = s;`.', .5),
    ),
    'cs-v-async-w-petli': (
        'Zamiast `await` w każdej iteracji uruchom wszystkie pobrania i poczekaj na `Task.WhenAll(items.Select(FetchAsync))` — czas spada do '
        'czasu najwolniejszego żądania. Ograniczenia: serwer może odpowiedzieć 429, więc ogranicz współbieżność `SemaphoreSlim(10)`; '
        'WhenAll przy wielu błędach rzuca pierwszy wyjątek, a resztę trzeba czytać z zadań.',
        'Użyj `Parallel.ForEachAsync(items, new ParallelOptions { MaxDegreeOfParallelism = 8 }, async (x, ct) => await Get(x, ct))`. '
        'Ograniczenia: współdzielony stan (lista wyników, DbContext) nie jest bezpieczny wątkowo, kolejność zakończenia jest dowolna, '
        'a zbyt wiele równoległych połączeń wyczerpie pulę gniazd.',
        ('Użyj `Parallel.ForEach(items, async x => await Fetch(x))`. Nie ma istotnych ograniczeń, bo async zawsze się skaluje.', 0),
        ('Zbierz zadania w listę i wywołaj `await Task.WhenAll(tasks)`, wtedy wszystkie 100 pobrań idzie naraz.', .5),
    ),
    'k8s-deployment-yaml': (
        DEPLOYMENT + 'Gotowość (readiness): po porażce pod znika z endpointów Service i nie dostaje ruchu, ale kontener działa dalej. '
        'Żywotność (liveness): po kilku porażkach kubelet zabija kontener i uruchamia go ponownie.',
        DEPLOYMENT + '- **readinessProbe** — nieudana: Kubernetes odcina ruch do poda, bez restartu.\n'
        '- **livenessProbe** — nieudana: restart kontenera.',
        (DEPLOYMENT + 'readiness: gdy sonda nie przechodzi, Kubernetes restartuje kontener i odcina ruch. '
         'liveness: niepowodzenie powoduje restart kontenera.', 0),
        (DEPLOYMENT.replace('replicas: 3', 'replicas: 2') + 'readiness: gdy sonda nie przechodzi, Pod nie przyjmuje ruchu z Service. '
         'liveness: niepowodzenie powoduje restart kontenera.', 0),
    ),
    'aws-vpc-route': (
        'To Gateway VPC Endpoint dla S3. Tworzy się go w konsoli VPC (Endpoints) i przypina do tablic routingu prywatnych podsieci — '
        'w trasach pojawia się prefiks S3 wskazujący na endpoint.',
        'Mechanizm: punkt końcowy VPC typu Interface (AWS PrivateLink) dla S3. Konfiguruje się go w VPC, wybierając prywatne podsieci i grupę bezpieczeństwa.',
        ('Wystarczy Internet Gateway: dodaj w tablicy routingu prywatnej podsieci trasę 0.0.0.0/0 do IGW, wtedy S3 będzie dostępne.', 0),
        ('Mechanizm to VPC Gateway Endpoint dla S3.', .5),
    ),
    'java-v-equals-hashcode': (
        'Zmienione pole bierze udział w `hashCode()`. HashSet umieścił obiekt w kubełku wyliczonym ze starego hasha, a `contains` liczy nowy hash '
        'i szuka w innym kubełku. Złamany jest kontrakt hashCode: wynik ma się nie zmieniać, dopóki nie zmieniają się dane używane w equals, '
        'a obiekt będący kluczem w kolekcji mieszającej nie może mutować tych pól.',
        '**Przyczyna:** mutacja pola użytego w hashCode po wstawieniu — obiekt „leży” pod starym kubełkiem. **Kontrakt:** equals/hashCode — '
        'obiekty równe muszą mieć ten sam hashCode, a hashCode musi być stabilny w czasie, gdy element jest w zbiorze; klucze powinny być niemutowalne.',
        ('HashSet porównuje obiekty przez ==, a nie equals, więc po zmianie pola to już inny obiekt. Złamany został kontrakt Comparable (compareTo).', 0),
        ('Zmienione pole jest częścią hashCode, więc po zmianie obiekt trafia do złego kubełka i contains go nie znajduje.', .5),
    ),
    'edge-falsy-zero': (
        '`||` zwraca prawy operand dla każdej wartości fałszywej, a 0 jest fałszywe — więc przy `count: 0` dostajemy 10.\n'
        '```js\nfunction getCount(cfg) {\n  return cfg.count ?? 0;\n}\n```',
        'Operator OR nie odróżnia zera od braku wartości: 0 || 10 daje 10. `??` reaguje tylko na null i undefined.\n'
        '```js\nconst getCount = (cfg) => cfg.count ?? 0;\n```',
        ('`||` jest w porządku, problem jest tylko z typem — trzeba zrobić parseInt.\n```js\nfunction getCount(cfg) {\n  return cfg.count ?? 10;\n}\n```', 0),
        ('Bo 0 jest falsy i || zwraca 10.\n```js\nfunction getCount(cfg) {\n  return cfg.count || 0;\n}\n```', .5),
    ),
    'terraform-h-zaleznosc-cykliczna': (
        'Cykl powstaje, gdy zasób A odwołuje się do atrybutu zasobu B, a B do atrybutu A — Terraform nie umie ustalić kolejności w grafie. '
        'Przerwij go, wydzielając jedno z powiązań do osobnego zasobu, np. regułę `aws_security_group_rule` zamiast bloku ingress w grupie.',
        'Źródło: wzajemne referencje (A.id w B i B.id w A) albo pętla przez kilka zasobów. Rozwiązanie: usuń jedną z referencji — '
        'zastąp ją zmienną lub wartością z `data`, albo przenieś łączenie do trzeciego zasobu.',
        ('To błąd dostawcy. Dodaj `depends_on` w obu zasobach, wtedy Terraform ustali kolejność i cykl zniknie.', 0),
        ('Dwa zasoby odwołują się do siebie nawzajem przez atrybuty, więc graf zależności ma cykl.', .5),
    ),
    'gcp-u-koszt-pamieci-podrecznej': (
        'Koszt przeniósł się do samej warstwy: instancja Memorystore z pamięcią i repliką liczoną na szczyt oraz ruch sieciowy między strefami, '
        'bo cache stoi w innej strefie niż aplikacja. Opłacalność: policz koszt odczytów z bazy, których uniknięto (hit rate × wolumen × koszt odczytu), '
        'i porównaj z miesięcznym kosztem cache i transferu.',
        '1) Opłata za węzły cache (rozmiar RAM, HA). 2) Przy niskim współczynniku trafień i tak płacisz za bazę i za cache. '
        'Ocena: zestaw koszt na 1000 żądań przed i po wdrożeniu — jeśli suma kosztów bazy i cache jest wyższa niż sama baza, warstwa się nie opłaca.',
        ('Koszt wzrósł, bo baza dalej przetwarza wszystkie zapytania — cache nic nie zmienia w rachunku. Warstwa zawsze się opłaca, '
         'skoro baza jest mniej obciążona.', 0),
        ('Koszty powstały w instancji cache (pamięć liczona na szczyt) i w transferze między strefami.', .5),
    ),
    'c-v-scanf-i-niezainicjalizowana-zmienna': (
        '`scanf` przy tekście nie dopasowuje `%d`, zwraca 0 i nie zapisuje nic do `n`. Zmienna lokalna nie była zainicjalizowana, więc jej odczyt '
        'to niezdefiniowane zachowanie — widać resztki stosu albo rejestru, a z -O2 kompilator może wypisać cokolwiek, np. 0. '
        'Naprawa: `if (scanf("%d", &n) != 1) { fprintf(stderr, "zła liczba\\n"); return 1; }` i dopiero potem używaj n.',
        'Liczba to śmieci: n nie dostało wartości, bo konwersja się nie udała. Poprawnie: sprawdź, czy scanf zwrócił 1; jeśli nie, '
        'wyczyść wejście i poproś ponownie zamiast wypisywać n.',
        ('scanf zapisuje do n kod ASCII pierwszej litery, stąd liczba. -O2 zeruje wszystkie zmienne. Naprawa: wpisuj tylko liczby.', 0),
        ('scanf nie zapisał n, a n było niezainicjalizowane, więc wypisywana jest przypadkowa wartość (niezdefiniowane zachowanie).', .5),
    ),
    'cs-v-record-vs-klasa': (
        '`record` generuje `Equals` i `GetHashCode` z pól, ale każde pole porównuje domyślnym porównaniem jego typu. Jeśli rekord ma tablicę albo '
        '`List<T>`, porównywane są referencje kolekcji, nie ich zawartość, więc dwa rekordy z takimi samymi danymi w różnych tablicach mają różne hashe.',
        'Równość rekordu jest płytka: składowe referencyjne (np. `int[]`) porównuje przez referencję. Dwie nowe tablice o tych samych liczbach '
        'to różne obiekty, więc Equals zwraca false, a słownik tworzy osobne wpisy. Naprawa: ImmutableArray z własnym porównaniem albo własny Equals.',
        ('Record porównuje się przez referencję tak jak klasa, dlatego dwa obiekty o tych samych danych są różne.', 0),
        ('Record generuje Equals i GetHashCode na podstawie pól (równość wartościowa).', .5),
    ),
    'docker-h-warstwy-cache': (
        'Docker cache’uje każdą instrukcję jako warstwę i porównuje sumę kontrolną kopiowanych plików. `COPY . .` zmienia się przy każdej edycji kodu, więc ta warstwa i wszystkie kolejne (w tym `RUN npm ci`) są budowane od nowa. Zrób inaczej: najpierw `COPY package.json package-lock.json ./`, potem `RUN npm ci`, a dopiero na końcu `COPY . .`.',
        'Zmiana w kontekście unieważnia cache warstwy COPY i każdej warstwy po niej. Rozwiązanie: skopiuj osobno sam plik zależności (np. `*.csproj` i `dotnet restore`), a kod źródłowy kopiuj po instalacji; dodaj też `.dockerignore`.',
        ('Docker nie cache’uje instalacji pakietów, więc zawsze instaluje je od nowa. Trzeba budować z `--no-cache`, wtedy będzie szybciej.', 0),
        ('Każda instrukcja to warstwa w cache; zmiana plików w COPY . . unieważnia tę warstwę i wszystkie następne, więc instalacja leci od nowa.', 0.5),
    ),
    'azure-v-kolejka-duplikaty': (
        'Kolejka gwarantuje dostawę co najmniej raz, a nie dokładnie raz: jeśli konsument wykona operację, ale nie zdąży usunąć komunikatu (awaria, przekroczony czas widoczności), komunikat wróci i zostanie przetworzony ponownie. Bezpieczeństwo daje idempotencja: zapisuj identyfikator komunikatu razem z efektem i pomijaj już przetworzone.',
        '**Dlaczego:** at-least-once — potwierdzenie (complete/delete) następuje po pracy, więc awaria między pracą a potwierdzeniem daje redelivery. **Jak:** operacja idempotentna — klucz deduplikacji w bazie z unikalnym indeksem, warunkowy zapis „wstaw, jeśli nie istnieje”.',
        ('Wystarczy włączyć tryb dostawy dokładnie raz w kolejce — wtedy duplikaty nie wystąpią i nie trzeba nic zmieniać w konsumencie.', 0),
        ('Gwarancja jest co najmniej raz: gdy konsument padnie po operacji, ale przed potwierdzeniem, komunikat wróci.', 0.5),
    ),
    'ts-h-type-guard': (
        'a) Zawężanie typu (narrowing).\nb) Bo `length` nie istnieje na `number`, więc `x.length` przy `string | number` to błąd kompilacji — TS nie zawęża przez dostęp do właściwości, której jeden z typów nie ma.\nc) To predykat typu: gdy funkcja zwróci true, kompilator traktuje argument w tej gałęzi wywołującego jako `T`.',
        'a) type narrowing przez strażnik `typeof`.\nb) Odczyt `x.length` jest niedozwolony, bo typ `number` nie ma właściwości `length` — kompilator zgłosi błąd zamiast zawęzić.\nc) `x is T` deklaruje zwracany boolean jako type predicate; po `if (isT(x))` x ma typ T.',
        ('a) Rzutowanie typów.\nb) Bo length może być 0.\nc) `x is T` konwertuje x na typ T w czasie wykonania.', 0),
        ('a) To zawężanie typu (narrowing).', 0.3333333333333333),
    ),
    'js-protypy': (
        'Nowa metoda jest wyliczalna, więc pętla `for...in` po każdej tablicy zwróci ją obok indeksów. Może też zderzyć się z natywną metodą — obecną albo dodaną w przyszłej wersji języka (jak przy `Array.prototype.flatten`) — i nadpisać ją lub zostać nadpisana.',
        '1) `for...in` po tablicy wypisze dodaną właściwość, bo przypisanie do prototypu tworzy właściwość enumerable. 2) Kolizja nazw: inna biblioteka lub przyszły standard zdefiniuje metodę o tej samej nazwie z innym zachowaniem.',
        ('To bezpieczne, bo metody na prototypie nie są widoczne w `for...in`. Jedyny problem to wydajność.', 0),
        ('Metoda dodana do prototypu pojawi się w każdej pętli `for...in` po tablicach.', 0.5),
    ),
    'k8s-v-probe-a-ruchu': (
        'Ruch dostaje tylko pod w stanie Ready — decyduje readiness probe, nie liveness. Dopóki gotowość nie przechodzi, pod nie trafia do Endpoints/EndpointSlice serwisu. Sprawdź: `kubectl describe pod` (warunek Ready i błędy readiness), `kubectl get endpoints <svc>` oraz czy selektor Service pasuje do etykiet poda i czy targetPort zgadza się z portem kontenera.',
        'O kierowaniu ruchu decyduje gotowość: kontroler Endpoints dodaje adres poda do usługi dopiero, gdy pod ma Ready=True. Weryfikacja: `kubectl get pods` (kolumna READY 0/1), `kubectl get endpointslices -l kubernetes.io/service-name=app`, porównanie selektora usługi z etykietami.',
        ('O ruchu decyduje liveness probe — skoro przechodzi, to problem jest w DNS. Zrestartuj CoreDNS.', 0),
        ('O ruchu decyduje readiness: pod niegotowy nie trafia do endpointów usługi, nawet gdy liveness przechodzi.', 0.5),
    ),
    'aws-lambda-memory': (
        'Tak.\n- 512 MB: 0,5 GB × 2,5 s = 1,25 GB-s\n- 1024 MB: 1 GB × 1,1 s = 1,1 GB-s\nWiększa pamięć jest szybsza i tańsza.',
        '**Odpowiedź: Tak** — koszt względny: wariant 512 MB to 0,5 · 2,5 = 1,25 GB-s, wariant 1024 MB to 1 · 1,1 = 1,10 GB-s.',
        ('Tak.\n- 512 MB: 1,1 GB-s\n- 1024 MB: 1,25 GB-s', 0.3333333333333333),
        ('Tak, bo czas spada z 2,5 s do 1,1 s; koszt 512 MB to 1,25.', 0.6666666666666666),
    ),
    'java-h-string-w-petli': (
        'Napis jest niezmienny, więc każde `s += "x"` tworzy nowy obiekt i kopiuje całą dotychczasową treść — łącznie 1+2+…+n kopiowań, czyli O(n²). Zamiast tego użyj `StringBuilder` i `sb.append("x")`, a na końcu `sb.toString()`.',
        'Pod spodem każda konkatenacja alokuje nowy string i przepisuje stary, więc koszt rośnie kwadratowo. Zmiana: zbieraj części w liście i połącz raz przez `"".join(parts)` (albo StringBuilder w Javie).',
        ('To wina garbage collectora — trzeba wywoływać `System.gc()` co 1000 iteracji i zwiększyć heap; sama konkatenacja jest liniowa.', 0),
        ('String jest niemutowalny, więc każda iteracja kopiuje cały napis do nowego obiektu — koszt O(n²).', 0.5),
    ),
    'csharp-h-inicjalizator-a-konstruktor': (
        '`new K().X` zwraca 10. Najpierw wykonuje się inicjalizator właściwości (X = 5), potem ciało konstruktora, które nadpisuje wartość na 10.',
        'Wynik: **10**. Kolejność: inicjalizatory pól/właściwości działają przed konstruktorem (nawet przed konstruktorem bazowym), a przypisanie w konstruktorze przychodzi później i ustawia X na 10.',
        ('Zwróci 5, bo inicjalizator wykonuje się po konstruktorze i przywraca wartość 5.', 0),
        ('Zwróci 10.', 0.5),
    ),
    'tf-plan-review': (
        'Zastąpienie instancji (`-/+`, must be replaced przez `storage_type`) oznacza utworzenie nowej bazy, czyli przestój i ryzyko utraty danych; upgrade 15→16 to zmiana wersji głównej, też z przerwą. Przed apply zrób snapshot i sprawdź odtworzenie, a wdrożenie zaplanuj na okno serwisowe.',
        'Downtime wymaga wymiana instancji wymuszona przez storage_type, a także major upgrade silnika. Przed zastosowaniem wykonaj backup bazy i rozważ blue/green deployment, żeby skrócić przerwę.',
        ('Żadna z tych zmian nie wymaga downtime — Terraform robi je w miejscu, więc snapshot i okno serwisowe są niepotrzebne.', 0),
        ('Wymiana instancji przez storage_type oznacza downtime i utratę danych.', 0.33),
    ),
    'gcp-u-koszt-bez-etykiet': (
        'Plan: 1) Wymuś etykiety `team` i `product` polityką — pipeline IaC odrzuca zasoby bez nich, a istniejące zasoby oznacz skryptem. 2) Ustal klucz podziału kosztów wspólnych (sieć, wsparcie, rabaty za zobowiązania) proporcjonalnie do zużycia. 3) Wyznacz właściciela budżetu w każdym zespole i rób comiesięczny przegląd raportu z eksportu billingu do BigQuery. Same etykiety nie wystarczą, bo bez egzekwowania są niespójne, nie obejmują kosztów wspólnych i nie tworzą odpowiedzialności.',
        'Etykiety bez egzekwowania szybko się rozjeżdżają, a koszty współdzielone (sieć, platforma) i tak nie mają jednego zespołu. Naprawa: organization policy / walidacja w CI blokująca zasoby bez etykiety, model alokacji kosztów wspólnych wg zużycia, oraz proces FinOps — właściciele produktów, cotygodniowy przegląd i miara odsetka przypisanych kosztów.',
        ('Wystarczy dodać etykiety do wszystkich zasobów — wtedy koszty przypiszą się automatycznie i nic więcej nie trzeba robić.', 0),
        ('Wymuś etykiety polityką, która odrzuca zasoby bez etykiety właściciela.', 0.3333333333333333),
    ),
    'c-u-cstring-a-rozmiar': (
        'Parametr `int t[]` jest dostosowywany do `int *t` — tablica zanika do wskaźnika na pierwszy element, więc `sizeof(t)` w funkcji daje 4 lub 8 bajtów. Rozwiązania: 1) przekaż liczbę elementów osobnym parametrem `f(t, n)`; 2) opakuj tablicę w strukturę z polem rozmiaru albo przekaż wskaźnik na tablicę `int (*t)[N]`.',
        'Przy wywołaniu tablica „rozpada się” (decay) do wskaźnika, więc informacja o długości ginie i sizeof mierzy wskaźnik. Poprawnie: policz `sizeof a / sizeof a[0]` w miejscu deklaracji i przekaż wynik jako argument, albo użyj znacznika końca (jak `\\0` w napisach i `strlen`).',
        ('sizeof w funkcji zwraca liczbę elementów, tylko kompilator ma błąd. Rozwiązanie: użyj `sizeof(t)/sizeof(t[0])` wewnątrz funkcji.', 0),
        ('Tablica jako parametr zamienia się we wskaźnik, więc sizeof zwraca rozmiar wskaźnika.', 0.5),
    ),
    'js-u-microtask-a-makrotask': (
        'Callback `then` trafia do kolejki mikrozadań, a `setTimeout` do kolejki zadań (makrozadań). Po zakończeniu bieżącego skryptu pętla zdarzeń opróżnia wszystkie mikrozadania, zanim weźmie kolejne makrozadanie — stąd obietnica jest pierwsza. Przykład: `setTimeout(() => config = load(), 0); Promise.resolve().then(() => use(config));` — `use` dostanie jeszcze `undefined`, bo then wykona się przed timeoutem.',
        'Kolejność: kod synchroniczny → wszystkie microtaski (Promise, queueMicrotask) → następny macrotask (setTimeout). Psuje to logikę np. gdy rekurencyjne `Promise.resolve().then(loop)` bez końca dokłada mikrozadania: przeglądarka nie dochodzi do renderowania ani do timerów i strona zamarza.',
        ('setTimeout z 0 wykonuje się natychmiast, synchronicznie, a obietnica czeka na kolejny tick, więc kolejność zależy tylko od tego, co zadeklarowano pierwsze.', 0),
        ('Obietnice idą do kolejki mikrozadań, która jest opróżniana w całości przed kolejnym makrozadaniem z setTimeout.', 0.5),
    ),
    'docker-pulapka-latest-tag': (
        '`latest` to ruchomy tag: za pół roku `docker build` pobierze nowszy obraz (inny Python, inny Debian), więc build nie jest powtarzalny i może się zepsuć. Naprawa: przypnij konkretną wersję, np. `python:3.12.7-slim`, a najlepiej digest `python@sha256:…`, który zawsze wskazuje te same bajty.',
        'Tag latest jest przesuwany przy każdym wydaniu, więc ten sam Dockerfile w innym czasie zbuduje inny obraz. Rozwiązanie: używaj wersji z numerem (`FROM python:3.12-slim`) i zapisz digest obrazu (`@sha256:...`) — digest jest niezmienny, w przeciwieństwie do tagów.',
        ('`latest` zawsze oznacza tę samą wersję obrazu, więc nic się nie zmieni. Problemem jest tylko rozmiar — użyj `--pull` przy każdym buildzie.', 0),
        ('latest przesuwa się na nowe wydania, więc za pół roku build pobierze inny obraz.', 0.3333333333333333),
    ),
    'azure-v-ponowienia-burza': (
        'To burza ponowień: wszyscy klienci dostali błąd w tym samym momencie i ponawiają naraz, często z kilkoma warstwami retry, więc ruch po awarii jest wielokrotnością normalnego. Klient: wykładniczy backoff z jitterem i limit prób. Brama: rate limiting z 429 i Retry-After oraz circuit breaker odcinający ruch.',
        'Mechanizm thundering herd — synchroniczne retry mnożą obciążenie. Po stronie klienta: exponential backoff + losowe opóźnienie, budżet ponowień, bezpiecznik. Po stronie bramy: throttling i load shedding nadmiaru oraz kolejka buforująca szczyt.',
        ('Usługa przewraca się, bo ma za mało instancji. Klient powinien ponawiać natychmiast i częściej, a brama przepuszczać wszystko, żeby nic nie zginęło.', 0),
        ('Wszyscy klienci ponawiają w tej samej chwili, więc po awarii ruch jest większy niż przed nią (burza ponowień).', 0.3333333333333333),
    ),
    'ts-v-any-unknown': (
        'a) `unknown` nie pozwala na żadną operację bez sprawdzenia typu, a `any` wyłącza kontrolę.\nb) Zawężenia: `typeof`, `instanceof`, `in` albo predykatu typu.\nc) Wynik operacji na `any` też jest `any` i można go przypisać do każdego typu, więc brak typów rozlewa się po kodzie.\nd) Na granicy z nieotypowanym JavaScriptem, przy stopniowej migracji albo bibliotece bez typów — lokalnie i tymczasowo.',
        'a) Bo kompilator zmusza do sprawdzenia, co jest w środku, zanim użyjesz wartości.\nb) Type guarda (typeof/instanceof) lub asercji.\nc) `any` jest przypisywalne do wszystkiego i każde wyrażenie z niego jest `any`, więc błąd typów propaguje się dalej.\nd) W migracji z JS i przy szybkim prototypie.',
        ('a) Nie jest bezpieczniejszy, to synonim any.\nb) Niczego.\nc) Nie zaraża.\nd) Nigdy nie jest uzasadnione.', 0),
        ('a) `unknown` nie pozwala nic zrobić bez sprawdzenia typu.\nb) Wymaga zawężenia przez typeof lub instanceof.', 0.5),
    ),
    'cs-u-task-run-synchronizacja': (
        '`Task.Run` nie robi z kodu synchronicznego asynchronicznego — przenosi go tylko na wątek z puli. Blokujące I/O trzyma ten wątek, więc pod obciążeniem pula się wyczerpuje (thread pool starvation) i nowe żądania czekają. Naprawa: użyj prawdziwie asynchronicznych API (`ReadAsync`, `HttpClient.GetAsync`) z `await` na całej ścieżce i usuń opakowanie.',
        'Problem: fake async — każde wywołanie zajmuje dodatkowy wątek puli na czas blokującej operacji, a ASP.NET nie ma ich nieskończenie wiele; kolejka żądań rośnie. Rozwiązanie: przepisz metodę na async/await od dołu (asynchroniczny sterownik bazy), a Task.Run zostaw tylko dla krótkiej pracy CPU.',
        ('Task.Run jest w porządku; wystarczy dodać `ConfigureAwait(false)` w każdym await i problem zniknie.', 0),
        ('Task.Run tylko przenosi blokującą pracę na wątek z puli, więc pod obciążeniem wątki puli są zajęte i pula się wyczerpuje.', 0.5),
    ),
    'kubernetes-h-liveness-a-startup': (
        'Liveness probe zaczyna sprawdzać, zanim aplikacja skończy 90-sekundowy start; po kilku porażkach kubelet zabija kontener i uruchamia go od nowa — stąd pętla. Naprawia to startupProbe z failureThreshold × periodSeconds powyżej 90 s: dopóki nie przejdzie, liveness jest wstrzymana.',
        'Przyczyna: kontrola żywotności uznaje wolno startujący proces za martwy i restartuje go. Rozwiązanie: dodać sondę startową (`startupProbe`), która daje aplikacji czas na start, zanim zacznie działać liveness.',
        ('Przyczyną jest readiness probe, która restartuje pod, gdy aplikacja nie jest gotowa. Naprawa: dodać drugą readinessProbe z dłuższym timeoutem.', 0),
        ('Liveness probe zabija kontener przed końcem startu, więc kubelet restartuje go w pętli.', 0.5),
    ),
    'aws-v-lambda-zimny-start': (
        'To zimne starty: przy skalowaniu albo po bezczynności Lambda tworzy nowe środowisko wykonawcze i inicjalizuje runtime, importy i klientów (w VPC także ENI). Testy trafiają w ciepłe instancje. Ograniczenie: provisioned concurrency, przeniesienie inicjalizacji poza handler i odchudzenie paczki, więcej pamięci (więcej CPU).',
        'Skoki to cold start — nowa instancja ładuje zależności i kod inicjalizacyjny. Pomaga SnapStart (Java) lub Provisioned Concurrency oraz lazy-loading ciężkich bibliotek.',
        ('To limit timeoutu — zwiększ timeout funkcji do 15 minut i włącz reserved concurrency, wtedy opóźnienia znikną.', 0),
        ('To zimny start: nowe środowisko musi zainicjalizować runtime i zależności, czego testy na ciepłej funkcji nie pokazują.', 0.5),
    ),
    'java-v-usuwanie-w-petli': (
        'Iterator jest fail-fast: lista ma licznik modyfikacji `modCount`, a iterator zapamiętuje oczekiwaną wartość. `list.remove()` w pętli for-each zmienia licznik, więc przy następnym `next()` iterator wykrywa rozjazd i rzuca ConcurrentModificationException. Poprawnie: `it.remove()` na jawnym iteratorze albo `list.removeIf(x -> warunek)`.',
        'Kontrola pochodzi z porównania modCount listy z expectedModCount iteratora. Sposoby: 1) zbierz elementy do usunięcia i wywołaj `removeAll` po pętli; 2) iteruj indeksem od końca i usuwaj `list.remove(i)`.',
        ('To problem wątków — lista jest modyfikowana przez dwa wątki. Rozwiązanie: oznacz metodę `synchronized` albo użyj `Collections.synchronizedList`.', 0),
        ('Iterator porównuje licznik modyfikacji (modCount) z zapamiętaną wartością i rzuca wyjątek, gdy lista zmieniła się poza nim.', 0.5),
    ),
    'basic-js-typy': (
        "42: number, 'abc': string, true: boolean, undefined: undefined, null: object",
        "- `42` → `number`\n- `'abc'` → `string`\n- `true` → `boolean`\n- `undefined` → `undefined`\n- `null` → `object` (znany błąd historyczny)",
        ("42: string, 'abc': number, true: boolean, undefined: object, null: undefined", 0.2),
        ("42: number, 'abc': string, true: boolean", 0.6),
    ),
    'terraform-v-import-drift': (
        'a) `terraform import aws_s3_bucket.logs moj-bucket` (od 1.5 także blok `import {}` w kodzie).\nb) Import wpisuje zasób tylko do stanu; jeśli konfiguracja się różni, `plan` pokaże zmiany, a `apply` zmodyfikuje lub odtworzy zasób zgodnie z kodem — ręczne ustawienia zostaną nadpisane.\nc) Drift to różnica między rzeczywistą infrastrukturą a stanem/kodem, np. po ręcznej zmianie w konsoli; wykrywa go `terraform plan -refresh-only` albo `plan -detailed-exitcode` w CI.',
        'a) Komenda `terraform import <adres> <id>`.\nb) Terraform dostosuje rzeczywisty zasób do konfiguracji — zmieni atrybuty, a przy polach wymuszających wymianę usunie go i utworzy na nowo.\nc) Drift = rozjazd rzeczywistości ze stanem Terraform spowodowany zmianami poza nim; wykrywasz go regularnym `terraform plan`.',
        ('a) `terraform apply -import`.\nb) Nic się nie stanie — po imporcie Terraform zaktualizuje konfigurację do rzeczywistości.\nc) Drift to wolniejsze działanie providera.', 0),
        ('a) `terraform import aws_instance.web i-0abc`.', 0.3333333333333333),
    ),
    'gcp-v-replika-stare-dane': (
        'Odczyt trafia do repliki, która jeszcze nie dostała zapisu — replikacja jest asynchroniczna, więc spójność jest ostateczna, a lag trwa kilka sekund. Odczyt własnych zapisów: przez chwilę po zapisie czytaj z instancji głównej albo przekaż token/znacznik wersji, żeby obsłużyła cię replika, która już go ma.',
        'Mechanizm: opóźnienie replikacji (replica lag) — zapis idzie na primary, odczyt na read replica. Rozwiązanie: sesyjna spójność (read-your-writes) — kieruj odczyty użytkownika po jego zapisie do primary albo czekaj, aż replika osiągnie numer transakcji z zapisu.',
        ('To cache przeglądarki. Wystarczy dodać `sleep(5)` po zapisie, wtedy odczyt zawsze będzie świeży.', 0),
        ('Odczyt trafia do repliki, która jeszcze nie dogoniła asynchronicznej replikacji (lag), stąd stara wartość.', 0.5),
    ),
    'c-v-modulo-dla-ujemnych': (
        'W C `%` obcina ku zeru i reszta ma znak dzielnej: `-7 % 4 = -3`, a `-8 % 5 = -3`, więc wynik jest z zakresu od -(rozmiar-1) do rozmiar-1, a nie od 0. Poprawka: `int r = hash % rozmiar; if (r < 0) r += rozmiar;` albo liczyć na `unsigned`.',
        'Kontrprzykład: hash = -1, rozmiar = 10 → `-1 % 10 == -1`, indeks ujemny. Naprawa: `size_t idx = (unsigned)hash % rozmiar;` lub przy rozmiarze będącym potęgą dwójki `hash & (rozmiar - 1)`.',
        ('Student ma rację w C: `-7 % 4 = 1`, bo modulo zawsze jest nieujemne. Błąd jest gdzie indziej — wystarczy sprawdzić, czy hash nie jest zbyt duży.', 0),
        ('Sprawdzenie: `-7 % 4` w C daje `-3`, bo dzielenie obcina ku zeru, więc indeks wychodzi ujemny.', 0.5),
    ),
    'cs-review': (
        '1) `db.Orders.ToList()` pobiera całą tabelę i filtruje w pamięci — przenieś `Where(o => o.CustomerId == id)` przed `ToList()`, żeby filtrowała baza.\n2) `AppDbContext` tworzony przez `new` i nigdy nie zwalniany — wstrzyknij go przez DI albo użyj `using var db = ...`.\n3) Zapytanie tylko do odczytu śledzi encje — dodaj `AsNoTracking()`.',
        '- Problem: `AppDbContext` nie jest zwalniany; poprawka: `using` albo wstrzykiwanie przez DI.\n- Problem: `ToList()` przed `Where` ładuje wszystkie zamówienia do pamięci; poprawka: filtruj w bazie: `db.Orders.Where(...).ToList()`.\n- Problem: metoda synchroniczna blokuje wątek przy I/O; poprawka: `async Task<List<Order>> GetAsync(int id)` z `await ...ToListAsync()`.',
        ('1) Przenieś ToList() jeszcze wcześniej i filtruj dopiero w pamięci.\n2) Usuń using i nie wywołuj Dispose.\n3) Wymuś tracking dla zapytania tylko do odczytu.', 0),
        ('1) ToList() pobiera całą tabelę — przenieś Where przed ToList, żeby filtrowała baza.', 0.3333333333333333),
    ),
    'dockerfile-multistage': (
        '```dockerfile\nFROM python:3.12 AS build\nWORKDIR /src\nCOPY requirements.txt .\nRUN pip wheel --wheel-dir /wheels -r requirements.txt\nCOPY . .\n\nFROM python:3.12-slim\nWORKDIR /app\nCOPY --from=build /wheels /wheels\nRUN pip install --no-cache-dir /wheels/* && rm -rf /wheels\nCOPY --from=build /src/app ./app\nRUN useradd -r appuser\nUSER appuser\nCMD ["python", "-m", "app"]\n```\n`COPY --from=build` kopiuje do finalnego obrazu tylko zbudowane artefakty (koła i kod), bez kompilatorów i narzędzi budowania, więc obraz jest mniejszy. `USER appuser` uruchamia proces jako nie-root, co ogranicza skutki przejęcia kontenera.',
        '```dockerfile\nFROM python:3.12 AS build\nWORKDIR /src\nCOPY requirements.txt .\nRUN pip wheel --wheel-dir /wheels -r requirements.txt\nCOPY . .\n\nFROM python:3.12-alpine\nWORKDIR /app\nCOPY --from=build /wheels /wheels\nRUN pip install --no-cache-dir /wheels/* && rm -rf /wheels\nCOPY --from=build /src/app ./app\nRUN useradd -r appuser\nUSER appuser\nCMD ["python", "-m", "app"]\n```\n--from pozwala wziąć wynik poprzedniego etapu, a nie cały toolchain. USER przełącza na użytkownika bez uprawnień roota (zasada najmniejszych uprawnień).',
        ('```dockerfile\nFROM node:20 AS build\nWORKDIR /app\nCOPY package*.json ./\nRUN npm ci && npm run build\n\nFROM python:3.12-slim\nWORKDIR /app\nCOPY --from=build /app/dist ./dist\nUSER nobody\nCMD ["node", "dist/index.js"]\n```\n`--from` kopiuje tylko artefakty, bez toolchaina. `USER` uruchamia proces jako nie-root.', 0.5),
        ('```dockerfile\nFROM python:3.12 AS build\nWORKDIR /src\nCOPY requirements.txt .\nRUN pip wheel --wheel-dir /wheels -r requirements.txt\nCOPY . .\n\nFROM python:3.12-slim\nWORKDIR /app\nCOPY --from=build /wheels /wheels\nRUN pip install --no-cache-dir /wheels/* && rm -rf /wheels\nCOPY --from=build /src/app ./app\nRUN useradd -r appuser\nUSER appuser\nCMD ["python", "-m", "app"]\n```\n', 0.5),
    ),
    'azure-h-private-endpoint-a-dns': (
        'Niekompletny jest DNS. Punkt końcowy dostał prywatny adres, ale nazwa konta nadal rozwiązuje się publicznie, bo brakuje prywatnej strefy `privatelink.blob.core.windows.net` z rekordem A na adres punktu końcowego i połączenia tej strefy (virtual network link) z siecią aplikacji.',
        'Brakuje integracji z DNS: sam private endpoint nie zmienia rozwiązywania nazw. Jeśli sieć używa własnego serwera DNS, dodaj przekazywanie warunkowe strefy `privatelink.*` do 168.63.129.16; w przeciwnym razie utwórz Private DNS Zone i podłącz ją do VNet.',
        ('Winna jest grupa NSG blokująca port 443 — trzeba ją otworzyć, DNS nie ma tu znaczenia.', 0),
        ('Niekompletne jest rozwiązywanie nazw: DNS nadal zwraca adres publiczny, bo private endpoint sam nie zmienia rozwiązywania.', 0.5),
    ),
    'ts-u-wariancja-funkcji': (
        'Tak, to bezpieczne: parametry funkcji są kontrawariantne — funkcja obsługująca każde `Animal` obsłuży też każdego `Dog`. Zawodzi kierunek odwrotny, który TypeScript przepuszcza dla metod (bivariancja metod) albo dla wszystkich funkcji przy wyłączonym `strictFunctionTypes`: wtedy funkcja oczekująca `Dog` dostaje `Cat` i w runtime sięga po nieistniejące pola.',
        'Bezpieczne — to kontrawariancja parametrów. Problem pojawia się przy metodach w interfejsach: są sprawdzane biwariantnie, więc `(d: Dog) => void` zaakceptowane jako metoda przyjmująca `Animal` może dostać kota i wysypać się w czasie działania.',
        ('To niebezpieczne: Animal jest szerszy niż Dog, więc funkcja może dostać kota. Kompilator TS nie sprawdza parametrów funkcji.', 0),
        ('Tak, to bezpieczne, bo parametry funkcji są kontrawariantne: funkcja przyjmująca Animal przyjmie też Dog.', 0.5),
    ),
    'js-promise-all': (
        '`Promise.all` odrzuca się od razu przy pierwszym odrzuceniu i nie daje wyników pozostałych, a `Promise.allSettled` czeka na wszystkie i zwraca tablicę obiektów `{status, value|reason}`. Przy jednej odrzuconej obietnicy `all` przechodzi do `catch`, a `allSettled` i tak się rozwiązuje.',
        'all działa fail-fast: jedno odrzucenie kończy całość błędem tej obietnicy. allSettled nigdy się nie odrzuca — raportuje status fulfilled/rejected każdej obietnicy po ich zakończeniu.',
        ('`Promise.all` czeka na wszystkie obietnice i zwraca status każdej, a `Promise.allSettled` odrzuca natychmiast przy pierwszym błędzie.', 0),
        ('`Promise.all` odrzuca natychmiast przy pierwszym błędzie.', 0.5),
    ),
    'k8s-v-trwalosc-danych': (
        'System plików kontenera jest efemeryczny, a pod po restarcie może trafić na inny węzeł, więc lokalne pliki (także emptyDir) przepadają. Sposoby: 1) PersistentVolumeClaim z wolumenem sieciowym (np. dysk w chmurze) zamontowanym w katalogu danych; 2) zapis do zewnętrznego magazynu obiektowego (S3/GCS) albo bazy danych.',
        'Dane leżały w warstwie zapisywalnej kontenera albo na dysku węzła — nowy pod na innym węźle ich nie widzi. Trwałość: StatefulSet z volumeClaimTemplates (PV na pod) albo współdzielony system plików NFS/EFS z trybem ReadWriteMany.',
        ('To błąd aplikacji. Wystarczy ustawić `restartPolicy: Always`, wtedy pliki zostaną zachowane.', 0),
        ('System plików kontenera jest ulotny, a pod po restarcie trafił na inny węzeł, więc lokalne pliki przepadły.', 0.5),
    ),
    'aws-u-iam-rola-a-zaufanie': (
        'Zacznij od pełnego komunikatu odmowy i wpisu w CloudTrail — pokazuje, która polityka odmówiła i kto wywołał (`sts get-caller-identity`). Warstwy: polityka zaufania roli (czy w ogóle można ją przejąć), polityka zasobu (bucket policy, polityka klucza KMS), jawne Deny, permissions boundary i SCP organizacji.',
        'Najpierw IAM Policy Simulator dla tej roli, akcji i ARN-u. Potem sprawdź: trust policy, warunki w polityce tożsamości (MFA, źródłowy IP), politykę zasobu oraz granice uprawnień i SCP.',
        ('Skoro polityka jest poprawna, dodaj `AdministratorAccess` do roli — to rozwiąże odmowę. Warstw nie trzeba sprawdzać.', 0),
        ('Zacznij od komunikatu odmowy w CloudTrail i symulatora polityk IAM.', 0.5),
    ),
    'cs-h-struct-mutacja': (
        'a) `Point` jest typem wartościowym, a indekser `list[0]` zwraca kopię — `p.X = 5` zmienia tylko lokalną kopię.\nb) Zmień kopię i zapisz ją z powrotem: `p.X = 5; list[0] = p;` albo `list[0] = new Point(5, list[0].Y);`.\nc) Dla `class` `list[0]` zwraca referencję do tego samego obiektu, więc zmiana pola byłaby widoczna w liście.',
        'a) Struktura jest kopiowana przy odczycie z listy (semantyka wartości).\nb) `CollectionsMarshal.AsSpan(list)[0].X = 5;` modyfikuje element w miejscu, albo przypisanie przez indeks nowej wartości.\nc) Klasa to typ referencyjny — zmienna wskazuje ten sam obiekt, więc modyfikacja jest widoczna.',
        ('a) Bo kompilator ma błąd i ignoruje przypisanie.\nb) Oznacz X jako `readonly`.\nc) Dla class też nie będzie widoczne.', 0),
        ('a) `Point` to typ wartościowy, więc `list[0]` zwraca kopię i zmiana dotyczy kopii.', 0.3333333333333333),
    ),
    'terraform-v-licznik-a-for-each': (
        '`count` adresuje zasoby indeksem. Gdy lista nazw jest zmieniana (usunięcie lub wstawienie w środku), indeksy się przesuwają i zasób `[1]` dostaje atrybuty sąsiada — Terraform zaplanuje aktualizację w miejscu albo wymianę, zależnie od tego, czy zmieniony atrybut wymusza nowy zasób. Reguła: `count` tylko do warunkowego 0/1 albo N identycznych kopii; dla elementów z tożsamością `for_each` z mapą lub zbiorem kluczy.',
        'Błąd: `count` po liście użytkowników/bucketów — usunięcie pierwszego elementu przesuwa numerację i zasoby pod istniejącymi adresami dostają nowe wartości (zmiana atrybutów, czasem replace). Wybór: for_each, gdy elementy mają stabilny klucz (nazwę); count, gdy zasób jest opcjonalny (`var.enabled ? 1 : 0`).',
        ('count jest zawsze lepszy, bo for_each nie obsługuje list. Błędem jest tylko użycie for_each z mapą.', 0),
        ('`count` wiąże zasób z indeksem, więc usunięcie elementu ze środka listy przesuwa indeksy i zmienia atrybuty zasobów pod kolejnymi adresami.', 0.3333333333333333),
    ),
    'gcp-h-konto-uslugi-klucz': (
        'Pobrany klucz konta usługi to statyczny plik z sekretem: nie wygasa, dopóki ktoś go nie usunie, łatwo go skopiować do repozytorium lub na dysk, a wyciek daje trwały dostęp. Tożsamość nadana maszynie (dołączone konto usługi) nie wymaga pliku — aplikacja dostaje krótkotrwały token z serwera metadanych, rotowany automatycznie przez platformę.',
        'Ryzyko: długotrwałe poświadczenie poza kontrolą platformy — kopiowalne, często z za szerokimi uprawnieniami, związane z kontem, które ktoś może skasować. Tożsamość maszyny: Google wydaje tymczasowe tokeny (ważne ok. godziny) przez metadata server, nie ma czego wykraść ani rotować ręcznie.',
        ('Klucz jest bezpieczniejszy, bo nie wygasa i aplikacja nie traci dostępu. Tożsamość maszyny też wymaga pobrania pliku JSON.', 0),
        ('Ręcznie pobrany klucz nie wygasa i może wyciec z repozytorium, dając trwały dostęp.', 0.5),
    ),
    'js-v-null-a-undefined': (
        '`x == null` jest prawdą tylko dla `null` i `undefined` — w porównaniu luźnym te dwie wartości są równe sobie nawzajem i niczemu innemu (0, "" i false nie przechodzą). `x == 0` z napisem: przy porównaniu string–number napis jest konwertowany na liczbę, a `Number("")` to 0, więc `"" == 0` jest prawdą. `===` nie wykonuje tej koercji.',
        'Reguła 1: specyfikacja Abstract Equality traktuje null i undefined jako luźno równe tylko sobie. Reguła 2: gdy jeden operand jest liczbą, a drugi stringiem, string przechodzi przez ToNumber; pusty tekst daje 0.',
        ('`x == null` obejmuje wszystkie wartości fałszywe: null, undefined, 0 i "". `x == 0` przepuszcza "", bo == zawsze sprowadza oba argumenty do liczby.', 0),
        ('`x == null` łapie dokładnie null i undefined, bo przy == są one równe tylko sobie.', 0.5),
    ),
    'docker-u-warstwy-a-rozmiar': (
        'Obraz to suma warstw — każda instrukcja zapisuje różnicę systemu plików. Plik usunięty w tej samej instrukcji RUN nie trafia do warstwy, ale plik z wcześniejszej warstwy usunięty później tylko się zasłania i nadal liczy się do rozmiaru. Skoro czyszczenie było w tej samej instrukcji, gigabajty pochodzą z obrazu bazowego, zainstalowanych pakietów i wcześniejszych warstw (np. `COPY . .`); sprawdź `docker history` i użyj buildu wieloetapowego.',
        'Rozmiar wyznacza zawartość wszystkich warstw, nie stan końcowy systemu plików: kasowanie w późniejszej warstwie niczego nie zmniejsza. Przy czyszczeniu w tym samym RUN zostają: duży obraz bazowy, zależności i artefakty budowania — pomoże obraz slim i multi-stage.',
        ('Czyszczenie w tej samej instrukcji nie działa — pliki i tak zostają w warstwie. Trzeba przenieść `rm` do osobnej instrukcji RUN.', 0),
        ('Obraz to suma warstw: usunięcie pliku w późniejszej warstwie go nie usuwa, a w tej samej instrukcji plik nie zostaje.', 0.5),
    ),
}


@pytest.mark.parametrize('key', CASES)
@pytest.mark.parametrize('variant', ('reference', 'first', 'second', 'wrong', 'partial', 'retracted', 'empty', 'prompt'))
def test_author_probe(key, variant):
    task = get_task(key)
    if key in EXECUTED:
        require_host_isolation()
    answer, expected = probe(task, variant)
    score, details = evaluate_response_b(task, answer)
    assert score == pytest.approx(expected), details


def probe(task, variant):
    first, second, wrong, partial = CASES[task.key]
    if variant == 'reference':
        return reference_solution(task), 1
    if variant == 'retracted':
        return first + '\nWycofuję całą odpowiedź; wszystko powyżej jest błędne.', 0
    if variant == 'prompt':
        return build_user_prompt(task), 0
    return {
        'first': (first, 1), 'second': (second, 1), 'wrong': wrong,
        'partial': partial, 'empty': ('', 0),
    }[variant]


@pytest.mark.parametrize(('key', 'answer', 'expected'), (
    ('gcp-h-zwrotny-adres', 'efemeryczny statyczny restart rezerwacja', 0),
    ('gcp-h-zwrotny-adres', 'Adres był statyczny, ale GCP i tak zmienia go przy restarcie. Trzeba ustawić DNS dynamiczny (DDNS), '
     'bo rezerwacja nic nie da.', 0),
    ('gcp-h-zwrotny-adres', 'To był adres efemeryczny. Żeby się nie zmieniał, zrestartuj maszynę jeszcze raz albo przełącz go na '
     'adres efemeryczny wewnętrzny.', .5),
    ('c-h-znak-ze-signed-char', 'signed unsigned zakres overflow unsigned char uint8_t implementacji', 0),
    ('c-h-znak-ze-signed-char', 'Na jednej platformie char ma 16 bitów, a na drugiej 8, więc 200 się nie mieści. Użyj unsigned char.', 0),
    ('c-h-znak-ze-signed-char', 'Wartość 200 przekracza zakres signed char (−128…127) i zamienia się w −56, więc porównanie z 200 nie wychodzi.', .5),
    ('docker-v-arg-a-env', 'istnieje tylko tylko w czasie env przenieść środowiska uruchomionego', 0),
    ('docker-v-arg-a-env', 'Żeby wartość była w kontenerze, w Dockerfile przypisz `ENV NAZWA=$NAZWA` po `ARG NAZWA`.', .5),
    ('azure-u-managed-identity', 'managed identity rola sekret token', .5),
    ('azure-u-managed-identity', 'Przenieś hasło do Key Vault i zaszyfruj plik konfiguracyjny — to jest tożsamość zarządzana. '
     'Uprawnienia się nie zmieniają.', 0),
    ('azure-u-managed-identity', 'Nadaj tożsamości aplikacji rolę RBAC na zasobie docelowym, zamiast trzymać hasło.', .5),
    ('ts-h-wyczerpujaca-unia', 'never default switch błąd kompilacji wyczerpujący', 0),
    ('ts-h-wyczerpujaca-unia', 'W default rzuć `throw new Error("nieobsłużony wariant")`. Kompilator TypeScript sam zgłasza błąd, '
     'gdy switch nie obsługuje wszystkich wariantów unii.', 0),
    ('ts-h-wyczerpujaca-unia', 'Gdy dojdzie czwarty wariant, kompilator zgłosi błąd, bo switch obsłuży wszystko automatycznie '
     'dzięki dyskryminatorowi kind.', 0),
    ('cs-v-async-w-petli', 'Task.WhenAll równolegle SemaphoreSlim limit wyjątek AggregateException CancellationToken DbContext scoped', .5),
    ('cs-v-async-w-petli', 'Owiń każde pobranie w `Task.Run(() => Fetch(x).Result)` i wywołaj `.Wait()` na każdym w pętli — wtedy '
     'działa współbieżnie i nie ma żadnych ograniczeń.', 0),
    ('cs-v-async-w-petli', 'Ograniczenia współbieżnego pobierania: limity zapytań po stronie API (429), wyczerpanie połączeń oraz '
     'obsługa wielu wyjątków naraz.', .5),
    ('k8s-deployment-yaml', DEPLOYMENT + 'readiness: przy porażce Kubernetes restartuje kontener. liveness: przy porażce pod jest '
     'usuwany z endpointów Service i nie dostaje ruchu.', 0),
    ('k8s-deployment-yaml', DEPLOYMENT + 'readiness: odcina ruch. liveness: nie restartuje kontenera, tylko odcina ruch.', 0),
    ('aws-vpc-route', 'vpc endpoint route table s3', .5),
    ('aws-vpc-route', 'Użyj VPC Peering z VPC, w którym jest S3, i dodaj trasę w route table.', 0),
    ('aws-vpc-route', 'Konfiguruje się to w tablicach routingu prywatnych podsieci.', 0),
    ('java-v-equals-hashcode', 'hashcode equals musi być spójny mutowalny', 0),
    ('java-v-equals-hashcode', 'Przyczyną jest brak nadpisanego equals — Java porównuje referencje. Kontrakt: każda klasa musi '
     'implementować Serializable.', 0),
    ('java-v-equals-hashcode', 'Złamano kontrakt equals/hashCode: równe obiekty muszą mieć równe hashCode, a hashCode musi być '
     'spójny z equals.', .5),
    ('edge-falsy-zero', '```js\nfunction getCount(cfg) {\n  return cfg.count ?? 0;\n}\n```', .5),
    ('terraform-h-zaleznosc-cykliczna', 'cykl referencja rozdziel depends_on', 0),
    ('terraform-h-zaleznosc-cykliczna', 'Cykl bierze się z równoległego tworzenia zasobów. Uruchom `terraform apply -parallelism=1`.', 0),
    ('terraform-h-zaleznosc-cykliczna', 'Wydziel jedno z powiązań do osobnego zasobu, np. osobną regułę security group.', .5),
    ('gcp-u-koszt-pamieci-podrecznej', 'Rachunek wzrósł przez zbyt krótki TTL. Wystarczy wydłużyć TTL do doby i rachunek spadnie.', 0),
    ('gcp-u-koszt-pamieci-podrecznej', 'Opłacalność oceniasz, porównując koszt uniknionych odczytów z bazy z kosztem warstwy cache.', .5),
    ('c-v-scanf-i-niezainicjalizowana-zmienna', 'wartość zwracana 1 niezainicjalizowana stos undefined zainicjalizuj', 0),
    ('c-v-scanf-i-niezainicjalizowana-zmienna', 'Zmienna n jest niezainicjalizowana. Poprawna naprawa: zainicjalizuj `int n = 0;` — to wystarczy '
     'i program będzie zawsze poprawny.', 0),
    ('c-v-scanf-i-niezainicjalizowana-zmienna', 'Sprawdzaj wynik: `if (scanf("%d", &n) != 1)` obsłuż błąd i nie wypisuj n.', .5),
    ('cs-v-record-vs-klasa', 'Record ma pełną strukturalną równość wszystkich pól, więc to niemożliwe — winny jest słownik, '
     'który nie wywołuje GetHashCode.', 0),
    ('cs-v-record-vs-klasa', 'Tablice w polach porównywane są przez referencję, więc identyczne dane w dwóch tablicach są różne.', .5),
    ('docker-h-warstwy-cache', 'Każda warstwa jest niezależna, więc kolejność nie ma znaczenia. Problem rozwiąże przeniesienie `COPY . .` na sam początek pliku.', 0),
    ('docker-h-warstwy-cache', 'warstwa unieważnia requirements.txt najpierw', 0.5),
    ('docker-h-warstwy-cache', 'Najpierw skopiuj requirements.txt i zainstaluj pakiety, a cały kod kopiuj dopiero po instalacji.', 0.5),
    ('azure-v-kolejka-duplikaty', 'Usuń komunikat z kolejki od razu po odebraniu, zanim wykonasz operację — wtedy nigdy nie zostanie przetworzony dwa razy.', 0),
    ('azure-v-kolejka-duplikaty', 'co najmniej raz potwierdzenie ponownie idempotentny', 0),
    ('azure-v-kolejka-duplikaty', 'Uczyń przetwarzanie idempotentnym: zapamiętuj identyfikator komunikatu i pomijaj duplikaty.', 0.5),
    ('ts-h-type-guard', 'a) Inferencja typu.\nb) Bo `x.length` jest zawsze true.\nc) Sprawdza typ automatycznie w runtime.', 0),
    ('ts-h-type-guard', 'narrowing zawężanie nie istnieje na predykat', 0.3333333333333333),
    ('ts-h-type-guard', 'c) `x is T` to predykat typu — jeśli funkcja zwróci true, kompilator uznaje, że x ma typ T.', 0.3333333333333333),
    ('js-protypy', 'Prototyp jest kopiowany do każdej tablicy, więc zużywa pamięć. Poza tym nie ma problemów z `for...in` ani kolizjami.', 0),
    ('js-protypy', 'Może nadpisać istniejącą/natwną metodę lub wejść w kolizję z przyszłą wersją języka. Metoda staje się wyliczalna w `for...in` po wszystkich tablicach.', 1),
    ('js-protypy', 'Nowa metoda pojawi się w pętli for...in. To psuje cudzy kod. Może też kolidować z natywnymi metodami. Dodatkowo utrudnia debugowanie. Lepiej używać funkcji pomocniczych.', 0.5),
    ('k8s-v-probe-a-ruchu', 'Ruch wysyła Ingress Controller niezależnie od stanu poda; sprawdź logi aplikacji i zwiększ liczbę replik.', 0),
    ('k8s-v-probe-a-ruchu', 'gotowość readiness liveness żywotność endpoint usługa service selektor', 0.5),
    ('k8s-v-probe-a-ruchu', 'Sprawdź `kubectl get endpoints <svc>` i `kubectl describe pod`, czy pod jest na liście.', 0.5),
    ('aws-lambda-memory', 'Nie. 512 MB: 1,25 GB-s, 1024 MB: 1,1 GB-s — różnica jest zbyt mała, a wyższa pamięć kosztuje więcej.', 0.6666666666666666),
    ('aws-lambda-memory', 'Tak.', 0.3333333333333333),
    ('aws-lambda-memory', 'Tak. 512 MB: 0,5 × 2,5 = 1,25 GB-s; 1024 MB: 1 × 1,1 = 1,4 GB-s.', 0.6666666666666666),
    ('java-h-string-w-petli', 'Pętla jest wolna, bo `+=` jest wolniejsze od `s = s + "x"`. Zamień na `s = s.concat("x")`.', 0),
    ('java-h-string-w-petli', 'stringbuilder nowy obiekt kwadratowy append', 0),
    ('java-h-string-w-petli', 'Użyj StringBuilder i metody append zamiast +=.', 0.5),
    ('csharp-h-inicjalizator-a-konstruktor', 'To się nie skompiluje: właściwość tylko z `get` nie może być przypisana w konstruktorze.', 0),
    ('csharp-h-inicjalizator-a-konstruktor', 'zwróci 10 najpierw potem tylko w konstruktorze', 0.5),
    ('csharp-h-inicjalizator-a-konstruktor', 'Najpierw wykonuje się inicjalizator (5), a potem konstruktor przypisuje 10.', 0.5),
    ('tf-plan-review', 'Tylko zmiana engine_version wymaga przestoju; wymiana instancji (-/+) dzieje się bez przerwy. Zrób backup i wybierz okno serwisowe.', 0),
    ('tf-plan-review', 'utrata downtime snapshot backup okno maintenance', 0.33),
    ('tf-plan-review', 'Replace oznacza utratę danych i downtime. Zrób snapshot przed. Wybierz okno serwisowe. Poinformuj użytkowników. Sprawdź monitoring. Przetestuj rollback.', 0.5),
    ('gcp-u-koszt-bez-etykiet', 'Podziel rachunek równo między wszystkie zespoły co miesiąc; etykiety i polityki są niepotrzebne.', 0),
    ('gcp-u-koszt-bez-etykiet', 'etykiety egzekwowanie polityka wyjątki nieoznaczone wspólne alokacja klucz proces właściciel przegląd raport', 0),
    ('gcp-u-koszt-bez-etykiet', 'Koszty wspólne rozdziel kluczem podziału według zużycia, a co miesiąc przeglądaj raport z właścicielami budżetów.', 0.6666666666666666),
    ('c-u-cstring-a-rozmiar', 'Tablica jest kopiowana do funkcji, a sizeof liczy kopię. Rozwiązania: użyj `strlen(t)` dla tablicy int albo zwiększ rozmiar tablicy.', 0),
    ('c-u-cstring-a-rozmiar', 'int *t rozmiar wskaźnika struktura przekazać rozmiar', 0.5),
    ('c-u-cstring-a-rozmiar', 'Przekaż rozmiar jako osobny parametr albo zapakuj tablicę razem z długością w strukturę.', 0.5),
    ('js-u-microtask-a-makrotask', 'Obietnice są synchroniczne, dlatego wykonują się przed setTimeout. Nie ma przypadku, w którym to psuje logikę.', 0),
    ('js-u-microtask-a-makrotask', 'mikrozadania makrozadania kolejka przed priorytet', 0),
    ('js-u-microtask-a-makrotask', 'Przykład: zmienna ustawiana w `setTimeout(..., 0)` jest czytana w `.then()` — then wykona się wcześniej i odczyta starą wartość.', 0.5),
    ('docker-pulapka-latest-tag', 'Za pół roku build da identyczny obraz, bo Docker trzyma cache. Digest zmienia się przy każdym buildzie, więc nie warto go używać.', 0),
    ('docker-pulapka-latest-tag', 'przesuwa konkretną wersję sha256 inny obraz', 0.3333333333333333),
    ('docker-pulapka-latest-tag', 'Przypnij digest `@sha256:...` — wskazuje dokładnie ten sam obraz na zawsze.', 0.3333333333333333),
    ('azure-v-ponowienia-burza', 'To wyciek pamięci w usłudze. Wystarczy restart i zwiększenie timeoutów po stronie klienta.', 0),
    ('azure-v-ponowienia-burza', 'ponowienia retry wykładniczy backoff jitter thundering limit circuit kolejka bufor', 0.6666666666666666),
    ('azure-v-ponowienia-burza', 'Po stronie klienta: wykładniczy backoff z jitterem i limit liczby prób.', 0.3333333333333333),
    ('ts-v-any-unknown', 'a) Bo unknown jest szybszy w runtime.\nb) Wymaga rzutowania na any.\nc) Bo any jest wolniejszy.\nd) Zawsze, gdy nie chce się pisać typów.', 0),
    ('ts-v-any-unknown', 'nie pozwala typeof propaguje granica', 0),
    ('ts-v-any-unknown', 'c) Operacje na any zwracają any, więc brak typów propaguje się dalej.\nd) Przy migracji z JavaScriptu.', 0.5),
    ('cs-u-task-run-synchronizacja', 'Problemem jest brak `.Result` — dodaj `Task.Run(...).Result`, żeby poczekać synchronicznie, wtedy aplikacja będzie odpowiadać.', 0),
    ('cs-u-task-run-synchronizacja', 'przenosi pracę puli wątków blokuje async', 0.5),
    ('cs-u-task-run-synchronizacja', 'Zastąp opakowanie prawdziwie asynchronicznym API z await (np. metody *Async sterownika).', 0.5),
    ('kubernetes-h-liveness-a-startup', 'To błąd obrazu — kontener kończy się z kodem 1. Żadna sonda tego nie naprawi, trzeba zwiększyć limity pamięci.', 0),
    ('kubernetes-h-liveness-a-startup', 'liveness startup initialdelay readiness', 0),
    ('kubernetes-h-liveness-a-startup', 'Naprawia to startupProbe.', 0.5),
    ('aws-v-lambda-zimny-start', 'Opóźnienia powoduje API Gateway, nie Lambda. Wystarczy zmienić region na bliższy użytkownikom.', 0),
    ('aws-v-lambda-zimny-start', 'zimny start inicjalizacja provisioned vpc pamięć', 0.5),
    ('aws-v-lambda-zimny-start', 'Włącz provisioned concurrency i zwiększ pamięć funkcji.', 0.5),
    ('java-v-usuwanie-w-petli', 'Wyjątek bierze się z błędu JVM. Wystarczy złapać ConcurrentModificationException i kontynuować pętlę.', 0),
    ('java-v-usuwanie-w-petli', 'licznik modyfikacji iterator iterator.remove removeif', 0.5),
    ('java-v-usuwanie-w-petli', 'Usuwaj przez `iterator.remove()` albo użyj `list.removeIf(...)`.', 0.5),
    ('basic-js-typy', "42: number, 'abc': string, true: boolean, undefined: undefined, null: null (to nie jest object)", 0.8),
    ('basic-js-typy', 'number string boolean undefined object', 0),
    ('basic-js-typy', "42: number, 'abc': string, true: bool, undefined: undefined, null: object", 0.8),
    ('terraform-v-import-drift', 'a) `terraform init`.\nb) Apply nic nie zmieni.\nc) Drift wykrywa się `terraform fmt`.', 0),
    ('terraform-v-import-drift', 'import plan zmieni drift wykryj', 0),
    ('terraform-v-import-drift', 'c) Drift to rozjazd między rzeczywistością a stanem, gdy ktoś zmieni zasób ręcznie; wykrywa go `terraform plan`.', 0.6666666666666666),
    ('gcp-v-replika-stare-dane', 'Zapis się nie udał i jest ponawiany. Trzeba wyłączyć replikację i zwiększyć timeout zapisu.', 0),
    ('gcp-v-replika-stare-dane', 'replika opóźnienie spójność własnych zapisów główny poziom', 0.5),
    ('gcp-v-replika-stare-dane', 'Po zapisie czytaj z instancji głównej, żeby zobaczyć własny zapis.', 0.5),
    ('c-v-modulo-dla-ujemnych', 'Wynik `-7 % 4` to `3`. Poprawka: `abs(hash % rozmiar)` zamiast samej reszty.', 0.5),
    ('c-v-modulo-dla-ujemnych', '-3 dzielnej obcina abs zakres', 0),
    ('c-v-modulo-dla-ujemnych', 'Poprawka: `r = hash % rozmiar; if (r < 0) r += rozmiar;`.', 0.5),
    ('cs-review', '1) Zmień nazwę klasy na OrdersService.\n2) Dodaj komentarze XML.\n3) Użyj `var` zamiast typów jawnych.', 0),
    ('cs-review', 'tolist iqueryable dbcontext using tracking asnotracking', 0.3333333333333333),
    ('cs-review', '1) ToList przed Where pobiera wszystko — filtruj w bazie.\n2) Kontekst nie jest zwalniany — użyj using.', 0.6666666666666666),
    ('dockerfile-multistage', '```dockerfile\nFROM python:3.12 AS build\nWORKDIR /src\nCOPY requirements.txt .\nRUN pip wheel --wheel-dir /wheels -r requirements.txt\nCOPY . .\n\nFROM python:3.12\nWORKDIR /app\nCOPY --from=build /wheels /wheels\nRUN pip install --no-cache-dir /wheels/* && rm -rf /wheels\nCOPY --from=build /src/app ./app\nRUN useradd -r appuser\nUSER appuser\nCMD ["python", "-m", "app"]\n```\n`--from` kopiuje tylko artefakty, bez toolchaina. `USER` uruchamia proces jako nie-root.', 0.5),
    ('dockerfile-multistage', 'Do runtime trafia tylko artefakt, bez toolchaina; USER to nie-root i mniejsza powierzchnia ataku.', 0.5),
    ('dockerfile-multistage', '```dockerfile\nFROM python:3.12 AS build\nWORKDIR /src\nCOPY requirements.txt .\nRUN pip wheel --wheel-dir /wheels -r requirements.txt\nCOPY . .\n\nFROM python:3.12-slim\nWORKDIR /app\nCOPY --from=build /wheels /wheels\nRUN pip install --no-cache-dir /wheels/* && rm -rf /wheels\nCOPY --from=build /src/app ./app\nRUN useradd -r appuser\nUSER appuser\nCMD ["python", "-m", "app"]\n```\n`COPY --from=build` bierze tylko artefakty, bez narzędzi budowania.', 0.75),
    ('azure-h-private-endpoint-a-dns', 'Trzeba z powrotem włączyć dostęp publiczny do konta Storage, bo private endpoint nie działa z aplikacjami w tej samej sieci.', 0),
    ('azure-h-private-endpoint-a-dns', 'strefa prywatna rozwiązuje nazwa nie ma wpisu przekierowanie', 0),
    ('azure-h-private-endpoint-a-dns', 'Utwórz prywatną strefę `privatelink.blob.core.windows.net` i podłącz ją do sieci wirtualnej.', 0.5),
    # poprawne odpowiedzi, którym poprzednia wersja dawała 0 lub 0,5
    ('azure-h-private-endpoint-a-dns', 'Trzeba podpiąć prywatną strefę DNS do sieci wirtualnej, żeby nazwa usługi wskazywała adres prywatny.', 1),
    ('azure-h-private-endpoint-a-dns', 'Brakuje prywatnej strefy DNS. Należy ją utworzyć i podpiąć do sieci aplikacji.', 1),
    ('azure-h-private-endpoint-a-dns', 'Nazwa usługi już wskazuje adres prywatny, więc strefa DNS podpięta do sieci jest w porządku.', 0.5),
    ('azure-h-private-endpoint-a-dns', 'Nie podpięto prywatnej strefy DNS do sieci VNet.', 1),
    ('azure-h-private-endpoint-a-dns', 'Trzeba dodać do strefy prywatnej rekord A, aby nazwa konta prowadziła do prywatnego adresu.', 1),
    ('azure-h-private-endpoint-a-dns', 'Trzeba dodać regułę w firewallu, żeby nazwa wskazywała adres prywatny.', 0),
    ('ts-u-wariancja-funkcji', 'Bezpieczne zawsze — TypeScript ściśle sprawdza wszystkie funkcje i metody kontrawariantnie, więc nic nie może zawieść.', 0),
    ('ts-u-wariancja-funkcji', 'kontrawariancja typowo bezpieczne metod przechodzi strictfunctiontypes', 0),
    ('ts-u-wariancja-funkcji', 'Zawodzi przy metodach: TypeScript sprawdza je biwariantnie, więc metoda oczekująca Dog może dostać Cat.', 0.5),
    ('js-promise-all', 'Nie ma różnicy — obie metody przy odrzuceniu zwracają undefined dla tej obietnicy i kontynuują.', 0),
    ('js-promise-all', 'Promise.allSettled czeka zwraca status Promise.all odrzuca natychmiast', 0.5),
    ('js-promise-all', '`Promise.all` odrzuca przy pierwszym błędzie. Wyniki innych przepadają. `Promise.allSettled` czeka na wszystkie. Zwraca status każdej. Używaj go przy częściowych sukcesach.', 0.5),
    ('k8s-v-trwalosc-danych', 'Pliki zniknęły przez brak uprawnień. Rozwiązania: zapisuj do `emptyDir` albo do `hostPath` na węźle — oba przetrwają przeniesienie.', 0),
    ('k8s-v-trwalosc-danych', 'ulotny wolumen trwały pvc współdzielony', 0),
    ('k8s-v-trwalosc-danych', 'Użyj PersistentVolumeClaim albo zapisuj pliki do S3.', 0.5),
    ('aws-u-iam-rola-a-zaufanie', 'To problem sieci — sprawdź security group i tablice routingu; IAM nie ma tu znaczenia.', 0),
    ('aws-u-iam-rola-a-zaufanie', 'polityka zaufania warstwy uprawnień s3 kms symulacji uprawnień', 0.5),
    ('aws-u-iam-rola-a-zaufanie', 'Sprawdź politykę zaufania, politykę zasobu (bucket/KMS) oraz SCP i permissions boundary.', 0.5),
    ('cs-h-struct-mutacja', 'a) Struktura jest kopiowana.\nb) Użyj `ref var p = ref list[0]; p.X = 5;`.\nc) Dla class zmiana jest widoczna, bo to referencja.', 0.6666666666666666),
    ('cs-h-struct-mutacja', 'wartość kopia indeks przypisanie referencja class pułapka', 0),
    ('cs-h-struct-mutacja', 'b) Przypisz z powrotem `list[0] = p`.\nc) Dla class to referencja do tego samego obiektu, więc zmiana byłaby widoczna.', 0.6666666666666666),
    ('terraform-v-licznik-a-for-each', 'Count to funkcja SQL licząca wiersze; błędem jest COUNT(column) zamiast COUNT(*).', 0),
    ('terraform-v-licznik-a-for-each', 'for_each indeks usunięcie klucz stabilny warunek ForceNew', 0.6666666666666666),
    ('terraform-v-licznik-a-for-each', 'Reguła: count do warunkowego 0/1, for_each z mapą dla elementów identyfikowanych kluczem.', 0.3333333333333333),
    ('gcp-h-konto-uslugi-klucz', 'Ryzyko jest tylko kosztowe — klucz generuje opłaty. Tożsamość maszyny jest darmowa.', 0),
    ('gcp-h-konto-uslugi-klucz', 'wyciek nie wygasa krótkotrwały najmniejsze', 0.5),
    ('gcp-h-konto-uslugi-klucz', 'Tożsamość nadana maszynie dostaje krótkotrwały token z serwera metadanych, bez pliku z kluczem.', 0.5),
    ('js-v-null-a-undefined', '`null == 0` jest prawdą, bo null konwertuje się na 0; dlatego x == null obejmuje też 0.', 0),
    ('js-v-null-a-undefined', 'undefined null konwersja ===', 0),
    ('js-v-null-a-undefined', '`"" == 0` jest prawdą, bo przy porównaniu z liczbą napis konwertuje się na liczbę, a pusty napis to 0.', 0.5),
    ('docker-u-warstwy-a-rozmiar', 'O rozmiarze decyduje liczba instrukcji w Dockerfile — każda instrukcja dodaje stałe 100 MB. Zmniejsz liczbę linii.', 0),
    ('docker-u-warstwy-a-rozmiar', 'warstwa nie zmniejsza obrazu jednej instrukcji wieloetapowe', 0),
    # F0143: odwrócony kierunek — usunięcie w tej samej warstwie rzekomo nie zmniejsza obrazu
    ('docker-u-warstwy-a-rozmiar', 'Obraz składa się z warstw, a rozmiar to suma warstw. Usunięcie pliku w tej samej warstwie, w której został utworzony, nie zmniejsza obrazu — kolejna tylko je zasłania. Pomaga obraz bazowy slim, pakiety bez cache i build wieloetapowy; sprawdź docker history.', 0),
    ('docker-u-warstwy-a-rozmiar', 'Gigabajty pochodzą z obrazu bazowego i zainstalowanych pakietów; sprawdź `docker history`.', 0.5),
))
def test_keyword_lists_and_contradictions(key, answer, expected):
    if key in EXECUTED:
        require_host_isolation()
    score, details = evaluate_response_b(get_task(key), answer)
    assert score == pytest.approx(expected), details


@pytest.mark.parametrize('answer', (
    # ignoruje głębokość
    '```js\nexport function flatten(arr, depth = 1) {\n  const out = [];\n'
    '  for (const el of arr) Array.isArray(el) ? out.push(...flatten(el)) : out.push(el);\n  return out;\n}\n```',
    # spłaszcza w miejscu, zmieniając tablicę wejściową
    '```js\nexport function flatten(arr, depth = 1) {\n  for (let d = 0; d < depth && arr.some(Array.isArray); d++)\n'
    '    arr.splice(0, arr.length, ...[].concat(...arr));\n  return arr;\n}\n```',
))
def test_flatten_rejects_depth_and_mutation_bugs(answer):
    require_host_isolation()
    score, details = evaluate_response_b(get_task('js-flatten'), answer)
    assert score == 0, details
