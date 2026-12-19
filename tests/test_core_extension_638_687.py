"""Karty 638–687: próby na publicznej ścieżce oceny kanału B."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


EXECUTED = {'js-debounce', 'js-closure'}

DEBOUNCE_THIS = '''```js
export function debounce(fn, ms) {
  let id;
  return function (...args) {
    clearTimeout(id);
    id = setTimeout(() => fn.apply(this, args), ms);
  };
}
```'''

DEBOUNCE_DATE_NOW = '''```js
export function debounce(fn, ms) {
  let last = 0, timer = null, lastArgs;
  const tick = () => {
    const left = last + ms - Date.now();
    if (left > 0) { timer = setTimeout(tick, left); return; }
    timer = null;
    fn(...lastArgs);
  };
  return (...args) => {
    last = Date.now();
    lastArgs = args;
    if (!timer) timer = setTimeout(tick, ms);
  };
}
```'''

# Warianty poprawne, odpowiedź błędna i przypadek częściowy.
CASES = {
    'gcp-v-prywatne-polaczenie': (
        'Pierwsze wymaganie to ruch wychodzący do internetu bez publicznego IP: pakiety pobierzesz przez Cloud NAT dla podsieci — '
        'NAT tłumaczy adresy prywatne na swój adres publiczny, a z internetu nie da się zainicjować połączenia do instancji. '
        'Drugie wymaganie to dostęp do usług bez internetu: Private Google Access albo Private Service Connect, ruch zostaje w sieci '
        'Google. Oba mechanizmy działają jednocześnie: NAT dla internetu, prywatny dostęp dla usług.',
        '**Internet:** prywatna podsieć + NAT Gateway — tylko połączenia wychodzące, instancje dalej bez publicznego adresu.\n'
        '**Usługi:** VPC endpoint (PrivateLink) — ruch do usługi idzie siecią dostawcy, a nie przez internet. Jedno nie wyklucza drugiego.',
        ('Nadaj instancjom publiczne adresy IP i ogranicz ruch firewallem — wtedy pobiorą pakiety, a do usług zewnętrznych połączą się '
         'bezpośrednio przez internet.', 0),
        ('Do pobierania pakietów użyj Cloud NAT: instancje wychodzą do internetu przez NAT, nie mając publicznych adresów.', .5),
    ),
    'android-pulapka-ui-watku': (
        'Wątek główny (UI) rysuje interfejs i obsługuje zdarzenia; blokujące wywołanie sieciowe zamraża go, a po kilku sekundach system '
        'zgłasza ANR, dlatego Android rzuca NetworkOnMainThreadException.\n'
        '1) Korutyny: `viewModelScope.launch { val d = withContext(Dispatchers.IO) { api.fetch() }; textView.text = d }` — pobranie na '
        'Dispatchers.IO, po powrocie z withContext jesteśmy znów na wątku głównym.\n'
        '2) ExecutorService + Handler: `executor.execute { val d = fetch(); handler.post { show(d) } }`, gdzie '
        '`Handler(Looper.getMainLooper())` przekazuje wynik do wątku UI.',
        'Main thread odpowiada za rysowanie i reakcję na dotyk — jeśli czeka na sieć, aplikacja przestaje odpowiadać (ANR).\n'
        '- **RxJava:** `api.load().subscribeOn(Schedulers.io()).observeOn(AndroidSchedulers.mainThread()).subscribe(::render)`.\n'
        '- **Wątek w tle + runOnUiThread:** `Thread { val d = fetch(); runOnUiThread { render(d) } }.start()`.',
        ('To zabezpieczenie jest zbędne: wystarczy `StrictMode.setThreadPolicy(ThreadPolicy.Builder().permitAll().build())` '
         'i wykonać zapytanie na wątku głównym.', 0),
        ('Wątek główny rysuje UI, więc blokujące I/O go zamraża i kończy się ANR. Użyj korutyn: '
         '`lifecycleScope.launch { val d = withContext(Dispatchers.IO) { fetch() }; show(d) }`.', .5),
    ),
    'js-debounce': (
        DEBOUNCE_THIS,
        DEBOUNCE_DATE_NOW,
        ('```js\nexport function debounce(fn, ms) {\n  let ready = true;\n  return (...args) => {\n    if (!ready) return;\n'
         '    ready = false;\n    fn(...args);\n    setTimeout(() => { ready = true; }, ms);\n  };\n}\n```', 0),
        ('```js\nlet timer;\nexport function debounce(fn, ms) {\n  return (...args) => {\n    clearTimeout(timer);\n'
         '    timer = setTimeout(() => fn(...args), ms);\n  };\n}\n```', 0),
    ),
    'docker-h-zdrowie-kontenera': (
        'Najczęściej zawodzi sama sonda HEALTHCHECK, a nie aplikacja: w obrazie slim nie ma `curl`, sonda pyta zły port lub ścieżkę '
        'albo `--start-period`/`--timeout` są krótsze niż rozruch. Sonda działa wewnątrz kontenera, więc musi użyć portu kontenera. '
        'Poprawka: sprawdź `docker inspect --format "{{json .State.Health}}"`, użyj narzędzia obecnego w obrazie lub doinstaluj '
        'curl, popraw adres i wydłuż start-period.',
        '**Przyczyna:** polecenie healthcheck kończy się kodem ≠ 0 — np. `curl` nie istnieje w obrazie albo sonda odpytuje '
        '`localhost:80`, a aplikacja słucha na 8080.\n**Poprawka:** ustaw właściwy endpoint (`/health` na porcie aplikacji) i '
        'zainstaluj `curl` albo użyj `wget` obecnego w obrazie.',
        ('Status unhealthy oznacza, że aplikacja się wywróciła i Docker ją restartuje. Zwiększ limit pamięci kontenera '
         'i zrestartuj usługę.', 0),
        ('Najczęściej zawodzi samo polecenie HEALTHCHECK, np. w obrazie brakuje `curl`, więc sonda zawsze zwraca błąd.', .5),
    ),
    'azure-u-migracja-hybrydowa': (
        'Architektura: sieć łącząca serwerownię z chmurą przez VPN site-to-site albo ExpressRoute oraz wspólna tożsamość '
        '(Entra ID synchronizowany z lokalnym AD, jednokrotne logowanie). Najgroźniejsze konsekwencje: wywołania między '
        'środowiskami przez łącze dostają opóźnienie, więc gadatliwe usługi zwalniają; dane w dwóch miejscach wymagają '
        'replikacji i decyzji o spójności, a zapis w obie strony grozi konfliktami; DNS musi rozwiązywać nazwy tam, gdzie '
        'zasób faktycznie mieszka.',
        '1. **Łączność:** redundantny tunel IPsec VPN, docelowo łącze dedykowane (ExpressRoute).\n'
        '2. **Tożsamość:** jeden katalog — AD synchronizowany do chmury (Entra Connect) + SSO.\n'
        'Ryzyka: latency i chatty API między on-prem a chmurą; niespójność danych i konflikty zapisu przy replikacji; '
        'koszt ruchu wychodzącego.',
        ('Najlepiej przenieść wszystko jednym ruchem w weekend (big bang) — wtedy nie trzeba łączyć środowisk, a ryzyk '
         'praktycznie nie ma, bo chmura jest szybsza.', 0),
        ('Połącz serwerownię z chmurą przez VPN albo ExpressRoute i wspólny katalog tożsamości z synchronizacją.', 2 / 3),
    ),
    'androidsdk-h-build-wolny': (
        'Najpierw zmierz: `./gradlew assembleDebug --scan` albo Build Analyzer w Android Studio pokaże, które zadania zajmują najwięcej '
        'czasu. Mechanizmy: build cache i configuration cache (`org.gradle.caching=true`, `org.gradle.configuration-cache=true`), '
        'równoległe wykonanie (`org.gradle.parallel=true`), daemon Gradle z większym heapem (`org.gradle.jvmargs=-Xmx4g`), kompilacja '
        'inkrementalna — zamiana kapt na KSP.',
        '**Co sprawdzić:** profil budowania (`--profile`) — które taski dominują i czy nie wykonują się za każdym razem.\n'
        '**Mechanizmy:** modularyzacja projektu (zmiana w jednym module nie przebudowuje reszty), ograniczenie liczby wariantów '
        '(flavors) w debug, zdalny cache budowania na CI.',
        ('Po prostu uruchamiaj `./gradlew clean build` przed każdym budowaniem i wyłącz daemon Gradle — wtedy czas będzie stabilny.', 0),
        ('Uruchom build scan (`--scan`) i sprawdź, które zadania trwają najdłużej.', .5),
    ),
    'asp-ef-migration': (
        '1) Model: `public class Invoice { public int Id { get; set; } public int CustomerId { get; set; } public Customer Customer '
        '{ get; set; } = null!; }`, a w `Customer` kolekcja `public List<Invoice> Invoices { get; set; } = new();`; w '
        '`AppDbContext : DbContext` dodaj `public DbSet<Invoice> Invoices => Set<Invoice>();`.\n'
        '2) Relacja: `modelBuilder.Entity<Invoice>().HasOne(i => i.Customer).WithMany(c => c.Invoices).HasForeignKey(i => i.CustomerId);`\n'
        '3) `dotnet ef migrations add AddInvoices`\n4) `dotnet ef database update`',
        '**Model** — klasa `Invoice` z `CustomerId` i nawigacją `Customer`, w `Customer` kolekcja `ICollection<Invoice> Invoices`; '
        'w kontekście (`DbContext`) `DbSet<Invoice> Invoices`.\n'
        '**Relacja** — `class CustomerConfig : IEntityTypeConfiguration<Customer> { public void Configure(EntityTypeBuilder<Customer> b) '
        '=> b.HasMany(c => c.Invoices).WithOne(i => i.Customer).HasForeignKey(i => i.CustomerId); }`\n'
        '**Migracja** — `dotnet ef migrations add Invoice`\n**Baza** — `dotnet ef database update`',
        ('1) Klasy Customer i Invoice, Invoice ma CustomerId. DbSet<Invoice> w DbContext. 2) '
         '`modelBuilder.Entity<Invoice>().HasMany(i => i.Customers).WithOne(c => c.Invoice);` 3) `dotnet ef migrations add AddInvoice` '
         '4) `dotnet ef database update`', .5),
        ('3) `dotnet ef migrations add AddInvoice`\n4) `dotnet ef database update`', .5),
    ),
    'k8s-u-wielosrodowiskowa-konfiguracja': (
        'Struktura: jedno repozytorium Git z katalogiem `base/` (wspólne manifesty) i cienkimi nakładkami Kustomize `overlays/dev`, '
        '`overlays/staging`, `overlays/prod`, które zawierają tylko różnice (repliki, obraz, limity). Zmiany przez pull request, a '
        'Argo CD synchronizuje klaster z repozytorium. Trudne: ręczne zmiany `kubectl edit` na klastrze powodują dryf, którego '
        'repozytorium nie widzi; nakładki puchną od wyjątków; sekrety nie mogą leżeć jawnie w repo — trzeba je szyfrować (SOPS).',
        'Helm: jeden chart jako wspólny szablon + pliki `values-dev.yaml`, `values-staging.yaml`, `values-prod.yaml` z różnicami. '
        'Wszystko wersjonowane w Git z przeglądem zmian i promocją wersji dev → staging → prod.\n'
        'Trudności: scalenie trzech rozjechanych kopii do jednego chartu; utrzymanie zgodności wersji obrazów między środowiskami.',
        ('Najprościej trzymać trzy niezależne katalogi z pełnymi kopiami manifestów i co tydzień ręcznie porównywać je diffem; '
         'zmiany wprowadzać bezpośrednio na klastrze przez `kubectl edit`.', 0),
        ('Zrób wspólną bazę manifestów i nakładki Kustomize z różnicami per środowisko.', 1 / 3),
    ),
    'aws-h-s3-vs-ebs': (
        'Wolumen EBS istnieje w jednej strefie dostępności i zwykle jest podłączony do jednej instancji; nawet Multi-Attach (io1/io2) '
        'działa tylko w obrębie tej samej strefy, więc instancji w trzech strefach nie podłączysz. Rozwiązanie: Amazon EFS — '
        'współdzielony system plików NFS montowany jednocześnie w wielu strefach; dla plików tylko do odczytu wystarczy S3.',
        'EBS to dysk blokowy przypisany do jednej AZ, a instancje są w trzech różnych AZ — nie da się go zamontować we wszystkich. '
        'Pliki aplikacji trzymaj w S3 i pobieraj przy starcie (albo wbuduj je w AMI).',
        ('To zadziała, jeśli włączysz EBS Multi-Attach — pozwala podłączyć ten sam wolumen do instancji w wielu strefach dostępności.', 0),
        ('Użyj EFS, który można zamontować na wszystkich trzech instancjach.', .5),
    ),
    'vb-procedury-zdarzenia': (
        'Deklarujesz pole z modyfikatorem: `Private WithEvents btnZapisz As Button` — WithEvents sprawia, że kompilator może '
        'automatycznie podłączać metody do zdarzeń tego pola. Przy metodzie dodajesz klauzulę: `Private Sub btnZapisz_Click(sender As '
        'Object, e As EventArgs) Handles btnZapisz.Click` — Handles wskazuje, które zdarzenie obsługuje metoda. W C# nie ma Handles; '
        'odpowiednikiem jest `btnZapisz.Click += btnZapisz_Click;`.',
        '**WithEvents** (przy deklaracji pola `Dim WithEvents b As Button`) — pole może być źródłem zdarzeń obsługiwanych deklaratywnie.\n'
        '**Handles** (przy metodzie `Sub b_Click(...) Handles b.Click`) — podpina tę metodę do zdarzenia Click.\n'
        '**C#:** subskrypcja operatorem `b.Click += B_Click;` (np. w konstruktorze lub w kodzie Designera).',
        ('Metodę oznacz modyfikatorem WithEvents, a pole klauzulą Handles btn.Click. W C# odpowiednikiem jest również słowo '
         'kluczowe Handles.', 0),
        ('`Private WithEvents btn As Button` i `Sub btn_Click(...) Handles btn.Click` — WithEvents przy polu, Handles przy metodzie.', 2 / 3),
    ),
    'js-json-clone': (
        'Bo JSON obsługuje tylko proste typy. Gubi właściwości z wartością `undefined` i funkcje, `Date` zamienia na string, a '
        '`Map`/`Set` na pusty obiekt `{}`; przy cyklu rzuca TypeError. Lepiej: `const kopia = structuredClone(obj);`.',
        '1. `NaN` i `Infinity` stają się `null`.\n2. `BigInt` rzuca wyjątek.\n3. Instancje klas tracą prototyp (zostaje zwykły obiekt).\n'
        'Rozwiązanie: `structuredClone(obj)` — kopiuje Date, Map, Set i cykle (ale nie funkcje).',
        ('JSON.parse(JSON.stringify(obj)) gubi tylko komentarze i kolejność kluczy. Lepiej użyć structuredClone, który dodatkowo '
         'obsługuje undefined, Date i Map.', .25),
        ('Gubi undefined i funkcje, a Date zamienia na string.', .5),
    ),
    'terraform-u-modul-a-stan': (
        'Terraform śledzi zasób po adresie w stanie, a przeniesienie do modułu zmienia adres z `aws_s3_bucket.logs` na '
        '`module.storage.aws_s3_bucket.logs` — dla planu to stary zasób do usunięcia i nowy do utworzenia. Dodaj blok:\n'
        '```hcl\nmoved {\n  from = aws_s3_bucket.logs\n  to   = module.storage.aws_s3_bucket.logs\n}\n```\n'
        'Po tym plan nie pokazuje zniszczenia.',
        'Przyczyna: zmienił się adres zasobu w stanie (doszedł prefiks `module.`). Rozwiązanie: `terraform state mv aws_instance.web '
        'module.app.aws_instance.web` przed `terraform apply` — stan wskaże ten sam obiekt pod nowym adresem.',
        ('Zmień nazwę zasobu w module na dokładnie taką samą jak wcześniej i dodaj `lifecycle { prevent_destroy = true }` — wtedy '
         'Terraform go nie zniszczy.', 0),
        ('Dodaj blok `moved { from = aws_instance.web  to = module.app.aws_instance.web }`.', .5),
    ),
    'aws-h-region-vs-az': (
        'Strefy dostępności leżą w jednym regionie, więc replikacja między nimi chroni tylko przed awarią pojedynczej strefy. Awaria '
        'całego regionu wyłącza wszystkie jego strefy naraz — do tego potrzebna jest replikacja do drugiego regionu (cross-region) z '
        'planem przełączenia.',
        'Błąd w skali: AZ to izolowane centra danych w obrębie tego samego regionu. Multi-AZ to nie multi-region; żeby przetrwać utratę '
        'regionu, dane i usługi muszą być także w innym regionie.',
        ('Rozumowanie jest poprawne — strefy dostępności to osobne regiony AWS, więc replikacja między nimi chroni przed awarią '
         'regionu.', 0),
        ('Strefy dostępności należą do jednego regionu, więc replikacja między nimi nie chroni przed awarią regionu.', .5),
    ),
    'cpp-v-const-i-wskaznik-do-elementu': (
        '`const` na referencji gwarantuje tylko, że funkcja nie zmieni wektora przez tę referencję — nie znaczy, że wektor jest '
        'niezmienny; wywołujący ma zwykły, niestały dostęp. `push_back` może przekroczyć pojemność i wymusić realokację bufora, a wtedy '
        'zapamiętany `&dane[0]` staje się wiszącym wskaźnikiem (niezdefiniowane zachowanie). Kompilator tego nie widzi, bo to kwestia '
        'czasu wykonania.',
        '**Gwarantuje:** brak modyfikacji przez `dane` w tej funkcji (tylko metody const).\n**Nie gwarantuje:** że obiekt nie zmieni '
        'się innymi ścieżkami ani że adresy elementów są stabilne — przy wzroście `std::vector` przenosi elementy do nowej pamięci, '
        'więc stary wskaźnik jest unieważniony (dangling).',
        ('`const` gwarantuje, że wektor nie może się zmienić, więc to błąd kompilatora — powinien odrzucić `push_back`.', 0),
        ('Dodanie elementu może spowodować realokację pamięci wektora i zapisany wskaźnik staje się nieważny.', .5),
    ),
    'js-closure': (
        'Wypisze `3`, `3`, `3`. `var` ma zasięg funkcji, więc wszystkie callbacki widzą jedną wspólną zmienną `i`, która po pętli ma '
        'wartość 3 — a `setTimeout` uruchamia je dopiero po zakończeniu pętli.\n'
        '```js\nfor (let i = 0; i < 3; i++) {\n  setTimeout(() => console.log(i), 0);\n}\n```\nZ `let` każda iteracja ma własne `i`: 0, 1, 2.',
        'Wypisze trzy razy liczbę 3, bo wszystkie funkcje odczytują po zakończeniu pętli tę samą zmienną `i` (var nie tworzy nowej '
        'zmiennej na iterację).\n```js\nfor (let i = 0; i < 3; i++) setTimeout(() => console.log(i), 0);\n```',
        ('Wypisze 0, 1, 2, bo setTimeout zapamiętuje wartość i w chwili wywołania.\n'
         '```js\nfor (let i = 0; i < 3; i++) setTimeout(() => console.log(i), 0);\n```', 1 / 3),
        ('Wypisze 3, 3, 3, bo `var` jest wspólną zmienną dla całej pętli.', .5),
    ),
    'docker-u-multiarch': (
        'a) Binaria w obrazie są skompilowane dla arm64 (ELF aarch64), a jądro serwera x86_64 nie potrafi ich wykonać — zły format '
        'pliku wykonywalnego.\nb) `--platform=linux/amd64` na M3 wymusza emulację QEMU (binfmt), stąd wolność; jeśli w obrazie zostały '
        'warstwy arm64, na serwerze też działa emulacja.\nc) `docker buildx build --platform linux/amd64,linux/arm64 -t repo/app:1.0 '
        '--push .` — powstaje manifest list, a każdy host pobiera natywny wariant.\nd) `docker buildx imagetools inspect repo/app:1.0` '
        "albo `docker image inspect --format '{{.Os}}/{{.Architecture}}' repo/app:1.0`.",
        'a) Niezgodna architektura binariów: obraz arm64 na hoście amd64.\nb) Bo działa przez emulację (QEMU) zamiast natywnie.\n'
        'c) Zbuduj osobno dla amd64 i arm64 (buildx) i połącz w jeden tag poleceniem `docker manifest create repo/app:1.0 '
        'repo/app:amd64 repo/app:arm64`, potem `docker manifest push`.\nd) `docker manifest inspect repo/app:1.0` — pole '
        '`architecture` w `platform`.',
        ('a) Brak uprawnień do wykonania pliku (chmod +x).\nb) Obraz z --platform jest większy, więc wolniej się pobiera.\n'
         'c) Zbuduj dwa obrazy z tagami :arm i :amd i wybieraj tag ręcznie na każdym serwerze.\nd) `docker run --rm repo/app uname -m`.', 0),
        ('a) Obraz zawiera binaria arm64, których procesor x86_64 nie wykona.\nb) Przez emulację QEMU.', .5),
    ),
    'tool-umask': (
        'plik: 0644, katalog: 0755',
        '`plik: 644, katalog: 755` (666 & ~022 = 644 → rw-r--r--, 777 & ~022 = 755 → rwxr-xr-x)',
        ('plik: 755, katalog: 644', 0),
        ('plik: 644, katalog: 777', 0),
    ),
    'windbg-v-symbole-prywatne': (
        'Rozdziel symbole: z kompilacji powstają pełne (prywatne) PDB i okrojone publiczne PDB (np. `/PDBSTRIPPED`). Na zewnątrz — '
        'serwer symboli lub dostawca — trafiają tylko publiczne symbole z nazwami funkcji, które wystarczą do odczytania stosu '
        'wywołań; prywatne, z typami, zmiennymi lokalnymi i numerami linii, zostają w firmie, a pełną analizę zrzutu robi się '
        'wewnętrznie. Traci się dokładność analizy zewnętrznej: bez typów, pól struktur i zmiennych lokalnych głębsze przypadki '
        'wracają do zespołu.',
        'Publiczne symbole na zewnątrz, prywatne wewnątrz firmy. Strata: kto ma tylko publiczne PDB, widzi nazwy funkcji i stos, ale '
        'nie zobaczy wartości zmiennych lokalnych, typów ani linii kodu.',
        ('Udostępnij pełne prywatne PDB wszystkim, bo symbole nie zdradzają żadnych informacji o kodzie; nic się nie traci.', 0),
        ('Na zewnątrz udostępniaj tylko publiczne symbole, a pełne prywatne PDB trzymaj wewnątrz firmy.', .5),
    ),
    'js-moduly': (
        "`export default` to jeden domyślny eksport modułu, importowany bez klamer pod dowolną nazwą: `import Kalkulator from "
        "'./kalk.js'`. `export const` to eksport nazwany — importujesz go w klamrach pod tą samą nazwą: `import { PI } from "
        "'./stale.js'` (zmiana nazwy tylko przez `as`). Default utrudnia refaktor, bo każdy plik może nazwać import inaczej — zmiana "
        "nazwy w module nie przenosi się do importów, a wyszukiwanie po nazwie nie znajdzie wszystkich użyć.",
        'Różnica: default — najwyżej jeden na moduł, nazwa wybierana przy imporcie; named — wiele, nazwa musi się zgadzać.\n'
        "```js\nimport api from './api.js';      // default\nimport { fetchUser } from './api.js'; // named\n```\n"
        'Refaktor: przy default nazwy importów są dowolne i rozjeżdżają się, więc IDE ani grep nie powiążą ich z definicją.',
        ("`export default` wymaga importu w klamrach pod dokładną nazwą: `import { App } from './app.js'`, a `export const` można "
         "importować pod dowolną nazwą: `import X from './x.js'`. Default ułatwia refaktor.", 0),
        ('`export default` importujesz pod dowolną nazwą bez klamer, a `export const` w klamrach pod tą samą nazwą.', 1 / 3),
    ),
    'k8s-svc-typ-clusterip': (
        'ClusterIP — domyślny, wirtualny adres dostępny tylko wewnątrz klastra. NodePort — otwiera ten sam port (30000–32767) na '
        'każdym węźle. LoadBalancer — dostawca chmury tworzy zewnętrzny balanser z publicznym adresem dla tej usługi. Ingress to '
        'obiekt warstwy HTTP: kieruje żądania do różnych usług według hosta i ścieżki i kończy TLS; jeden kontroler Ingress za '
        'jednym balanserem obsługuje wiele usług, więc nie płacisz za osobny LoadBalancer dla każdej.',
        '1. **ClusterIP** – usługa widoczna wyłącznie w klastrze.\n2. **NodePort** – dostęp przez `<IP węzła>:<port>` na każdym węźle.\n'
        '3. **LoadBalancer** – zewnętrzny load balancer (zwykle w chmurze).\n**Ingress** – reguły routingu HTTP(S) po domenie i '
        'ścieżce do wielu Service; wystarcza jedno wejście (jeden balanser przed kontrolerem) zamiast balansera na każdą usługę.',
        ('ClusterIP – port otwarty na każdym węźle. NodePort – zewnętrzny balanser chmury. LoadBalancer – dostęp tylko wewnątrz '
         'klastra. Ingress to rodzaj bazy danych konfiguracji.', 0),
        ('ClusterIP: tylko wewnątrz klastra. NodePort: port na każdym węźle. LoadBalancer: zewnętrzny balanser.', 1 / 3),
    ),
    'msbuild-pulapka-copy': (
        'Przyczyna: `Do not copy` sprawia, że `dane.json` nie trafia do katalogu wyjściowego ani publikacji. W IDE działa, bo katalog '
        'roboczy to katalog projektu, gdzie plik leży; po `dotnet publish` aplikacja szuka go obok exe. Rozwiązanie 1:\n'
        '```xml\n<ItemGroup>\n  <None Update="dane.json">\n    <CopyToOutputDirectory>PreserveNewest</CopyToOutputDirectory>\n'
        '    <CopyToPublishDirectory>PreserveNewest</CopyToPublishDirectory>\n  </None>\n</ItemGroup>\n```\n'
        'Rozwiązanie 2 — zasób osadzony:\n```xml\n<ItemGroup>\n  <EmbeddedResource Include="dane.json" />\n</ItemGroup>\n```\n'
        'i odczyt przez `Assembly.GetManifestResourceStream`.',
        'Plik nie jest kopiowany do wyjścia (Do not copy); Debug z IDE czyta go z katalogu projektu. Naprawa: '
        '`<Content Include="dane.json" CopyToOutputDirectory="Always" CopyToPublishDirectory="Always" />` albo '
        '`<None Include="dane.json" CopyToOutputDirectory="PreserveNewest" />`.',
        ('To błąd Release: publikuj w konfiguracji Debug (`dotnet publish -c Debug`), wtedy plik się znajdzie.', 0),
        ('Plik nie jest kopiowany do katalogu publikacji, bo ma Do not copy; w IDE katalog roboczy to katalog projektu.', 1 / 3),
    ),
    'kt-u-synchronized-a-korutyny': (
        'Bo `synchronized` blokuje wątek, a nie zawiesza korutyny. Na jednym wątku dispatchera działa wiele korutyn — gdy jedna trzyma '
        'blokadę podczas I/O, wątek stoi i wszystkie pozostałe korutyny na nim czekają; na `Dispatchers.Main` zamarza UI, a na małej '
        'puli wątków może dojść do wyczerpania puli albo zakleszczenia.',
        'Korutyny są lekkie właśnie dlatego, że dzielą kilka wątków: zawieszenie zwalnia wątek dla innych. Blokujące I/O pod blokadą '
        'tego nie robi — zajmuje wątek na cały czas operacji, więc setki korutyn przypisanych do tej puli przestają się wykonywać.',
        ('W korutynach to bezpieczne: każda korutyna ma własny wątek, więc blokada zatrzymuje tylko ją; problem wynika wyłącznie z '
         'wolnego dysku.', 0),
        ('Bo blokada i I/O blokują wątek, na którym działa korutyna, zamiast ją zawiesić.', .5),
    ),
    'bash-v-pulapka-cd-w-skrypcie': (
        '`source` (czyli `.`) wykonuje skrypt w bieżącej powłoce, nie w osobnym procesie, więc każdy `cd`, `export` i przypisanie '
        'zmiennej zostaje w sesji. Naprawa: uruchom go jako osobny proces `bash skrypt.sh`, a jeśli musi być ładowany przez source, '
        'zamknij zmiany w podpowłoce `( cd /tmp && ... )` albo w funkcji z `local` i wracaj przez `pushd`/`popd`.',
        'Przyczyna: przy `source` nie powstaje podpowłoka — skrypt modyfikuje Twoją bieżącą sesję. Rozwiązanie: `./skrypt.sh` (z '
        'shebangiem) zamiast `source`; wtedy zmiany katalogu i zmiennych giną razem z procesem potomnym.',
        ('`source` uruchamia skrypt w podpowłoce, a problem robi brak `exit` — dodaj `exit 0` na końcu skryptu, wtedy wszystko się '
         'wyczyści.', 0),
        ('Bo `source` wykonuje skrypt w bieżącej powłoce, więc `cd` i `export` zostają w sesji.', .5),
    ),
    'docker-v-siec-kontenerow': (
        'Każdy kontener ma własny stos sieciowy, więc `localhost` w kontenerze aplikacji oznacza ten sam kontener, a nie bazę. W '
        'compose usługi są w jednej sieci i widzą się po nazwie usługi przez wbudowany DNS: `DB_HOST=db` (nazwa z sekcji `services`). '
        'Do usługi działającej na hoście: `host.docker.internal`.',
        'Przyczyna: localhost = sam kontener (osobny network namespace). Poprawnie: `DB_HOST=postgres`, jeśli usługa w compose nazywa '
        'się `postgres` — Docker rozwiązuje tę nazwę na adres kontenera w sieci projektu.',
        ('localhost wskazuje na hosta Dockera, więc wystarczy opublikować port bazy `-p 5432:5432` i zostawić DB_HOST=localhost.', 0),
        ('`localhost` w kontenerze wskazuje na ten sam kontener, a nie na inną usługę.', .5),
    ),
    'nuget-pakowanie': (
        'Polecenie: `dotnet pack -c Release` (tworzy `.nupkg` w `bin/Release`). Metadane w pliku `.csproj` w `<PropertyGroup>`: '
        '`<PackageId>`, `<Version>1.2.0</Version>`, `<Authors>Zespół</Authors>`.',
        '`nuget pack MojaBiblioteka.nuspec` — metadane (id, version, authors) są w pliku `.nuspec`; w nowym SDK zwykle `dotnet pack` '
        'z metadanymi w csproj.',
        ('Uruchom `dotnet build -c Release` — pakiet powstaje automatycznie; wersję i autora ustawiasz w `appsettings.json`.', 0),
        ('`dotnet pack -c Release`', .5),
    ),
    'android-cykl-zycia': (
        'Start: `onCreate()` → `onStart()` → `onResume()`. Przy obrocie Activity jest niszczona i tworzona od nowa: stan zapisz w '
        '`onSaveInstanceState(outState)`, a odtwórz w `onCreate(savedInstanceState)` (gdy Bundle nie jest null) albo w '
        '`onRestoreInstanceState()`.',
        '1. onCreate\n2. onStart\n3. onResume\nStan po obrocie przywracasz w onRestoreInstanceState(Bundle) — wywoływane po onStart — '
        'albo trzymasz go w ViewModel, który przeżywa zmianę konfiguracji.',
        ('Kolejność: onStart → onCreate → onResume. Stan odtwórz w onDestroy z savedInstanceState.', 0),
        ('onCreate → onStart → onResume.', .5),
    ),
    'ps-u-moduly-wspoldzielone': (
        'Wydziel funkcje do modułu PowerShell (`Narzedzia.psm1` + manifest `.psd1` z wersją) i publikuj go w wewnętrznym repozytorium '
        '(`Register-PSRepository`, `Publish-Module`); skrypty robią `Import-Module Narzedzia -RequiredVersion 2.1.0` zamiast kopiować '
        'kod. Bezpieczeństwo: wersjonowanie semantyczne, podpisywanie modułu certyfikatem i `ExecutionPolicy AllSigned`, testy Pester '
        'w CI przed publikacją. Ryzyka: zmiana łamiąca zgodność psuje skrypty wszystkich trzech zespołów naraz; zespół utrzymujący '
        'moduł staje się wąskim gardłem; skrypty bez przypiętej wersji cicho dostają nową wersję.',
        'Jedno źródło: repozytorium Git z modułem i potok, który po przeglądzie (pull request) buduje i wydaje paczkę do wewnętrznej '
        'galerii. Zespoły przypinają wersje (MinimumVersion/RequiredVersion). Co może pójść nie tak: zespoły na różnych wersjach i '
        'konflikty zależności; podmieniona paczka w galerii bez podpisu.',
        ('Najprościej skopiować funkcje do każdego skryptu i co miesiąc ręcznie synchronizować kopie mailem; nic nie może pójść nie '
         'tak.', 0),
        ('Wydziel funkcje do wspólnego modułu publikowanego w wewnętrznym repozytorium i importuj go w skryptach.', 1 / 3),
    ),
    'mvvm-h-wlasciwosc-wyliczana': (
        'Wartość zależna (suma) powinna być wyliczana z pól źródłowych — np. właściwość tylko z getterem `Suma => A + B` — a nie '
        'przechowywana w osobnym polu. Brakuje powiadomienia: zmiana `A` lub `B` musi wywołać `OnPropertyChanged(nameof(Suma))` w ich '
        'setterach, bo widok odświeża tylko właściwości, o których dostał powiadomienie.',
        'Suma to wartość pochodna: zawsze liczona z aktualnych składników. Jeśli jest wyliczana, ale widok jej nie odświeża, to przy '
        'zmianie składnika nikt nie zgłasza zdarzenia PropertyChanged dla sumy — trzeba je podnieść także dla niej.',
        ('Trzeba zapisać sumę raz w konstruktorze do osobnego pola; powiadomienia nie są potrzebne, bo widok sam wykryje zmianę.', 0),
        ('Suma powinna być wyliczana w getterze z dwóch pól, a nie przechowywana osobno.', .5),
    ),
    'tool-u-tar-przyrostowy': (
        'Mechanizm: `tar --create --listed-incremental=stan.snar -f pelna.tar katalog` — przy braku pliku stanu (snapshot) tar robi '
        'kopię pełną (poziom 0) i zapisuje w nim stan katalogów; kolejne uruchomienie z tym samym plikiem archiwizuje tylko pliki '
        'zmienione od tamtej chwili i aktualizuje snapshot. Pułapki: snapshot jest nadpisywany, więc przed każdym przyrostem kopiuj '
        'plik poziomu 0, jeśli chcesz przyrosty względem pełnej kopii; odtwarzanie wymaga pełnej kopii i przyrostów po kolei z '
        '`--listed-incremental=/dev/null`, a przyrostowe odtwarzanie usuwa pliki, które zniknęły ze źródła; zmiana urządzenia lub '
        'inode (ponowne zamontowanie, NFS) sprawia, że tar uzna wszystko za zmienione.',
        'Plik `-g backup.snar` przechowuje metadane (czasy, i-węzły) z ostatniego przebiegu. Pierwszy przebieg bez pliku = pełne '
        'archiwum, następne = tylko różnice. Pułapki: zgubienie snapshotu oznacza kolejną pełną kopię; `touch`/`chmod` zmienia ctime i '
        'plik trafia do przyrostu, choć treść jest ta sama.',
        ('tar porównuje zawartość plików sumami MD5 i nie potrzebuje żadnego pliku stanu; nie ma tu pułapek.', 0),
        ('Przy pierwszym uruchomieniu z `--listed-incremental=stan.snar` powstaje pełna kopia i plik stanu; kolejne kopie zawierają '
         'tylko zmiany od zapisanego stanu.', .5),
    ),
    'androidsdk-u-aktualizacja-sdk': (
        'Diagnoza: porównaj wersje przed i po (AGP, Gradle wrapper, JDK, build-tools), przeczytaj pierwszy błąd w logu z '
        '`--stacktrace` i sprawdź tabelę zgodności AGP ↔ Gradle ↔ JDK; potwierdź, przywracając poprzednią wersję. Zabezpieczenie: '
        'przypięte wersje (wrapper z konkretną dystrybucją, wersje wtyczek bez `+`), aktualizacje narzędzi w osobnych PR z buildem w CI.',
        '1. Ustal, co się zmieniło: `gradle --version`, wersja AGP w `build.gradle`, wersja JDK; porównaj z ostatnim zielonym buildem.\n'
        '2. Sprawdź changelog i macierz kompatybilności nowej wersji.\nNa przyszłość: wersje zamrożone w repozytorium (lockfile) i CI, '
        'które buduje projekt przy każdej podbitce narzędzi.',
        ('Wyczyść cache i reinstaluj Android Studio; jeśli nie pomoże, zawsze używaj najnowszych wersji (`latest`), żeby to się nie '
         'powtórzyło.', 0),
        ('Porównaj wersje narzędzi przed i po aktualizacji i sprawdź ich zgodność w changelogu.', .5),
    ),
    'pwsh-pliki': (
        "```powershell\nGet-ChildItem -Path 'C:\\logs' -Filter '*.log' -File -Force |\n"
        "  Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-30) } |\n  Select-Object Name, Length\n```",
        "```powershell\nGet-ChildItem C:\\logs -File -Force | Where-Object { $_.Extension -eq '.log' -and $_.LastWriteTime -lt "
        "(Get-Date).AddDays(-30) } | Select-Object Name, Length\n```",
        ("```powershell\nGet-ChildItem -Path 'C:\\logs' -Filter '*.log' -File -Force |\n"
         "  Where-Object { $_.LastWriteTime -gt (Get-Date).AddDays(-30) } |\n  Select-Object Name, Length\n```", 0),
        ("```powershell\nGet-ChildItem -Path 'C:\\logs' -Filter '*.log' -File -Force |\n"
         "  Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-30) } |\n  Select-Object Name\n```", .5),
    ),
    'winforms-u-doublebuffer': (
        'Przyczyna: przy każdym `Invalidate` system najpierw czyści tło (WM_ERASEBKGND), a potem `OnPaint` rysuje elementy po kolei '
        'bezpośrednio na ekran — użytkownik widzi stany pośrednie. Poziom 1: `DoubleBuffered = true` albo `SetStyle(ControlStyles.'
        'OptimizedDoubleBuffer | ControlStyles.AllPaintingInWmPaint | ControlStyles.UserPaint, true)`. Poziom 2: własny bufor — '
        'rysowanie do `Bitmap`/`BufferedGraphics` w pamięci i jedno `DrawImage` na ekran. Poziom 3: `Invalidate(rect)` tylko dla '
        'zmienionego obszaru i przeniesienie kosztownych obliczeń poza `OnPaint`.',
        'Migotanie = kasowanie tła i rysowanie w kilku krokach widoczne na ekranie. Poprawy: (1) podwójne buforowanie wbudowane '
        '(OptimizedDoubleBuffer); (2) ręczny bufor offscreen (BufferedGraphicsContext); (3) mniejszy obszar odświeżania zamiast '
        'pełnego Refresh().',
        ('Migotanie powoduje zbyt rzadkie odświeżanie — wywołuj `Refresh()` w pętli co 1 ms i `Application.DoEvents()`.', 0),
        ('Kontrolka migocze, bo tło jest czyszczone i rysowanie widać etapami. Włącz `DoubleBuffered = true`.', .5),
    ),
    'msbuild-config': (
        '```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup Condition="\'Debug\' == \'$(Configuration)\'">\n'
        '    <DefineConstants>DEBUG</DefineConstants>\n    <Optimize>false</Optimize>\n  </PropertyGroup>\n'
        '  <PropertyGroup Condition="\'Release\' == \'$(Configuration)\'">\n    <Optimize>true</Optimize>\n'
        '    <DebugType>none</DebugType>\n  </PropertyGroup>\n</Project>\n```',
        '```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup>\n    <TargetFramework>net8.0</TargetFramework>\n  </PropertyGroup>\n'
        '  <PropertyGroup Condition="\'$(Configuration)\' == \'Debug\'">\n    <DefineConstants>DEBUG;TRACE</DefineConstants>\n'
        '    <Optimize>false</Optimize>\n  </PropertyGroup>\n  <PropertyGroup Condition="\'$(Configuration)\' == \'Release\'">\n'
        '    <Optimize>true</Optimize>\n    <DebugType>none</DebugType>\n    <DebugSymbols>false</DebugSymbols>\n  </PropertyGroup>\n'
        '</Project>\n```',
        ('```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup Condition="\'$(Configuration)\' == \'Debug\'">\n'
         '    <DefineConstants>DEBUG</DefineConstants>\n    <Optimize>true</Optimize>\n  </PropertyGroup>\n'
         '  <PropertyGroup Condition="\'$(Configuration)\' == \'Release\'">\n    <Optimize>false</Optimize>\n'
         '    <DebugType>portable</DebugType>\n  </PropertyGroup>\n</Project>\n```', .25),
        ('```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup Condition="\'$(Configuration)\' == \'Debug\'">\n'
         '    <DefineConstants>DEBUG</DefineConstants>\n    <Optimize>false</Optimize>\n  </PropertyGroup>\n'
         '  <PropertyGroup Condition="\'$(Configuration)\' == \'Release\'">\n    <Optimize>true</Optimize>\n  </PropertyGroup>\n'
         '</Project>\n```', .5),
    ),
    'vb-u-watki-a-forma': (
        'Kontrolki WinForms wolno zmieniać tylko z wątku, który utworzył ich uchwyt (wątku UI). Poprawnie: przekaż aktualizację przez '
        '`Control.BeginInvoke`/`Invoke`, albo użyj `Progress<T>`/`await`, który wraca do kontekstu synchronizacji UI. Samo sprawdzenie '
        '`InvokeRequired` nie wystarcza: zwraca False, gdy uchwyt jeszcze nie istnieje, nawet z wątku w tle, a między sprawdzeniem a '
        'wywołaniem formularz może zostać zamknięty i uchwyt zniszczony — wtedy Invoke rzuca wyjątek; trzeba obsłużyć cykl życia i '
        'anulowanie.',
        'Użyj `Me.BeginInvoke(Sub() lblStatus.Text = wynik)` albo `SynchronizationContext` uchwyconego na wątku UI. `InvokeRequired` to '
        'tylko odczyt chwili — wyścig: kontrolka może zostać usunięta (Dispose), zanim delegat się wykona, więc wywołanie i tak może się '
        'nie udać (ObjectDisposedException).',
        ('Ustaw `Control.CheckForIllegalCrossThreadCalls = False` — wtedy można aktualizować kontrolkę z dowolnego wątku i błąd zniknie.', 0),
        ('Aktualizuj kontrolkę przez `Invoke`/`BeginInvoke`, żeby kod wykonał się na wątku UI.', .5),
    ),
    'powershell-h-pipeline-a-zmienna': (
        'Brak wyników → `$x` to `$null`; jeden wynik → pojedynczy obiekt `Process` (skalar, nie tablica); wiele → tablica '
        '`Object[]`. Tablicę zawsze zapewnia operator `@()`: `$x = @(Get-Process -Name notepad)` — wtedy `$x.Count` wynosi 0, 1 lub '
        'więcej.',
        'Kształt zależy od liczby wyników: 0 = $null, 1 = sam obiekt, więcej = Object[]. Żeby zawsze mieć tablicę: '
        '`[array]$x = Get-Process -Name notepad` albo `$x = @(Get-Process -Name notepad)`.',
        ('`$x` jest zawsze tablicą, także dla zera i jednego wyniku, więc nic nie trzeba robić.', 0),
        ('0 wyników to $null, jeden to pojedynczy obiekt, wiele to tablica.', .5),
    ),
    'wpf-v-styl-i-zasoby': (
        'Kolory (`SolidColorBrush`) i style przycisków przenieś do wspólnego `ResourceDictionary`, dołączonego w `App.xaml` przez '
        '`MergedDictionaries` — definiujesz je raz i używasz we wszystkich widokach. O wyborze decyduje wyszukiwanie zasobu: WPF '
        'szuka najpierw w zasobach samego elementu, potem u kolejnych rodziców w drzewie, w oknie, w `Application.Resources`, a na '
        'końcu w motywie systemowym — wygrywa najbliższy. Styl wskazany jawnie kluczem (`Style="{StaticResource Primary}"`) ma '
        'pierwszeństwo przed stylem domyślnym z samym `TargetType`.',
        '**Organizacja:** plik `Theme.xaml` (ResourceDictionary) z kolorami i stylami, włączony globalnie w aplikacji.\n'
        '**Wybór:** liczy się zakres — zasób zdefiniowany bliżej kontrolki (np. w `Window.Resources`) przesłania ten z poziomu '
        'aplikacji; styl bez `x:Key` stosuje się automatycznie do wszystkich kontrolek danego typu.',
        ('Skopiuj styl do zasobów każdego widoku osobno; WPF zawsze bierze pierwszy zasób zdefiniowany w App.xaml, a lokalne są '
         'ignorowane.', 0),
        ('Przenieś style i kolory do wspólnego ResourceDictionary dołączonego w App.xaml.', .5),
    ),
    'nuget-v-wersjonowanie-semantyczne': (
        'Wersja ma postać MAJOR.MINOR.PATCH: MAJOR — zmiany niezgodne wstecz, MINOR — nowe funkcje zgodne wstecz, PATCH — tylko '
        'poprawki. Podniesienie łatki nie powinno nic psuć, ale to tylko umowa, którą autor złamał. Deklaruj zakres z górną granicą, '
        'np. `[1.4.0, 2.0.0)`, a w aplikacji używaj pliku blokady (`packages.lock.json`, `RestorePackagesWithLockFile`), żeby '
        'aktualizacja wchodziła świadomie, po testach.',
        'Trzy liczby: główna (łamie zgodność), pomniejsza (dodaje funkcje), łatka (naprawia błędy). Na produkcji przypnij dokładną '
        'wersję (`Version="1.4.2"`) i podnoś ją ręcznie po przejściu testów.',
        ('Numer łatki nie ma znaczenia, więc zawsze deklaruj zależność jako `*` — najnowsza wersja jest najbezpieczniejsza.', 0),
        ('MAJOR oznacza zmiany niezgodne wstecz, MINOR nowe funkcje zgodne wstecz, a PATCH poprawki błędów.', .5),
    ),
    'cpp-h-wirtualny-destruktor': (
        'To zachowanie niezdefiniowane: standard nie gwarantuje wyniku. W praktyce `delete` przez wskaźnik bazy wywołuje tylko '
        'destruktor bazy, więc destruktor klasy pochodnej się nie wykona i jej zasoby (pliki, pamięć) wyciekną. Poprawka: '
        '`virtual ~Base() = default;` w klasie bazowej.',
        'UB. Typowo nie uruchomi się `~Derived()` — wyciek zasobów pochodnej. Rozwiązanie: wirtualny destruktor w bazie albo '
        'chroniony niewirtualny, jeśli usuwanie przez wskaźnik bazy ma być zabronione.',
        ('Nic złego się nie dzieje: skoro klasa ma metodę wirtualną, destruktor też jest automatycznie wirtualny i wywołają się '
         'oba destruktory.', 0),
        ('To niezdefiniowane zachowanie.', 1 / 3),
    ),
    'bash-v-cytowanie-w-find-exec': (
        '`-exec rm {} \\;` uruchamia `rm` osobno dla każdego pliku. `-exec rm {} +` zbiera ścieżki w partie i przekazuje je jako '
        'osobne argumenty jednego wywołania; find sam dzieli listę tak, by nie przekroczyć limitu argumentów (ARG_MAX), więc sama '
        'liczba plików nie powinna niczego psuć — trzeba sprawdzić komunikat błędu. Bezpiecznie: `find . -name \'*.log\' -type f '
        '-exec rm -- {} +` albo `find . -name \'*.log\' -type f -delete`.',
        'Różnica: `\\;` = jedno wywołanie na plik, `+` = jedno wywołanie na partię plików (find dopasowuje wielkość partii do '
        'limitu). Bezpieczna wersja: `find . -type f -name \'*.log\' -print0 | xargs -0 rm --`.',
        ('`+` przekazuje zawsze wszystkie pliki do jednego procesu, więc przy wielu plikach przekracza ARG_MAX — używaj tylko `\\;` '
         'albo `find . | xargs rm`.', 0),
        ('`\\;` uruchamia rm dla każdego pliku osobno, a `+` przekazuje pliki partiami w jednym wywołaniu.', .5),
    ),
    'ef-u-dlugo-zyjacy-kontekst': (
        '1) `DbContext` nie jest bezpieczny wątkowo — dwa żądania używają go równocześnie i EF zgłasza błąd drugiej operacji na '
        'tym samym kontekście. 2) Stare dane: change tracker (identity map) zwraca już śledzone instancje zamiast świeżych wierszy, '
        'więc zmiany zrobione gdzie indziej są niewidoczne. 3) Wyciek: śledzone encje gromadzą się w trackerze przez cały czas '
        'życia procesu i nigdy nie są zwalniane. Właściwy cykl życia: Scoped — jeden kontekst na żądanie (`AddDbContext`), a w '
        'zadaniach w tle `IDbContextFactory` i krótki kontekst na jednostkę pracy.',
        '**Współbieżność:** kontekst nie jest thread-safe, a singleton dzielą wszystkie wątki.\n**Stare dane:** śledzenie zmian '
        'trzyma raz wczytane encje i zwraca je z pamięci.\n**Pamięć:** ChangeTracker rośnie bez końca, bo singleton nie jest nigdy '
        'usuwany.\n**Cykl życia:** jeden DbContext per request (scoped), zwalniany po żądaniu.',
        ('To wina bazy danych — DbContext jako singleton jest najwydajniejszy; wystarczy zwiększyć pulę połączeń i dodać `lock` '
         'wokół każdego zapytania.', 0),
        ('DbContext powinien mieć cykl życia Scoped — jeden na żądanie.', .25),
    ),
    'tool-kubectl': (
        '1) kubectl get pods --namespace prod\n2) kubectl logs -n prod api-1\n3) kubectl exec -it -n prod api-1 -- sh',
        '1) kubectl -n prod get po\n2) kubectl -n prod logs pod/api-1\n3) kubectl -n prod exec -it api-1 -- /bin/bash',
        ('1) kubectl get pods\n2) kubectl logs api-1\n3) kubectl exec -it api-1 -- sh', 0),
        ('1) kubectl get pods -n prod\n2) kubectl logs api-1 -n prod\n3) kubectl attach api-1 -n prod', 0),
    ),
    'windbg-u-heap-nie-usunieta': (
        'Zbierz statystyki sterty (`!heap -s`, `!heap -stat -h`, albo zrzuty pamięci) w kilku porównywalnych momentach — po '
        'rozgrzaniu i po kolejnych cyklach pracy — i porównaj, które bloki rosną. Włącz śledzenie alokacji ze stosami (`gflags '
        '+ust`, UMDH) i zobacz, który stos wywołań tworzy rosnące obiekty i kto je trzyma. Pamiętaj, że sam wzrost to trop, nie '
        'dowód wycieku: to może być cache, żywe obiekty albo pamięć zatrzymana przez alokator.',
        '1. Snapshoty pamięci przed i po powtarzalnej operacji, różnica między nimi.\n2. Profiler alokacji: które miejsca w kodzie '
        '(stosy wywołań) przydzielają rosnące obiekty i co je trzyma (retained, dominators).\n3. Ostrożnie z wnioskiem: `free` nie '
        'musi oddać pamięci systemowi (fragmentacja, pule alokatora), więc rosnący RSS nie przesądza o wycieku.',
        ('Jeśli rozmiar rośnie, to wyciek — wystarczy przejrzeć kod i dodać brakujące `delete` tam, gdzie wydaje się podejrzanie.', 0),
        ('Porównaj snapshoty sterty z kilku momentów i sprawdź, co rośnie.', 1 / 3),
    ),
    'ps-blad-terminating': (
        'Błąd terminating przerywa bieżące polecenie i potok (a bez obsługi cały skrypt) — np. `throw`. Non-terminating tylko '
        'zapisuje błąd do `$Error` i wykonanie trwa dalej, np. `Get-Item` dla brakującej ścieżki. Zatrzymanie na pierwszym błędzie: '
        '`$ErrorActionPreference = \'Stop\'` na początku skryptu albo `-ErrorAction Stop` przy poleceniu.',
        '**Terminating** – kończy wykonywanie (można je złapać w try/catch).\n**Non-terminating** – wypisuje błąd i PowerShell '
        'idzie dalej.\nWymuszenie: `-ErrorAction Stop` (zamienia błędy polecenia w terminating).',
        ('Nie ma różnicy, oba zatrzymują skrypt. Żeby zatrzymać skrypt na pierwszym błędzie, wystarczy owinąć kod w `try { }` — '
         'blok try sam zamienia błędy w terminating.', 0),
        ('Ustaw `$ErrorActionPreference = \'Stop\'`.', .5),
    ),
    'webforms-viewstate': (
        'ViewState to serializowany stan kontrolek strony, który przetrwa postback mimo bezstanowości HTTP. Trafia do ukrytego '
        'pola `__VIEWSTATE` w formularzu jako base64 i wraca z każdym postbackiem. Warto go wyłączyć (`EnableViewState="false"`) dla '
        'dużych gridów i kontrolek, które i tak są wiązane przy każdym żądaniu, bo zwiększa rozmiar strony. Bezpieczeństwo: base64 to '
        'nie szyfrowanie — każdy może go odczytać, więc nie trzymaj tam danych wrażliwych; podpis MAC (`EnableViewStateMac`) chroni '
        'przed manipulacją, a szyfrowanie włącza się przez `machineKey`/`ViewStateEncryptionMode`.',
        '**Co:** stan kontrolek między postbackami.\n**Jak:** ukryte pole formularza `__VIEWSTATE`, zakodowane base64.\n'
        '**Kiedy wyłączyć:** gdy kontrolka nie potrzebuje stanu albo strona robi się ciężka (duże listy).\n'
        '**Bezpieczeństwo:** zawartość da się odkodować; włącz weryfikację MAC i szyfrowanie, a sekretów tam nie umieszczaj.',
        ('ViewState jest przechowywany w sesji na serwerze i szyfrowany zawsze silnym algorytmem, więc można tam bezpiecznie trzymać '
         'hasła; nigdy nie warto go wyłączać.', 0),
        ('ViewState to stan kontrolek przenoszony w ukrytym polu `__VIEWSTATE` jako base64.', .5),
    ),
    'msbuild-csproj': (
        '```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup>\n    <TargetFramework>net9.0</TargetFramework>\n'
        '    <Nullable>enable</Nullable>\n    <ImplicitUsings>enable</ImplicitUsings>\n  </PropertyGroup>\n</Project>\n```',
        '```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup>\n    <ImplicitUsings>enable</ImplicitUsings>\n'
        '    <Nullable>enable</Nullable>\n    <TargetFramework>net9.0</TargetFramework>\n    <RootNamespace>MojaBiblioteka</RootNamespace>\n'
        '  </PropertyGroup>\n</Project>\n```',
        ('```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup>\n    <TargetFramework>net8.0</TargetFramework>\n'
         '    <Nullable>disable</Nullable>\n  </PropertyGroup>\n</Project>\n```', 0),
        ('```xml\n<Project Sdk="Microsoft.NET.Sdk">\n  <PropertyGroup>\n    <OutputType>Exe</OutputType>\n'
         '    <TargetFramework>net9.0</TargetFramework>\n    <Nullable>enable</Nullable>\n    <ImplicitUsings>enable</ImplicitUsings>\n'
         '  </PropertyGroup>\n</Project>\n```', .5),
    ),
    'android-recyclerview': (
        'Adapter dostarcza dane: mówi, ile jest elementów, tworzy ViewHoldery (`onCreateViewHolder`) i wiąże z nimi dane '
        '(`onBindViewHolder`). ViewHolder opakowuje widok jednego wiersza i trzyma referencje do jego kontrolek, żeby nie wołać '
        '`findViewById` przy każdym przewinięciu. LayoutManager decyduje o rozmieszczeniu (lista, siatka) i o tym, które widoki '
        'wypadają z ekranu i trafiają do puli do ponownego użycia. RecyclerView zastąpił ListView, bo wymusza wzorzec ViewHolder i '
        'recykling, oddziela układ od danych i obsługuje animacje. `notifyItemChanged(position)` każe ponownie powiązać tylko ten '
        'jeden element zamiast odświeżać całą listę.',
        '- **Adapter** – źródło danych, tworzy i wypełnia wiersze.\n- **ViewHolder** – opakowanie jednego wiersza z odnośnikami do '
        'widoków.\n- **LayoutManager** – układ elementów (Linear/Grid).\nZastąpił ListView, bo ponowne używanie widoków jest '
        'wbudowane i elastyczne układy są możliwe bez własnego kodu. `notifyItemChanged(i)` odświeża tylko element `i` (z animacją).',
        ('LayoutManager dostarcza dane, Adapter decyduje o układzie, a ViewHolder przechowuje całą listę. RecyclerView zastąpił '
         'ListView, bo jest nowszy. notifyItemChanged przeładowuje całą listę od nowa.', 0),
        ('Adapter dostarcza dane, ViewHolder opakowuje jeden wiersz, a LayoutManager decyduje o układzie.', 1 / 3),
    ),
    'bash-u-while-read-podpowloka': (
        'Pętla stoi po prawej stronie potoku (`cat plik | while read ...`), więc bash uruchamia ją w podpowłoce — osobnym procesie z '
        'kopią zmiennych; licznik rośnie w kopii i znika po zakończeniu potoku. Naprawy: 1) przekierowanie zamiast potoku: '
        '`while read l; do ((n++)); done < plik`; 2) process substitution: `while read l; do ((n++)); done < <(grep x plik)`.',
        'Przyczyna: potok tworzy podpowłokę, a zmiana zmiennej w niej nie wraca do skryptu. Naprawa: `shopt -s lastpipe` (ostatni '
        'element potoku w bieżącej powłoce, w skrypcie bez kontroli zadań) albo `done < plik` bez potoku.',
        ('Licznik zeruje się, bo `read` resetuje wszystkie zmienne po każdej linii — trzeba użyć `export licznik` wewnątrz pętli.', 0),
        ('Pętla w potoku działa w podpowłoce, więc zmiana licznika nie wraca do skryptu.', .5),
    ),
    'orm-n-plus-one': (
        'To problem N+1: jedno zapytanie po listę zamówień i potem N osobnych zapytań po klienta (leniwe ładowanie). W logach SQL '
        'widać 100 niemal identycznych zapytań `SELECT ... FROM customers WHERE id = ?` po jednym na zamówienie. Naprawa: eager '
        'loading (`Include(o => o.Customer)`, `JOIN FETCH`) albo jedno zapytanie zbiorcze `WHERE id IN (...)` po wszystkich klientów.',
        '**Nazwa:** N+1 zapytań.\n**Rozpoznanie:** profiler/log pokazuje serię powtarzalnych zapytań różniących się tylko id.\n'
        '**Naprawa:** (1) JOIN w jednym zapytaniu; (2) projekcja do DTO z danymi klienta jednym zapytaniem.',
        ('To deadlock bazy danych; trzeba dodać indeks na tabeli zamówień i zwiększyć timeout.', 0),
        ('To problem N+1 zapytań.', 1 / 3),
    ),
    'nuget-restore': (
        '`dotnet restore` pobiera pakiety NuGet, od których zależy projekt, i zapisuje graf zależności w `obj/project.assets.json`. '
        '`dotnet build` kompiluje kod, a przed kompilacją sam wykonuje restore (chyba że podasz `--no-restore`).',
        'restore = przywrócenie zależności (pakiety NuGet do lokalnego cache). build = kompilacja projektu; domyślnie zawiera '
        'niejawny restore.',
        ('`dotnet restore` przywraca kod z kopii zapasowej repozytorium, a `dotnet build` pobiera pakiety NuGet i nie kompiluje.', 0),
        ('`dotnet restore` pobiera pakiety NuGet projektu.', 1 / 3),
    ),
    'androidsdk-struktura': (
        '`platforms/` — pliki platformy (`android.jar`) dla każdego API; `build-tools/` — aapt2, d8, zipalign, apksigner; '
        '`platform-tools/` — adb i fastboot do pracy z urządzeniem; `cmdline-tools/` — sdkmanager i avdmanager. compileSdk — wersja '
        'API, z którą kompilujesz kod; minSdk — najniższa wspierana wersja systemu; targetSdk — wersja, dla której deklarujesz '
        'zachowanie aplikacji.',
        '1. platforms (android.jar)\n2. build-tools (aapt2, zipalign)\n3. platform-tools (adb)\n4. cmdline-tools (sdkmanager)\n'
        'compileSdkVersion — API używane przy kompilacji. minSdkVersion — minimalne API, na którym aplikacja się zainstaluje. '
        'targetSdkVersion — API, którego zachowania aplikacja deklaruje.',
        ('Katalogi: bin, lib, include, share. compileSdk, minSdk i targetSdk oznaczają to samo — wersję Androida na telefonie.', 0),
        ('platforms, build-tools, platform-tools, cmdline-tools.', .5),
    ),
}

EXTRA = (
    ('gcp-v-prywatne-polaczenie', 'nat prywatne adres trasa brama peering publiczny', 0),
    ('gcp-v-prywatne-polaczenie', 'Private Google Access daje instancjom dostęp do całego internetu, więc pobiorą pakiety z PyPI; '
     'to samo rozwiązuje dostęp do usług.', 0),
    ('gcp-v-prywatne-polaczenie', 'Cloud NAT pozwala też przyjmować połączenia z internetu do instancji. Do usług użyj Private '
     'Service Connect, ruch zostaje w sieci Google.', .5),
    ('gcp-v-prywatne-polaczenie', 'Utwórz trasę 0.0.0.0/0 z next hopem ustawionym na Cloud NAT. Do usług użyj Private Service '
     'Connect, ruch nie wychodzi do internetu.', .5),
    ('gcp-v-prywatne-polaczenie', 'Do usług użyj Private Service Connect — ruch zostaje w sieci Google, bez internetu.', .5),
    ('android-pulapka-ui-watku', 'zawiesza coroutine dispatchers.io dispatchers.main executor handler', .5),
    ('android-pulapka-ui-watku', 'Sieć na Androidzie jest zabroniona na wątku głównym, bo wątek główny nie ma uprawnień INTERNET. '
     'Korutyny: `withContext(Dispatchers.IO)` i wynik w Dispatchers.Main; Executor + runOnUiThread.', .5),
    ('android-pulapka-ui-watku', 'Wątek UI rysuje ekran, więc blokada sieci go zamraża (ANR). Uruchom `Thread { val d = fetch(); '
     'textView.text = d }.start()` albo `executor.execute { textView.text = fetch() }`.', .5),
    ('android-pulapka-ui-watku', 'Wątek główny rysuje UI i obsługuje dotyk; blokujące I/O go zamraża (ANR). Korutyny: '
     'lifecycleScope + Dispatchers.IO, wynik w Dispatchers.Main. AsyncTask: doInBackground i onPostExecute.', .5),
    ('docker-h-zdrowie-kontenera', 'interval timeout retries start-period startup curl healthcheck sonda', 0),
    ('docker-h-zdrowie-kontenera', 'Sonda nie widzi aplikacji, bo w HEALTHCHECK trzeba podać port opublikowany na hoście '
     '(np. 8080 z `-p 8080:80`), a nie port kontenera. Popraw port na hostowy.', 0),
    ('docker-h-zdrowie-kontenera', 'Przyczyną jest zbyt krótki start-period: sonda sprawdza, zanim aplikacja wstanie. Poprawka: '
     'usuń HEALTHCHECK z Dockerfile, wtedy status zniknie.', .5),
    ('docker-h-zdrowie-kontenera', 'Wydłuż `--start-period` i `--timeout` w HEALTHCHECK.', .5),
    ('azure-u-migracja-hybrydowa', 'sieć vpn tożsamość katalog opóźnienie dane replikacja spójność dns trasowanie', 1 / 3),
    ('azure-u-migracja-hybrydowa', 'Połącz środowiska przez publiczny internet bez tunelu — ruch HTTPS wystarczy. Konta trzymaj '
     'osobno w obu środowiskach. Ryzyka: opóźnienie wywołań przez sieć i niespójność danych.', 1 / 3),
    ('azure-u-migracja-hybrydowa', 'Najgroźniejsze konsekwencje: opóźnienie wywołań między środowiskami, konflikty zapisu przy '
     'replikacji danych i rozstrzyganie nazw DNS.', 1 / 3),
    ('androidsdk-h-build-wolny', 'cache konfiguracji daemon inkrementalna profil raport', .5),
    ('androidsdk-h-build-wolny', 'Włącz build cache i równoległe budowanie.', .5),
    ('androidsdk-h-build-wolny', 'Zmierz build scanem, które zadania dominują. Pomoże wyłączenie build cache i daemona, bo zajmują '
     'pamięć.', .5),
    ('asp-ef-migration', '1) Klasa Invoice z CustomerId i DbSet<Invoice> w DbContext. 2) '
     '`modelBuilder.Entity<Customer>().HasMany(c => c.Invoices).WithOne(i => i.Customer);` 3) `migrations add AddInvoice` '
     '4) `database update`', .5),
    ('asp-ef-migration', '1) `public class Invoice { public int Id { get; set; } public int CustomerId { get; set; } }` i '
     '`DbSet<Invoice>` w DbContext. 2) `modelBuilder.Entity<Customer>().HasOne(c => c.Invoice).WithMany(i => i.Customers);` '
     '3) `dotnet ef migrations add AddInvoice` 4) `dotnet ef database update`', .5),
    ('k8s-u-wielosrodowiskowa-konfiguracja', 'szablon nakładka git sekret dryf helm overlay', 0),
    ('k8s-u-wielosrodowiskowa-konfiguracja', 'Repozytorium Git z przeglądem zmian i synchronizacją przez Argo CD. Trudne: dryf przez '
     'ręczne zmiany na klastrze i sekrety, których nie wolno trzymać jawnie w repo.', 2 / 3),
    ('aws-h-s3-vs-ebs', 'przywiązany jednej strefy s3 efs współdzielony wiele instancji', .5),
    ('aws-h-s3-vs-ebs', 'EBS jest za wolny do współdzielenia; użyj instance store na każdej maszynie.', 0),
    ('aws-h-s3-vs-ebs', 'Wolumen EBS jest w jednej strefie, więc nie podłączysz go w trzech. Zrób snapshot i podłącz ten sam '
     'wolumen przez Multi-Attach do instancji w trzech strefach.', .5),
    ('vb-procedury-zdarzenia', 'withevents handles btn.click c# +=', 0),
    ('vb-procedury-zdarzenia', 'Pole `Private WithEvents btn As Button`, metoda `Sub btn_Click(...) Handles btn.Click`. W C#: '
     '`AddHandler btn.Click, AddressOf btn_Click`.', 2 / 3),
    ('js-json-clone', 'undefined funkcje date structuredClone', .25),
    ('js-json-clone', 'structuredClone gubi undefined, funkcje i Date, więc lepszy jest JSON.parse(JSON.stringify(obj)).', 0),
    ('terraform-u-modul-a-stan', 'moved adres module. pusty zachowany', 0),
    ('terraform-u-modul-a-stan', 'Plan chce usunąć zasób, bo Terraform identyfikuje go po adresie w stanie, a ten się zmienił. '
     'Rozwiązanie: `terraform taint` i apply.', .5),
    ('terraform-u-modul-a-stan', 'Zmienił się adres zasobu w stanie. Zaimportuj go: `terraform import module.app.aws_instance.web i-123`.', .5),
    ('aws-h-region-vs-az', 'region strefa dostępności awaria regionu inny region', 0),
    ('aws-h-region-vs-az', 'Problem w tym, że replikacja jest asynchroniczna; trzeba replikować synchronicznie do trzeciej strefy.', 0),
    ('aws-h-region-vs-az', 'Trzeba replikować do innego regionu.', .5),
    ('cpp-v-const-i-wskaznik-do-elementu', 'nie gwarantuje realokacja nieważny wskaźnik reserve', .5),
    ('cpp-v-const-i-wskaznik-do-elementu', 'const kopiuje wektor do funkcji, więc wskaźnik pokazuje na kopię, która znika.', 0),
    ('cpp-v-const-i-wskaznik-do-elementu', 'const dotyczy tylko tej referencji, nie samego obiektu; wywołujący może go zmieniać.', .5),
    ('js-closure', 'Wypisze 3, 3, 3, bo var to wspólna zmienna. Po zmianie na let też wypisze 3, 3, 3.\n'
     '```js\nfor (let i = 0; i < 3; i++) setTimeout(() => console.log(i), 0);\n```', .5),
    ('docker-u-multiarch', 'architektura emulacja qemu buildx manifest inspect format elf', .5),
    ('docker-u-multiarch', 'a) Architektura binariów nie pasuje: arm64 na x86_64.\nb) Emulacja QEMU.\n'
     'c) `docker buildx build --platform linux/amd64,linux/arm64 --push -t app .`\nd) `docker run --rm app uname -m`', .75),
    ('tool-umask', 'plik: 644, katalog: 755. Poprawka: plik: 622, katalog: 755.', 0),
    ('tool-umask', 'Plik dostanie 644, a katalog 755.', 0),
    ('windbg-v-symbole-prywatne', 'symbol pdb prywatne nazwy funkcji wewnętrzny stos', 0),
    ('windbg-v-symbole-prywatne', 'Analizuj zrzuty wyłącznie wewnątrz firmy i anonimizuj dane przed wysłaniem; traci się pełną '
     'wierność stanu systemu i szybką pomoc zewnętrznych ekspertów.', 0),
    ('windbg-v-symbole-prywatne', 'Publiczne symbole zawierają typy i zmienne lokalne, a prywatne tylko nazwy funkcji; na zewnątrz '
     'dawaj prywatne.', 0),
    ('js-moduly', 'default dowolna nazwa nazwany refaktor import', 0),
    ('js-moduly', "Default jest szybszy przy ładowaniu, a named wolniejszy. `import X from './m'`; `import { foo } from './m'`.", 1 / 3),
    ('k8s-svc-typ-clusterip', 'clusterip nodeport loadbalancer ingress http host routing tls', 1 / 3),
    ('msbuild-pulapka-copy', 'PreserveNewest EmbeddedResource Content przyczyna kopiowanie', 0),
    ('msbuild-pulapka-copy', 'Ustaw `<None Update="dane.json" CopyToOutputDirectory="Never" />` i `<EmbeddedResource Include="dane.json" />`.', 1 / 3),
    ('kt-u-synchronized-a-korutyny', 'blokuje wątek mutex wiele korutyn niweczy', .5),
    ('kt-u-synchronized-a-korutyny', 'suspend automatycznie przenosi kod do tła, więc blokada nie szkodzi; trzeba tylko dodać więcej wątków.', 0),
    ('bash-v-pulapka-cd-w-skrypcie', 'source podpowłoka cd export local funkcja', 0),
    ('bash-v-pulapka-cd-w-skrypcie', 'Dodaj na końcu skryptu `exit`, żeby posprzątać.', 0),
    ('bash-v-pulapka-cd-w-skrypcie', 'Uruchom go przez `bash skrypt.sh`.', .5),
    ('docker-v-siec-kontenerow', 'własna sieć nazwa usługi dns host.docker.internal', .5),
    ('docker-v-siec-kontenerow', '`localhost` to ten sam kontener; wpisz IP kontenera bazy z `docker inspect`, np. DB_HOST=172.18.0.2.', .5),
    ('nuget-pakowanie', 'dotnet pack csproj version autor', .5),
    ('nuget-pakowanie', '`dotnet pack`, a wersję i autora ustawiasz w `AssemblyInfo.cs`.', .5),
    ('android-cykl-zycia', 'onCreate → onStart → onResume; stan zapisz w Bundle w onPause i odczytaj w onResume.', .5),
    ('ps-u-moduly-wspoldzielone', 'moduł wersja podpis zależności test pipeline', 1 / 3),
    ('mvvm-h-wlasciwosc-wyliczana', 'wyliczana powiadomienie składnik setter', .5),
    ('tool-u-tar-przyrostowy', 'poziom snapshot pełna usunięte ścieżki uprawnienia', 0),
    ('androidsdk-u-aktualizacja-sdk', 'wersja agp wrapper macierz rollback', 0),
    ('winforms-u-doublebuffer', 'doublebuffer onpaint invalidate setstyle bitmap migotanie', .5),
    ('vb-u-watki-a-forma', 'wątek invoke uchwyt cykl życia ui błąd', 0),
    ('vb-u-watki-a-forma', 'Aktualizuj przez `BeginInvoke` na wątku UI. Invoke zawsze tworzy uchwyt, więc sprawdzenie InvokeRequired '
     'wystarczy, a wyścig z zamknięciem formularza nie istnieje.', .5),
    ('powershell-h-pipeline-a-zmienna', 'jeden obiekt .count foreach @(...) tablica', .5),
    ('powershell-h-pipeline-a-zmienna', '0 → $null, 1 → pojedynczy obiekt, wiele → tablica; $x[0] już się nie uda dla jednego obiektu. '
     'Użyj `$x = @(Get-Process -Name a)`.', .5),
    ('wpf-v-styl-i-zasoby', 'zasób wspólny zakres klucz', 0),
    ('nuget-v-wersjonowanie-semantyczne', 'numer major zgodność zakres lock', 0),
    ('cpp-h-wirtualny-destruktor', 'wyciek destruktor bazowy musi być wirtualny undefined', 1 / 3),
    ('bash-v-cytowanie-w-find-exec', 'find -exec partie argumenty osobno limit status', 0),
    ('ef-u-dlugo-zyjacy-kontekst', 'thread-safe scoped tracking referencje asnotracking', .25),
    ('windbg-u-heap-nie-usunieta', 'heap statystyki wyciek alokacje stack', 1 / 3),
    ('ps-blad-terminating', 'erroractionpreference terminating przerywa non-terminating kontynuuje', .5),
    ('ps-blad-terminating', 'Terminating przerywa skrypt, non-terminating idzie dalej. Zatrzymanie wymuszasz `-ErrorAction Stop` albo '
     'blokiem `try { }` — sam try zamienia błędy w terminating.', .5),
    ('webforms-viewstate', 'hidden base64 podpis rozmiar wyłącz', .25),
    ('msbuild-csproj', 'net9.0 <nullable>enable</nullable> <implicitusings>enable</implicitusings>', 0),
    ('android-recyclerview', 'adapter viewholder layoutmanager recykling notifyitemchanged', 0),
    ('bash-u-while-read-podpowloka', 'Pętla w potoku działa w podpowłoce. Naprawa: `done < plik`.', .5),
    ('orm-n-plus-one', 'n+1 lazy eager log', 1 / 3),
    ('nuget-restore', 'restore pakiety build kompiluje', 1 / 3),
)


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


@pytest.mark.parametrize(('key', 'answer', 'expected'), EXTRA)
def test_keyword_lists_and_contradictions(key, answer, expected):
    if key in EXECUTED:
        require_host_isolation()
    score, details = evaluate_response_b(get_task(key), answer)
    assert score == pytest.approx(expected), details


@pytest.mark.parametrize('answer', (
    # wywołuje od razu (leading edge) i ignoruje późniejsze wywołania
    '```js\nexport function debounce(fn, ms) {\n  let t = null;\n  return (...a) => {\n    if (t === null) fn(...a);\n'
    '    clearTimeout(t);\n    t = setTimeout(() => { t = null; }, ms);\n  };\n}\n```',
    # nie anuluje poprzedniego timera
    '```js\nexport function debounce(fn, ms) {\n  return (...a) => { setTimeout(() => fn(...a), ms); };\n}\n```',
    # gubi argumenty ostatniego wywołania
    '```js\nexport function debounce(fn, ms) {\n  let t;\n  return () => { clearTimeout(t); t = setTimeout(fn, ms); };\n}\n```',
))
def test_debounce_rejects_timing_and_argument_bugs(answer):
    require_host_isolation()
    score, details = evaluate_response_b(get_task('js-debounce'), answer)
    assert score == 0, details
