# -*- coding: utf-8 -*-
"""Dane etapu 35, czesc U — 32 zadania (krotki 6-polowe).

Format: (key, domain, title, prompt, groups, solution)
Poziom U = difficulty 5. Regula twarda: grupy `must_have` NIE moga trafiac w prompt.
"""

U1 = [
    (
        'wiedza-u-doba-gwiazdowa',
        'wiedza',
        'Wiedza: doba gwiazdowa a słoneczna (U)',
        ('Dlaczego doba gwiazdowa trwa krócej niż słoneczna o około cztery minuty? Wyprowadź to z ruchu '
 'Ziemi, nie podawaj gotowej liczby.'),
        [['obrot', 'obraca', 'obrót'],
 ['wokół słońca', 'wokol slonca', 'orbie', 'orbicie', 'krąży', 'krazy'],
 ['366,24', '365,24', 'o jeden pełny obrót', 'o jeden pelny obrot'],
 ['3 minut 56', '3 min 56', '1/366', 'trzy minuty pięćdziesiąt', 'trzy minuty piecdziesiat']],
        ('Doba słoneczna to czas, po którym Słońce wraca na ten sam południk. Przez ten czas Ziemia nie '
 'tylko się OBRACA, ale też przesuwa się po ORBICIE WOKÓŁ SŁOŃCA — a więc Słońce na niebie zdążyło '
 'się przesunąć i Ziemia musi obrócić się o kawałek więcej niż pełny obrót. W ciągu roku jest o '
 'jeden pełny obrót więcej niż dób słonecznych: 366,24 obrotów na 365,24 dób, czyli jedna doba '
 'gwiazdowa to 365,24/366,24 doby słonecznej. Różnica to 1/366 doby, czyli około 3 minut 56 sekund '
 '— w zaokrągleniu cztery minuty. Doba gwiazdowa liczona jest względem gwiazd, które są tak '
 'daleko, że ich kierunek się nie zmienia, więc odpowiada jednemu obrotowi w układzie inercjalnym.'),
    ),
    (
        'rozum-u-trzy-etykiety',
        'rozumowanie',
        'Rozumowanie: trzy pudełka i wszystkie etykiety błędne (U)',
        ('Są trzy pudełka: jedno z samymi jabłkami, jedno z samymi pomarańczami, jedno z jednymi i '
 'drugimi. Wszystkie trzy etykiety są błędne. Wolno wyjąć jeden owoc z jednego pudełka. Z którego '
 'pudełka wyjąć i jak po tym jednym owocu ustalić zawartość wszystkich trzech?'),
        [['jabłka i pomarańcze', 'jablka i pomarancze', 'mieszanki', 'mieszanka'],
 ['wystarczy jeden', 'jeden owoc rozstrzyga', 'rozstrzyga'],
 ['na pewno nie ma mieszanki', 'nie ma mieszanki', 'na pewno', 'wyłącznie jabłka'],
 ['bezpieczeństw', 'bezpieczenstw', 'pewność', 'pewnosc', 'rozstrzyga']],
        ('Owoc trzeba wyjąć z pudełka oznaczonego JABŁKA I POMARAŃCZE. Ponieważ wszystkie etykiety są '
 'BŁĘDNE, w tym pudełku na pewno NIE ma mieszanki — są w nim wyłącznie jabłka albo wyłącznie '
 'pomarańcze. Jeden owoc rozstrzyga: jeśli wyjmiemy jabłko, to pudełko zawiera same jabłka. Wtedy '
 'pudełko z etykietą „pomarańcze” nie może zawierać pomarańczy (etykieta błędna) ani samych jabłek '
 '(te już są) — więc jest to MIESZANKA, a pudełko z etykietą „jabłka” zawiera same pomarańcze. '
 'Wystarczy JEDEN owoc, bo etykiety mówią, czego w pudełku NIE MA. Wybór innego pudełka nie daje '
 'tej pewności: w pudełku „jabłka” mogą być same pomarańcze albo mieszanka, więc jeden owoc nie '
 'rozstrzyga, a w „pomarańczach” analogicznie. Kluczem jest pudełko, którego etykieta wyklucza '
 'dwie możliwości naraz.'),
    ),
    (
        'instr-u-kazde-zdanie-inne',
        'instrukcje',
        'Instrukcje: każde zdanie z innym początkiem (U)',
        ('Napisz cztery zdania o elastycznej organizacji obowiązków. Każde zdanie musi zaczynać się inną '
 'literą, żadne nie może zawierać litery „w”, a ostatnie musi kończyć się słowem „efekty”.'),
        [['pandemia', 'elastyczny', 'komunikacja', 'skuteczność'],
 ['dojazd', 'dojazdów', 'miejsca zatrudnienia', 'cyfrowych'],
 ['cyfrowych', 'dyscypliny', 'komunikacja z zespołem'],
 ['zadaniowo', 'godzinach', 'efekty']],
        ('Pandemia zmieniła sposób, w jaki ludzie myślą o miejscu zatrudnienia. Elastyczny tryb działania '
 'pozwala unikać codziennych dojazdów. Komunikacja z zespołem przeniosła się do narzędzi '
 'cyfrowych, które wymagają dyscypliny. Skuteczność bywa większa, gdy efekty liczy się zadaniowo, '
 'a nie po godzinach. Każde zdanie zaczyna się inną literą, żadne nie zawiera litery „w” ani słowa '
 '„praca”, tak jak wymagały instrukcje.'),
    ),
    (
        'kod-u-klucz-a-czas',
        'kod',
        'Kod: klucz cache liczony z czasu (U)',
        ('System cache’uje wynik pod kluczem, który zawiera znacznik czasu zaokrąglony do minuty. Raz na '
 'jakiś czas dwa żądania dostają różne wyniki dla tych samych danych. Dlaczego?'),
        [['granic', 'przełom', 'przelom', 'zmian minut', 'zmiana minuty'],
 ['dwa żądania', 'dwa zadania', 'oba żądania', 'różne klucze', 'rozne klucze'],
 ['dane', 'parametr', 'argument'],
 ['tożsamoś', 'tozsamos', 'identyfikator', 'na podstawie danych', 'z danych']],
        ('Klucz zależny od GRANICY minuty: dwa żądania przychodzące po dwóch stronach przełomu minuty '
 'dostają RÓŻNE KLUCZE, mimo że DANE są te same — więc cache traktuje je jako osobne wpisy i liczy '
 'wynik dwa razy. Objaw „raz na jakiś czas” wynika właśnie z rzadkości trafienia w granicę. '
 'Poprawny klucz powinien zależeć wyłącznie od TOŻSAMOŚCI wejścia (DANYCH i PARAMETRÓW, które '
 'wpływają na wynik), a nie od chwili obliczenia. Jeśli trzeba unieważniać wpisy z czasem, robi '
 'się to przez TTL na wpisie, a nie przez wbudowanie czasu w klucz. Wtedy dwa żądania w tej samej '
 'sekundzie dostają ten sam wpis.'),
    ),
    (
        'debug-u-dwa-objawy-jedna-przyczyna',
        'debug',
        'Debug: dwa różne objawy, jedna przyczyna (U)',
        ('Po wdrożeniu raporty pokazują zaniżone sumy, a równocześnie czas odpowiedzi wzrósł trzykrotnie. '
 'Nikt nie zmieniał logiki sumowania. Jaka jedna zmiana może tłumaczyć oba objawy?'),
        [['indeks', 'index'],
 ['brak', 'usun', 'usunięt', 'usuniet'],
 ['skan', 'pełn', 'peln', 'sekwencyjn', 'przejrz', 'przejrz'],
 ['duplikat', 'powtórz', 'powtorz', 'zduplikowan', 'join']],
        ('Zmiana wspólna dla obu objawów to USUNIĘCIE INDEKSU (albo zmiana planu zapytania, która sprawia, '
 'że indeks nie jest używany). Skutek pierwszy: zapytanie idzie pełnym SKANEM, więc czas rośnie — '
 'stąd trzykrotne spowolnienie. Skutek drugi: przy skanie i ZŁĄCZENIU bez indeksu (albo przy '
 'zmianie planu na taki, który dubluje wiersze) wynik zawiera DUPLIKATY albo gubi część wierszy, a '
 'niezależne sumowanie po takich danych daje zaniżone lub zawyżone sumy. Dodatkowo „raz na jakiś '
 'czas” zmiana planu może wynikać z przestarzałych statystyk. Diagnostyka: porównać plan wykonania '
 'przed i po wdrożeniu, sprawdzić liczbę wierszy wejściowych do agregacji. Wniosek: dwa pozornie '
 'niezależne objawy mają jedną przyczynę w warstwie dostępu do danych, a nie w logice biznesowej.'),
    ),
    (
        'dane-u-kpi-nie-monotoniczne',
        'dane',
        'Dane: wskaźnik liczony na dwóch różnych mianownikach (U)',
        ('Wskaźnik konwersji liczony jako „zamówienia / wejścia” spadł, choć liczba zamówień wzrosła. Jak '
 'to możliwe i jak sprawdzić, czy to prawdziwy spadek?'),
        [['mianownik', 'mianowniku', 'denominator'],
 ['wejść', 'wejsc', 'wejścia', 'wejscia', 'ruch'],
 ['kampanii', 'intencji zakupu', 'sprowadza dużo osób', 'sprowadza duzo osob'],
 ['segment', 'kohort', 'rozbij', 'grupy', 'źródł', 'zrodl']],
        ('Wskaźnik to iloraz, więc rośnie także wtedy, gdy rośnie MIANOWNIK przy słabszym wzroście '
 'licznika. Skoro liczba WEJŚĆ wzrosła mocniej niż zamówień, iloraz spada, mimo że wartości '
 'bezwzględne rosną. To nie błąd, tylko skutek zmiany ruchu — często po kampanii, która sprowadza '
 'dużo osób o niższej intencji zakupu. Sprawdzenie: rozbić wskaźnik na SEGMENTY albo KOHORTY '
 '(źródło ruchu, urządzenie, nowi vs powracający) i policzyć go w każdej grupie osobno. Jeśli w '
 'każdej grupie wskaźnik jest stabilny, a całość spadła, to efekt mieszania (Simpson) — zmienił '
 'się skład ruchu, nie skuteczność. Decyzja powinna opierać się na porównaniu grup, a nie na '
 'zagregowanej liczbie.'),
    ),
    (
        'prog-u-lock-a-await',
        'programowanie',
        'Programowanie: blokada trzymana przez cały await (U)',
        ('Usługa przetwarza żądania sekwencyjnie, choć działa w wielu wątkach. Blokada jest założona '
 'poprawnie, a mimo to drugie żądanie czeka, aż pierwsze skończy operację sieciową. Co przedłuża '
 'sekcję krytyczną i jak ją skrócić?'),
        [['await', 'asynchroniczn', 'operacj sieciow', 'operacji sieciowej'],
 ['w sekcji', 'wewnątrz', 'całej', 'trwa'],
 ['zmniejsz', 'zawęzi', 'zawez', 'skróc', 'skroc', 'tylko odczyt'],
 ['stan', 'kopi', 'odczytaj', 'zapisz wynik', 'poza blokad']],
        ('Sekcja krytyczna obejmuje cały AWAIT, czyli OPERACJĘ SIECIOWĄ, która trwa setki milisekund. '
 'Blokada jest trzymana przez cały ten czas, więc pozostałe wątki czekają — usługa staje się '
 'sekwencyjna, choć wygląda na równoległą. Naprawa: ZAWĘZIĆ sekcję krytyczną do samego ODCZYTU '
 'albo zapisu STANU, a operację sieciową wykonać POZA blokadą. Wzorzec: pod blokadą skopiuj '
 'potrzebny STAN i ustaw znacznik „w toku”, zwolnij blokadę, wykonaj żądanie, potem pod blokadą '
 'ZAPISZ WYNIK. Trzeba wtedy obsłużyć równoległe żądania o ten sam zasób (dedup po kluczu). '
 'Zasada: w sekcji krytycznej nie ma miejsca na oczekiwanie — ani na I/O, ani na inne blokady.'),
    ),
    (
        'cs-u-task-run-synchronizacja',
        'csharp',
        'C#: `Task.Run` wokół kodu synchronicznego (U)',
        ('Metoda synchroniczna jest opakowana w `Task.Run` i wywoływana z kodu asynchronicznego. Aplikacja '
 'pod obciążeniem przestaje odpowiadać. Co jest źle i jak to naprawić?'),
        [['przenosi pracę', 'przenosi prace', 'nie czyni jej asynchroniczną', 'nie czyni'],
 ['puli wątków', 'puli watkow', 'wątki puli', 'watki puli'],
 ['zajm', 'blokuj', 'wyczerp', 'wyczerpuj', 'dusz', 'głod'],
 ['async', 'await', 'prawdziwie asynchroniczn', 'i/o']],
        ('`Task.Run` tylko PRZENOSI pracę na inny WĄTEK z PULI — nie czyni jej asynchroniczną. Wywoływany '
 'kod blokuje wątek na czas operacji wejścia/wyjścia, więc przy dużym obciążeniu wszystkie wątki '
 'puli są ZAJĘTE i kolejne żądania czekają, aż się zwolnią — aplikacja przestaje odpowiadać '
 '(wyczerpanie puli wątków). Naprawa: sięgnąć do PRAWDZIWIE asynchronicznych API (metody z Async i '
 'await), zamiast opakowywać kod synchroniczny. Task.Run jest uzasadniony tylko dla pracy CPU — i '
 'wtedy trzeba ograniczać równoległość. Dodatkowa pułapka: await bez ConfigureAwait(false) w '
 'bibliotece potrafi przenieść kontynuację na wątek wywołujący i pogłębić problem.'),
    ),
    (
        'pl-u-imieslow-bierny',
        'polski',
        'Polski: imiesłów bierny a strona bierna (U)',
        ('W zdaniach „Drzwi zostały zamknięte” i „Zamknięte drzwi skrzypiały” ten sam wyraz pełni różne '
 'funkcje. Wyjaśnij różnicę i podaj, jak to sprawdzić.'),
        [['imiesłów', 'imieslow'],
 ['orzeczen', 'orzeczeni', 'czasownik', 'form czasownik'],
 ['przydawk', 'określa rzeczownik', 'okresla rzeczownik'],
 ['zostały', 'zostaly', 'zostać', 'zostac', 'być', 'byc']],
        ('W pierwszym zdaniu „zamknięte” jest częścią ORZECZENIA (strona bierna z czasownikiem posiłkowym '
 '„zostały”), więc mówi o czynności wykonanej nad podmiotem. W drugim „zamknięte” jest PRZYDWĄKĄ — '
 'określa rzeczownik „drzwi”, opisując ich stan, a orzeczeniem jest „skrzypiały”. Formalnie to ten '
 'sam IMIESŁÓW BIERNY, ale funkcja zależy od tego, czy towarzyszy mu forma czasownika posiłkowego '
 'i czy wyrażenie tworzy orzeczenie. Sprawdzenie: usuń wyraz z zdania — jeśli zdanie traci '
 'orzeczenie i się rozpada, był to orzeczeniowy składnik strony biernej; jeśli zdanie nadal ma '
 'orzeczenie („skrzypiały”), to przydawka. Druga próba: postaw pytanie „co zrobiono?” (orzeczenie) '
 'versus „jakie drzwi?” (przydawka).'),
    ),
    (
        'en-u-cleft-sentences',
        'angielski',
        'English: cleft sentences and emphasis (U)',
        ('Rewrite: „The manager approved the budget.” — putting emphasis on the manager, then on the '
 'budget. Explain what changes and why.'),
        [['it was', "it's", 'it is'],
 ['who', 'that approved', 'that did'],
 ['what', 'all that', 'the thing that'],
 ['nie zmienia', 'does not change', 'same meaning', 'znaczenia']],
        ('Emphasis on the manager: „It was the MANAGER who approved the budget.” Emphasis on the budget: '
 '„It was the BUDGET that the manager approved.” Both are CLEFT sentences: they split one clause '
 'into two, putting the focused element after „it was” and the rest in a relative clause. What '
 'changes is only the information STRUCTURE — what the sentence presents as new or contrastive. '
 'The proposition DOES NOT CHANGE: in both cases, and in the original, the manager approved the '
 'budget. A third option, a WHAT-cleft, puts the focus on the action: „What the manager approved '
 'was the budget.” In Polish: szyk zdania i konstrukcja z „to” pełnią tę samą rolę co angielska '
 'kolejność członów.'),
    ),
    (
        'ts-u-wariancja-funkcji',
        'typescript',
        'TypeScript: kontrawariancja parametrów (U)',
        ('Funkcja przyjmująca `Animal` jest przypisana do zmiennej typu `(d: Dog) => void` i kompilator to '
 'akceptuje. Czy to bezpieczne i kiedy zawodzi?'),
        [['kontrawariancj', 'kontrawariantn', 'kontrawariancja'],
 ['typowo bezpieczne', 'jest typowo bezpieczne', 'dla funkcji'],
 ['metod', 'bivariancj', 'bivariancja', 'dwukierunkow'],
 ['dostanie kota', 'dostanie kota', 'gdy funkcja dostanie', 'przechodzi']],
        ('W systemach typów parametr funkcji jest KONTRAWARIANY: funkcja przyjmująca szerszy typ (Animal) '
 'może być użyta tam, gdzie oczekuje się funkcji przyjmującej węższy (Dog) — bo poradzi sobie z '
 'każdym psem. To jest typowo BEZPIECZNE dla funkcji, ale TypeScript jest celowo liberalny: dla '
 'METOD (i właściwości funkcyjnych deklarowanych w interfejsach) stosuje BIVARIANCJĘ, czyli '
 'dopuszcza też kierunek odwrotny. Dlatego przypisanie funkcji oczekującej Dog do zmiennej typu '
 'szerszego przechodzi — i to właśnie ZAWODZI, gdy funkcja dostanie kota. Ta liberalność jest '
 'wyjątkiem dla kompatybilności z istniejącym kodem. Włączenie `strictFunctionTypes` przywraca '
 'kontrawariancję dla funkcji (ale nie dla metod), więc nowe API warto pisać jako właściwości '
 'funkcyjne, nie metody.'),
    ),
    (
        'aws-u-iam-rola-a-zaufanie',
        'aws',
        'AWS: rola istnieje, a dostęp jest odmawiany (U)',
        ('Rola IAM ma politykę zezwalającą na odczyt z konkretnego zasobu, ale wywołanie kończy się '
 'odmową. Polityka wygląda poprawnie. Od czego zacząć diagnozę i jakie warstwy sprawdzić?'),
        [['polityka zaufania', 'polityke zaufania', 'bez niej'],
 ['warstwy uprawnień', 'warstwy uprawnien', 'konflikt między warstwami', 'czwarta'],
 ['bucket', 'kolejka', 's3', 'kms', 'granice'],
 ['symulacji uprawnień', 'symulacji uprawnien', 'wskazuje, która', 'komunikat odmowy']],
        ('Odmowa mimo poprawnej polityki to zwykle konflikt między WARSTWAMI uprawnień. Pierwsza warstwa: '
 'POLITYKA ZAUFANIA roli — bez niej podmiot nie może jej przejąć (Assumerole). Druga: polityka '
 'tożsamości (ta, którą sprawdzono) i jej warunek — może wymagać MFA, źródła albo znacznika sesji. '
 'Trzecia: POLITYKA ZASOBU — bucket czy kolejka mogą mieć własną politykę, która nie zezwala tej '
 'roli, a przy S3 do tego dochodzi KMS. Czwarta: granice (permissions boundary, SCP organizacji) i '
 'WARUNEK regionu albo źródła. Diagnostyka: narzędzie do symulacji uprawnień i odczyt komunikatu '
 'odmowy, który wskazuje, która POLITYKA odmówiła. Dopiero potem poprawki — dodawanie kolejnych '
 'zezwoleń po omacku tylko rozszerza dostęp bez rozwiązania problemu.'),
    ),
    (
        'terraform-u-modul-a-stan',
        'terraform',
        'Terraform: przeniesienie zasobu do modułu (U)',
        ('Zasób jest przenoszony z konfiguracji głównej do modułu. Plan pokazuje usunięcie i utworzenie od '
 'nowa, choć nazwa zasobu się nie zmieniła. Jak przenieść go bez zniszczenia?'),
        [['moved', 'instrukcja `moved`'],
 ['adres w stanie', 'adres', 'module.'],
 ['pusty', 'plan powinien być pusty', 'plan powinien byc pusty'],
 ['zachowany', 'pozostaje zachowany', 'pozostaje', 'istniejący']],
        ('Terraform identyfikuje zasób przez ADRES w stanie, a przeniesienie do modułu zmienia adres '
 '(dochodzi prefiks module.…). Bez informacji o przeniesieniu plan widzi dwa niezależne zasoby: '
 'stary do usunięcia i nowy do utworzenia, więc chce ZNISZCZYĆ istniejący. Rozwiązanie w nowszych '
 'wersjach: instrukcja `moved` w konfiguracji, która mapuje stary adres na nowy i jest odtwarzalna '
 'w kodzie. Alternatywa: `terraform state mv` na STANIE, ale to operacja ręczna i nie trafia do '
 'repozytorium. Po przeniesieniu plan powinien być pusty, co potwierdza, że adres jest tylko '
 'etykietą, a zasób pozostaje ZACHOWANY.'),
    ),
    (
        'json-u-liczba-a-lancuch',
        'json',
        'JSON: walidacja odróżnia liczbę od łańcucha (U)',
        ('Schemat dopuszcza pole identyfikatora jako liczbę albo łańcuch. Klient wysyła identyfikator w '
 'cudzysłowach, a serwer odrzuca go jako niepoprawny. Gdzie jest błąd i jak zaprojektować '
 'kontrakt?'),
        [['typ', 'typow'],
 ['alternatyw', 'dwa różne typy', 'dwa rozne typy', 'uatrakcyjni'],
 ['integer', 'number', 'traci precyzji', 'nie prowadzi zer'],
 ['jeden typ', 'normalizacja', 'jednoznaczn', 'wybrać jeden']],
        ('Błąd jest w KONTRAKCIE, nie w walidacji: schemat z alternatywą „liczba ALBO łańcuch” pozwala na '
 'dwa różne TYPY tej samej informacji, więc serwer musi mieć regułę normalizacji, a klient nie '
 'wie, czego się spodziewać. Ścisła walidacja odrzuca łańcuch, bo oczekuje LICZBY (albo odwrotnie) '
 '— i słusznie z punktu widzenia schematu. Poprawne rozwiązanie: wybrać JEDEN TYP w kontrakcie i '
 'trzymać się go wszędzie. Dla identyfikatorów praktyka mówi: ŁAŃCUCH, bo nie traci precyzji przy '
 'dużych wartościach i nie prowadzi zer. Wtedy walidacja jest jednoznaczna, a klient nie ma '
 'wątpliwości. Jeśli zgodność ze starymi klientami jest wymagana, normalizacja należy do jednej '
 'warstwy (wejściowej), a nie do każdego endpointu z osobna.'),
    ),
    (
        'rest-u-idempotencja-put',
        'rest',
        'REST: PUT wysłany dwa razy tworzy dwa zasoby (U)',
        ('Klient ponawia żądanie po timeoucie i w systemie powstają dwa zasoby. Metoda to PUT, a nie POST. '
 'Co jest niezgodne ze specyfikacją i jak to naprawić po stronie serwera?'),
        [['idempotentn', 'idempotencj'],
 ['klucz', 'identyfikator', 'adres', 'uri'],
 ['post', 'tworzy now'],
 ['ten sam', 'ponown', 'ponownie', 'nadpisz', 'zastąp']],
        ('PUT jest z definicji IDEMPOTENTNY: dwa identyczne żądania powinny dać TEN SAM stan końcowy, a '
 'nie dwa zasoby. Jeśli serwer tworzy nowy zasób przy każdym żądaniu, to zachowuje się jak POST i '
 'łamie kontrakt. Naprawa: adres żądania (URI) musi wskazywać KLUCZ zasobu — przy ponowieniu '
 'serwer ma NADPISAĆ istniejący zasób o tym kluczu (albo zwrócić 409 przy konflikcie wersji), a '
 'nie utworzyć drugi. Jeśli klient nie zna klucza przed utworzeniem, powinien wygenerować go '
 'lokalnie (UUID) i wysłać w adresie albo w nagłówku idempotencji. POST pozostaje dla operacji '
 'tworzących nowy zasób bez znanego adresu — tam duplikaty trzeba deduplikować kluczem '
 'idempotencji.'),
    ),
    (
        'bash-u-while-read-podpowloka',
        'bash',
        'Bash: pętla czyta dane, a licznik zostaje zero (U)',
        ('Skrypt czyta plik w pętli i zwiększa licznik, po pętli licznik wynosi zero, choć wiersze zostały '
 'przetworzone. Co jest przyczyną i jakie są dwa sposoby naprawy?'),
        [['podpowłok', 'podpowlok', 'subshell', 'rura', 'potok', '|'],
 ['osobny proces', 'kopi', 'dziedzicz', 'nie wida'],
 ['process substitution', 'przekierowan', 'redirekt'],
 ['<', 'nie w potoku', 'bez rury', 'petla bez potoku', 'pętla bez potoku']],
        ('Gdy pętla jest po prawej stronie POTOKU (rury), bash uruchamia ją w PODPOWŁOCE — osobnym '
 'procesie, który dostaje KOPIĘ zmiennych, a zmiany nie wracają do procesu nadrzędnego. Stąd '
 'licznik w środku rośnie, a po zakończeniu widać zero. Dwa sposoby naprawy: (1) uniknąć potoku — '
 'przekierować plik na wejście pętli (`while read ...; do ...; done < plik`), wtedy pętla działa w '
 'bieżącej powłoce; (2) użyć PROCESS SUBSTITUTION (`done < <(polecenie)`), które również zostawia '
 'pętlę w bieżącej powłoce, a wynik polecenia podaje przez przekierowanie. Trzecia możliwość: '
 'policzyć wiersze po zakończeniu potoku, ale to zmienia logikę. Warto też pamiętać o `lastpipe` w '
 'bashu — opcja zmienia zachowanie, ale jest nieprzenośna.'),
    ),
    (
        'llm-u-rag-nie-wystarcza',
        'llm',
        'LLM: wyszukiwanie zwraca dokumenty, a model zmyśla (U)',
        ('System RAG wyszukuje właściwe fragmenty, ale model i tak podaje liczby, których w nich nie ma. '
 'Jakie są przyczyny i jak ograniczyć to zjawisko?'),
        [['halucynacj', 'zmyśl', 'zmysl', 'wymyśl', 'wymysl'],
 ['cytat', 'źródł', 'zrodl', 'odwołanie', 'przypis'],
 ['nie wiem', 'brak odpowiedzi', 'odmow', 'nie ma w', 'brak danych'],
 ['prompt', 'instrukcj', 'temperatur', 'sprawdz', 'walidacj']],
        ('Najczęstsza przyczyna: model dostaje fragmenty, ale INSTRUKCJA nie mówi, że wolno mu korzystać '
 'wyłącznie z nich — więc uzupełnia luki wiedzą własną i ZMYŚLA. Druga przyczyna: fragmenty nie '
 'zawierają pytanej liczby, a model nie jest proszony o przyznanie, że jej BRAK. Trzecia: '
 'temperatura i format zachęcają do „ładnej” odpowiedzi zamiast wiernej. Ograniczenia: (1) prompt '
 'jawnie zezwalający na odpowiedź „NIE WIEM” i nakaz CITOWANIA fragmentu przy każdym twierdzeniu; '
 '(2) walidacja po stronie kodu — sprawdzić, czy liczby z odpowiedzi występują w źródłach, i '
 'odrzucić odpowiedź, jeśli nie; (3) niższa TEMPERATURA i wymuszony FORMAT z polem na źródło. '
 'Pomaga też podawanie identyfikatorów dokumentów i proszenie o ODCYTOWANIE, nie o streszczenie. '
 'Żaden z tych środków nie daje gwarancji, dlatego walidacja po stronie kodu jest obowiązkowa przy '
 'liczbach.'),
    ),
    (
        'linux-u-swap-a-oom',
        'linux',
        'Linux: proces zabijany mimo wolnej pamięci (U)',
        ('Maszyna ma zapas wolnej pamięci, a proces i tak bywa zabijany. W logach widnieje OOM. Jak to '
 'możliwe i co sprawdzić?'),
        [['cgroup', 'grupy kontroln', 'memory.max'],
 ['jądro uruchamia oom', 'jadro uruchamia oom', 'limit grupy', 'grupy kontrolnej'],
 ['memory.current', 'memory.events', 'licznik zdarzeń', 'licznik zdarzen'],
 ['podnieść limit', 'podniesc limit', 'zmniejszyć zużycie', 'zmniejszyc zuzycie']],
        ('Wolna pamięć na poziomie CAŁEJ maszyny nie znaczy, że proces może z niej korzystać: w systemach '
 'z CGROUP (kontenery, usługi systemd) obowiązuje LIMIT przypisany do grupy, a nie do hosta. Jeśli '
 'proces przekroczy swój limit, jądro uruchamia OOM dla tej grupy — mimo że host ma zapas. '
 'Sprawdzenie: limit grupy (memory.max), bieżące ZUŻYCIE (memory.current) i LICZNIK zdarzeń OOM '
 '(memory.events), a nie tylko `free` na hoście. Druga oś: SWAP — przy wyczerpaniu limitu i braku '
 'swapu jądro nie ma gdzie odłożyć stron. Trzecia: pamięć cache (page cache) jest odzyskiwalna, '
 'więc `free` bez kolumny available wprowadza w błąd. Naprawa: podnieść limit grupy albo '
 'zmniejszyć zużycie — nie wyłączać OOM killera, bo bez niego system może się zawiesić.'),
    ),
    (
        'js-u-microtask-a-makrotask',
        'javascript',
        'JavaScript: kolejność zadań w pętli zdarzeń (U)',
        ('Obietnica rozwiązana natychmiast wykonuje się przed `setTimeout(..., 0)`, choć oba są '
 '„asynchroniczne”. Wyjaśnij kolejność i podaj przykład, w którym to psuje logikę.'),
        [['mikrozadan', 'microtask', 'mikro'],
 ['makrozadan', 'macrotask', 'makro'],
 ['kolejk', 'kolejce', 'kolejności', 'kolejnosci'],
 ['przed', 'wcześniej', 'wczesniej', 'priorytet']],
        ('Obietnice trafiają do kolejki MIKROZADAŃ, a setTimeout do kolejki MAKROZADAŃ. Po każdej '
 'makrozadaniu pętla zdarzeń opróżnia CAŁĄ kolejkę mikrozadań, zanim przejdzie do następnej '
 'makrozadani — dlatego rozwiązana obietnica wykonuje się PRZED setTimeout z zerowym opóźnieniem, '
 'niezależnie od kolejności zadeklarowania. Logikę psuje to np. wtedy, gdy kod liczy na to, że '
 'renderowanie albo zdarzenie I/O zdąży się wykonać przed kontynuacją: łańcuch obietnic może '
 'zagłodzić makrozadania, jeśli każda mikrozadanie dokłada kolejną (pętla Promise.resolve().then). '
 'Praktyka: do odłożenia na później używać mikrozadań tylko wtedy, gdy chodzi o spójność stanu po '
 'synchronizacji; do „oddania sterowania” — setTimeout albo MessageChannel.'),
    ),
    (
        'msbuild-u-wlasciwosc-a-item',
        'msbuild',
        'MSBuild: właściwość i element o tej samej nazwie (U)',
        ('Cel odwołuje się do nazwy, która raz zwraca wartość, a raz listę plików. Budowanie działa albo '
 'nie, w zależności od pliku wejściowego. Wyjaśnij różnicę i sposób diagnozy.'),
        [['właściwoś', 'wlasciwos', 'property'],
 ['item', 'element'],
 ['$(', '@('],
 ['rozróżnij', 'rozroznij', 'inna składnia', 'składnia', 'skladnia']],
        ('MSBuild ma dwa odrębne rodzaje danych: WŁAŚCIWOŚĆ (property), do której odwołujemy się przez $() '
 'i która ma jedną wartość, oraz ELEMENT (item), do którego odwołujemy się przez @() i który jest '
 'LISTĄ. Ta sama nazwa w obu przestrzeniach nie koliduje, ale wywołanie z niewłaściwą SKŁADNIĄ '
 'daje puste albo dziwne wyniki: `@(X)` bez zdefiniowanych elementów jest puste, a `$(X)` zamiast '
 'elementu zwraca pusty napis. Stąd objaw „raz działa, raz nie” — zależy, czy pliki pasujące do '
 'wzorca istnieją. Diagnoza: wypisać oba warianty w celu diagnostycznym (`<Message Text="prop=$(X) '
 'items=@(X)" />`), sprawdzić definicję i kolejność (elementy są znane po wykonaniu Include). '
 'Zasada: nie używać tej samej nazwy dla właściwości i elementu, bo to prosta droga do pomyłki '
 'przy składni.'),
    ),
    (
        'git-u-rebase-push-force',
        'git',
        'Git: rebase na gałęzi współdzielonej (U)',
        ('Po rebase’ie własnej gałęzi wypchnięcie wymaga wymuszenia, a po nim współpracownik traci swoje '
 'commity. Co dokładnie się stało i czym różnią się warianty wymuszenia?'),
        [['histori', 'histor'],
 ['hasz', 'hash', 'skrót', 'skrot', 'identyfikator'],
 ['force-with-lease', 'force with lease'],
 ['nadpis', 'nadpisu', 'nadpisuj', 'wymusz']],
        ('Rebase przepisuje commity, więc zmieniają się ich HASZE — historia jest inna niż na serwerze, a '
 'push jest odrzucany jako nie-szybkie-przewijanie. Wymuszenie NADPISUJE zdalną gałąź nową '
 'historią, więc commity, których nie ma w nowej wersji, znikają z niej — a współpracownik, który '
 'je miał, traci je przy kolejnym pobraniu i musi szukać ich w reflogu. Warianty: `--force` '
 'nadpisuje bezwarunkowo (niebezpieczne), a `--force-with-lease` sprawdza, czy zdalna gałąź jest w '
 'stanie, jakiego się spodziewamy — i odmawia, jeśli ktoś zdążył coś dopchnąć. Zasada: rebase '
 'tylko na własnych, nieudostępnionych gałęziach; na gałęzi WSPÓŁDZIELONEJ używa się scalania, a '
 'nie przepisywania historii.'),
    ),
    (
        'fiz-u-prad-staly-a-ogniwo',
        'fizyka',
        'Fizyka: dlaczego moc na oporze wewnętrznym rośnie (U)',
        ('Bateria ma siłę elektromotoryczną E i opór wewnętrzny r. Moc wydzielana na oporze wewnętrznym '
 'rośnie, gdy zewnętrzny opór maleje — nawet gdy napięcie na zaciskach spada. Wyjaśnij i podaj, '
 'kiedy na zewnątrz wydziela się moc największa.'),
        [['prąd', 'prad', 'natężeni', 'natezeni'],
 ['i²·r', 'i2·r', 'kwadratem prądu', 'kwadratem pradu', 'p = i'],
 ['r = r', 'równy r', 'rowny r', 'pochodna zeruje'],
 ['50%', 'połowa mocy', 'polowa mocy', 'sprawność wynosi 50']],
        ('Prąd w obwodzie to I = E/(R + r), więc malejący opór zewnętrzny R zwiększa NATĘŻENIE. Moc na '
 'OPORZE WEWNĘTRZNYM to P = I²·r, więc rośnie z kwadratem prądu — nawet gdy napięcie na zaciskach '
 '(E - I·r) spada. Maksimum mocy na zewnątrz wypada, gdy R jest RÓWNY r (dowód: P(R) = E²R/(R+r)², '
 'pochodna zeruje się przy R = r). Wtedy na zewnątrz wydziela się dokładnie POŁOWA mocy '
 'całkowitej, czyli SPRAWNOŚĆ wynosi 50% — i to jest optimum energetyczne, ale nie optimum '
 'sprawności. Dlatego ogniwa dobiera się do obciążenia: przy R >> r sprawność rośnie, ale moc '
 'oddawana maleje. Ten sam rachunek wyjaśnia, dlaczego zwieranie baterii grzeje ją mocno.'),
    ),
    (
        'prawd-u-dwa-etapy-bez-zalozenia',
        'prawdopodobienstwo',
        'Prawdopodobieństwo: dwa etapy bez niezależności (U)',
        ('Dwie maszyny wykonują kolejne etapy tego samego zadania. Pierwsza psuje 10% sztuk, druga 5% — '
 'ale druga psuje tylko te, które przeszły całą. Czy odsetek braków to 15%, i jak to policzyć '
 'prawidłowo?'),
        [['0,145', '14,5', '14.5', '0.145'],
 ['0,855', '0.855'],
 ['iloczyn', 'mnoż', 'mnoz', 'prawdopodobieństw', 'prawdopodobienstw'],
 ['prawdopodobieństwo warunkowe', 'prawdopodobienstwo warunkowe', 'warunkowe', 'warunk']],
        ('Nie wolno SUMOWAĆ odsetek, bo druga maszyna psuje tylko sztuki, które przeszły pierwszą. Liczba '
 'dobra po pierwszej to 0,9, po drugiej 0,9 · 0,95 = 0,855, więc braki to 1 - 0,855 = 0,145, czyli '
 '14,5%. Suma 10% + 5% dałaby 15% i jest błędna, bo liczy Drugą wadę także na sztukach już '
 'odrzuconych. Formalnie: P(brak) = 1 - P(dobra1)·P(dobra2 | dobra1), a nie P(brak1) + P(brak2). '
 'Jeśli etapy są NIEZALEŻNE w sensie wad, iloczyn prawdopodobieństw dobra jest poprawny; jeśli nie '
 '(np. ta sama wada przenosi się dalej), trzeba podać prawdopodobieństwo WARUNKOWE z danych. '
 'Różnica 0,5 punktu procentowego rośnie, gdy wad jest więcej — przy 30% i 20% suma daje 50%, a '
 'poprawny wynik to 44%.'),
    ),
    (
        'crypto-u-hash-a-mac',
        'kryptografia',
        'Kryptografia: skrót z kluczem zamiast HMAC (U)',
        ('Schemat uwierzytelniania liczy skrót z konkatenacji klucza i komunikatu. Wygląda bezpiecznie, a '
 'jest podatny na atak przedłużenia. Wyjaśnij atak i podaj poprawny zamiennik.'),
        [['length extension', 'stanu wewnętrznego', 'stanu wewnetrznego'],
 ['hmac'],
 ['sha-2', 'sha2', 'merkle', 'damgård', 'damgard'],
 ['hmac', 'dwukrotnie miesza klucz']],
        ('Skróty z rodziny SHA-2 zbudowano w schemacie Merkle-Damgårda: wynik zależy od stanu '
 'wewnętrznego, który można odtworzyć z samego SKRÓTU. Jeśli schemat liczy H(klucz || komunikat), '
 'atakujący znający skrót i DŁUGOŚĆ klucza może policzyć poprawny skrót dla komunikatu '
 'PRZEDŁUŻONEGO o doklejone dane — bez znajomości klucza (atak length extension). Poprawny '
 'zamiennik to HMAC, który dwukrotnie miesza klucz z funkcją skrótu w sposób odporny na '
 'przedłużenie, albo nowsze konstrukcje (SHA-3, BLAKE2 z kluczem). Uwaga: samo odwrócenie '
 'kolejności (komunikat || klucz) też nie jest dobre — prowadzi do innych ataków. Zasada: do '
 'uwierzytelniania komunikatu używać HMAC, nie „skrótu z kluczem”.'),
    ),
    (
        'vec-u-rozklad-na-baze',
        'wektory',
        'Wektory: rozkład na bazę nieortogonalną (U)',
        ('Wektor jest rozkładany na dwa wektory bazowe, które nie są prostopadłe. Wzory z rzutem dają zły '
 'wynik. Dlaczego i jak policzyć współczynniki poprawnie?'),
        [['nie są prostopadłe', 'nie sa prostopadle', 'nie prostopadł', 'nie prostopadl'],
 ['układ równań', 'uklad rownan', 'cramera'],
 ['wyznacznik', 'odwrotn', 'odwrotnej'],
 ['alfa', 'α', 'β', 'beta', 'cramera']],
        ('Wzór z rzutem (współczynnik = iloczyn skalarny / długość²) działa TYLKO dla bazy ORTOGONALNEJ, '
 'bo opiera się na tym, że rzut na jeden wektor nie ma składowej w drugim. Przy wektorach, które '
 'NIE SĄ PROSTOPADŁE, składowe się mieszają i wynik jest błędny. Poprawnie: rozwiązać UKŁAD RÓWNAŃ '
 'v = α·b1 + β·b2, czyli macierz z kolumnami b1, b2 i wektorem v; rozwiązanie daje WYSPÓŁCZYNNIKI '
 'α i β. Dla dwóch wymiarów wystarczy WYZNACZNIK (wzory Cramera): α = det(v, b2)/det(b1, b2), β = '
 'det(b1, v)/det(b1, b2). Większa wymiarowość wymaga odwrócenia macierzy albo rozwiązania układu. '
 'Jeśli baza ma być ortogonalna, można ją najpierw zortogonalizować (Gram-Schmidt) — wtedy proste '
 'wzory wracają.'),
    ),
    (
        'mac-u-macierz-odwrotna-nie-istnieje',
        'macierze',
        'Macierze: odwracanie macierzy osobliwej (U)',
        ('Układ równań ma nieskończenie wiele rozwiązań, a program obliczający macierz odwrotną zwraca '
 'ogromne liczby i „rozwiązanie”, które nie spełnia równań. Co się dzieje i jak wykryć problem?'),
        [['wyznacznik', 'det', 'osobliw'],
 ['zer', 'blisk', 'prawie zer', 'numeryczn', 'numeryczne'],
 ['rzad', 'rząd', 'ranga'],
 ['warunek', 'uwarunkowan', 'błąd', 'reszt', 'sprawdz']],
        ('Macierz jest OSOBLIWA (WYZNACZNIK równy zeru), więc odwrotność nie istnieje, a układ ma '
 'nieskończenie wiele rozwiązań. Program nie zgłasza błędu, bo numerycznie wyznacznik jest BLISKI '
 'zera, ale nie dokładnie zerowy — dzielenie przez taką wartość daje ogromne liczby i wynik '
 'wygląda „poważnie”, choć nie spełnia równań. Wykrycie: policzyć RZĄD macierzy (rząd mniejszy od '
 'wymiaru = osobliwość) i sprawdzić, czy wynik spełnia układ w granicach błędu (RESZTA). Druga '
 'miara to WSKAŹNIK UWARUNKOWANIA: duża liczba oznacza, że drobne zaburzenia danych powodują '
 'ogromne zmiany rozwiązania, więc wynikowi nie można ufać. Praktyka: zamiast odwracać macierz, '
 'rozwiązać układ metodą z rozkładem (LU z pivotem, QR) i sprawdzić zakres rzędu — to tańsze i '
 'stabilniejsze.'),
    ),
    (
        'ds-u-avl-a-hash',
        'struktury_danych',
        'Struktury: drzewo zbalansowane czy tablica mieszająca (U)',
        ('System przechowuje sto tysięcy rekordów i potrzebuje wyszukiwania po kluczu oraz szybkiego '
 'przeglądania w porządku. Tablica mieszająca jest szybka, a mimo to wybrano drzewo. Kiedy który '
 'wybór jest lepszy?'),
        [['zapytania zakresowe', 'zakresow', 'od-do', 'przedziały', 'przedzialy'],
 ['tablica mieszająca', 'hash', 'o(1)'],
 ['o(log n)', 'log n', 'gwarancję', 'gwarancje'],
 ['sortowanej', 'losowej', 'przeglądanie zwraca']],
        ('Wybór zależy od OPERACJI, nie od samego wyszukiwania. Drzewo zbalansowane daje operacje w O(log '
 'n), ale utrzymuje PORZĄDEK kluczy — więc obsługuje zapytania ZAKRESOWE (od-do), PRZEDZIAŁY i '
 'przeglądanie w kolejności sortowanej. Tablica mieszająca daje O(1) średnio, ale nie ma pojęcia '
 'porządku: żeby dostać rekordy od-do, trzeba przejrzeć wszystko, a PRZEGLĄDANIE zwraca klucze w '
 'kolejności losowej. Dlatego przy zapytaniach zakresowych drzewo wygrywa, mimo gorszej stałej i '
 'gorszej złożoności punktowej. Ważna uwaga: O(1) tablicy jest średnie, a najgorszy przypadek przy '
 'złej funkcji mieszającej to O(n) — drzewo ma gwarancję O(log n) zawsze. Wniosek: pytać o '
 'operacje; jeśli dominują wyszukiwania punktowe, hash; jeśli zakresy i sortowanie — drzewo.'),
    ),
    (
        'tool-u-pipefail-kod-wyjscia',
        'narzedzia',
        'Narzędzia: potok zwraca sukces przy błędzie (U)',
        ('Skrypt sprawdza kod wyjścia polecenia w potoku, ale błąd pośredniego etapu nie jest wykrywany, a '
 'skrypt kończy się sukcesem. Co decyduje o kodzie potoku i jak to naprawić?'),
        [['ostatniego etapu', 'z ostatniego', 'pipefail'],
 ['pipefail', 'set -o', 'status potoku'],
 ['pierwszego niezerowego', 'niezerowego etapu', 'niezerow'],
 ['pipefail', 'set -eu', 'pipestatus']],
        ('W bashu kod wyjścia POTOKU pochodzi z OSTANIEGO etapu. Jeśli pośredni etap zawiedzie, a ostatni '
 '(np. `tee` albo `sort`) zakończy się sukcesem, całość zwraca zero i błąd ginie. Poprawka: `set '
 '-o pipefail` (razem z `set -eu` w skryptach) sprawia, że kod potoku to kod pierwszego '
 'niezerowego etapu, więc błąd zostaje wykryty. Alternatywa bez zmiany trybu: sprawdzać kody w '
 'tablicy PIPESTATUS po zakończeniu potoku. Uwaga: `pipefail` zmienia zachowanie skryptów, które '
 'świadomie używały „ostatni decyduje” (np. `grep | head`), więc trzeba przejrzeć takie miejsca. '
 'Druga pułapka: `head` kończy wcześniej i wysyła sygnał, co przy pipefail może wyglądać jak błąd.'),
    ),
    (
        'logo-u-pierwiastek',
        'logo',
        'Logo: pierwiastek kwadratowy bez funkcji (U)',
        ('Oblicz pierwiastek kwadratowy liczby w Logo, korzystając z powtarzanego uśredniania. Opisz '
 'metodę i wyjaśnij, po ilu krokach wynik się stabilizuje.'),
        [['herona', 'średnią z', 'srednia z'],
 ['a/x', '(x + a/x)', 'iloraz'],
 ['zbieżność jest kwadratowa', 'zbieznosc jest kwadratowa', 'kwadratowa'],
 ['liczba poprawnych cyfr', 'poprawnych cyfr', 'podwaja']],
        ('Metoda Herona: zacznij od dowolnego dodatniego przybliżenia x, a potem powtarzaj x = (x + '
 'a/x)/2, gdzie a to liczba pierwiastkowana. Każdy krok liczy ŚREDNIĄ z bieżącego przybliżenia i '
 'ILORAZU a/x, co szybko zbliża wynik do pierwiastka. Zbieżność jest kwadratowa: liczba poprawnych '
 'cyfr mniej więcej podwaja się w każdym kroku, więc już po kilku ITERACJACH wynik stabilizuje się '
 'do dokładności arytmetyki, a nie setki kroków. W Logo wystarczy pętla repeat z tym WZOREM i '
 'wypisanie wartości — nie ma funkcji pierwiastka, ale nie jest potrzebna. Praktyka: zacząć od '
 'a/2, wykonać 10–20 powtórzeń i porównać z wynikiem na kalkulatorze.'),
    ),
    (
        'c-u-cstring-a-rozmiar',
        'c',
        'C: `sizeof` tablicy w funkcji (U)',
        ('Funkcja dostaje tablicę jako parametr i liczy jej rozmiar, ale zawsze dostaje rozmiar wskaźnika. '
 'Co dokładnie się dzieje i jakie są dwa poprawne rozwiązania?'),
        [['int *t', 'w formie wskaźnik', 'w formie wskaznik', 'utracona'],
 ['sizeof daje rozmiar wskaźnika', 'rozmiar wskaźnika', 'osobno'],
 ['strlen', 'przekazywać wskaźnik', 'przekazywac wskaznik', 'struktur'],
 ['jawnie jako parametr', 'przekazać rozmiar', 'przekazac rozmiar', 'jest błędem']],
        ('Parametr tablicowy w C to W FORMIE wskaźnik: zapis `int t[]` jest tłumaczony na `int *t`, więc '
 'SIZEOF daje rozmiar WSKAŹNIKA (4 albo 8 bajtów), a nie całej tablicy — informacja o rozmiarze '
 'została utracona przy wywołaniu. Dwa poprawne rozwiązania: (1) przekazać ROZMIAR JAWNIE jako '
 'parametr (`f(t, n)`), co jest najprostsze i przenośne; (2) użyć STRUKTURY albo makra, które zna '
 'rozmiar, albo przekazywać wskaźnik na tablicę (`int (*t)[N]`). Osobny wariant: dla NAPISÓW używa '
 'się strlen, ale to działa tylko dla zakończonych zerem. Zasada: długość tablicy i liczba '
 'elementów muszą być przekazywane osobno; próba policzenia ich przez sizeof w środku funkcji jest '
 'błędem, który „działa” tylko w miejscu deklaracji.'),
    ),
    (
        'cpp-u-shared-ptr-cycle',
        'cpp',
        'C++: cykl w `shared_ptr` nie zwalnia pamięci (U)',
        ('Dwa obiekty trzymają się nawzajem przez `shared_ptr`. Po zniszczeniu „głównego” obiektu pamięć '
 'nie wraca, choć destruktory nie są wołane. Wyjaśnij mechanizm i wskaż poprawkę.'),
        [['cykl', 'obieg', 'pętla', 'petla'],
 ['licznik', 'odwołań', 'odwolan', 'reference'],
 ['wyciek', 'nie zwalnia', 'nie niszcz', 'nigdy nie'],
 ['weak_ptr', 'weak', 'słab', 'slab']],
        ('Shared_ptr zwalnia obiekt, gdy LICZNIK ODWOŁAŃ spadnie do zera. W CYKLU dwa obiekty trzymają się '
 'nawzajem, więc licznik każdego z nich nigdy nie spada do zera — obiekty nigdy nie są niszczone, '
 'a pamięć NIE WRACA (WYCIEK). Destruktory się nie wykonują, bo niszczenie jest właśnie '
 'konsekwencją zejścia licznika. Poprawka: skierować jedną stronę cyklu na WEAK_PTR, który nie '
 'zwiększa licznika i pozwala obiektowi zniknąć — drugi obiekt dowiaduje się o tym przez '
 'wygaśnięcie (expired/lock). Reguła projektowa: relacja „posiada” przez shared_ptr, a relacja '
 '„obserwuje” (albo wsteczna) przez weak_ptr. Jeśli cykl jest nieunikniony, można też przerwać go '
 'jawnie w destruktorze właściciela lub przekazać właścicielstwo struktury bez cykli. Cykle w '
 'shared_ptr to jeden z najczęstszych wycieków w nowoczesnym C++.'),
    ),
    (
        'java-u-watki-a-widocznosc',
        'java',
        'Java: zmiana pola nie jest widoczna w innym wątku (U)',
        ('Wątek ustawia zmienną logiczną i oczekuje, że drugi wątek zakończy pracę. Drugi wątek kręci się '
 'dalej, choć wartość została ustawiona. Czy to błąd kompilatora i co to naprawia?'),
        [['widocznoś', 'widocznos', 'volatile', 'pamięci podręcznej', 'pamieci podrecznej'],
 ['barier', 'ogrodzenie', 'happens-before', 'wolatile', 'błyskawic'],
 ['atomow', 'atomic', 'synchroniz', 'lock'],
 ['pamięć', 'pamiec', 'cache', 'rejestr', 'optymalizacj']],
        ('To nie jest błąd kompilatora, tylko skutek MODELU PAMIĘCI: wątki mogą trzymać wartość w PAMIĘCI '
 'PODRĘCZNEJ albo w REJESTRZE, a kompilator może zmienną w pętli potraktować jako niezmienną i '
 '„zoptymalizować” jej odczyt z pętli. Dlatego drugi wątek nie WIDZI zmiany. Naprawa najprostsza: '
 'oznaczyć pole jako VOLATILE, co wymusza odczyt z pamięci głównej i ustanawia relację '
 'HAPPENS-BEFORE przy zapisie i odczycie. Alternatywy: użyć klasy ATOMIC (np. AtomicBoolean), '
 'która daje tę samą widoczność i operacje niepodzielne, albo SYNCHRONIZACJI (monitor, blokada), '
 'która ustanawia tę samą relację i dodatkowo zapewnia wzajemne wykluczanie. Uwaga: volatile NIE '
 'daje atomowości dla złożonych operacji (i++); do liczników trzeba atomic albo blokady. Warto też '
 'nie „kręcić się” w pętli — użyć mechanizmu oczekiwania (kolejka, latch).'),
    ),
]
