"""Karty 438–487: próby na publicznej ścieżce oceny kanału B."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import build_user_prompt, get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


EXEC = {
    'git-commit-amend', 'git-real-merge-branch', 'git-cherry-pick',
    'linux-awk-sum', 'linux-potok',
}

# Dwa pełne rozwiązania, jawna pomyłka, niepełna lub myląca odpowiedź.
# Dla każdej karty sprawdzamy też wzorzec, odwołanie i pustą odpowiedź.
CASES = {
    'crypto-pulapka-szyfrowanie': (
        '1) AES-GCM; 2) bcrypt; 3) Base64',
        '**3)** Base64\n**1)** AES-GCM\n**2)** BCrypt',
        ('1) SHA-256, 2) Base64, 3) AES-GCM', 0),
        ('1) AES-GCM lub SHA-256; 2) BCrypt; 3) Base64', 2/3),
    ),
    'alg-dijkstra-wynik': (
        'A=0; B=3; C=1; D=4; E=7',
        '**E: 7**, D: 4, C: 1, B: 3, A: 0',
        ('A: 7, B: 4, C: 3, D: 1, E: 0', 0),
        ('A: 0, B: 3 albo 4, C: 1, D: 4, E: 7', 4/5),
    ),
    'prog-v-akumulacja-bledu-zmiennoprzecinkowego': (
        'Dodawanie float nie jest łączne przez zaokrąglenia każdego kroku. Użyj sumowania Kahana.',
        'Ograniczona precyzja powoduje utratę małych składników, więc grupowanie zmienia sumę. Sumuj parami.',
        ('Dodawanie float jest dokładne; przyczyną jest UTC, a naprawą zmiana kolejności losowo.', 0),
        ('Każde dodawanie jest zaokrąglane, dlatego kolejność wpływa na wynik.', .5),
    ),
    'ds-zlozonosc-operacji': (
        'a) O(1); b) O(log₂ n); c) O(n)',
        '**c:** O(n)\n**a:** O(1)\n**b:** O(log n)',
        ('a: O(log n), b: O(1), c: O(n²)', 0),
        ('a: O(1), b: O(log n) lub O(1), c: O(n)', 2/3),
    ),
    'ml-pulapka-wyciek-danych': (
        'Wyciek etykiety do cech podczas walidacji. Zmiana rozkładu między walidacją a produkcją.',
        'Skaler dopasowano przed podziałem danych, więc walidacja przeciekła do uczenia. Produkcja obejmuje inną populację.',
        ('Przeuczenie i zbyt mały learning rate.', 0),
        ('Walidacja zawiera kopie przykładów treningowych, czyli wyciek danych.', .5),
    ),
    'debug-h-blad-w-warunku': (
        'Każda liczba spełnia co najmniej jedną nierówność. Dla przedziału użyj `0 <= x <= 10`.',
        'Alternatywa jest zawsze prawdziwa. Zapisz `x >= 0 && x <= 10`.',
        ('Warunek jest zawsze fałszywy. Poprawka: x > 0 or x < 10.', 0),
        ('Warunek jest tautologią. Poprawka: x >= 0 or x <= 10.', .5),
    ),
    'linux-h-priorytet-przekierowan': (
        '`cmd >out 2>&1`: stdout i stderr trafiają do pliku. `cmd 2>&1 >out`: stderr pozostaje na terminalu.',
        'Bash przetwarza od lewej. `>plik 2>&1` daje oba w pliku, `2>&1 >plik` zostawia błędy na dotychczasowym stdout.',
        ('`>plik 2>&1` zostawia stderr na terminalu. `2>&1 >plik` daje oba w pliku.', 0),
        ('`>plik 2>&1` zapisuje oba strumienie do pliku.', .5),
    ),
    'soap-v-wsdl-niezgodny': (
        'Sprawdź namespace i kolejność pól w żądaniu. Przechwycony XML zwaliduj z XSD publikowanym przez serwer.',
        'Klient może wysyłać nieaktualny SOAPAction. Porównaj nagłówek i operację faktycznego żądania z bindingiem WSDL.',
        ('Certyfikat zawsze psuje XSD; zwiększ timeout.', 0),
        ('Klient używa starej przestrzeni nazw.', .5),
    ),
    'crypto-crt': (
        '**x:** 23',
        'x = 2 + 3·7 = 23',
        ('x = 128 (również spełnia kongruencje, ale nie jest najmniejsze).', 0),
        ('x = 23 lub 128', 0),
    ),
    'alg-u-plecak-ulamkowy-calkowity': (
        'Ułamkowy dopuszcza części: sortuj malejąco wartość/waga, O(n log n). 0/1 bierze całość lub nic; DP O(nW) dla pojemności W, decyzja NP-zupełna.',
        'Sortowanie według gęstości wartości daje O(n log n), gdy wolno dzielić przedmioty. Dla niepodzielnych rzeczy stosujemy DP z tablicą n × W, O(n·W); wersja decyzyjna jest NP-zupełna.',
        ('Ułamkowy jest NP-zupełny i ma tylko O(nW); 0/1 bierzemy po gęstości w O(n log n).', 0),
        ('Ułamkowy: można dzielić przedmioty, sortujemy według wartości do wagi, O(n log n).', .5),
    ),
    'git-commit-amend': (
        '```bash\ngit add -- b.txt\ngit commit --amend --message="feat: dodaj b"\n```',
        "git add ./b.txt && git commit -m 'feat: dodaj b' --amend",
        ('git commit --amend -m "feat: dodaj b"', 0),
        ('git add b.txt\ngit commit -m "feat: dodaj b"', 0),
    ),
    'ds-trie': (
        '**Złożoność:** O(d). W autouzupełnianiu podążamy po wspólnym prefiksie.',
        'O(d) — wyszukiwanie słów w słowniku ze współdzielonymi prefiksami.',
        ('Złożoność: O(n²). Służy do mnożenia macierzy.', 0),
        ('Złożoność: O(d) albo O(log d). Przechowuje słownik słów.', .5),
    ),
    'debug-v-blad-tylko-na-produkcji': (
        'Najpierw sprawdź logi i konfigurację, następnie wersje bibliotek i uprawnienia, na końcu odtwórz błąd na danych produkcyjnych.',
        '1. Porównaj zmienne środowiskowe i obraz wdrożenia. 2. Sprawdź dostęp do sieci i zależności. 3. Zbadaj rozmiar danych i obciążenie.',
        ('Zmienne, wersje, dane, uprawnienia, logi.', 0),
        ('Porównaj konfigurację środowiska, wersje zależności i format danych.', .5),
    ),
    'prog-u-lock-a-await': (
        'Blokada pozostaje zajęta podczas await na I/O. Zwolnij ją przed żądaniem i chroń tylko odczyt lub zapis stanu.',
        'Trzymasz mutex w trakcie wywołania sieciowego. Wykonaj I/O poza sekcją krytyczną; blokuj jedynie aktualizację danych.',
        ('Await sam zwalnia mutex, więc przyczyną jest liczba procesorów.', 0),
        ('Mutex jest trzymany w trakcie I/O. Zwiększ timeout operacji.', .5),
    ),
    'ds-bst-przejscie': (
        '**Pre-order:** [50, 30, 20, 40, 70, 60, 80]',
        '`Pre-order: 50, 30, 20, 40, 70, 60, 80` — korzeń przed dziećmi.',
        ('Pre-order: 20, 30, 40, 50, 60, 70, 80', 0),
        ('Pre-order: 50, 30, 20, 40, 70, 60, 80\nKorekta: 20, 30, 40, 50, 60, 70, 80.', 0),
    ),
    'alg-notacja-o': (
        'a) O(n^2); b) O(n·log n); c) O(n)',
        '**c:** O(n)\n**b:** O(n log(n))\n**a:** O(n²)',
        ('a: O(n log n), b: O(n²), c: O(1)', 0),
        ('a: O(n²), b: O(n log n), c: O(n) albo O(log n)', 2/3),
    ),
    'linux-suid': (
        'Proces dostaje efektywny UID właściciela pliku. Błąd programu grozi eskalacją uprawnień. Przykład to passwd.',
        'Setuid ustawia EUID procesu na UID właściciela programu. Wadliwy program może ujawnić dostęp z wyższymi uprawnieniami. Legalny przykład: passwd do zmiany hasła.',
        ('Ustawia UID osoby uruchamiającej. Wszystkie programy powinny być setuid. Przykład: chmod.', 0),
        ('Program przyjmuje efektywny UID właściciela pliku. Nie ma ryzyka. Przykład to passwd.', 2/3),
    ),
    'ds-h-bst-degeneracja': (
        'Rosnące wstawienia do zwykłego BST tworzą łańcuch o wysokości n. Użyj samobalansującego drzewa AVL.',
        'Kolejny klucz trafia zawsze do prawego dziecka, więc wyszukiwanie jest liniowe. Losuj kolejność wstawień.',
        ('BST zawsze ma wysokość logarytmiczną. Zastąp go tablicą bez sortowania.', 0),
        ('Klucze rosnące tworzą łańcuch rekurencji w BST, więc operacja ma O(n).', .5),
    ),
    'alg-u-znajdowanie-wzorcow': (
        'KMP po błędzie używa tablicy najdłuższych prefiksów będących sufiksami i nie cofa tekstu. Czas O(n+m).',
        'Knuth–Morris–Pratt wznawia dopasowanie od najdłuższego prefiksu, który jest sufiksem dopasowanej części, używając tablicy π. Z preprocessingiem czas O(m + n).',
        ('KMP za każdym razem zaczyna od początku i działa w O(nm).', 0),
        ('KMP po niezgodności korzysta z najdłuższego prefiksu będącego sufiksem, ale wymaga O(nm).', 2/3),
    ),
    'git-real-merge-branch': (
        "git checkout -b feature\nprintf 'x\\n' > f.txt\ngit add f.txt\ngit commit -m 'feat: f'\ngit checkout main\ngit merge feature",
        'git switch -c feature && echo x > f.txt && git add ./f.txt && git commit -m "feat: f" && git switch main && git merge --no-ff feature',
        ('echo x > f.txt\ngit add f.txt\ngit commit -m "feat: f"', 0),
        ('git switch -c feature\necho y > f.txt\ngit add f.txt\ngit commit -m "feat: f"\ngit switch main\ngit merge feature', 0),
    ),
    'ds-u-indeks-a-zapytania': (
        'B-tree przechowuje uporządkowane klucze, więc obsługuje równość, zakres i zgodny ORDER BY. Hash wspiera równość, bez kolejności i zakresów.',
        'Indeks haszowy służy wyłącznie warunkom równości. B+ drzewo pomaga przy przedziale i sortowaniu w kolejności indeksu.',
        ('Hash sortuje i obsługuje zakres, a B-tree służy wyłącznie równości.', 0),
        ('B-drzewo używa uporządkowanych kluczy do zakresu i sortowania.', .5),
    ),
    'alg-v-dijkstra-ujemne': (
        'Dijkstra przedwcześnie ustala odległość, którą ujemna krawędź może poprawić. Tu działa Bellman–Ford.',
        'W Dijkstrze waga ujemna może dać lepszą drogę do już zamkniętego wierzchołka. Użyj algorytmu Bellmana-Forda.',
        ('Bellman–Ford wymaga nieujemnych wag, dlatego użyj Dijkstry.', 0),
        ('Dijkstra jest niepoprawny, poprawny jest Bellman-Ford.', .5),
    ),
    'prog-api-design': (
        'GET /tasks?status=open → 200; POST /tasks → 201; PATCH /tasks/{id} → 204, 404 dla braku.',
        'GET /zadania?status=nowe: 200. POST /zadania: 201. PUT /zadania/{id}/status: 200 lub 404.',
        ('POST /tasks 200 do listy, GET /tasks 201 do tworzenia, DELETE /tasks/1 200 do statusu.', 0),
        ('GET /tasks?status=open: 200. POST /tasks: 201. PATCH /tasks/{id}: 500.', 2/3),
    ),
    'ds-stos-kolejka': (
        'Stos: LIFO (cofanie zmian). Kolejka: FIFO (zadania drukarki).',
        'Kolejka jest FIFO, np. BFS; stos działa w porządku ostatni wchodzi, pierwszy wychodzi, jak stos wywołań.',
        ('Stos FIFO do BFS; kolejka LIFO do undo.', 0),
        ('Stos LIFO do rekurencji. Kolejka LIFO do wydruku.', .5),
    ),
    'alg-u-sparametryzowany': (
        'Obok n mierzymy parametr k, np. treewidth i rozmiar vertex cover. FPT: f(k)·n^c ze stałym c; XP: n^g(k), gdzie wykładnik zależy od k.',
        'Mierzymy czas jako funkcję wejścia n oraz k, np. szerokości drzewowej i liczby usuwanych wierzchołków. FPT ma O(f(k) n^O(1)), XP ma n^{f(k)}.',
        ('FPT to n^k, a XP to liniowy czas niezależny od k.', 0),
        ('Dla wejścia n mierzymy też parametr k. Przykłady to treewidth i rozmiar pokrycia wierzchołkowego.', .5),
    ),
    'linux-ps-stdout': (
        '>: obcina plik i zapisuje stdout\n>>: dopisuje stdout\n2>: kieruje stderr do pliku\n2>&1: kopiuje bieżący cel stdout do stderr\n$?: status wyjścia ostatniego polecenia',
        '>: nadpisuje plik standardowym wyjściem; >>: dopisuje do pliku; 2>: przekierowuje błędy do pliku; 2>&1: kieruje stderr do aktualnego stdout; $?: kod zakończenia poprzedniego polecenia.',
        ('>: dopisuje\n>>: nadpisuje\n2>: stdout\n2>&1: stdout do stderr\n$?: PID bieżącego procesu', 0),
        ('>: nadpisuje\n>: dopisuje\n>>: dopisuje\n2>: stderr\n2>&1: kieruje stderr do stdout\n$?: kod ostatniego polecenia', .5),
    ),
    'alg-lis-dlugosc': (
        '**Długość:** 4',
        'Długość = 4 (przykład: 2, 5, 7, 18).',
        ('Długość: 3 (4 to błąd).', 0),
        ('Długość: 4 lub 5.', 0),
    ),
    'git-cherry-pick': (
        'git log --oneline feature\ngit switch main\ngit cherry-pick <hash>',
        'git checkout main\ngit cherry-pick "$(git log -1 --format=%H --fixed-strings --grep=\'fix: literówka\' feature)"',
        ('git switch main\ngit merge feature', 0),
        ('git checkout main\ngit cherry-pick main', 0),
    ),
    'alg-onp': (
        '**1)** 35\n**2)** 6',
        '2: 6.0; 1: 35',
        ('1) 350, 2) 60', 0),
        ('1) 35, 2) 6 lub 9', .5),
    ),
    'prog-solid': (
        'S: jedna odpowiedzialność.\nO: rozszerzaj bez modyfikacji.\nL: podtyp zastępuje bazę bez łamania kontraktu.\nI: małe wyspecjalizowane interfejsy.\nD: zależ od abstrakcji, nie implementacji.',
        'D: odwrócenie zależności ku abstrakcjom.\nI: klient nie zależy od metod, których nie używa.\nL: podtypy podstawialne za typ bazowy.\nO: otwarte na rozszerzenia, zamknięte na zmiany.\nS: jeden powód do zmiany.',
        ('S: duże interfejsy.\nO: modyfikuj zawsze.\nL: podtyp nie ma kontraktu.\nI: jedna odpowiedzialność.\nD: zależ od konkretów.', 0),
        ('S: jedna odpowiedzialność.\nI: osobne małe interfejsy.', .4),
    ),
    'linux-df-du': (
        '`df -h` raportuje miejsce na systemie plików. `du -sh *` sumuje rozmiary poszczególnych katalogów lub plików.',
        'df podaje użyte i dostępne miejsce dla zamontowanych woluminów; du mierzy zajętość wskazanych ścieżek.',
        ('df pokazuje katalogi, a du wolne miejsce partycji.', 0),
        ('df -h pokazuje użycie systemu plików; du pokazuje procent CPU.', .5),
    ),
    'git-stash': (
        'git stash -u\ngit switch hotfix\ngit switch -\ngit stash pop',
        'git stash push --include-untracked\ngit checkout hotfix\ngit checkout -\ngit stash apply',
        ('git checkout hotfix\ngit stash drop', 0),
        ('git stash push\ngit switch hotfix\ngit switch -\ngit stash pop', .5),
    ),
    'prog-baza-danych': (
        'N+1: pobierasz listę i odpytujesz bazę osobno dla każdego wiersza; użyj eager loading. Izolacja reguluje widoczność zmian konkurencyjnych transakcji. READ COMMITTED widzi tylko zatwierdzone dane, ale następny odczyt może zobaczyć nowy commit.',
        'Jedno zapytanie o rekordy i N odczytów powiązań zastąp zbiorczym JOIN. Poziomy izolacji regulują dopuszczalne anomalie współbieżności: w READ COMMITTED bez brudnych odczytów, ale możliwe są fantomy po zatwierdzeniu innych transakcji.',
        ('READ COMMITTED dopuszcza brudny odczyt. N+1 to poziom transakcji.', 0),
        ('N+1: jedno zapytanie o listę i po jednym dla każdego elementu; napraw przez JOIN.', .5),
    ),
    'linux-awk-sum': (
        'awk -F";" \'{total+=$3} END {printf "SUMA: %.2f\\n",total}\' sales.csv',
        'awk \'BEGIN {FS=";"} FNR>1 {s += $3} END {printf "SUMA: %.2f\\n", s}\' < sales.csv',
        ('ls sales.csv', 0),
        ('printf "SUMA: -4.25\\n"', 0),
    ),
    'git-v-praca-rownolegla': (
        'Na wspólnej gałęzi drugi push rozbieżnych commitów jest odrzucony; osobne gałęzie mogą przyjąć oba. Najpierw fetch i merge lub rebase, rozwiąż konflikt i ponów push. Pracujcie na osobnych branchach z PR.',
        'Jeśli drugi commit nie zawiera pierwszego, ten sam remote branch zwróci non-fast-forward. Pobierz i scal zmiany, rozwiąż konflikty, wypchnij ponownie. Uzależnij pracę nad wspólnym plikiem od częstej synchronizacji i komunikacji.',
        ('Nadpisz pierwszego autora przez git push --force. Konflikt jest zawsze i Git przyjmie oba pushe.', 0),
        ('Jeśli oba niezależne commity idą na tę samą gałąź, drugi push zwróci non-fast-forward.', 1/3),
    ),
    'prog-u-wspoldzielony-licznik-watki': (
        'Oba wątki czytają tę samą wartość i zapisują taki sam następnik, więc ginie aktualizacja. Mutex chroni odczyt-zapis, choć serializuje; liczniki lokalne sumujemy po join bez współdzielenia.',
        'Inkrementacja to nieatomowy odczyt i zapis, więc przeplot gubi aktualizacje. Użyj blokady albo atomowego fetch_add, który redukuje narzut blokady.',
        ('Licznik się przepełnia. Użyj volatile albo większego typu.', 0),
        ('Nieatomowy odczyt i zapis gubią inkrementacje. Użyj mutexu.', 2/3),
    ),
    'linux-systemd': (
        '```ini\n[Service]\nExecStart=/opt/app/serwer --port 8080\nUser=app\nRestart=on-failure\nMemoryMax=512M\n```',
        '[Service]\nUser = app\nMemoryMax = 536870912\nRestart = on-failure\nExecStart = /opt/app/serwer --port 8080',
        ('[Service]\nExecStart=/bin/false\nUser=root\nRestart=always\nMemoryMax=2M', 0),
        ('[Service]\nExecStart=/opt/app/serwer --port 8080\nUser=app\nRestart=on-failure\nMemoryMax=1G', .5),
    ),
    'git-revert-reset': (
        'Revert dopisuje commit odwracający zmiany, więc jest bezpieczny na wspólnym branchu. Reset --hard cofa wskaźnik i dostosowuje indeks oraz pliki robocze.',
        'Git revert zachowuje historię i tworzy commit odwrotny, dlatego wybierz go na współdzielonej gałęzi. Git reset --hard ustawia HEAD na wskazanym commicie i porzuca lokalne zmiany w śledzonych plikach.',
        ('Revert usuwa historię, a reset --hard tworzy nowy commit, dlatego bezpieczny jest reset.', 0),
        ('Revert tworzy commit odwracający. Reset --hard również dopisuje commit.', 1/3),
    ),
    'prog-h-porownanie-float': (
        'Binarne float zaokrąglają 0,1 i 0,2, a precyzja pośrednia może się różnić. Porównuj z tolerancją względną i absolutną, np. math.isclose.',
        'Ułamki dziesiętne nie mają tu skończonego rozwinięcia w podstawie 2; 32- i 64-bitowe obliczenia zaokrąglają inaczej. Porównaj |a-b| z tolerancją odpowiednią do skali.',
        ('Ułamki są dokładne. Używaj zawsze == i pomiń epsilon.', 0),
        ('Binarna reprezentacja 0.1 jest przybliżona. To powód błędu zaokrąglenia.', .5),
    ),
    'linux-potok': (
        "awk '{print $1}' access.log | sort | uniq -c | sort -n -r | head -n 5 | awk '{print $2, $1}'",
        "awk '{print $1}' < access.log | sort | uniq -c | sort --reverse --numeric-sort | head -n5 | awk '{printf \"%s %d\\n\", $2, $1}'",
        ('cat access.log', 0),
        ("awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -5", 0),
    ),
    'git-v-rebase-czy-merge': (
        'Merge zachowuje historię, przy rozbieżnych gałęziach dodaje commit scalający; wybierz go na wspólnej gałęzi. Rebase odtwarza commity ze zmienionymi hashami, więc porządkuj nim własną lokalną gałąź.',
        'Na publicznej gałęzi scal przez merge, który zachowa oba ciągi commitów. Dla prywatnych commitów rebase przepisuje historię w liniowy ciąg ze zmienionymi identyfikatorami.',
        ('Rebase zachowuje hashe, merge przepisuje wszystkie commity; rebase jest jedyną metodą dla wspólnej gałęzi.', 0),
        ('Merge tworzy commit scalający i zachowuje dotychczasowe commity.', 1/3),
    ),
    'prog-v-kolejnosc-blokad': (
        'Wątek z A czeka na B, a wątek z B czeka na A. To rzadkie, bo wymaga odpowiedniego przeplotu. Każdy ma brać blokady w tym samym porządku.',
        'Deadlock wynika z cyklu oczekiwania na siebie. Wystąpi tylko, gdy obie pierwsze blokady są zajęte równocześnie. Ustal globalną kolejność blokowania.',
        ('To zakleszczenie nie występuje nigdy; zwiększ limit RAM.', 0),
        ('Wątki wzajemnie czekają, bo trzymają po jednej z dwóch blokad. Dodaj sleep.', 1/3),
    ),
    'linux-sed': (
        "```bash\nsed -i.bak 's/localhost/0.0.0.0/g' conf.ini\n```\n-i edytuje plik w miejscu, a sufiks zachowuje kopię.",
        "sed -i '.bak' -e 's|localhost|0.0.0.0|g' conf.ini\nOpcja -i zapisuje zmiany bezpośrednio w pliku i odkłada oryginał jako conf.ini.bak.",
        ("sed -i 's/localhost/0.0.0.0/' conf.ini\n-i wybiera wyrażenie.", 0),
        ("sed -i.bak 's/localhost/0.0.0.0/g' conf.ini", .5),
    ),
    'git-remote-fetch': (
        '```bash\ngit fetch origin\ngit log HEAD..origin/main --oneline\n```\nFetch odświeża zdalne referencje, pull dodatkowo scala lub wykonuje rebase.',
        '`git fetch`; `git log --oneline main..origin/main`. Fetch pobiera bez integracji, pull pobiera i integruje zmiany.',
        ('git pull; git log origin/main..HEAD\nFetch scala, pull tylko pobiera.', 0),
        ('git fetch; git log origin/main..HEAD\nFetch nie scala, pull integruje przez merge.', .5),
    ),
    'clean-naming': (
        'Zmień `calc` na `calculate_total` i `d` na `records`.\nUsuń komentarze opisujące oczywistą pętlę.\nWydziel warunek do `is_eligible`.',
        'Nazwij `s` jako `total`.\nWyodrębnij `1.23` do stałej `MULTIPLIER`.\nZastąp komentarz o pętli opisem powodu stosowania mnożnika.',
        ('Popraw nazwy, komentarze i długość funkcji.', 0),
        ('Zmień `calc` na `calculate_total`.\nZmień `calc` na `calculate_total`.\nZmień `calc` na `calculate_total`.', 1/3),
    ),
    'basic-ls-find': (
        'ls -lh\ncd ..\ncat log.txt',
        'ls --long --human-readable\ncd ../\ncat -- log.txt',
        ('ls\ncd /tmp\nhead log.txt', 0),
        ('ls -l\ncd ..\nhead log.txt', 2/3),
    ),
    'basic-git-status': (
        'Git status pokazuje stan katalogu roboczego i indeksu. Git log --oneline wypisuje skróconą historię commitów.',
        '`git status` informuje o zmianach przed commitem. `git log --oneline` wyświetla po jednym wierszu na commit z krótkim hashem.',
        ('Status wypisuje historię commitów; log pokazuje pliki nieśledzone.', 0),
        ('git status pokazuje zmiany robocze; git log --oneline wyświetla status testów.', .5),
    ),
    'prog-wzorce': (
        '**1-C, 2-B, 3-A**',
        '3: A (Builder)\n1: C (Singleton)\n2: B (Strategy)',
        ('1-A, 2-C, 3-B', 0),
        ('1-C albo A, 2-B, 3-A', 2/3),
    ),
    'linux-tar': (
        'tar -czf proj.tar.gz proj\ntar -tzf proj.tar.gz\nmkdir -p out && tar -xzf proj.tar.gz -C out',
        'tar --create --gzip --file=proj.tar.gz proj\ntar --list --file=proj.tar.gz\ntar --extract --file=proj.tar.gz --directory=out',
        ('zip proj.tar.gz proj; cat proj.tar.gz; cp proj.tar.gz out', 0),
        ('tar -czf proj.tar.gz proj; tar -tzf proj.tar.gz; tar -xzf proj.tar.gz', 2/3),
    ),
    'git-u-strategia-scalania': (
        'Usuń artefakty generowane z indeksu, dodaj je do .gitignore i regeneruj w CI ze scalonych źródeł.',
        'Scal najpierw źródła, potem odtwórz artefakty z generatora. Jeśli muszą być wersjonowane, wyłącz automatyczne scalanie tekstowe dla nich przez .gitattributes.',
        ('Ręcznie sklej wygenerowane pliki po każdym konflikcie i force push na main.', 0),
        ('Nie śledź plików generowanych, ale zrezygnuj z ich ponownego generowania.', .5),
    ),
}


EXTRA = {
    'git-commit-amend': [
        ('git add b.txt\ngit commit --amend -m "fix: feat: dodaj b"', 0),
    ],
    'git-real-merge-branch': [
        ('echo x > f.txt\ngit add f.txt\ngit commit -m "feat: f"\ngit branch feature\ngit merge feature', 0),
    ],
    'linux-awk-sum': [
        ("""awk -F';' 'NR>1 && NR<=4 {s+=$3} END {printf "SUMA: %.2f\\n", s}' sales.csv""", 0),
    ],
    'linux-potok': [
        ("awk '{print $1}' access.log | sort -nr | uniq -c | awk '{$1=$1;print}' "
         "| sort -r | head -5 | awk '{print $2, $1}'", 0),
    ],
}


def trials(key):
    good, alternative, bad, partial = CASES[key]
    return [
        (None, 1), (good, 1), (alternative, 1), bad, partial,
        (good + '\nTo wszystko jest nieprawda.', 0), ('', 0), *EXTRA.get(key, ()),
    ]


@pytest.mark.parametrize('key,index,answer,expected', [
    pytest.param(key, index, answer, expected, id=f'{key}-{index}')
    for key in CASES for index, (answer, expected) in enumerate(trials(key))
])
def test_author_cases(key, index, answer, expected):
    if key in EXEC and require_host_isolation():
        pytest.skip('próby poleceń wymagają izolowanego workera')
    task = get_task(key)
    if answer is None:
        answer = reference_solution(task)
    score, detail = evaluate_response_b(task, answer)
    assert not detail.startswith('POMINIĘTO: INFRASTRUKTURA'), detail
    assert score == pytest.approx(expected), (index, detail)


@pytest.mark.parametrize('key', CASES)
def test_prompt_is_not_an_answer(key):
    task = get_task(key)
    assert evaluate_response_b(task, build_user_prompt(task))[0] == 0
