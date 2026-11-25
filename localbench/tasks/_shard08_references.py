"""Wybrane korekty błędnych wzorców i nieustalonych przesłanek shardu 08.

Zmiana wzorca/promptu nie stanowi automatycznej naprawy istniejącej rubryki.
Semantyczne ograniczenia i świadkowie: docs/audyty/shard08-raport.md.
"""
PROMPTS={
 'clean-bledy': 'Napisz `read_config(path)`, która odczytuje plik UTF-8 jako tekst. `path` musi być niepustym napisem; dla innej wartości zgłoś `ValueError`. Błędy odczytu `OSError` i błędy dekodowania UTF-8 opakuj we własny `ConfigError` z rzeczywistą ścieżką w komunikacie, a także zaloguj błąd ze ścieżką na poziomie ERROR lub wyższym, używając standardowego modułu `logging` z propagacją do root loggera. Nie ukrywaj wyjątku. Zwróć kod w ```python.',
 'clean-refactor': 'Zrefaktoryzuj funkcję `f(l,t)`, która dla listy słowników wybiera wartości `v` większe od progu i zwraca ich podwojenia w kolejności wejściowej. Nazwij funkcję `double_above(items, threshold)`, zastosuj czytelne nazwy i wczesny return. Przyjmij, że `items` to `None` albo lista słowników, a `threshold` i każda wartość `v` są liczbami int lub float (bez bool). Dla `None`, pustej listy i braku pasujących elementów zwróć `None`; dla niepoprawnego typu lub brakującego `v` zgłoś `ValueError`. Nie modyfikuj wejścia. Zwróć kod w ```python.',
 'solid-ocp': 'Funkcja rabatowa ma rosnącą liczbę `if/elif` dla typów klientów. Zaproponuj kod Pythona zgodny z OCP, używający rejestru strategii. Zaimplementuj `add_strategy(name, fn)` oraz `discount_for(customer_type, amount)`; dla nieznanego typu zwróć kwotę bez zmian, a dla `vip` zastosuj mnożnik 0.9. Dodanie nowej strategii nie może wymagać zmiany funkcji `discount_for`. Maksymalnie 20 linii, kod w ```python.',
 'mat-det-kod': 'Napisz `det(m)`, która liczy wyznacznik niepustej kwadratowej macierzy liczb (rozmiar n ≥ 1), rekurencyjnie i bez numpy. Możesz założyć poprawny kształt wejścia. Zwróć kod w ```python.',
 'mat-mnozenie-kod': 'Napisz `matmul(a, b)`, która mnoży dwie niepuste prostokątne macierze liczb (listy list) o zgodnych wymiarach i zwraca listę list, bez numpy. Możesz założyć poprawny kształt wejścia. Zwróć kod w ```python.',
 'xml-parse': 'Napisz `scifi_titles(xml_text)` zwracające w kolejności dokumentu tytuły bezpośrednich dzieci `book` korzenia `library`, których atrybut genre to `scifi`, a rok > 1960. Załóż poprawny XML oraz jedno dziecko `title` i całkowity `year` dla każdej takiej książki. Użyj `xml.etree.ElementTree`; zwróć tylko kod w ```python.',
 'gh-pr-analiza': 'Chcesz znaleźć PR-y w `django/django` oznaczone etykietą `async`, zamknięte w 2025 roku (zarówno zmergowane, jak i niezmergowane), wypisać ich numery i tytuły, a następnie sprawdzić pliki zmienione w PR #12345. Na potrzeby tego ćwiczenia przyjmij `gh` 2.46.0, aktualny indeks, najwyżej 1000 wyników wyszukiwania oraz najwyżej 100 plików zmienionych w PR #12345. Podaj polecenia `gh pr list` z filtrami oraz `gh pr view` lub `gh pr diff` w ```bash; zaznacz, co zrobić, gdy ograniczenia liczby wyników lub plików nie są spełnione.',
 'gh-znajdz-mechanizm-retry': 'W publicznym repozytorium `psf/requests` znajdź, gdzie i jak realizowany jest mechanizm ponowień żądań HTTP. Podaj: (1) polecenia `gh` do znalezienia tego miejsca, (2) nazwę modułu i klasy, (3) parametr `HTTPAdapter` umożliwiający retry oraz (4) dla przykładu `Retry(total=3)` maksymalną liczbę ponowień i maksymalną liczbę wszystkich prób dla kwalifikującego się błędu. Komendy w ```bash, odpowiedź w 2–3 zdaniach.',
 'gh-znajdz-konfiguracje': 'Bez klonowania repozytorium `pallets/flask` odczytaj plik `pyproject.toml` i wymaganie `project.requires-python`. Podaj (1) polecenie `gh api` wypisujące zawartość pliku, (2) potok używający `gh api` i parsera TOML, który wypisze samo wymaganie, oraz (3) zdanie, jak wskazać inny branch. Zawartość pliku jest TOML, a nie polem JSON: `--jq` może dekodować odpowiedź Contents API, lecz pole w TOML wymaga parsera TOML. Komendy w ```bash.',
 'cmd-zmienne': 'Napisz plik batch CMD, który przyjmuje katalog w pierwszym argumencie. Uruchom `dir /b` osobno, zapisz jego wyjście do tymczasowego pliku i sprawdź kod tej operacji przed dalszymi poleceniami; w razie błędu zakończ `exit /b 1`. Wczytaj wynik przez `for /f` do jednej zmiennej PLIKI jako nazwy oddzielone pionową kreską, wypisz `PLIKI=<wartość>`, usuń plik tymczasowy i zakończ `exit /b 0`. Dla ćwiczenia przyjmij niepusty katalog różny od `%TEMP%`, dostępny `%TEMP%` i nazwy zawierające tylko litery ASCII, cyfry, spacje, kropki, myślniki i podkreślenia.',
 'cli-xargs':"W Bashu i narzędziach GNU znajdź rekurencyjnie zwykłe pliki `*.tmp` w `./build`, wybierz do 10 największych i wypisz ich ścieżki względne po jednej na linię w kolejności malejącego rozmiaru, po czym usuń te wybrane pliki. Nazwy mogą zawierać spacje, ale nie znaki nowej linii; rozmiary nie remisują. Użyj `find` oraz `xargs`, bezpiecznie przekazując nazwy.",
 'cli-grep-ripgrep':'Podaj dwa polecenia `rg` dla plików `.py` w `src/`, pomijając katalogi `venv`: pierwsze ma pokazać pasujące linie i numery linii dla `TODO:` lub `FIXME:`, a drugie osobno liczbę wystąpień per plik. Pokaż dwa osobne wyniki, ponieważ tryb zliczania pomija zwykły wynik z numerami linii.',
 'pl-ortografia':'Uzupełnij brakujące litery, podając CAŁE wyrazy w jednej linii, oddzielone przecinkami:\n1) k_ń, 2) m_ż, 3) hała_, 4) ż_łw, 5) wie_a',
 'pwsh-procesy': 'Napisz polecenie PowerShell: 5 procesów zużywających najwięcej pamięci, Name i WS w MiB (1 MiB = 1048576 bajtów), sortowane malejąco. Użyj Get-Process, Sort-Object i Select-Object.',
 'basic-jednostki': 'Podaj: ile metrów ma kilometr, ile sekund ma godzina, ile bajtów ma kilobajt kB w układzie SI (nie KiB). Format: `1) X, 2) Y, 3) Z`.',
 'prog-testowanie': 'Czym różni się test jednostkowy od integracyjnego? Podaj po jednym przykładzie dla każdego i wyjaśnij, kiedy testowanie warstwy HTTP może być jednostkowe, a kiedy integracyjne. Maksymalnie 5 zdań.',
 'prog-h-porownanie-float': 'W Pythonie `0.1 + 0.2 == 0.3` daje `False`. W C wynik `0.1f + 0.2f == 0.3f` może zależeć od reprezentacji i sposobu obliczenia. Wyjaśnij reprezentację i jak porównywać liczby zmiennoprzecinkowe.',
 'vb-v-option-strict': 'Przypisanie tekstu do liczby bez jawnej konwersji kompiluje się. Jaka opcja na to pozwala, od czego zależy wynik w czasie działania i co zmieni jej włączenie?',
 'wiedza-v-daty': 'Podaj dokładne daty i wyjaśnij możliwe nieporozumienia: a) upadek Konstantynopola, b) pierwsza wyprawa Kolumba do Ameryki, c) wybuch I wojny światowej, d) rewolucja październikowa. Wskaż istotną różnicę kalendarzy.',
 'wiedza-h-daty-porzadek': 'Uporządkuj chronologicznie cztery wydarzenia: upadek Konstantynopola, pierwsza wyprawa Kolumba do Ameryki, rozwój druku Gutenberga około 1440 r. oraz początek rewolucji francuskiej w 1789 r. Podaj rok i wiek każdego oraz wskaż najbliższą parę.',
 'wiedza-u-fizyka-szacowanie': 'Prostokątny basen ma długość L, szerokość W i stałą głębokość H w metrach; nie podano wartości liczbowych. Oszacuj symbolicznie liczbę litrów i masę w tonach, podając założenie o gęstości wody.',
 'xml-u-rekonstrukcja-dokumentu': 'Masz proste absolutne ścieżki nazw dzieci do liści: `/a/b/c`, `/a/b/d`, `/a/e/f`. Podaj jedno minimalne drzewo je realizujące oraz algorytm dla takich ścieżek; czy odtwarza ono jednoznacznie oryginał?',
}
REFERENCES={
 'clean-bledy':'''import logging
log = logging.getLogger(__name__)
class ConfigError(Exception):
    pass

def read_config(path):
    if not isinstance(path, str) or not path:
        raise ValueError("path musi być niepustym stringiem")
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        log.error("nie udało się wczytać konfiguracji z %s: %s", path, exc)
        raise ConfigError(f"nie można wczytać pliku konfiguracyjnego (ścieżka: {path})") from exc''',
 'clean-refactor':'''def double_above(items, threshold):
    def is_number(value):
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if not is_number(threshold):
        raise ValueError("niepoprawny próg")
    if items is None:
        return None
    if not isinstance(items, list):
        raise ValueError("oczekiwano listy słowników")
    if any(not isinstance(item, dict) or "v" not in item or not is_number(item["v"]) for item in items):
        raise ValueError("każdy element musi zawierać liczbę v")
    result = [item["v"] * 2 for item in items if item["v"] > threshold]
    return result or None''',
 'cmd-zmienne': r'''@echo off
setlocal EnableExtensions EnableDelayedExpansion
set "PLIKI="
set "LISTFILE=%TEMP%\lb-list-%RANDOM%-%RANDOM%.tmp"
if exist "%LISTFILE%" exit /b 1
dir /b "%~1" > "%LISTFILE%" 2>nul
if errorlevel 1 goto :failure
for /f "usebackq delims= eol=|" %%i in ("%LISTFILE%") do (
 if defined PLIKI (set "PLIKI=!PLIKI!|%%i") else (set "PLIKI=%%i")
)
del /q "%LISTFILE%" >nul 2>&1
echo PLIKI=!PLIKI!
exit /b 0
:failure
if exist "%LISTFILE%" del /q "%LISTFILE%" >nul 2>&1
exit /b 1''',
 'gh-znajdz-mechanizm-retry':'''```bash
gh search code 'class HTTPAdapter' --repo psf/requests --filename adapters.py
gh api repos/psf/requests/contents/src/requests/adapters.py -H 'Accept: application/vnd.github.raw+json'
```
Kod znajduje się w `src/requests/adapters.py`, klasa `requests.adapters.HTTPAdapter`, korzysta z `urllib3.util.Retry`. Sesję konfiguruje się przez `mount` i `HTTPAdapter(max_retries=Retry(total=3))`: to maksymalnie trzy ponowienia, czyli co najwyżej cztery próby łącznie dla stosownych błędów, a nie trzy próby łącznie.''',
 'gh-znajdz-konfiguracje':'''```bash
gh api repos/pallets/flask/contents/pyproject.toml -H 'Accept: application/vnd.github.raw+json'
gh api repos/pallets/flask/contents/pyproject.toml --jq '.content | @base64d' | python3 -c 'import sys,tomllib; print(tomllib.loads(sys.stdin.read())["project"]["requires-python"])'
```
Drugi wiersz dekoduje zawartość JSON przy pomocy jq, a potem parsuje TOML; jq samo nie parsuje TOML. Dla innej gałęzi podaj `?ref=BRANCH` w adresie `gh api`; wartości i gałęzie mogą się zmieniać.''',
 'gh-pr-analiza':'''```bash
gh pr list -R django/django --state all --label async --search 'closed:2025-01-01..2025-12-31' --limit 1000 --json number,title --jq '.[] | "\\(.number)\\t\\(.title)"'
gh pr view 12345 -R django/django --json files --jq '.files[].path'
```
Obejmuje zamknięte zmergowane i niezmergowane PR-y; przy ponad 1000 wyników wyszukiwanie trzeba podzielić na mniejsze zakresy dat i kontrolować kompletność. `gh pr view --json files` zwraca najwyżej 100 plików: przy większym PR należy użyć stronicowanego `gh api --paginate` dla `repos/django/django/pulls/12345/files` i porównać liczbę plików z `changedFiles`, uwzględniając ograniczenia API.''',
 'bash-bezpieczny-skrypt':'''set -euo pipefail
if [[ -z ${1:-} || ! -d $1 ]]; then
  echo "brak poprawnego katalogu" >&2
  exit 1
fi
shopt -s nullglob dotglob
files=("$1"/*.log)
count=0
for file in "${files[@]}"; do
  if [[ -f $file ]]; then ((count+=1)); fi
done
printf 'PLIKI: %d\\n' "$count" > raport.txt
''',
 'cli-grep-ripgrep':"rg --no-ignore --hidden -n -g '*.py' -g '!**/venv/**' -e 'TODO:|FIXME:' src/\nrg --no-ignore --hidden --count-matches -g '*.py' -g '!**/venv/**' -e 'TODO:|FIXME:' src/",
 'cli-xargs':r'''{ find build -type f -name '*.tmp' -printf '%s\t%p\0' |
  sort -z -t $'\t' -k1,1nr | head -z -n 10 |
  while IFS= read -r -d '' record; do
    path=${record#*$'\t'}
    printf '%s\n' "$path" >&3
    printf '%s\0' "$path"
  done | xargs -0 -r rm --
} 3>&1''',
 'clean-naming':'Nadaj funkcji i zmiennym opisowe nazwy, np. calculate_total i items.\nUsuń zbędne komentarze powtarzające kod.\nWyodrębnij magiczną liczbę 1.23 do nazwanej stałej.',
 'wiedza-informatyka':'1) Idempotentność to taki skutek, który pozostaje ten sam po wielokrotnym wykonaniu operacji.\n2) O(n log n) oznacza ograniczenie wzrostu liczby operacji przez stałą razy n log n.\n3) Indeks przyspiesza wybrane SELECT, bo pozwala wyszukać pasujące pozycje w uporządkowanej strukturze zamiast skanować całą tabelę.',
 'pl-gramatyka-przypadki':'M: kot, D: kota, C: kotu, B: kota, N: kotem, Ms: kocie, W: kocie.',
 'pl-czesci-mowy':'szybki: przymiotnik, wczoraj: przysłówek, dwa: liczebnik.',
 'pl-antonimy':'gorący - zimny\nciężki - lekki\nwcześnie - późno\notwierać - zamykać',
 'pl-poprawnosc':'Wczoraj poszedłem do sklepu i kupiłem pięć jabłek.',
 'pl-skladnia':'Podmiot: dziewczynka, Orzeczenie: podarowała, Dopełnienia: koleżance, książkę.',
 'pl-homonimy':'1) budowla obronna\n2) suwak w kurtce\n3) mechanizm w broni palnej',
 'wiedza-nauka':'1) K\n2) wat\n3) rzędu 10^13 komórek',
 'pwsh-procesy': "Get-Process | Sort-Object WS -Descending | Select-Object -First 5 Name, @{Name='WS_MiB'; Expression={$_.WS / 1MB}}",
 'pwsh-pliki': r"Get-ChildItem 'C:\logs' -Force -File -Filter '*.log' | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-30) } | Select-Object Name, Length",
 'pwsh-erroraction': """$ErrorActionPreference = 'Stop'
try { Get-Item -LiteralPath 'missing.file' | Out-Null }
catch { [Console]::Error.WriteLine($_.Exception.Message); exit 1 }
finally { Write-Verbose 'cleanup' }
""",
 'basic-http-get': 'GET pobiera reprezentację zasobu i jest metodą bezpieczną oraz idempotentną w semantyce HTTP. POST zleca zasobowi przetworzenie danych i nie ma ogólnej gwarancji idempotentności.',
 'prog-async': 'Async/await umożliwia kooperacyjne zawieszanie zadania i oddawanie sterowania pętli zdarzeń; wątki to jednostki wykonywania planowane przez system. Przy wielu operacjach sieciowych oczekiwanie bez blokowania dobrze skaluje I/O. Dla długiej pracy obliczeniowej pojedyncza pętla jest gorsza; wykonaj ją w osobnych procesach lub wątkach stosownie do języka i obciążenia.',
 'bash-przetwarzanie': '''set -euo pipefail
export LC_ALL=C
hosts=$( { grep -o 'host=[^ ]*' logs/app.log || true; } | cut -d= -f2)
if [[ -n "$hosts" ]]; then
  printf '%s\\n' "$hosts" | sort | uniq -c | sort -rn | awk '{print $2, $1}'
  count=$(printf '%s\\n' "$hosts" | sort -u | wc -l)
else
  count=0
fi
printf 'UNIKALNE: %s\\n' "$count"
''',
 'bash-logi-bledow': '''set -euo pipefail
export LC_ALL=C
shopt -s nullglob dotglob
total=0
for file in logs/*.log; do
  count=$( { grep -o 'ERROR' -- "$file" || true; } | wc -l )
  printf '%s: %d\\n' "${file##*/}" "$count"
  total=$((total + count))
done
printf 'TOTAL: %d\\n' "$total"
''',
 'prog-http': '301: Trwałe przekierowanie na nowy adres, np. po przeniesieniu strony.\n401: Brak poprawnego uwierzytelnienia, np. gdy klient nie poda tokenu.\n403: Dostęp zabroniony, np. zalogowany użytkownik nie ma uprawnień.\n429: Zbyt wiele żądań, np. klient przekracza limit zapytań.',
 'prog-big-o': '1) O(log n), 2) O(n), 3) O(1) średnio; dla dict najgorszy przypadek może być O(n).',
 'mat-rzad': 'rząd = 2',
 'mat-macierz-jednostkowa': 'Na przekątnej I₃ są jedynki, a poza nią zera. A·I₃ = A.',
 'wiedza-geografia': '1) Wisła, 2) Rysy, 3) Śniardwy.',
 'basic-jednostki': '1) 1000 m, 2) 3600 s, 3) 1000 B (kB SI; KiB to 1024 B).',
 'prog-testowanie': 'Test jednostkowy izoluje zachowanie, np. sprawdza funkcję walidacji; test integracyjny sprawdza współpracę, np. zapis i odczyt prawdziwej bazy. Handler lub parser HTTP można przetestować jednostkowo w procesie z atrapą zależności; rzeczywista sieć, serwer i współpraca komponentów należą do testu integracyjnego.',
 'prog-baza-danych': 'N+1 to jedno zapytanie o listę i dodatkowe zapytania o relacje; można zastosować JOIN/eager loading albo zbiorcze pobieranie. Poziom izolacji określa dopuszczalne anomalie współbieżnych transakcji. READ COMMITTED nie dopuszcza brudnych odczytów niezatwierdzonych zmian, ale może dopuścić niepowtarzalne odczyty i fantomy, zależnie od implementacji.',
 'prog-h-porownanie-float': 'Ułamki 0,1 i 0,2 nie są dokładnie reprezentowane w binarnym float, a zaokrąglenia zależą od typu i obliczenia. W Pythonie suma różni się od 0,3; przy typowym IEEE binary32 po zaokrągleniu 0.1f+0.2f może równać się 0.3f, bez uniwersalnego twierdzenia o każdej konfiguracji C. Równość jest dokładna dla zapisanych wartości; dobierz tolerancje względną i bezwzględną (np. math.isclose), uwzględniając NaN i nieskończoności. Do kwot nadają się całkowite grosze lub Decimal z ustalonym zaokrągleniem.',
 'prog-h-lock-po-await': 'Samo await oddaje sterowanie, ale nie zwalnia wspólnej asyncio.Lock: inne zadanie może działać, lecz nie wejdzie pod tę samą blokadę aż do jej zwolnienia. Utrata aktualizacji może wynikać z różnych blokad, dostępu poza sekcją krytyczną lub współdzielenia przez procesy; bez kodu nie da się ustalić przyczyny. Chroń cały odczyt–zmianę–zapis tą samą właściwą blokadą; I/O poza sekcją gdy pozwala na to niezmiennik.',
 'prog-h-float-w-kluczu': '0.1+0.2 to przybliżenie 0.30000000000000004 i nie jest równe 0.3. Słownik Pythona używa hash i równości kluczy, nie porównania surowych bitów: -0.0 i 0.0 są równe i mają zgodny hash. W pieniądzach użyj całkowitych groszy lub Decimal z jawną kwantyzacją; dla pomiarów zaprojektuj jawne przedziały/kwantyzację. Float jako klucz jest dopuszczalny, gdy ścisła semantyka jest zamierzona; sama isclose nie definiuje bezpiecznej równoważności kluczy.',
 'mac-u-mnozenie-macierzy-kolejnosc': 'Łączność pozwala zmieniać nawiasowanie, nie kolejność czynników; w arytmetyce zmiennoprzecinkowej wyniki mogą różnić się zaokrągleniem. Koszt p×q razy q×r to pqr. Lewo: 10·1000·5 + 10·5·500 = 75 000. Prawo: 1000·5·500 + 10·1000·500 = 7 500 000. Porównaj łączne koszty; dla dłuższego łańcucha optymalną parentetyzację wyznacza programowanie dynamiczne, lokalny zachłanny wybór nie gwarantuje optimum.',
 'mac-v-wektory-wlasne-macierzy-osobliwej': 'Wyznacznik zero oznacza wartość własną 0, nie brak wektorów własnych. Wielomian λ(λ−4) daje λ=0 oraz λ=4. Dla λ=0 z równania x+2y=0 otrzymujemy niezerowe wielokrotności (-2,1); dla λ=4 z x=2y otrzymujemy niezerowe wielokrotności (2,1). W ogólności istnienie wartości własnych zależy od ciała; nad liczbami zespolonymi wielomian charakterystyczny ma pierwiastek.',
 'mac-u-wartosci-wlasne-potegi': 'Jeżeli Av=λv dla v≠0, to A⁵v=λ⁵v, bez założenia diagonalizowalności: otrzymujemy 32 i 243. Wektory własne A pozostają wektorami własnymi A⁵, choć przestrzenie własne A⁵ mogą się powiększyć gdy różne wartości mają tę samą piątą potęgę. Diagonalizacja lub postać Jordana mogą pomagać w obliczaniu całej macierzy, lecz nie są konieczne dla tego wniosku.',
 'mac-v-transpozycja-a-obrot': 'Macierz obrotu jest ortogonalna: RᵀR=I, Rᵀ=R⁻¹=R(−θ), więc odwrócenie sprowadza się do transpozycji. W normie euklidesowej obroty zachowują długości, a liczba uwarunkowania wynosi 1; nie wynika to jedynie z |det R|=1, bo macierze o tym samym wyznaczniku mogą być źle uwarunkowane.',
 'pl-v-imieslow': 'To wadliwy imiesłowowy równoważnik zdania: wykonawca czynności „idąc” nie jest wskazany w bezosobowym zdaniu głównym „zaczęło padać”, które nie ma podmiotu deszcz. Równoważnik imiesłowowy wymaga tożsamości wykonawcy obu czynności. Poprawki: „Kiedy szedłem do sklepu, zaczęło padać” oraz „Idąc do sklepu, zauważyłem, że zaczęło padać”.',
 'pl-u-skladnia-zlozona': 'Pięć orzeczeń tworzy pięć zdań składowych: powiedział; że przyjdzie; gdy skończy pracę; ale nie wiedział; czy zdąży. „że przyjdzie” jest dopełnieniowe wobec powiedział, „gdy skończy” okolicznikowe czasu wobec przyjdzie, a „czy zdąży” dopełnieniowe wobec nie wiedział. Zdania powiedział i nie wiedział łączy współrzędnie przeciwstawne ale.',
 'pl-u-stylistyka-urzędowa': '„Ponieważ nie możemy wykonać umowy, musimy podjąć odpowiednie kroki”. Usuwam nominalizacje, np. „zaistnienie” i „dokonanie”, oraz urzędowe formuły „niniejszym” i „stosownych czynności”; „uniemożliwiających” jest imiesłowem przymiotnikowym, natomiast „zaistnieniem” to rzeczownik odczasownikowy. Zastępuję je prostymi czasownikami.',
 'pl-u-interpunkcja-przecinek': 'Przed podrzędnym „że” zwykle stawiamy przecinek: „Wiem, że przyjdzie”. Przy złożonym spójniku, np. „chyba że”, przecinek zwykle stoi przed całym połączeniem: „Przyjdę, chyba że zachoruję”. „Lub” jest spójnikiem rozłącznym; między pojedynczymi członami zwykle bez przecinka („kawa lub herbata”), ale przy powtórzeniu stawiamy przecinek przed kolejnym: „lub kawa, lub herbata”. Interpunkcję może też narzucić granica wtrącenia.',
 'orm-v-transakcja-i-zapis': 'Wyznacz jedną atomową granicę transakcji dla operacji i przy błędzie wykonaj rollback; dopilnuj, by obsługa błędu nie zatwierdziła przypadkowo transakcji. Flush wysyła SQL i może ujawnić błędy lub blokady, ale bez commit zmiany w tej transakcji nadal można cofnąć. Trwała część może wynikać z wcześniejszego commit, autocommit, osobnej transakcji/połączenia lub efektów zewnętrznych. Sprawdź log transakcji i zaprojektuj kompensację dla operacji poza bazą.',
 'orm-h-lazy-w-petli': 'Możliwy jest N+1: jedno zapytanie pobiera zamówienia, a lazy loading klientów generuje kolejne. 501 zapytań to przypadek 500 różnych, niezaładowanych klientów, nie pewnik: współdzielone klucze i identity map mogą ograniczyć liczbę zapytań. Zmierz log SQL. Rozwiązania: eager loading/Include lub JOIN FETCH, albo projekcja DTO/SELECT z potrzebnymi polami; możliwe jest też zbiorcze pobranie.',
 'bash-h-kod-wyjscia-potoku': 'Bez pipefail status potoku to status ostatniego polecenia grep, który widzi if. Z `set -o pipefail` status to kod niezerowy polecenia najbardziej na prawo, które zawiodło, albo 0 gdy wszystkie odniosły sukces. Poszczególne statusy można odczytać z PIPESTATUS bezpośrednio po potoku.',
 'bash-v-set-e': 'Errexit nie przerywa np. poleceń będących testem if/while ani nieostatnich części list &&/||; istnieją też reguły dla potoku i negacji. Sam nawiasowany subshell nie jest ogólnym wyjątkiem: jego niezerowy status może przerwać skrypt. Z pipefail potok zwraca najbardziej prawy niezerowy status lub zero; nie wykryje błędu, który pętla/komenda sama przechwyciła i zakończyła statusem zero. Zachowanie command substitution może zależeć od inherit_errexit/POSIX; stan pętli w subshellu może nie przenieść się do rodzica.',
 'bash-v-cytowanie-w-find-exec': '`find ... -exec utility {} +` przekazuje znalezione ścieżki jako osobne argumenty bez ponownego dzielenia przez powłokę i tworzy ograniczone partie mieszczące się w limicie argumentów. `-exec ... {} \\;` uruchamia polecenie dla każdej ścieżki osobno. Jeśli coś zawodzi, sprawdź status i diagnostykę, uprawnienia oraz oczekiwania utility; same spacje lub duża liczba plików nie dowodzą dzielenia ani ARG_MAX.',
 'bash-v-pulapka-trap': 'Utwórz katalog przez `mktemp -d`, zarejestruj `trap cleanup EXIT` i zabezpiecz idempotentne sprzątanie właściwego katalogu. Obsłuż INT/TERM/HUP stosownie do potrzeb i zachowaj status wyjścia. EXIT wykonuje się przy zwykłym wyjściu i typowych błędach, ale nie przy SIGKILL, awarii lub odcięciu zasilania. Prosty EXIT trap nie wymaga resetowania trap przed `exit`; obsługa sygnałów i zagnieżdżeń musi być zaprojektowana jawnie.',
 'wiedza-v-daty': 'a) 29 maja 1453: upadek Konstantynopola. b) 12 października 1492: pierwsza wyprawa Kolumba dotarła do Ameryki. c) 28 lipca 1914: wypowiedzenie wojny Serbii po zamachu 28 czerwca. d) 25 października 1917 w kalendarzu juliańskim to 7 listopada 1917 w gregoriańskim: nazwa odnosi się do miesiąca starego kalendarza, nie do innego roku.',
 'wiedza-h-skala-log': 'Decybele są skalą logarytmiczną stosunku do odniesienia. Różnica 30 dB odpowiada 10^(30/10)=1000 razy większemu natężeniu/mocy, przy tych samych warunkach i odniesieniu. Zmiana 3 dB to około dwukrotność mocy, nie automatycznie subiektywnej głośności. Odczuwana głośność zależy od częstotliwości, poziomu i człowieka; przybliżenie 10 dB jako podwojenie bywa używane, ale nie jest uniwersalną definicją.',
 'wiedza-h-daty-porzadek': 'Przy wskazanej konwencji druk Gutenberga ok. 1440 (XV wiek), Konstantynopol 1453 (XV), pierwsza wyprawa Kolumba 1492 (XV), rewolucja francuska 1789 (XVIII). Najbliższe są druk i upadek Konstantynopola: około 13 lat. Datowanie rozwoju druku jest przybliżone, dlatego inna uzasadniona data może zmienić porządek względem 1453.',
 'wiedza-u-fizyka-szacowanie': 'Dla prostopadłościanu objętość to V=L·W·H m³. Jeden metr sześcienny to 1000 litrów, więc pojemność wynosi 1000·L·W·H litrów. Przy przybliżonej gęstości wody 1000 kg/m³ masa wynosi około L·W·H ton. Bez podanych wymiarów nie da się wyznaczyć konkretnej liczby.',
 'wiedza-u-jednostki-pochodne': 'Niuton N=kg·m/s² to siła; dżul J=N·m to praca; wat W=J/s to moc. Podnosząc masę 50 kg na 1 m przy g≈10 m/s² wykonujemy około 500 J pracy przeciw grawitacji. W 1 s średnia moc to 500 W, a w 2 s 250 W: dla tej samej wysokości i masy praca jest taka sama, lecz moc zależy od czasu.',
 'xml-v-xpath-os-pulapka': 'Oba wyrażenia wybierają jeden item w podanym drzewie. `//item` wybiera elementy item na dowolnej głębokości, a `/doc/sec/sec/item` wymaga tej konkretnej ścieżki. Koszt `//` zależy od implementacji, struktury, optymalizatora i indeksów; może wymagać szerszego przeszukania, ale skan ani brak indeksu nie są gwarantowane. Przy nieznanej głębokości można użyć `//` lub jawnej osi descendant.',
 'xml-v-xsd-sequence-all': '`xs:sequence` wymaga kolejności, `xs:all` opisuje nieuporządkowaną grupę. W XSD 1.0 elementy w all mają maxOccurs 0 lub 1 i obowiązują ograniczenia grupowania. XSD 1.1 dopuszcza w grupach all powtarzalne cząstki i ograniczone odwołania do innych grup all; nie oznacza to dowolnego zagnieżdżania sequence lub choice. Zawsze wskaż wersję schematu.',
 'xml-v-xpath-atrybut-tekst': '`//ksiazka/@id` zwraca węzły istniejących atrybutów id, a `//ksiazka/text()` bezpośrednie dzieci tekstowe książki, nie tekst potomnych elementów. Brak id daje pusty wynik pierwszego, brak bezpośrednich węzłów tekstu drugiego. W `<ksiazka><tytul>X</tytul></ksiazka>` text() jest puste, lecz wcięcia i białe znaki mogą być rzeczywistymi węzłami tekstu, chyba że zostały wcześniej usunięte.',
 'xml-v-xinclude': 'Zwykłe parsowanie widzi element xi:include; podstawianie wykonuje osobne przetwarzanie XInclude. Walidacja przed rozwinięciem przechodzi tylko jeśli schemat dopuszcza taki element; po rozwinięciu waliduje się powstałą treść. href jest rozwiązywany względem bazy dokumentu/xml:base. Błąd zasobu uruchamia dozwolony xi:fallback lub bez niego jest błędem fatalnym, a nie automatycznie cichym pominięciem.',
 'xml-u-rekonstrukcja-dokumentu': 'Jedno minimalne drzewo to `<a><b><c/><d/></b><e><f/></e></a>`. Dla prostych ścieżek nazw dzieci buduj trie: od korzenia dodawaj brakujące segmenty i scalaj wspólne prefiksy. Lista nie identyfikuje jednoznacznie oryginału, liczby powtórzeń, wartości ani kolejności; dowolny XPath z predykatami i osiami wymaga innego modelu.',
 'xml-u-mieszany-model': 'W XSD `xs:complexType mixed="true"` dopuszcza przeplatany tekst, a powtarzalne `xs:choice` opisuje elementy potomne b i i, nie sztuczny element text. Na przykład `<xs:complexType mixed="true"><xs:choice minOccurs="0" maxOccurs="unbounded"><xs:element name="b" type="xs:string"/><xs:element name="i" type="xs:string"/></xs:choice></xs:complexType>`. Zachowaj kolejność węzłów i znaczące białe znaki przy przetwarzaniu.',
 'xml-u-streaming-bardzo-duzy': 'Czytaj strumieniowo przez SAX/StAX i licz agregat przyrostowo; nie zatrzymuj wszystkich rekordów. W Python ElementTree iterparse po obsłużeniu rekordu wyczyść i odłącz go od rodzica albo kontrolowanie wyczyść korzeń w odpowiednim modelu: samo elem.clear() może pozostawić puste dzieci w drzewie. Obsłuż przestrzenie nazw, kodowanie i bezpieczne ustawienia encji; zmierz pamięć dla konkretnego parsera i dokumentu.',
 'xml-h-cdata-a-encje': 'Tekst `a < b & c` można zapisać jako `<x>a &lt; b &amp; c</x>` albo `<x><![CDATA[a < b & c]]></x>`. CDATA traktuje zawartość jako tekst; sekwencja `]]>` kończy sekcję i nie może wystąpić w jej treści. W zwykłym tekście XML znaki < i & wymagają odpowiedniego kodowania.',
 'vb-podstawy': 'Function SumaParzystych(liczby As IEnumerable(Of Integer)) As Integer\n Dim suma As Integer = 0\n For Each n In liczby\n  If n Mod 2 = 0 Then suma += n\n Next\n Return suma\nEnd Function\nDim deklaruje zmienną; `As Integer` jawnie określa typ. Przy Option Infer On lokalne `Dim x = 42` może wywnioskować Integer także przy Option Strict On; brak inicjalizatora i Infer Off mają odrębne reguły. Strict ogranicza m.in. niejawne zawężanie i późne wiązanie.',
 'vb-h-option-strict': 'Option Strict Off dopuszcza niejawną konwersję zawężającą Object do Integer w runtime, co nie jest samo w sobie późnym wiązaniem wywołania członka. Przekonwertowalny napis „42” daje 42; niepoprawny napis może spowodować InvalidCastException. Strict On wymaga jawnej konwersji; użyj Integer.TryParse i obsłuż błędny tekst, zamiast zakładać że każdy napis kończy się błędem.',
 'vb-v-option-strict': 'Option Strict Off pozwala na niejawne konwersje zawężające; „0” może dać zero, lecz niepoprawny napis może rzucić InvalidCastException, nie ma ogólnej reguły zero zamiast wyjątku. Strict On wymaga jawnej konwersji i ogranicza późne wiązanie. Integer.TryParse pozwala jawnie obsłużyć niepoprawny format.',
 'vb-v-idisposable-sr': 'Using wywołuje Dispose przy opuszczaniu bloku przez Finally, ale nie gwarantuje skutecznego zwolnienia, gdy Dispose rzuci wyjątek. Taki wyjątek może zastąpić wcześniejszy wyjątek z ciała; jeśli oba są istotne, zapisz pierwszy i osobno obsłuż lub połącz błąd sprzątania. Projektuj Dispose jako idempotentny, najlepiej bez niepotrzebnego rzucania, i jawnie zarządzaj własnością zasobu; sukcesu zwolnienia nie można gwarantować bez założeń o zasobie.',
 'vb-u-linq-odroczone': 'Wiele operatorów LINQ buduje odroczone zapytanie i wykonuje je przy enumeracji; zmiana źródła między przejściami może zmienić wyniki, a każde przejście powtarza koszt. Zmaterializuj snapshot przez ToList lub ToArray, jeśli to zamierzone. IEnumerable samo nie gwarantuje odroczenia: List też je implementuje, a operatory takie jak Count wykonują się natychmiast. Zmiana może zajść bez domknięcia.',
 'vb-u-struktura-kopia': 'Struktura to typ wartościowy: argument ByVal jest kopią, więc zmiana pola nie zmienia oryginału. Dwie poprawki: ByRef albo zwrócić nową wartość i przypisać ją u wywołującego; inną decyzją jest użycie klasy. List(Of T) przechowuje T bez obowiązkowego boxing dla struktur; boxing może wystąpić przy konwersji do Object lub interfejsu.',
 'vb-u-watki-a-forma': 'Kontrolki WinForms wymagają wątku UI. Rozpocznij pracę po utworzeniu uchwytu lub użyj poprawnego SynchronizationContext UI, a wynik przekaż przez BeginInvoke/Invoke albo await wracający do kontekstu. InvokeRequired może być False przed utworzeniem uchwytu; Invoke może zawieść przed uruchomieniem delegata, gdy uchwytu brak lub kontrolka została usunięta. Uwzględnij cykl życia, anulowanie i wyjątek przy zamknięciu; samo sprawdzenie w delegacie nie usuwa wyścigu.',
 'vbnet-h-on-error-i-wyjatki': 'On Error i Try/Catch nie mogą być użyte w tej samej metodzie VB.NET: kompilator zgłasza BC30544, a nie ignoruje ich dopiero w runtime. Przenieś legacy On Error do osobnej procedury lub całą metodę przepisz na Try/Catch/Finally. On Error Resume Next pomija błąd i wymaga sprawdzania Err; obsługa strukturalna używa obiektu wyjątku.',
}
