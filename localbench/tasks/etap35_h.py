"""Etap 35 — część 1: piąte zadanie H w sześćdziesięciu dziedzinach.

Etap 34 ustawił próg CZTERECH zadań H/V/U w każdej dziedzinie. Etap 35 podnosi go
do PIĘCIU — przy czterech jeden trafiony przypadek przesuwa wynik dziedziny o 25
punktów procentowych, przy pięciu o 20. Partia obejmuje 60 dziedzin, które miały
dokładnie 4 zadania H, 4 V i 4 U (po jednym nowym zadaniu każdego poziomu).

Poziom H = difficulty=3 + tag edge (zob. compute_level). Tematy nie powtarzają
istniejących zadań — każdy bierze inny mechanizm tej samej dziedziny:

  wiedza               — wiedza-h-rok-przestepny-wiek
  rozumowanie          — rozum-h-ryczalt-czy-godziny
  instrukcje           — instrukcje-h-liczba-od-tylu
  kod                  — kod-h-idempotentny-klucz
  debug                — debug-h-zero-jako-falsz
  dane                 — dane-h-suma-a-srednia-kontrolna
  programowanie        — prog-h-lock-po-await
  csharp               — csharp-h-inicjalizator-a-konstruktor
  angielski            — en-h-past-perfect-vs-past
  typescript           — typescript-h-readonly-a-stale
  aws                  — aws-h-koszt-nat-gateway
  terraform            — terraform-h-licznik-na-mapie
  json                 — json-h-null-a-brak-klucza
  rest                 — rest-h-kod-204-a-200
  bash                 — bash-h-ifs-i-spacje
  llm                  — llm-h-kontekst-rosnacy
  regex                — regex-h-kotwica-wielolinijkowa
  javascript           — javascript-h-trojka-i-falsy
  msbuild              — msbuild-h-copy-to-output
  fizyka               — fizyka-h-moc-a-energia
  prawdopodobienstwo   — prawd-h-sito-paradoks
  kryptografia         — kryptografia-h-nonce-raz-uzyty
  wektory              — wektory-h-rzut-a-dlugosc
  macierze             — macierze-h-sluch-wierszy
  narzedzia            — narzedzia-h-ssh-agent-forward
  logo                 — logo-h-grubosc-piora
  c                    — c-h-znak-ze-signed-char
  cpp                  — cpp-h-wirtualny-destruktor
  java                 — java-h-string-w-petli
  python               — python-h-domyslny-argument
  yaml                 — yaml-h-wciecie-tabulatorem
  powershell           — powershell-h-pipeline-a-zmienna
  winforms             — winforms-h-cross-thread
  wpf                  — wpf-h-tryb-wiazania
  wcf                  — wcf-h-kontrakt-wiadomosci
  azure                — azure-h-kolejka-a-kolejnosc
  gcp                  — gcp-h-zwrotny-adres
  grpc                 — grpc-h-strumien-blokuje
  olap                 — olap-h-wymiar-powolnie-zmienny
  hurtownia            — hurtownia-h-duplikat-a-klucz
  ml                   — ml-h-rozklad-trening-test
  nuget                — nuget-h-transitive-a-pin
  soap                 — soap-h-namespace-a-wersja
  webforms             — webforms-h-viewstate-wielokrotnosc
  docker               — docker-h-kopiowanie-a-cache
  kubernetes           — kubernetes-h-liveness-a-startup
  vbnet                — vbnet-h-on-error-i-wyjatki
  postgres             — postgres-h-autovacuum-blokada
  orm                  — orm-h-lazy-w-petli
  entityframework      — ef-h-zmiana-sledzenia
  sqlite               — sqlite-h-wal-a-wiele-procesow
  kotlin               — kotlin-h-rozszerzenie-a-czlonek
  android              — android-h-obrot-ekranu
  androidsdk           — androidsdk-h-uprawnienie-a-poziom
  wnioskowanie         — wniosk-h-swiadomy-blad
  bledy                — bledy-h-retry-bez-backoff
  anomalie             — anomalie-h-sezonowosc-podwojna
  wzorce               — wzorce-h-singleton-a-watki
  algorytmika          — algorytmika-h-zachlanne-nie-optymalne
  probabilistyka       — probabilistyka-h-powrot-do-poczatku
  wiedza               — wiedza-h-skala-richtera
  kod                  — kod-h-limit-a-strumien
  debug                — debug-h-blad-tylko-po-restarcie
  dane                 — dane-h-filtr-na-wymiarze
  programowanie        — prog-h-float-w-kluczu

Reguły z etapów 29–34: grupa must_have nie może trafiać w słowa promptu (próg
0,5), wzorzec musi dawać 1,00, a pusta odpowiedź 0,00. Pilnuje tego
test_etap35_kazda_dziedzina_ma_piec_h_v_u.
"""
from __future__ import annotations

from . import Task, register
from ._answer_fields import answer_fields
from ..static_eval import must_have, reject_specific_claim



def _rzut_dlugosci(text: str, reference: str = '') -> tuple[float, str]:
    """Rozpoznaje liczby przypisane do obu pytanych długości, nie same cyfry."""
    import re
    from ..util import fold_diacritics
    t = fold_diacritics((text or '').lower())
    t = re.sub(r'\\(?:boxed|fbox)\s*\{([^{}]+)\}', r'\1', t)
    t = re.sub(r'\\[()\[\]]|[*`$]', '', t)
    value = r'(-?\d+(?:[.,]\d+)?|trzy\b|piec\b)(?!\w|[.,]\d|\s*[/^×+])'

    def correct(label, expected):
        # Nie przeskakuj cezury, obcej liczby ani pierwszego znaku '='.
        pattern = (rf'\bdlugosc\s+{label}[^;\n.\d:=]{{0,50}}?'
                   rf'(?:\b(?:wynosi|to|jest)\b|=|:)\s*(?:wiec\s+)?{value}')
        numbers = {'trzy': '3', 'piec': '5'}
        values = [m.group(1) for m in re.finditer(pattern, t)]
        return bool(values) and all(float(numbers.get(n, n).replace(',', '.')) == expected for n in values)

    projection = correct(r'(?:rzutu|projekcji)\b', 3)
    vector = correct(r'(?:samego\s+)?wektora\b', 5)
    return 0.5 * (projection + vector), f'dlugosc rzutu={projection} | wektora={vector}'


def _srednia_mediana_wyplat(text: str, reference: str = '') -> tuple[float, str]:
    import re
    from ..util import fold_diacritics

    body = fold_diacritics(re.sub(r'[*`]', '', text or '').lower())

    def amounts(label: str) -> set[float]:
        pattern = (
            rf'\b{label}(?:[ \t]+(?:arytmetyczna|wynagrodzen\w*|plac\w*|pensj\w*))?'
            r'[ \t]*(?:wynosi|jest|to|[:=])?[ \t]*'
            r'(-?(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+|\d+)(?:[.,]\d+)?)'
            r'(?!\d|[.,]\d)(?:[ \t]*(tys\b\.?|tysiecy\b))?'
        )
        return {
            float(re.sub(r'\s+', '', m.group(1)).replace(',', '.')) * (1000 if m.group(2) else 1)
            for m in re.finditer(pattern, body)
        }

    mean, median = amounts('srednia'), amounts('mediana')
    if 4000 in mean and 7600 in median:
        return 0.0, 'jawnie zamieniono średnią z medianą'

    typical = bool(re.search(
        r'\b(?:mediana|wartosc srodkowa)\b[^.!?;\n]{0,80}'
        r'(?:lepiej\s+(?:opisuj\w*|oddaj\w*|reprezentuj\w*)|odporn\w*\s+na\s+skrajn\w*)'
        r'|\btypow\w*[^.!?;\n]{0,60}\blepiej\s+opisuj\w*\s+mediana\b', body,
    ))
    mean_ok, median_ok = mean == {7600}, median == {4000}
    score = 0.375 * (mean_ok + median_ok) + 0.25 * typical
    return score, f'średnia={mean_ok} | mediana={median_ok} | typowa płaca={typical}'


def _kontrprzyklad_monet(text: str, reference: str = '') -> tuple[float, str]:
    import re

    fields = answer_fields(text, ('kwota', 'zachlannie', 'lepiej'))
    if fields is None:
        return 0.0, 'niepoprawny układ pól'
    amount = fields.get('kwota', '')
    if not re.fullmatch(r'[0-9]{1,3}', amount) or not 1 <= int(amount) <= 100:
        return 0.0, 'brak kwoty z zakresu 1–100'

    def coins(field):
        value = fields.get(field, '')
        if not re.fullmatch(r'[134](?:\s*[+,]\s*[134]){0,99}', value):
            return []
        return [int(coin) for coin in re.findall(r'[134]', value)]

    total = int(amount)
    remainder = total
    greedy = []
    for coin in (4, 3, 1):
        count, remainder = divmod(remainder, coin)
        greedy.extend([coin] * count)
    greedy_ok = sorted(coins('zachlannie')) == sorted(greedy)
    better = coins('lepiej')
    better_ok = sum(better) == total and len(better) < len(greedy)
    return 0.5 * (greedy_ok + better_ok), f'zachłanny={greedy_ok} | mniej monet={better_ok}'


def _filtr_kwoty_eval():
    """Dwa mechanizmy; heurystyka tekstowa nie jest dowodem poprawności SQL."""
    signed = must_have([
        ['ujemn', 'minus', '-90', 'zwrot', 'korekt'],
        ['usun', 'usuw', 'odrzuc', 'wyklucz', 'poza warszaw', 'bez krakowa'],
        ['100', 'suma wzr', 'suma rośnie', 'suma rosnie', 'większa suma', 'wieksza suma'],
        ['wiersz', 'rekord', 'przykład', 'przyklad'],
    ])
    join = must_have([
        ['powiela', 'zwielokrotn', 'duplik'],
        ['join', 'złączen', 'zlaczen'],
        ['wymiar', 'klient'],
        ['zmian', 'inny plan', 'inna kwerend', 'innego zapytan', 'różne zapytan', 'rozne zapytan'],
    ])
    def _ev(text, reference=''):
        return max((signed(text, reference), join(text, reference)), key=lambda x: x[0])
    _ev.requires = signed.requires
    return _ev


def _minus_potegi(text: str, reference: str = '') -> tuple[float, str]:
    import re
    from ..util import fold_diacritics
    body = fold_diacritics((text or '').lower()).replace('−', '-').replace('**', '^')
    power = r'(?:²|\^\s*2)'
    signed = r'([+-]?\s*9)(?!\d)'
    unparenthesized = re.findall(r'(?<![\d(])-\s*3\s*' + power + r'\s*=\s*' + signed, body)
    parenthesized = re.findall(r'\(\s*-\s*3\s*\)\s*' + power + r'\s*=\s*' + signed, body)
    def normalize(xs):
        return [int(x.replace(' ', '')) for x in xs]
    if unparenthesized and parenthesized:
        correct = all(n == -9 for n in normalize(unparenthesized)) and all(n == 9 for n in normalize(parenthesized))
    else:
        correct = bool(re.match(r'^\s*-9\s*(?:,|;|i)\s*\+?9(?!\d)', body))
    if not correct:
        return 0.0, 'należy przypisać -9 i 9 do właściwych wyrażeń'
    explanation = ('nawias' in body and any(x in body for x in ('potegow', 'pierwszenstwo', 'silniejsz', 'kolejnosc')))
    return (1.0, 'poprawne wyniki i wyjaśnienie') if explanation else (0.5, 'brak wyjaśnienia nawiasów i pierwszeństwa')

def _slowa_od_tylu(text: str, _reference: str = '') -> tuple[float, str]:
    """Ścisły wynik listy: dwa małe słowa, we właściwej kolejności."""
    import re
    body = (text or '').strip()
    good = bool(re.fullmatch(r'werandzie\s*,\s*smaczny[.]?', body))
    return (1.0 if good else 0.0), 'poprawna lista' if good else 'oczekiwano: werandzie, smaczny'


def fill() -> None:
    zadania = [
        Task(key='wiedza-h-rok-przestepny-wiek', domain='wiedza', difficulty=3, tags=["edge"],
             title='Wiedza: urodziny 29 lutego a licznik lat (H)',
             prompt='Ktoś urodził się 29 lutego 2000 roku. Dziś jest 28 lutego 2021. Ile razy obchodził swoje urodziny w kalendarzu? Podaj liczbę i wyjaśnij, dlaczego licznik „lat” w dokumentach bywa inny.',
             max_tokens=900,
             evaluator=must_have([
                 ['pięć', 'piec', '5 razy', '5 uro'],
                 ['nie ma 29', 'brak 29', 'nie istnieje'],
                 ['rok przestępny', 'rok przestepny', 'co cztery lata', 'co 4 lata'],
                 ['liczy wiek', 'wiek liczy', 'pełne lata', 'pelne lata', 'rocznic'],
             ]),
             solution='Urodziny 29 lutego wypadają tylko w ROKU PRZESTĘPNYM, czyli co cztery lata: 2004, 2008, 2012, 2016 i 2020 — razem PIĘĆ razy (2020 mieści się przed 28 lutego 2021). W latach nieprzestępnych data 29 lutego po prostu NIE ISTNIEJE, więc nie ma czego obchodzić. Dokumenty i systemy liczą jednak PEŁNE LATA (wiek) od daty urodzenia, a nie liczbę urodzin — stąd różnica między „mam 21 lat” a „obchodziłem urodziny pięć razy”. Dodatkowa pułapka: rok 2000 był przestępny (podzielny przez 400), ale 1900 już nie.',
             expect='5 razy (2004, 2008, 2012, 2016, 2020); wiek w dokumentach liczy się w pełnych latach, nie w liczbie urodzin.'),
        Task(key='rozum-h-ryczalt-czy-godziny', domain='rozumowanie', difficulty=3, tags=["edge"],
             title='Rozumowanie: ryczałt a koszt godzin (H)',
             prompt='Dwie firmy remontowe. Pierwsza bierze 200 zł za roboczogodzinę i 0 zł opłaty stałej. Druga bierze 120 zł za roboczogodzinę plus 400 zł opłaty stałej. Przy jakiej liczbie godzin koszt jest równy i która firma jest tańsza przy krótkiej pracy?',
             max_tokens=900,
             evaluator=must_have([
                 ['pięć godzin', 'pieciu godzin', '5 godzin', '5 godz', 'pięciu godzin'],
                 ['bez opłaty stałej', 'bez oplaty stalej', 'nie płaci się', 'nie placi sie'],
                 ['stawka godzinowa', 'rozkłada', 'rozkłada'],
                 ['1000 zł', '600 zł', 'punkt przecięcia', 'punkt przeciecia'],
             ]),
             solution='Oba koszty to funkcje liniowe: pierwsza firma 200·h, druga 120·h + 400. Równość: 200·h = 120·h + 400, czyli 80·h = 400, więc h = 5 PIĘĆ GODZIN — wtedy obie faktury wynoszą po 1000 zł (200·5 = 120·5 + 400 = 1000). PRZY KRÓTKIEJ PRACY tańsza jest PIERWSZA firma, bo nie płaci się OPŁATY STAŁEJ: przy 3 godzinach 600 zł kontra 760 zł. DRUGA firma wygrywa dopiero powyżej pięciu godzin, bo jej stawka godzinowa jest niższa i rozkłada 400 zł opłaty stałej na więcej godzin. Wniosek ogólny: przy porównywaniu ofert nie wystarczy porównać stawek — trzeba znać przewidywany wolumen, bo punkt przecięcia leży w innym miejscu dla innych kwot.',
             expect='Równość przy 5 godzinach (1000 zł). Przy krótkiej pracy tańsza pierwsza firma (brak opłaty stałej); druga wygrywa powyżej 5 godzin.'),
        Task(key='instrukcje-h-liczba-od-tylu', domain='instrukcje', difficulty=3, tags=["edge"],
             title='Instrukcje: liczba mnoga od końca (H)',
             prompt='Wypisz słowa z tego zdania, które mają więcej niż 6 liter, w kolejności OD KOŃCA zdania, małymi literami. Zdanie: „Szybki kot zjadł smaczny obiad na werandzie”.',
             max_tokens=900,
             evaluator=_slowa_od_tylu,
             solution='werandzie, smaczny',
             expect='werandzie, smaczny — dwa słowa (szybki ma dokładnie 6 liter, więc nie spełnia „więcej niż 6”); w kolejności od końca zdania.'),
        Task(key='kod-h-idempotentny-klucz', domain='kod', difficulty=3, tags=["edge"],
             title='Kod: idempotentny klucz żądania (H)',
             prompt='Dwa identyczne żądania HTTP wysłano równocześnie i powstały dwa zamówienia. Jaki mechanizm ma to zatrzymać po stronie serwera i dlaczego sam warunek „sprawdź, czy istnieje” nie wystarcza?',
             max_tokens=900,
             evaluator=must_have([
                 ['klucz idempotentno', 'idempotency', 'idempotent'],
                 ['wyścig', 'równolegle', 'rownolegle', 'atomow', 'transakcj'],
                 ['unikaln', 'unique', 'ograniczeni', 'constraint', 'indeks'],
                 ['zapamiętan', 'ten sam wynik', 'odpowiedź z cache', 'odpowiedz z cache'],
             ]),
             solution='Potrzebny jest KLUCZ IDEMPOTENTNOŚCI: klient nadaje żądaniu własny identyfikator, a serwer zapisuje wynik pod tym kluczem i przy powtórzeniu zwraca ZAPAMIĘTANĄ ODPOWIEDŹ, nie tworząc nowej encji. Samo „sprawdź, czy istnieje” nie wystarcza, bo między sprawdzeniem a zapisem jest okno WYŚCIGU — dwa równoległe żądania oba zobaczą „nie ma”, oba utworzą zamówienie. Rozwiązanie: UNIKALNY OGRANICZNIK (indeks) na kluczu w bazie, a zapis w JEDNEJ transakcji/operacji ATOMOWEJ: drugie żądanie dostaje błąd naruszenia ograniczenia i wtedy czyta istniejący rekord. Klucz musi być nadany przez KLIENTA (losowy UUID albo hash treści), bo serwer nie odróżni intencjonalnego powtórzenia od pomyłki. Warto też ustalić czas życia klucza i zakres (per użytkownik).',
             expect='Klucz idempotentności + unikalny ogranicznik w bazie w jednej transakcji; „sprawdź, czy istnieje” ma wyścig między odczytem a zapisem.'),
        Task(key='debug-h-zero-jako-falsz', domain='debug', difficulty=3, tags=["edge"],
             title='Debug: zero i pusty napis w warunku (H)',
             prompt='Funkcja zwraca 0 przy poprawnym wyniku, ale kod wchodzi w gałąź błędu. Co jest przyczyną i jak to naprawić? Fragment: if not policz(): return blad().',
             max_tokens=900,
             evaluator=must_have([
                 ['0 jest fałszem', 'zero jest fałszem', 'falsy', 'fałszem', 'falszem'],
                 ['is none', 'is not none', '== 0', 'porownaj z none', 'porównaj z none'],
                 ['brak rozroznienia', 'brak rozróżnienia', 'nie odroznia', 'nie odróżnia', 'myl'],
                 ['graniczn', 'przypadk', 'test'],
             ]),
             solution='PRZYCZYNA: w Pythonie 0 (i pusty napis, i pusta lista) jest FAŁSZEM w kontekście logicznym. Wyrażenie „if not policz()” nie odróżnia „funkcja zwróciła 0, czyli poprawny wynik” od „funkcja zwróciła None, czyli nie policzyła”. To BRAK ROZRÓŻNIENIA między brakiem wartości a wartością zerową. Naprawa: porównuj jawnie — „if policz() is None” albo „if wynik is None”. Jeżeli funkcja może zwrócić None jako sygnał błędu, warto zamiast tego rzucić wyjątek: wtedy żadna poprawna wartość (w tym 0) nie może zostać pomylona z błędem. Do kompletu TEST PRZYPADKU GRANICZNEGO: wynik 0 musi przechodzić jako sukces.',
             expect='0 jest w Pythonie fałszem; „if not f()” myli brak wyniku z wynikiem zerowym. Naprawa: „is None” albo wyjątek, plus test przypadku z wynikiem 0.'),
        Task(key='dane-h-suma-a-srednia-kontrolna', domain='dane', difficulty=3, tags=["edge"],
             title='Dane: suma kontrolna a średnia (H)',
             prompt='W hurtowni po ponownym wczytaniu tabeli liczba wierszy i suma kwot się zgadzają, ale średnia się zmieniła. Jak to możliwe i czego brakuje w kontroli jakości?',
             max_tokens=900,
             evaluator=must_have([
                 ['null', 'niepust', 'niepustych', 'niepustych wartości', 'count(kwota)', 'count(x)'],
                 ['mianownik', 'count(kwota)', 'count(x)', 'liczba wartości'],
                 ['suma /', 'suma podziel', 'sum/count'],
                 ['sprawdź liczbę null', 'sprawdz liczbe null', 'definicję ważenia', 'definicje wazenia', 'liczbę brak', 'liczbe brak', 'mianownik'],
             ]),
             solution='Dla tej samej populacji niepustych kwot średnia to suma / liczba wartości, więc przy tej samej sumie i mianowniku nie może się zmienić. Jednak COUNT(*) liczy wszystkie wiersze, a AVG i COUNT(kwota) pomijają NULL: [10, NULL] i [5, 5] mają po dwa wiersze i sumę 10, lecz średnie 10 i 5. To tylko jedna hipoteza; sprawdź liczbę NULL i mianownik, definicję ważenia, grupowania i zaokrąglania. Kontroluj też klucze i rozkład, by wykryć zmianę składu danych.',
             expect='Sprawdź mianownik AVG: COUNT(*) nie musi równać się COUNT(kwota), bo NULL jest pomijany; rozważ także wagi, grupy i zaokrąglanie.'),
        Task(key='prog-h-lock-po-await', domain='programowanie', difficulty=3, tags=["edge"],
             title='Programowanie: blokada a asynchroniczne I/O (H)',
             prompt='W kodzie asynchronicznym aktualizacja licznika ginie przy współbieżności, choć użyto blokady. Co jest przyczyną i jaka jest reguła?',
             max_tokens=900,
             evaluator=must_have([
                 ['przez await', 'await oddaje', 'oddaje sterowanie', 'pętli zdarzeń', 'petli zdarzen'],
                 ['między', 'miedzy', 'w środku', 'okno'],
                 ['sekcja krytyczna', 'sekcji krytycznej', 'critical section'],
                 ['zwalniana natychmiast', 'bez operacji wejścia', 'bez operacji wejscia', 'poza nią', 'poza nia'],
             ]),
             solution='PRZYCZYNA: blokada jest trzymana PRZEZ await. W kodzie asynchronicznym await oddaje sterowanie pętli zdarzeń, więc inne zadanie może wejść w ten sam fragment i zobaczyć nieaktualny stan — blokada nie chroni przed przeplotem, bo w czasie oczekiwania na I/O proces wykonuje inny kod. Licznik (odczyt–modyfikacja–zapis) przestaje być ATOMOWY: dwa zadania czytają tę samą wartość, obie dodają jeden, jedna zmiana ginie. REGUŁA: sekcja krytyczna musi być KRÓTKA i bez operacji wejścia–wyjścia — trzymaj blokadę wyłącznie wokół modyfikacji stanu (odczyt, dodanie, zapis), a operacje sieciowe i zapisy do bazy wykonuj POZA nią. Lepiej: nie współdziel stanu między zadaniami (niezależne akumulatory, a potem redukcja).',
             expect='Blokada trzymana przez await — pętla zdarzeń wykonuje wtedy inny kod. Sekcja krytyczna bez I/O, zwalniana natychmiast po zmianie stanu.'),
        Task(key='csharp-h-inicjalizator-a-konstruktor', domain='csharp', difficulty=3, tags=["edge"],
             title='C#: inicjalizator właściwości a konstruktor (H)',
             prompt='Klasa ma właściwość public int X { get; } = 5; a konstruktor bezparametrowy przypisuje X = 10. Co zwróci new K().X i w jakiej kolejności wykonywane są te przypisania?',
             max_tokens=900,
             evaluator=must_have([
                 ['zwróci 10', 'zwroci 10', 'wynik to 10', 'odpowie 10'],
                 ['najpierw', 'przed konstruktor', 'pierwsze'],
                 ['potem', 'nadpis', 'nadpisuje', 'przesłania'],
                 ['tylko w konstruktorze', 'tylko przez', 'nie można zmienić', 'nie mozna zmienic'],
             ]),
             solution='Zwróci 10. Kolejność wykonania: NAJPIERW działają inicjalizatory pól i właściwości (w kolejności deklaracji w klasie), POTEM ciało konstruktora — więc przypisanie w konstruktorze NADPISUJE wartość z inicjalizatora. Warto wiedzieć, że inicjalizator wykonuje się PRZED wywołaniem konstruktora bazowego, a pola readonly można ustawiać TYLKO W KONSTRUKTORZE (albo w inicjalizatorze), więc właściwość tylko do odczytu z wartością 5 i przypisaniem w konstruktorze jest legalna. Pułapka: w klasach z wieloma konstruktorami łańcuch „: this(...)” powoduje, że inicjalizatory wykonują się RAZ, a nie raz na każdy konstruktor.',
             expect='10 — inicjalizatory działają najpierw, potem ciało konstruktora nadpisuje wartość.'),
        Task(key='en-h-past-perfect-vs-past', domain='angielski', difficulty=3, tags=["edge"],
             title='Angielski: past perfect a zwykłe past (H)',
             prompt='Uzupełnij: „When we ___ (arrive) at the cinema, the film ___ (already / start).” Wyjaśnij, dlaczego jeden czasownik wymaga innej formy niż drugi.',
             max_tokens=900,
             evaluator=must_have([
                 ['arrived'],
                 ['had already started', 'had already start', 'already started'],
                 ['wcześniej', 'wczesniej', 'przed', 'earlier', 'before'],
                 ['past perfect', 'zaprzeszł', 'zaprzeszl'],
             ]),
             solution='„When we ARRIVED at the cinema, the film HAD ALREADY STARTED.” Pierwszy czasownik w zwykłym past simple, bo podaje moment odniesienia. Drugi w PAST PERFECT (had + 3. forma), bo wydarzył się WCZEŚNIEJ niż ten moment — to „przeszłość w przeszłości”. Bez tej formy zdanie „the film already started” jest zrozumiałe, ale gubi informację o kolejności. Słowo „already” zwykle współwystępuje z past perfect, ale samo go nie wymusza — o formie decyduje KOLEJNOŚĆ zdarzeń. Uwaga: „when we had arrived” znaczyłoby „po tym, jak dotarliśmy”, czyli odwrotną kolejność.',
             expect='arrived / had already started — film zaczął się wcześniej niż przyjście, stąd past perfect (przeszłość w przeszłości).'),
        Task(key='typescript-h-readonly-a-stale', domain='typescript', difficulty=3, tags=["edge"],
             title='TypeScript: readonly nie chroni danych (H)',
             prompt='Pole readonly items: string[] w interfejsie nie powstrzymało zmiany zawartości tablicy. Dlaczego i co daje realną ochronę?',
             max_tokens=900,
             evaluator=must_have([
                 ['readonly array', 'readonlyarray', 'tylko do odczytu', 'readonly nie'],
                 ['mutowaln', 'mutabiln', 'referencj', 'wskazuj'],
                 ['push', 'splice', 'sort', 'element'],
                 ['kopi', 'skopiow', 'klon', 'nową tablic', 'nowa tablic'],
             ]),
             solution='„readonly items: string[]” chroni WYŁĄCZNIE przypisanie pola (nie podmienisz referencji na inną tablicę), ale tablica pod tą referencją pozostaje MUTOWALNA: push, splice, sort i przypisanie po indeksie działają normalnie. Realną ochronę daje typ „readonly string[]” (alias ReadOnlyArray<string>), który nie ma metod mutujących i jest sprawdzany już przez kompilator; jeśli potrzebujesz niezmienności także w czasie wykonania, użyj Object.freeze (płytko!) albo nowej tablicy zamiast modyfikacji w miejscu. Reguła: przy przekazywaniu danych do funkcji przyjmuj „readonly T[]”, a przy zwracaniu KOPIUJ — [...items] — żeby nikt nie zmienił wewnętrznego stanu obiektu przez otrzymaną REFERENCJĘ.',
             expect='readonly blokuje tylko podmianę referencji; tablica dalej jest mutowalna (push/splice). Ochrona: readonly T[] + kopiowanie przy zwrocie.'),
        Task(key='aws-h-koszt-nat-gateway', domain='aws', difficulty=3, tags=["edge"],
             title='AWS: koszt NAT Gateway a ruch w VPC (H)',
             prompt='Aplikacja w prywatnej podsieci pobiera duże pliki z S3 i rachunek za NAT Gateway jest ogromny. Co jest przyczyną i jak to naprawić bez wystawiania podsieci do internetu?',
             max_tokens=900,
             evaluator=must_have([
                 ['vpc endpoint', 'gateway endpoint', 'bezpłatny', 'bezplatny'],
                 ['przetwarzanie', 'gigabajt', 'za ruch', 'opłata za dane', 'oplata za dane'],
                 ['trasa do s3', 'ruch do s3', 'zostaje w sieci aws'],
                 ['wewnętrzn', 'wewnetrzn', 'zostaje w sieci', 'nie opuszcza aws'],
             ]),
             solution='NAT Gateway pobiera opłatę ZA PRZETWORZONE DANE (za gigabajt w obie strony), a każdy request do S3 z prywatnej podsieci przechodzi przez niego, jeśli nie ma innej trasy — dlatego duży ruch do S3 generuje ogromny rachunek. Naprawa: VPC ENDPOINT dla S3. Typ GATEWAY jest bezpłatny i dodaje trasę do S3 bezpośrednio z tabeli routingu (ruch do S3 ZOSTAJE W SIECI AWS); typ INTERFACE daje prywatny adres w podsieci, ale liczy się za godziny i przetworzone dane — przy S3 wybierz GATEWAY. To samo dotyczy DynamoDB. Podsieć pozostaje prywatna, więc warunek bezpieczeństwa jest spełniony.',
             expect='Ruch do S3 idzie przez NAT Gateway (opłata za dane). Naprawa: VPC Gateway Endpoint dla S3 — darmowy, ruch zostaje wewnątrz AWS.'),
        Task(key='terraform-h-licznik-na-mapie', domain='terraform', difficulty=3, tags=["edge"],
             title='Terraform: licznik zamiast mapy (H)',
             prompt='Zasoby utworzone przez for_each podmieniono w kodzie na count, bo „było prościej”. Jaki to miało skutek przy zmianie jednego elementu i jak wrócić bezpiecznie?',
             max_tokens=900,
             # F0400: zachowane adresy dostają nowe atrybuty, ostatni slot znika;
             # wymiana wynika z ForceNew, nie z 'przesuwania się elementów'.
             evaluator=must_have([
                 ['usuwa', 'usunięcie', 'usuniecie', 'odtwarza', 'stracisz', 'traci'],
                 ['adres', 'indeks', 'numer'],
                 ['przesuwają się', 'przesuwaja sie', 'wszystkie kolejne', 'ogranicza',
                  'nowe atrybuty', 'dostają nowe', 'dostaja nowe', 'zachowane adresy',
                  'slot znika', 'ostatni slot'],
                 ['state mv', 'terraform state mv', 'import'],
                 ['ForceNew', 'wymusza wymianę', 'wymusza wymiane', 'zależy od atrybutu',
                  'zalezy od atrybutu', 'zależnie od atrybutu', 'zaleznie od atrybutu',
                  'aktualizacja w miejscu'],
             ]),
             solution='Skutek: count adresuje zasoby po INDEKSIE NUMEROWANYM (element[0], element[1]…), więc po usunięciu elementu ze środka listy zachowane adresy DOSTAJĄ NOWE ATRYBUTY (wartości kolejnego elementu), a ostatni slot znika — skoro zmienione atrybuty wymuszają WYMIANĘ (ForceNew), Terraform planuje USUNIĘCIE i ponowne utworzenie zasobów, które nie powinny się zmienić (a przy bazach danych to utrata danych). for_each adresuje zasoby KLUCZEM (element["k1"]), więc usunięcie jednego klucza dotyczy tylko tego zasobu. Powrót zrobisz BEZPIECZNIE przez terraform state mv (przemapowanie adresów pojedynczo) albo terraform import — nie przez samo przepisanie kodu. Wniosek: count do jednorodnych kopii; wszystko, co ma tożsamość, powinno używać for_each z mapy.',
             expect='Zachowane adresy dostają nowe atrybuty (wymiana, bo ForceNew), ostatni slot znika. Wróć przez for_each + terraform state mv.'),
        Task(key='json-h-null-a-brak-klucza', domain='json', difficulty=3, tags=["edge"],
             title='JSON: null a brak klucza (H)',
             prompt='W API pole „wiek” raz przychodzi jako null, raz go nie ma. Jaka jest różnica dla klienta i jak odróżnić „nie wiem” od „nie podano”?',
             max_tokens=900,
             evaluator=must_have([
                 ['świadomie wstawił', 'swiadomie wstawil', 'pole jest', 'pola jest'],
                 ['brak klucza', 'klucza nie ma', 'nieobecn', 'absent'],
                 ['obecność klucza', 'obecnosc klucza', 'osobno od wartości', 'osobno od wartosci'],
                 ['trzeci stan', 'trzy stany', 'trzecia wartoś', 'trzecia wartosc', 'obecnos'],
             ]),
             solution='To dwa RÓŻNE stany i JSON je rozróżnia. „wiek”: null znaczy „pole JEST, ale wartość jest pusta/nieznana” — klient widzi, że producent świadomie wstawił null. BRAK KLUCZA znaczy „pole nie istnieje” — nie ma go w ogóle, więc to inna informacja (np. stary klient, inna wersja API, pole nie dotyczy tego zasobu). W kodzie trzeba to odróżnić jawnie, bo większość maszyn deserializacji spłaszcza oba przypadki do „wartości domyślnej”, a wtedy informacja ginie. Praktyka: sprawdzaj OBECNOŚĆ klucza osobno od wartości; w API dokumentuj, że null znaczy „nieznane”, a brak „nie dotyczy”; jeśli potrzebujesz trzeciego stanu w schemacie, użyj pola z jawną wartością.',
             expect='null = klucz jest, wartość nieznana; brak klucza = pola nie ma. Sprawdzaj obecność osobno od wartości (albo trzeci stan w schemacie).'),
        Task(key='rest-h-kod-204-a-200', domain='rest', difficulty=3, tags=["edge"],
             title='REST: 204 a 200 z pustym ciałem (H)',
             prompt='Endpoint usuwający zasób zwraca 200 z pustym ciałem. Dlaczego to problem dla klientów i jaka odpowiedź jest poprawna?',
             max_tokens=900,
             # F0495: pusty 200 jest DOZWOLONY przez HTTP — problem leży w kontrakcie
             # aplikacji, a idempotencja to ten sam skutek, nie ten sam status.
             evaluator=reject_specific_claim(must_have([
                 ['204', 'no content'],
                 ['dozwolon', 'dopuszcza', 'poprawny protok', 'nie łamie http', 'nie lamie http',
                  'content-length: 0', 'zerowej długości', 'zerowej dlugosci'],
                 ['content-length', 'content length', 'nagłówek', 'naglowek'],
                 ['idempotentn', 'idempotenc', 'ten sam stan', 'skutek'],
                 ['jaśniejsz', 'jasniejsz', 'czytelniejsz', 'zaleca', 'konwencj',
                  'kontrakt aplikacji', 'oczekiwanie aplikacji'],
             ]), ["sprzeczne z kontraktem", "lamie kontrakt", "200 wymaga ciala",
                   "200 musi miec cialo", "puste cialo jest bledem", "ten sam status",
                   "musi zwrocic ten sam kod", "musi dać 204", "musi dac 204"]),
             solution='Pusty 200 jest DOZWOLONY przez protokół HTTP (Content-Length: 0 to poprawna odpowiedź) — to nie błąd protokołu. Problem leży w KONTRAKCIE APLIKACJI: klient operacji usuwania spodziewa się jasnego „usunięto, nic do czytania", a pusty 200 kusi do parsowania ciała, którego nie ma — stąd błędy klientów. Dlatego ZALECANA odpowiedź to 204 NO CONTENT: bez ciała i bez Content-Length, klient wie, że nie czyta. Uwaga na DELETE: ma być IDEMPOTENTNY w sensie SKUTKU (ten sam stan końcowy), a nie kodu — drugie wywołanie może dać 404 i to nie narusza idempotencji.',
             expect='Pusty 200 dozwolony przez HTTP; problem w kontrakcie aplikacji. Zalecane: 204; idempotencja to skutek, nie status.'),
        Task(key='bash-h-ifs-i-spacje', domain='bash', difficulty=3, tags=["edge"],
             title='Bash: IFS a spacje w nazwach plików (H)',
             prompt='Pętla for f in $(ls *.txt) gubi pliki z odstępami w nazwie. Dlaczego i jak to naprawić?',
             max_tokens=900,
             evaluator=must_have([
                 ['ifs', 'rozdziela', 'dzieli na słowa', 'word splitting'],
                 ['glob', 'globowanie', 'nie dzieli nazw', 'podstaw glob'],
                 ['print0', 'find -print0', 'null', ' -d'],
                 ['mapfile', 'readarray', 'while read', 'xargs -0'],
             ]),
             solution="PRZYCZYNA: wynik $(ls *.txt) jest najpierw dzielony na słowa według IFS (domyślnie spacja, tabulator, nowa linia), a potem każdy kawałek podlega globowaniu. Plik „moj plik.txt” staje się dwoma elementami „moj” i „plik.txt”, a żaden z nich nie istnieje — pętla dostaje śmieci. Naprawa najprostsza: nie używaj ls, podstaw GLOB bezpośrednio w „for f in *.txt” — powłoka robi globowanie, ale NIE dzieli nazw na słowa. Gdy lista pochodzi z find, użyj „find . -name '*.txt' -print0” i „while IFS= read -r -d '' f”, albo mapfile -d ''; dla xargs odpowiednikiem jest -0. Reguła: dane (nazwy) i sterowanie nie mogą iść przez ten sam strumień tekstowy bez separatora, którego nie ma w danych.",
             expect="IFS dzieli wynik $(ls) na słowa, więc nazwy ze spacją pękają. Naprawa: glob bezpośrednio w for, a z find — -print0 + read -d ''/mapfile."),
        Task(key='llm-h-kontekst-rosnacy', domain='llm', difficulty=3, tags=["edge"],
             title='LLM: rosnący kontekst a koszt (H)',
             prompt='Rozmowa z asystentem po 20 turach zwalnia i drożeje, choć każda odpowiedź jest krótka. Jaki mechanizm za to odpowiada i co się zmieni po włączeniu strumieniowania?',
             max_tokens=900,
             evaluator=must_have([
                 ['kontekst', 'historia', 'cała rozmowa', 'cala rozmowa'],
                 ['przeliczan', 'liczon na nowo', 'od nowa', 'prefill'],
                 ['kv cache', 'cache', 'pamięc podręczn', 'pamiec podreczn'],
                 ['pierwsz', 'prefill', 'czas do pierwszego', 'ttft'],
             ]),
             solution='Każda tura wysyła CAŁĄ HISTORIĘ rozmowy, a model przy każdej odpowiedzi PRZELICZA cały kontekst (faza prefill). Koszt rośnie więc w przybliżeniu kwadratowo z liczbą tur: 20 tur to 20 × rosnący prefiks. Serwery oszczędzają to KV CACHE — jeśli prefiks się nie zmienił, nie liczą go ponownie — ale cache działa tylko dla IDENTYCZNEGO początku: dopisanie czegokolwiek na początku (system prompt ze zmienną datą) kasuje go w całości. Strumieniowanie NIE zmienia liczby liczonych tokenów ani kosztu — poprawia tylko CZAS DO PIERWSZEGO TOKENU (TTFT). Realne sposoby: skracanie historii (okno + streszczenie), stała treść na początku, limit max_tokens i liczenie kosztu per token wejścia i wyjścia osobno.',
             expect='Każda tura przelicza całą historię (prefill), koszt rośnie z długością kontekstu; KV cache pomaga tylko przy niezmienionym prefiksie. Strumieniowanie zmienia TTFT, nie koszt.'),
        Task(key='regex-h-kotwica-wielolinijkowa', domain='regex', difficulty=3, tags=["edge"],
             title='Regex: kotwice a tryb wielolinijkowy (H)',
             prompt='Wzorzec ^\\d+$ nie znajduje liczb w tekście wielolinijkowym. Dlaczego i co zmienić?',
             max_tokens=900,
             evaluator=must_have([
                 ['tryb multiline', 're.m', 'flaga m', 'włącz tryb', 'wlacz tryb'],
                 ['^ i $', 'kotwic', 'początek i koniec', 'poczatek i koniec'],
                 ['nowa linia', 'nowej linii', 'całego tekstu', 'calego tekstu', '\\n'],
             ]),
             solution='Domyślnie w większości silników ^ i $ kotwiczą do POCZĄTKU I KOŃCA CAŁEGO TEKSTU (a w Pythonie $ dopuszcza jeszcze końcowy znak nowej linii). W tekście wielolinijkowym „123\\n456” wzorzec ^\\d+$ nie pasuje, bo po „123” nie ma końca tekstu. Rozwiązanie: włącz tryb MULTILINE (re.M w Pythonie, flaga m w JS/PCRE), wtedy ^ i $ znaczą początek i koniec KAŻDEJ LINII. Alternatywnie można umieścić (?m) na początku wzorca w Pythonie. Uwaga na pułapkę: \\Z (Python) i \\z (PCRE/Java) znaczą twardy koniec tekstu — jeśli chcesz wymagać końca CAŁEGO tekstu, użyj właśnie ich, bo samo $ w trybie wielolinijkowym przestaje to gwarantować.',
             expect='Bez trybu multiline ^/$ dotyczą całego tekstu. Włącz re.M/flagę m; twardy koniec tekstu to \\z/\\Z, nie $.'),
        Task(key='javascript-h-trojka-i-falsy', domain='javascript', difficulty=3, tags=["edge"],
             title='JavaScript: falsy a porównanie (H)',
             prompt='if (tablica.length) działa, ale if (liczba) już nie. Gdzie jest granica i jak napisać warunek, który nie zależy od przypadków?',
             max_tokens=900,
             evaluator=must_have([
                 ['falsy', 'fałszem', 'falszem'],
                 ['0', 'zero', 'pusty napis', 'nan', 'undefined'],
                 ['===', 'jawne', 'explicit', 'porownuj'],
                 ['typeof', 'array.isarray', 'number.isnan', 'sprawdz typ', 'sprawdź typ'],
             ]),
             solution='Wartości FALSY w JavaScript to dokładnie: false, 0, -0, 0n, "", null, undefined i NaN. Pusta tablica [] jest PRAWDZIWA (obiekt!), dlatego if (tablica.length) sprawdza LICZBĘ elementów, a nie samą tablicę. if (liczba) wywala się na poprawnym zerze — dokładnie jak w Pythonie. Naprawa: porównuj JAWNIE (liczba !== null && liczba !== undefined, tablica.length > 0), używaj === zamiast == (bo 0 == "" i null == undefined dają true), a gdy zmienna może być różnego typu, sprawdź TYP (typeof x === "number" i Number.isNaN(x)). Do sprawdzania tablicy służy Array.isArray, nie typeof (zwraca "object"). Jeśli chcesz „domyślnej wartości przy braku”, użyj ?? (nullish), a nie || — bo || podmienia także poprawne 0 i pusty napis.',
             expect='Falsy to false, 0, -0, 0n, "", null, undefined, NaN — pusta tablica jest prawdziwa. Porównuj jawnie (===, .length > 0, ?? zamiast ||).'),
        Task(key='msbuild-h-copy-to-output', domain='msbuild', difficulty=3, tags=["edge"],
             title='MSBuild: CopyToOutputDirectory (H)',
             prompt='Plik dodany do projektu z CopyToOutputDirectory=PreserveNewest nie trafia do katalogu wyjściowego aplikacji publikowanej jako single-file. Dlaczego?',
             max_tokens=900,
             evaluator=must_have([
                 ['inny potok', 'potok publish', 'przy publikacji decyduje', 'publish to inny'],
                 ['wbudowan', 'zasob', 'embedded', 'include'],
                 ['content', 'none', 'kopiowan'],
                 ['copytopublishdirectory', 'excludefromsinglefile', 'rozpakowuje', 'appcontext.basedirectory'],
             ]),
             solution='PUBLISH to inny potok niż BUILD: CopyToOutputDirectory kopiuje plik do bin/ przy zwykłej kompilacji, ale przy publikacji single-file decyduje lista elementów uwzględnianych w pakiecie. Plik musi być w grupie CONTENT (albo RESOURCE) z metadanymi CopyToPublishDirectory=PreserveNewest (a nie tylko CopyToOutputDirectory). Do tego single-file pakuje wszystko w jeden plik wykonywalny i domyślnie ROZPAKOWUJE zasoby do katalogu tymczasowego w czasie działania — ścieżka AppContext.BaseDirectory wskazuje wtedy na katalog rozpakowania, a nie na katalog, w którym leży exe. Naprawa: dla danych, które muszą leżeć OBOK aplikacji, użyj ExcludeFromSingleFile=true; dla danych tylko do odczytu — osadź je jako ZASÓB (embedded resource).',
             expect='Publish rządzi się CopyToPublishDirectory; single-file pakuje content do środka. Użyj CopyToPublishDirectory=PreserveNewest albo ExcludeFromSingleFile=true.'),
        Task(key='fizyka-h-moc-a-energia', domain='fizyka', difficulty=3, tags=["edge"],
             title='Fizyka: moc a energia (H)',
             prompt='Dwa silniki wykonują tę samą pracę: pierwszy w 2 s, drugi w 10 s. Który ma większą moc i ile razy? Co można powiedzieć o wykonanej pracy?',
             max_tokens=900,
             evaluator=must_have([
                 ['pięć razy', 'piec razy', '5 razy', 'pięciokrotnie', 'pieciokrotnie'],
                 ['pierwszy silnik', 'silnik pierwszy', 'pierwszy ma'],
                 ['praca jest ta sama', 'ta sama praca', 'ta sama (to założenie', 'to założenie zadania'],
                 ['dżul', 'dzul', 'wat', 'praca przez czas', 'praca / czas'],
             ]),
             solution='Praca jest TA SAMA (to założenie zadania), a moc to praca przez czas (P = W/t). Pierwszy silnik: W/2, drugi: W/10 — PIERWSZY ma więc PIĘĆ RAZY większą moc (10/2 = 5). Jednostki: praca w DŻULACH, moc w WATACH (1 W = 1 J/s). Pułapka potoczna: „mocniejszy silnik wykona więcej pracy” — nie, mocniejszy wykona tę samą pracę SZYBCIEJ. Drugą stroną jest sprawność: silnik o większej mocy nie musi być sprawniejszy — moc mówi o tempie, sprawność o stratach.',
             expect='Pierwszy ma 5× większą moc (P = W/t przy tej samej pracy). Praca jest identyczna; moc mówi o tempie, nie o ilości pracy.'),
        Task(key='prawd-h-sito-paradoks', domain='prawdopodobienstwo', difficulty=3, tags=["edge"],
             title='Prawdopodobieństwo: sito testów (H)',
             prompt='Dwa niezależne testy wykrywają defekt z prawdopodobieństwem 0,9 każdy. Jaka jest szansa, że defekt wykryje co najmniej jeden z nich i co to znaczy dla liczby testów?',
             max_tokens=900,
             evaluator=must_have([
                 ['0,99', '0.99', '99%'],
                 ['1 -', '1 −', '1-', 'dopełnien', 'dopelnien'],
                 ['0,1', '0.1', '0,01', '0.01'],
                 ['fałszyw', 'falszyw', 'false positive', 'alarm'],
             ]),
             solution='P(co najmniej jeden) = 1 − P(żaden). Pojedynczy test przegapia defekt z prawdopodobieństwem 0,1, więc dwa niezależne testy przegapiają go z 0,1 × 0,1 = 0,01. Stąd P(wykrycia przez co najmniej jeden) = 1 − 0,01 = 0,99, czyli 99%. To pokazuje, dlaczego DWA różne testy są dużo lepsze niż jeden powtórzony: przy trzech testach przegapienie spada do 0,001. Warunek jest jednak twardy — testy muszą być NIEZALEŻNE (badać inne źródło sygnału), bo powtórzenie tego samego testu na tej samej próbce powtarza ten sam błąd. Drugą stronę stanowi FAŁSZYWY ALARM: zwiększanie czułości podnosi liczbę wyników fałszywie dodatnich.',
             expect='1 − 0,1² = 0,99 (99%), ale tylko przy niezależnych testach; rośnie też ryzyko fałszywych alarmów.'),
        Task(key='kryptografia-h-nonce-raz-uzyty', domain='kryptografia', difficulty=3, tags=["edge"],
             title='Kryptografia: nonce użyty dwa razy (H)',
             prompt='W trybie GCM ten sam nonce użyto dla dwóch różnych wiadomości tym samym kluczem. Co się stanie i dlaczego to gorsze niż w trybie CBC?',
             max_tokens=900,
             evaluator=must_have([
                 ['trybie gcm', 'w gcm', 'gcm nonce', 'keystream'],
                 ['xor', 'różnicę', 'roznice', 'różnica', 'xoruja'],
                 ['tag', 'uwierzytelnien', 'podrobion', 'fałszyw', 'falszyw'],
                 ['nie wolno', 'nigdy', 'zakaz', 'bezwzgledn', 'bezwzględn'],
             ]),
             solution='W GCM szyfrowanie to strumień: kolejne bloki powstają przez XOR tekstu z KEESTREAMEM zależnym od klucza i NONCE. Powtórzenie nonce daje TEN SAM keystream, więc XOR obu szyfrogramów równa się XOR obu tekstów jawnych — atakujący odzyskuje różnicę i przy znajomości jednej wiadomości od razu drugą. To nie wszystko: w GCM nonce wchodzi do obliczenia TAG-u uwierzytelniającego, więc powtórzenie umożliwia podrobienie tagu (istnieje znany atak odzyskujący klucz uwierzytelniania H). W CBC ten sam IV daje „tylko” ujawnienie, że identyczne prefiksy są identyczne, i nie łamie integralności. Dlatego w GCM zasada jest BEZWZGLĘDNA: nonce nigdy nie może się powtórzyć w obrębie jednego klucza. Nonce nie musi być tajny — musi być JEDNORAZOWY; tajny jest klucz.',
             expect='Ten sam keystream → XOR szyfrogramów ujawnia różnicę tekstów; tag można podrobić. Nonce w GCM nigdy nie może się powtórzyć przy tym samym kluczu.'),
        Task(key='wektory-h-rzut-a-dlugosc', domain='wektory', difficulty=3, tags=["edge"],
             title='Wektory: rzut a długość (H)',
             prompt='Wektor (3, 4) rzutujemy na kierunek osi X. Ile wynosi długość rzutu i ile długość samego wektora?',
             max_tokens=900,
             evaluator=_rzut_dlugosci,
             solution='Długość rzutu na oś X wynosi 3; długość samego wektora wynosi 5, bo √(3² + 4²) = 5.',
             expect='Rzut na oś X: długość 3 (składowa x). Długość wektora: √(3²+4²) = 5. Rzut jest krótszy lub równy długości wektora.'),
        Task(key='macierze-h-sluch-wierszy', domain='macierze', difficulty=3, tags=["edge"],
             title='Macierze: ślad a wyznacznik (H)',
             prompt='Dwie macierze 2×2 mają ten sam wyznacznik i ten sam ślad, a mimo to są różne. Co odróżnia je wymiarowo i ile stopni swobody ma macierz 2×2?',
             max_tokens=900,
             evaluator=must_have([
                 ['wielomian charakterystyczny', 'charakterystyczn', 'wielomian'],
                 ['niewystarczaj', 'za malo', 'za mało', 'nie wystarcz'],
                 ['cztery', '4 '],
                 ['suma elementów na przekątnej', 'suma elementow na przekatnej', 'iloczyn', 'dwie informacje'],
             ]),
             solution='Macierz 2×2 ma CZTERY niezależne liczby. Ślad (suma elementów na przekątnej) i wyznacznik to tylko DWIE informacje — więc WYSTARCZAJĄ jedynie do WIELOMIANU CHARAKTERYSTYCZNEGO λ² − (ślad)λ + (wyznacznik), czyli do wartości własnych. Nie opisują pełnej macierzy: można zmienić elementy poza przekątną (zachowując sumę i iloczyn) i dostać inną macierz o tych samych wartościach własnych — a więc także o tym samym śladzie i wyznaczniku. Przykład: [[1, 0], [0, 2]] i [[1, 1], [0, 2]] mają ślad 3 i wyznacznik 2, ale nie są równe. Ślad i wyznacznik NIE WYSTARCZAJĄ do identyfikacji macierzy — potrzeba wszystkich czterech elementów (albo dwóch wartości własnych i dwóch wektorów własnych).',
             expect='Macierz 2×2 ma cztery stopnie swobody; ślad i wyznacznik (dwa parametry) dają tylko wielomian charakterystyczny — nie wystarczają do odróżnienia macierzy.'),
        Task(key='narzedzia-h-ssh-agent-forward', domain='narzedzia', difficulty=3, tags=["edge"],
             title='Narzędzia: przekazywanie agenta SSH (H)',
             prompt='Przez ssh -A na serwerze pośrednim widać twoje klucze agenta. Co to znaczy dla bezpieczeństwa i jak to ograniczyć?',
             max_tokens=900,
             evaluator=must_have([
                 ['ssh_auth_sock', 'gniazdo', 'przekazywanie agenta', 'podpisanie'],
                 ['zaufan', 'obcym', 'root', 'administrator'],
                 ['socket', 'ssh_auth_sock', 'połączen'],
                 ['bez -a', 'bez przekazywania', 'proxyjump', 'forwardagent no',
                  'no-agent-forwarding', 'wylacz przekazywanie', 'wyłącz przekazywanie'],
             ]),
             solution='Przekazywanie AGENTA (-A) tworzy na serwerze gniazdo SSH_AUTH_SOCK, przez które serwer może prosić TWÓJ lokalny agent o podpisanie czegokolwiek, do czego klucz ma prawo. Konsekwencja: administrator (root) serwera pośredniego może użyć tego gniazda i zalogować się wszędzie tam, gdzie klucz daje dostęp — mimo że samego klucza nie skopiował. To klasyczny błąd przy przeskokach przez maszynę, której nie w pełni ZAUFASZ. Ograniczenia: nie używaj -A do maszyn, którym nie ufasz; konfiguruj przekazywanie tylko dla konkretnych hostów w ~/.ssh/config (ForwardAgent yes przy jednym wpisie); ogranicz klucz w authorized_keys opcjami (from=, command=, no-agent-forwarding). Alternatywa: ProxyJump (ssh -J), które łączy się bezpośrednio z celem, bez zostawiania agenta na pośredniku.',
             expect='Serwer z -A może użyć twojego agenta do podpisania dowolnego żądania — root pośrednika przejmuje twoją tożsamość. Używaj ProxyJump, ogranicz klucze, nie włączaj ForwardAgent globalnie.'),
        Task(key='logo-h-grubosc-piora', domain='logo', difficulty=3, tags=["edge"],
             title='Logo: grubość pióra a rozmiar figury (H)',
             prompt='Zmieniono grubość pióra (setpensize) i figura przestała się domykać w tym samym punkcie. Czy to możliwe i dlaczego?',
             max_tokens=900,
             # F0456: uniwersalna „reguła 360°" jest fałszywa (marsz tam i z powrotem
             # wraca do punktu przy sumie 180°; 12 × 30° z jednym dłuższym bokiem
             # daje 360° bez domknięcia). Liczy się suma wektorów, nie same kąty.
             # Kanoniczna fałszywa regułka to błędna teza.
             evaluator=reject_specific_claim(must_have([
                 ['setpensize', 'tor żółwia', 'tor zolwia', 'nie zmienia toru'],
                 ['nie zmienia', 'nie wpływa', 'nie przesuwa', 'środka', 'srodka'],
                 ['liczba kroków', 'liczba powtórzeń', 'liczba powtorzen', 'powtórzeń',
                  'powtorzen', 'repeat', 'inny kąt', 'inny kat', 'zaokrąglenie',
                  'zaokraglenie', 'krok ułamkowy', 'krok ulamkowy', 'długość kroku',
                  'dlugosc kroku', 'suma wektorów', 'suma wektorow', 'wektor'],
                 ['kierunek a pozycja', 'kierunek a pozycja', 'kierunek wraca',
                  'pozycja', 'pozycji', 'optycznie', 'optyczn', 'wystaje',
                  'wygląda jak', 'wyglada jak', 'wyłącznie na wygląd',
                  'wylacznie na wyglad', 'samo 360', 'sama suma', 'nie wystarcza',
                  'nie wystarczy'],
             ]), [r"suma katow (musi byc|musi wynosic|musi dawac) wielokrotnoscia 360"]),
             solution='Sama GRUBOŚĆ pióra (setpensize) nie zmienia toru żółwia ani pozycji końcowej — rysuje się grubiej, ale wektory kroków pozostają te same, więc figura domyka się w tym samym punkcie. Jeśli jednak figura przestała się domykać, przyczyną jest coś innego: zmieniona liczba kroków albo powtórzeń (repeat), inny KĄT (np. 90 zamiast 72 dla pięciokąta), zaokrąglenie przy dzieleniu kąta, albo krok ułamkowy. Domknięcie pozycji to ZEROWA SUMA WEKTORÓW — sama suma skrętów 360° gwarantuje tylko powrót kierunku i nie wystarcza: marsz tam i z powrotem wraca do punktu przy sumie 180°, a dwanaście skrętów po 30° z jednym dłuższym bokiem daje 360° bez domknięcia. Grubość pióra wpływa WYŁĄCZNIE na wygląd linii, a przy bardzo dużej grubości może optycznie „wystawać” poza narysowany wielokąt, co wygląda jak niedomknięcie.',
             expect='Grubość pióra nie zmienia toru ani pozycji — domykanie to zerowa suma wektorów; samo 360° zwraca tylko kierunek. Gruba linia może optycznie wystawać.'),
        Task(key='c-h-znak-ze-signed-char', domain='c', difficulty=3, tags=["edge"],
             title='C: znak a zakres char (H)',
             prompt='Program wczytuje bajty do char i porównuje z 200. Na jednej platformie działa, na innej nie. Dlaczego?',
             max_tokens=900,
             evaluator=must_have([
                 ['signed', 'unsigned', 'znakiem', 'znakow'],
                 ['zakres', 'przekroczen', 'overflow', 'zawija'],
                 ['unsigned char', 'uint8_t', 'stdint'],
                 ['w implementacji', 'od implementacji', '−56', '-56', 'zawinięcie'],
             ]),
             solution='W C char jest typem ZALEŻNYM OD IMPLEMENTACJI: na x86 w GCC/MSVC jest zwykle SIGNED (zakres −128…127), a na ARM bywa UNSIGNED (0…255). Wartość 200 nie mieści się w zakresie signed char — przy przypisaniu z liczby całkowitej dostajesz −56 (albo zawinięcie), więc porównanie z 200 daje fałsz. Poprawne rozwiązanie: do bajtów używaj unsigned char albo uint8_t z <stdint.h>, a do porównań rzutuj jawnie. Uwaga druga: getchar() i fgetc() zwracają int, nie char — właśnie po to, żeby odróżnić EOF (−1) od bajtu 0xFF. Trzecia pułapka: w printf znak typu char bywa promowany do int ze znakiem, więc %d wypisze −56, a %u — 4294967240. Reguła: bajty to unsigned char, znaki tekstu to char, a wynik funkcji czytającej — int.',
             expect='char ma znak zależny od platformy: 200 nie mieści się w signed char. Do bajtów używaj unsigned char/uint8_t, a wynik getchar() trzymaj w int.'),
        Task(key='cpp-h-wirtualny-destruktor', domain='cpp', difficulty=3, tags=["edge"],
             title='C++: brak wirtualnego destruktora (H)',
             prompt='Klasa bazowa ma metodę wirtualną, ale destruktor nie-wirtualny. Obiekt klasy pochodnej usuwany przez wskaźnik bazy — co się dzieje?',
             max_tokens=900,
             evaluator=must_have([
                 ['wyciek', 'nie wywoła', 'nie wywola', 'nie zostanie'],
                 ['destruktor bazowy', 'destruktor klasy pochodnej', '~b()',
                  # F0531: krótszy wariant
                  'destruktor pochodnej'],
                 ['wirtualnego destruktora', 'musi być wirtualny', 'musi byc wirtualny'],
                 ['undefined', 'niezdefiniowan', 'zachowanie'],
             ]),
             solution='Usunięcie obiektu pochodnego przez wskaźnik na bazę bez WIRTUALNEGO destruktora to ZACHOWANIE NIEZDEFINIOWANE: standard nie daje przyrzeczenia, że „woła się tylko destruktor bazowy” — to tylko obraz typowy (undefined, wyciek MOŻE wyglądać tak, że destruktor klasy pochodnej NIE ZOSTANIE wywołany, więc zasoby zwalniane w nim — uchwyty plików, bufory, blokady — przeciekają). Żadnego wyniku nie wolno zakładać. Reguła: jeśli klasa ma choć jedną funkcję WIRTUALNĄ, destruktor też musi być wirtualny (w C++11 „virtual ~B() = default;”). Alternatywy: final na klasie pochodnej albo chroniony destruktor nie-wirtualny w bazie, jeśli obiektów nie wolno usuwać przez wskaźnik bazy. Warto też pamiętać o odwrotnej pułapce: destruktor wirtualny wywołuje kod z klasy pochodnej w czasie niszczenia bazy, więc nie wolno w nim wołać metod wirtualnych zależnych od stanu pochodnej — te są już częściowo zniszczone.',
             expect='Zachowanie niezdefiniowane: woła się tylko destruktor bazowy, więc destruktor pochodnej nie zwalnia zasobów (wyciek). Reguła: klasa z metodą wirtualną wymaga wirtualnego destruktora.'),
        Task(key='java-h-string-w-petli', domain='java', difficulty=3, tags=["edge"],
             title='Java: konkatenacja napisów w pętli (H)',
             prompt='Pętla s += "x" w 100 000 iteracji działa bardzo wolno. Co się dzieje pod spodem i co zmienić?',
             max_tokens=900,
             evaluator=must_have([
                 ['stringbuilder', 'stringbuffer'],
                 ['nowy obiekt', 'nowy napis', 'niemutowaln', 'niezmienn', 'kopiowan'],
                 ['quadratic', 'kwadratow', 'o(n^2)', 'o(n²)', 'o(n2)'],
                 ['tochararray', 'join', 'append'],
             ]),
             solution='String w Javie jest NIEMUTOWALNY, więc s += "x” nie dopisuje znaku — tworzy NOWY obiekt napisu, kopiując CAŁĄ dotychczasową treść. W pętli n iteracji koszt to 1 + 2 + … + n, czyli złożoność KWADRATOWA O(n²), plus ogromna presja na garbage collector (100 000 niepotrzebnych obiektów). Rozwiązanie: StringBuilder (sb.append(...)) — jedna mutowalna tablica, koszt liniowy. StringBuffer jest jego wersją synchronizowaną (bezpieczną w wielu wątkach, ale wolniejszą). Kompilator czasem zamienia proste konkatenacje na StringBuilder, ale NIE w pętli złożonej z kilku zmiennych (od Javy 9 jest to StringConcatFactory, które w pętli też nie pomoże). Dodatkowa pułapka: String.join i Collectors.joining bywają lepsze czytelnością, a sb.setLength(0) pozwala ponownie użyć bufora.',
             expect='String jest niemutowalny — += kopiuje całą treść, co daje O(n²) i śmieci. Użyj StringBuilder z append.'),
        Task(key='python-h-domyslny-argument', domain='python', difficulty=3, tags=["edge"],
             title='Python: wspólny argument domyślny (H)',
             prompt='Funkcja def f(x, acc=[]) zwraca różne wyniki przy kolejnych wywołaniach. Dlaczego i jaka jest poprawna konstrukcja?',
             max_tokens=900,
             evaluator=must_have([
                 ['domysln', 'domyśln', 'wspólny', 'wspolny'],
                 ['raz', 'przy definicji', 'definicji'],
                 ['none'],
                 ['if acc is none', 'acc is none', 'nowa lista', 'nową listę', 'nowa pust'],
             ]),
             solution='Argument DOMYŚLNY jest obliczany RAZ, przy DEFINICJI funkcji, a nie przy każdym wywołaniu — więc wszystkie wywołania współdzielą TĘ SAMĄ listę, którą poprzednie modyfikowały. To nie błąd języka, a konsekwencja tego, że wartości domyślne są przechowywane w obiekcie funkcji (f.__defaults__). Poprawna konstrukcja: def f(x, acc=None) i wewnątrz „if acc is None: acc = []” — dopiero wtedy każda pusta lista jest nowa. Ten sam wzorzec dotyczy słowników i zbiorów. Jeśli natomiast ŚWIADOMIE chcesz pamiętać stan między wywołaniami (cache, memoizacja), ten mechanizm bywa użyteczny — ale trzeba go wtedy opisać i zabezpieczyć przed współbieżnością. Warto sprawdzić f.__defaults__ w debuggerze: to najszybsza diagnoza.',
             expect='Wartość domyślna jest tworzona raz przy definicji, więc kolejne wywołania dzielą tę samą listę. Poprawnie: acc=None i „if acc is None: acc = []”.'),
        Task(key='yaml-h-wciecie-tabulatorem', domain='yaml', difficulty=3, tags=["edge"],
             title='YAML: tabulator a wcięcie (H)',
             prompt='Plik YAML z wcięciem tabulatorem nie parsuje się, choć w edytorze wygląda poprawnie. Dlaczego i jaka jest reguła?',
             max_tokens=900,
             evaluator=must_have([
                 ['znak tabulatora', 'tylko spacji', 'wyłącznie spacji', 'wylacznie spacji', 'tabów', 'tabow'],
                 ['spacj', 'spacja'],
                 ['yamllint', 'specyfikacja mówi', 'specyfikacja mowi', 'nie wolno używać', 'specyfikacja yaml', 'parser odrzuca'],
                 ['nie wolno', 'niedozwolon', 'błąd', 'blad', 'zakaz', 'zabrania', 'odrzuca'],
             ]),
             solution="W YAML do WCIĘĆ wolno używać WYŁĄCZNIE SPACJI — znak TABULATORA jest niedozwolony w roli wcięcia (specyfikacja mówi o spacjach, a parsery zgłaszają błąd typu „found character '\\t' that cannot start any token”). W edytorze tabulator wygląda jak kilka spacji, stąd złudzenie poprawności. Reguła: ustal liczbę spacji (najczęściej 2 lub 4) i trzymaj się jej w całym pliku; w edytorze włącz zamianę tabulatora na spacje i pokazywanie białych znaków. Dodatkowa pułapka: w BLOKACH tekstowych (| i >) tabulator jest już treścią, ale wcięcie bloku nadal musi być spacjami. Narzędzia: yamllint wskaże dokładną linię i kolumnę. Podobny problem dotyczy mieszania 2 i 4 spacji w różnych częściach pliku — parser tego nie zgłosi, ale struktura będzie inna, niż wygląda.",
             expect='YAML dopuszcza w wcięciach tylko spacje — tabulator jest błędem składni, mimo że w edytorze wygląda jak wcięcie. Ustal liczbę spacji i sprawdzaj yamllint.'),
        Task(key='powershell-h-pipeline-a-zmienna', domain='powershell', difficulty=3, tags=["edge", "statyczna"],
             title='PowerShell: potok a zmienna (H)',
             prompt='W PowerShell 7 przypisujemy $x = Get-Process z filtrem dającym zero, jeden lub wiele wyników. Jaki kształt ma $x i jak zapewnić tablicę?',
             max_tokens=900,
             evaluator=must_have([
                 ['jeden obiekt', 'jednym obiekcie', 'pojedyncz', 'nie tablic'],
                 ['.count na', 'właściwość count', 'wlasciwosc count'],
                 ['@(...)', '@(get-process', 'wymuś tablicę', 'wymus tablice'],
                 ['foreach', 'foreach-object', 'petl', 'pętli'],
             ]),
             solution='W PowerShell 7 brak wyników daje $null, jeden obiekt pozostaje skalarem, a wiele tworzy tablicę. Właściwość Count na typowym pojedynczym obiekcie Get-Process wynosi 1; $x[0] i $x.ForEach(...) działają też dla takiego skalara. Foreach iteruje zarówno skalar, jak i tablicę. Gdy potrzebna jest rzeczywista tablica także dla zera lub jednego wyniku, wymuś tablicę: $x = @(Get-Process -Name nazwa).',
             expect='Zero wyników to $null, jeden to skalar, wiele to tablica; @(...) wymusza tablicę. W PowerShell 7 scalar Count, [0] i ForEach działają.'),
        Task(key='winforms-h-invoke-a-async', domain='winforms', difficulty=3, tags=["edge", "statyczna"],
             title='WinForms: modyfikacja kontrolki z innego wątku (H)',
             prompt='Aktualizacja etykiety z wątku roboczego rzuca InvalidOperationException. Jaki mechanizm stoi za tym i jak to zrobić poprawnie?',
             max_tokens=900,
             evaluator=must_have([
                 ['wątek', 'watek', 'thread'],
                 ['invoke', 'begininvoke', 'marshaling'],
                 ['ui', 'interfejs', 'kontrolk'],
                 ['asynchroniczn', 'async', 'await', 'progress', 'progressbar'],
             ]),
             solution='Kontrolki WinForms są powiązane z WĄTKIEM, który je utworzył (wątek UI), i mogą być modyfikowane wyłącznie z niego — to nie jest ostrożność, a wymuszenie: win32 uchwyty okien mają powinowactwo wątku. Modyfikacja z innego wątku rzuca wyjątek (a przed wprowadzeniem CheckForIllegalCrossThreadCalls mogła cicho psuć rysowanie). Poprawnie: kontrolka.Invoke(...) (synchronicznie) albo BeginInvoke (asynchronicznie) — te MARSHALUJĄ wywołanie do wątku UI. W nowoczesnym kodzie lepiej użyć async/await: „await Task.Run(...)” zwraca sterowanie do wątku UI, więc po await można aktualizować kontrolki bez Invoke. Do raportowania postępu jest IProgress<T>/Progress<T>, który sam robi marshaling. Uwaga na zakleszczenie: Invoke czeka na wątek UI, więc nie wolno go wołać, gdy wątek UI czeka na wątek roboczy (Control.Invoke + .Result = klasyczny deadlock).',
             expect='Kontrolki mają powinowactwo do wątku UI — modyfikacja z innego wątku rzuca wyjątek. Użyj Invoke/BeginInvoke, async/await albo IProgress<T>.'),
        Task(key='wpf-h-tryb-wiazania', domain='wpf', difficulty=3, tags=["edge", "statyczna"],
             title='WPF: tryb wiązania a źródło (H)',
             prompt='Pole tekstowe edytuje właściwość, ale widok nie odświeża się po zmianie z kodu, a UpdateSourceTrigger zmieniono na PropertyChanged. Co jest przyczyną?',
             max_tokens=900,
             evaluator=must_have([
                 ['inotifypropertychanged', 'implementować', 'implementowac', 'podnosić zdarzenie', 'podnosic zdarzenie'],
                 ['tryb', 'twoway', 'w jedną', 'oneway'],
                 ['kierunku kontrolka', 'kierunek od kontrolki', 'nie wpływa na kierunek', 'nie wplywa na kierunek'],
                 ['datacontext', 'źródł', 'zrodl', 'bindowan'],
             ]),
             solution='Zmiana UpdateSourceTrigger reguluje tylko kierunek OD KONTROLKI DO ŹRÓDŁA (kiedy edycja trafia do właściwości) — nie wpływa na kierunek odwrotny. Aby widok odświeżał się po zmianie właściwości z KODU, klasa źródła musi implementować INotifyPropertyChanged i podnosić zdarzenie PropertyChanged, a wiązanie musi mieć tryb co najmniej TwoWay albo OneWay (domyślny dla TextBox to TwoWay). Drugi częsty powód: zmieniono POLA, a nie właściwości, albo wymieniono zagnieżdżoną właściwość CLR źródła bez jej powiadomienia. Bezpośrednie przypisanie FrameworkElement.DataContext jest zmianą dependency property i samo odświeża zależne wiązania. Diagnostyka: w Output okna Visual Studio ustaw „WPF Trace Settings → Data Binding” na Warning. Warto też pamiętać, że INotifyPropertyChanged nie powiadomi o zmianach wewnątrz kolekcji — do tego służy ObservableCollection.',
             expect='UpdateSourceTrigger dotyczy tylko kierunku kontrolka→źródło. Odświeżanie z kodu wymaga INotifyPropertyChanged, właściwości (nie pól) i trybu TwoWay/OneWay.'),
        Task(key='wcf-h-kontrakt-wiadomosci', domain='wcf', difficulty=3, tags=["edge", "statyczna"],
             title='WCF: kontrakt komunikatu a serializacja (H)',
             prompt='Serwis WCF zwraca obiekt z prywatnym polem — klient go nie widzi, choć pole ma wartość. Jaki mechanizm o tym decyduje?',
             max_tokens=900,
             evaluator=must_have([
                 ['datacontract', 'datamember', 'kontrakt danych'],
                 ['publiczn', 'wlasciwosc', 'właściwości', 'propercj'],
                 ['serializacj', 'serializow'],
                 ['xmlserializer', 'datacontractserializer', 'atrybut'],
             ]),
             solution='Domyślnym serializatorem WCF jest DataContractSerializer, który bierze pod uwagę WYŁĄCZNIE to, co jest oznaczone [DataMember] w typie z [DataContract] — a gdy atrybutów nie ma, stosuje regułę „publiczne pola i właściwości”. PRYWATNE pole nie ma [DataMember], więc nie trafia do komunikatu — nawet jeśli w obiekcie ma wartość. Naprawa: dodaj [DataMember] (klasa musi mieć [DataContract]) albo udostępnij wartość przez publiczną właściwość. Druga strona: [DataMember] można nadać polu prywatnemu — wtedy jest serializowane, choć nie jest widoczne w kodzie klienta. Uwaga na XmlSerializer (używany przy [XmlSerializerFormat] i w starych usługach ASMX): on serializuje tylko PUBLICZNE składowe i ignoruje [DataMember]. Reguła: kontrakt danych to osobna decyzja od widoczności w C#.',
             expect='DataContractSerializer serializuje tylko [DataMember] (a bez atrybutów — publiczne składowe). Prywatne pole bez atrybutu nie wejdzie do komunikatu; dodaj [DataMember].'),
        Task(key='azure-h-kolejka-a-kolejnosc', domain='azure', difficulty=3, tags=["edge", "statyczna"],
             title='Azure: kolejka nie gwarantuje kolejności (H)',
             prompt='Wiadomości wysłane do kolejki Storage Queue w kolejności 1, 2, 3 są przetwarzane w innej kolejności. Jak to możliwe i czego użyć, gdy kolejność jest wymagana?',
             max_tokens=900,
             evaluator=must_have([
                 ['best effort', 'nie gwarantuje kolejności', 'nie gwarantuje kolejnosci', 'widoczności'],
                 ['sesj', 'session'],
                 ['service bus', 'servicebus'],
                 ['duplikat', 'at-least-once', 'co najmniej raz', 'idempotent'],
             ]),
             solution='Storage Queue nie GWARANTUJE kolejności FIFO: komunikat staje się widoczny po czasie widoczności, a przy wielu konsumentach i ponowieniach kolejność przetwarzania może się zmienić (kolejka oferuje „best effort” ordering, a nie gwarancję). Do tego dostarczanie jest typu at-least-once, więc ten sam komunikat może przyjść DWA RAZY — dlatego konsument musi być IDEMPOTENTNY (klucz komunikatu, deduplikacja). Gdy kolejność jest wymagana, użyj Azure Service Bus z SESJAMI: komunikaty z tą samą SessionId są dostarczane po kolei i przetwarzane przez jednego konsumenta na raz. Warto pamiętać, że „kolejność” i „skala” są w konflikcie: gwarancja kolejności zawsze ogranicza równoległość, więc wybieraj ją świadomie tylko tam, gdzie ma znaczenie biznesowe.',
             expect='Storage Queue nie gwarantuje kolejności i dostarcza co najmniej raz — wymagana idempotencja. Do kolejności: Service Bus z sesjami (SessionId).'),
        Task(key='gcp-h-zwrotny-adres', domain='gcp', difficulty=3, tags=["edge", "statyczna"],
             title='GCP: zwrotny adres IP a mit „stałego IP” (H)',
             prompt='Maszyna w GCP ma „zewnętrzny” adres IP, ale po restarcie się zmienił, choć nie zmieniano konfiguracji. Jaki typ adresu był przypisany i co zrobić, by się nie zmieniał?',
             max_tokens=900,
             evaluator=must_have([
                 ['efemeryczn', 'ephemeral', 'tymczasow'],
                 ['statyczn', 'static', 'zarezerwowan'],
                 ['restart', 'zatrzyman', 'uruchomien'],
                 ['rezerwacj', 'reserve', 'adres statyczny'],
             ]),
             solution='Adres był EFEMERYCZNY (ephemeral): GCP przydziela go na czas życia instancji, a przy zatrzymaniu i ponownym uruchomieniu maszyna dostaje NOWY adres z puli. Adres STATYCZNY trzeba ZAREZERWOWAĆ jawnie („gcloud compute addresses create”) i przypisać do zasobu — wtedy pozostaje ten sam także po restarcie. Uwaga: rezerwacja ma koszt, gdy adres nie jest przypisany do działającej maszyny, więc rezerwowanie „na zapas” to strata pieniędzy. Dodatkowo: adres wewnętrzny jest trwały tylko wtedy, gdy nie jest efemeryczny — domyślnie wewnętrzny adres też bywa przydzielany na nowo przy odtworzeniu instancji. W praktyce dla usług publicznych lepiej używać adresu statycznego z load balancerem, a maszyny trzymać za nim. To samo dotyczy DNS: rekord powinien wskazywać na nazwę, nie na surowy adres.',
             expect='To adres efemeryczny — zmienia się przy ponownym uruchomieniu. Zarezerwuj adres statyczny (compute addresses create) i przypisz go do zasobu.'),
        Task(key='grpc-h-strumien-blokuje', domain='grpc', difficulty=3, tags=["edge", "statyczna"],
             title='gRPC: strumień blokuje drugi strumień (H)',
             prompt='Dwa wywołania RPC na tym samym połączeniu HTTP/2: jedno strumieniuje dane, drugie ma krótki deadline. Krótkie wywołanie nie kończy się w terminie. Dlaczego?',
             max_tokens=900,
             evaluator=must_have([
                 ['multipleksuje', 'jeden kanał', 'jeden kanal', 'współdzielone połączenie', 'wspoldzielone polaczenie'],
                 ['head-of-line', 'blokowan', 'kolejkuje', 'kolejkowan'],
                 ['flow control', 'okno', 'window'],
                 ['max_connection', 'max_concurrent', 'limit', 'jedno polaczenie', 'jedno połączenie'],
             ]),
             solution='HTTP/2 MULTIPLEKSUJE strumienie na jednym połączeniu TCP, ale to nie znaczy, że są niezależne: obowiązuje FLOW CONTROL na poziomie strumienia i POŁĄCZENIA — jeśli jedno strumieniowanie wysyła dużo danych, zużywa okno połączenia i drugi strumień czeka (HEAD-OF-LINE blocking na poziomie przepływności, nie tylko pakietów). Do tego istnieje limit MAX_CONCURRENT_STREAMS i limity po stronie serwera. W gRPC dochodzi współdzielone połączenie: klient trzyma JEDEN kanał HTTP/2 dla wszystkich wywołań, więc duży transfer potrafi zablokować drobne RPC. Rozwiązania: osobny kanał (osobne połączenie TCP) dla ruchu masowego, okna flow control dopasowane do profilu, throttling po stronie nadawcy albo przeniesienie dużych danych poza RPC (np. podpisany URL do obiektu). Deadline po stronie klienta nie przyspieszy transmisji — tylko przerwie oczekiwanie.',
             expect='HTTP/2 multipleksuje strumienie, ale flow control i limity połączenia powodują blokowanie: duży transfer zużywa okno. Rozwiązanie: osobny kanał dla ruchu masowego, throttling, duże dane poza RPC.'),
        Task(key='olap-h-wymiar-powolnie-zmienny', domain='olap', difficulty=3, tags=["edge", "statyczna"],
             title='OLAP: wymiar powoli zmienny typ 2 (H)',
             prompt='Raport pokazuje, że klient z 2023 roku miał przypisany region, którego wtedy jeszcze nie było. Jaki mechanizm wymiaru za to odpowiada?',
             max_tokens=900,
             evaluator=must_have([
                 ['typ 2', 'scd', 'historyz', 'wersj'],
                 ['nadpis', 'nadpisuje', 'aktualizuj', 'jeden wiersz'],
                 ['valid from', 'valid to', 'okresem obowiązywania', 'okresem obowiazywania'],
                 ['klucz', 'surrogat'],
             ]),
             solution='Raport czyta BIEŻĄCY wiersz wymiaru, a ten został NADPISANY przy zmianie atrybutu (to wymiar typu 1). Wymiar POWOLI ZMIENNY typu 2 (SCD2) rozwiązuje to przez HISTORYZACJĘ: każda zmiana dodaje NOWY wiersz z okresem OBOWIĄZYWANIA (valid from / valid to, ewentualnie flaga „czy bieżący”), a fakty wskazują na wersję przez KLUCZ ZASTĘPCZY (surrogate key), nie przez identyfikator biznesowy. Wtedy sprzedaż z 2023 łączy się z wersją wymiaru, która wtedy obowiązywała. Warunek poprawności: przy łączeniu trzeba użyć zakresu czasowego, a nie samego klucza klienta; wiersz musi mieć dokładnie jeden okres bez luki i bez nakładania. Wymiar typu 2 rośnie, więc planuje się go jak każdą tabelę historyczną — to koszt, ale jedyny sposób, by raporty historyczne były odtwarzalne.',
             expect='Wymiar został nadpisany (typ 1). Historyzacja SCD2: nowy wiersz na każdą zmianę, okres obowiązywania i klucz zastępczy w faktach.'),
        Task(key='hurtownia-h-duplikat-a-klucz', domain='hurtownia', difficulty=3, tags=["edge", "statyczna"],
             title='Hurtownia: klucz naturalny bez kolacji (H)',
             prompt='Ładowanie faktów kończy się duplikatami po ponownym uruchomieniu, choć klucz tabeli faktów jest unikalny. Jak to możliwe?',
             max_tokens=900,
             evaluator=must_have([
                 ['technicz', 'surrogat', 'zastępcz', 'zastepcz'],
                 ['zdarzen', 'biznesow', 'naturaln', 'zamówien', 'zamowien'],
                 ['identyfikator', 'klucz', 'id '],
                 ['idempotent', 'merge', 'upsert', 'unique', 'unikalnoś', 'unikalnos'],
             ]),
             solution=('Unikalne techniczne ID faktu może być generowane od nowa przy każdym '
                       'uruchomieniu. Różne ID mogą oznaczać to samo zdarzenie biznesowe. '
                       'Zdefiniuj ziarno oraz stabilny klucz biznesowy zdarzenia, a następnie '
                       'wymuś unikalność na właściwym kluczu i idempotentny MERGE lub UPSERT. '
                       'Zmiany kluczy wymiarów są inną możliwą przyczyną, nie założeniem.'),
             expect='Techniczne ID nie gwarantuje unikalności zdarzenia; stabilny klucz biznesowy i idempotentne ładowanie.'),
        Task(key='ml-h-rozklad-trening-test', domain='ml', difficulty=3, tags=["edge", "statyczna"],
             title='ML: przeciek przez normalizację (H)',
             prompt='Standaryzacja wykonana na CAŁYM zbiorze przed podziałem na trening i test daje na teście wyniki lepsze niż w produkcji. Jaki to błąd?',
             max_tokens=900,
             evaluator=must_have([
                 ['data leakage', 'przeciek informacji', 'wyciek informacji'],
                 ['zawierają informację z', 'zawieraja informacje z', 'zawyżony', 'zawyzony'],
                 ['na treningu', 'tylko na treningu', 'fit na treningu', 'treningow'],
                 ['statystyk', 'sredni', 'średni', 'odchylen'],
             ]),
             solution='To PRZECIEK INFORMACJI (data leakage): statystyki (średnia, odchylenie standardowe) policzone na CAŁYM ZBIORZE zawierają informację z części testowej, więc model „widział” coś, czego w produkcji nie zobaczy. Skutek: wynik na teście jest zawyżony, a na produkcji spada. Poprawnie: podziel dane NAJPIERW, a potem FIT transformacji TYLKO NA TRENINGU i tym samym obiektem przekształć test (w scikit-learn: Pipeline + fit_transform na treningu, transform na teście; walidacja krzyżowa wewnątrz treningu). Ta sama zasada dotyczy imputacji braków, selekcji cech, kodowania kategorii i ważenia klas. Reguła do zapamiętania: wszystko, co liczy STATYSTYKI z danych, jest częścią modelu i musi być dopasowane wyłącznie na treningu.',
             expect='Przeciek: statystyki policzone na całym zbiorze przed podziałem. Transformacje dopasowuje się WYŁĄCZNIE na treningu, potem stosuje na teście (Pipeline).'),
        Task(key='nuget-h-transitive-a-pin', domain='nuget', difficulty=3, tags=["edge", "statyczna"],
             title='NuGet: zależność przechodnia a przypięcie (H)',
             prompt='Projekt odwołuje się do pakietu A (1.0), który wymaga B (2.0), ale w projekcie jest bezpośrednie odwołanie do B (1.0). Która wersja B zostanie użyta i jak to wymusić?',
             max_tokens=900,
             evaluator=must_have([
                 ['najwyższej wersji', 'najwyzszej wersji', 'wersja 2.0', 'zostanie użyta 2.0', 'zostanie uzyta 2.0'],
                 ['nie przypina', 'nie przypina wersji', 'regułę najwyższej', 'regule najwyzszej'],
                 ['warnings', 'ostrzeżen', 'ostrzez', 'nu1605'],
                 ['central', 'directory.packages', 'pin', 'przypie'],
             ]),
             solution='NuGet stosuje regułę NAJWYŻSZEJ wersji w grafie: jeśli gdziekolwiek w grafie pojawia się B 2.0, zostanie użyta 2.0 — nawet jeśli projekt ma bezpośrednie odwołanie do 1.0, bo bezpośrednie odwołanie NIE przypina wersji na sztywno. Jeśli faktycznie potrzebujesz 1.0, musisz to wymusić jawnie: PackageReference z Version="[1.0.0]” (nawiasy kwadratowe znaczą dokładnie tę wersję), a najlepiej Central Package Management (Directory.Packages.props), gdzie wersja jest zdefiniowana w jednym miejscu dla całego rozwiązania. Ostrzeżenia NU1605 (obniżenie wersji) i NU1608 (wersja poza zakresem) warto traktować jako błędy (TreatWarningsAsErrors). To ta sama rodzina problemów co „diamond dependency” w innych ekosystemach.',
             expect='Wygrywa NAJWYŻSZA wersja w grafie (2.0) — bezpośrednie odwołanie nie przypina wersji. Wymuszenie: [1.0.0] albo Central Package Management.'),
        Task(key='soap-h-namespace-a-wersja', domain='soap', difficulty=3, tags=["edge", "statyczna"],
             title='SOAP: przestrzeń nazw a wersja (H)',
             prompt='Klient wysyła poprawny XML, ale serwer odpowiada błędem „nieznany element”. Co jest najczęstszą przyczyną w SOAP 1.1 i 1.2?',
             max_tokens=900,
             evaluator=must_have([
                 ['namespace', 'przestrzen nazw', 'przestrzeni nazw', 'xmlns'],
                 ['dwa różne elementy', 'dwa rozne elementy', 'schemas.xmlsoap.org', 'w3.org'],
                 ['envelope', 'kopert'],
                 ['wsdl', 'kontrakt'],
             ]),
             solution='W SOAP o znaczeniu elementu decyduje PRZESTRZEŃ NAZW (xmlns), a nie nazwa lokalna: „Envelope” w przestrzeni SOAP 1.1 (http://schemas.xmlsoap.org/soap/envelope/) i w przestrzeni 1.2 (http://www.w3.org/2003/05/soap-envelope) to dla serwera DWA RÓŻNE elementy. Ten sam problem dotyczy nagłówka, ciała i elementów operacji: jeśli klient wygenerował komunikat z innej wersji WSDL niż ta, której słucha serwer, dostaniesz „nieznany element” mimo poprawnie zbudowanego XML. Naprawa: porównaj xmlns z WSDL serwera (element soap:binding, soap12: vs soap:), wygeneruj klienta z AKTUALNEGO WSDL i sprawdź wersję akcji SOAP (SOAPAction w 1.1, parametr action w Content-Type w 1.2 — to kolejna różnica). Diagnostyka: zapisz pełny komunikat i porównaj z przykładem z WSDL, nie z pamięci.',
             expect='Decyduje przestrzeń nazw: SOAP 1.1 i 1.2 mają INNE namespace’y Envelope, więc poprawny XML z niewłaściwym xmlns daje „nieznany element”. Porównaj z WSDL.'),
        Task(key='webforms-h-viewstate-wielokrotnosc', domain='webforms', difficulty=3, tags=["edge", "statyczna"],
             title='WebForms: ViewState a cykl życia (H)',
             prompt='Wartość ustawiona w Page_Load przy każdym odświeżeniu nadpisuje to, co użytkownik wpisał w polu. Jaki etap cyklu życia jest przyczyną?',
             max_tokens=900,
             evaluator=must_have([
                 ['viewstate', 'view state', 'stan widoku'],
                 ['loadviewstate', 'load view state', 'postback', 'odtworzen'],
                 ['w page_load', 'przed zdarzeniem', 'loadviewstate', 'odtwarza stan'],
                 ['ispostback', 'is postback', '!ispostback'],
             ]),
             solution='Przy ODPOWIEDZI na zdarzenie (POSTBACK) WebForms najpierw odtwarza stan kontrolek z VIEWSTATE (etap LoadViewState), POTEM wykonuje Page_Load, a dopiero na końcu podnosi ZDARZENIA kontrolki (Click, TextChanged). Kod w Page_Load, który bezwarunkowo ustawia wartość pola, nadpisuje to, co użytkownik wpisał — bo działa po odtworzeniu stanu, a przed zdarzeniem. Rozwiązanie: inicjalizuj dane tylko przy PIERWSZYM żądaniu — „if (!IsPostBack) { ... }” — a odczytuj wartości w obsłudze zdarzenia, nie w Page_Load. Dodatkowa pułapka: zmiana właściwości kontrolki w Page_Load przy postbacku jest i tak odtwarzana z ViewState przy następnym żądaniu, jeśli ViewState jest włączony — więc „ustawiam co żądanie, a i tak wraca stara wartość” to ten sam mechanizm.',
             expect='Przy postbacku ViewState jest odtwarzany PRZED Page_Load, więc bezwarunkowe ustawienie w Load nadpisuje wpis użytkownika. Inicjalizuj tylko gdy !IsPostBack.'),
        Task(key='docker-h-kopiowanie-a-cache', domain='docker', difficulty=3, tags=["edge", "statyczna"],
             title='Docker: kolejność COPY a cache warstw (H)',
             prompt='Po dodaniu jednej linii do README kompilacja obrazu znowu instaluje wszystkie zależności od zera. Jak to naprawić?',
             max_tokens=900,
             evaluator=must_have([
                 ['cache', 'pamięc podreczn', 'pamięci podręcznej', 'warstw'],
                 ['copy', 'kolejnośc', 'kolejnosc', 'przed'],
                 ['lock', 'package.json', 'requirements', 'go.sum'],
                 ['install', 'npm ci', 'pip install', 'osobna warstwa'],
             ]),
             solution='Każda instrukcja tworzy WARSTWĘ, a cache jest unieważniany dla danej warstwy i WSZYSTKICH KOLEJNYCH, gdy zmieni się jej kontekst. Jeśli „COPY . .” stoi PRZED instalacją zależności, to zmiana README unieważnia warstwę kopiowania, a wraz z nią wszystko dalej — w tym instalację zależności. Naprawa: kopiuj najpierw TYLKO pliki opisujące zależności (package.json + package-lock.json, requirements.txt, go.sum), potem npm ci / pip install, a DOPIERO na końcu COPY reszty kodu. Wtedy zmiana pliku źródłowego trafia w cache instalacji i budowa jest szybka. Dodatkowo: używaj npm ci (zgodne z lockfile, deterministyczne), nie npm install; a .dockerignore ogranicza kontekst i przyspiesza wysyłkę. Reguła ogólna: od najmniej zmiennych do najbardziej zmiennych.',
             expect='COPY . . przed instalacją unieważnia cache: zmiana README kasuje warstwę zależności. Kopiuj najpierw pliki lockfile, instaluj, a kod kopiuj na końcu.'),
        Task(key='kubernetes-h-liveness-a-startup', domain='kubernetes', difficulty=3, tags=["edge", "statyczna"],
             title='Kubernetes: liveness a wolny start (H)',
             prompt='Aplikacja startuje 90 sekund, a po wdrożeniu jest restartowana w pętli. Co jest przyczyną i jaka sonda to naprawia?',
             max_tokens=900,
             evaluator=must_have([
                 ['liveness', 'livenessprobe'],
                 ['startup', 'startupprobe'],
                 ['initialdelay', 'opoznien', 'opóźnien', 'failurethreshold', 'progow'],
                 ['readiness', 'gotowosc', 'gotowości', 'nie zabijaj', 'nie restartuj'],
             ]),
             solution='LIVENESS probe mówi „czy proces żyje”, a jej porażka powoduje RESTART kontenera. Jeśli aplikacja potrzebuje 90 sekund na start, a sonda ma initialDelaySeconds 10 i trzy próby po 5 sekund, Kubernetes uzna ją za martwą i zabije, zanim wstanie — stąd pętla restartów. Rozwiązania: (1) startupProbe — do jej sukcesu liveness i readiness są WSTRZYMANE, więc wolny start nie jest karany; (2) zwiększenie failureThreshold/initialDelaySeconds w liveness. Sonda READINESS ma inne zadanie: decyduje o wysyłaniu ruchu, nie o restarcie — jej porażka tylko wyłącza pod z usługi, więc nie zabija procesu. Reguła: liveness sprawdza tylko „czy się zawiesił”, nigdy „czy już gotowy do pracy”; do tego drugiego służą readiness i startup. Sprawdzaj też kubectl describe pod — w Events widać wprost „Liveness probe failed: …”.',
             expect='Liveness zabija kontener, zanim aplikacja wstanie. Dodaj startupProbe (wstrzymuje liveness/readiness) i rozdziel role sond: readiness = ruch, liveness = zawieszenie.'),
        Task(key='vbnet-h-on-error-i-wyjatki', domain='vbnet', difficulty=3, tags=["edge", "statyczna"],
             title='VB.NET: On Error a Try (H)',
             prompt='Kod w VB.NET łapie błąd przez On Error Resume Next, a Try/Catch w tym samym miejscu nie działa. Dlaczego i jaka jest reguła?',
             max_tokens=900,
             evaluator=must_have([
                 ['niestrukturalnej obsługi', 'niestrukturalnej obslugi', 'czasów vb6', 'czasow vb6'],
                 ['try/catch', 'strukturalna obsługa', 'strukturalna obsluga'],
                 ['nie laczy', 'nie łączy', 'wyklucza', 'zastepuje', 'zastępuje', 'obejmuje cala', 'całą'],
                 ['err.description', 'ex.message', 'ex.stacktrace'],
             ]),
             solution='On Error to mechanizm NIESTRUKTURALNEJ obsługi błędów z czasów VB6: działa na poziomie PROCEDURY i obejmuje CAŁĄ procedurę od miejsca włączenia — a wewnątrz bloku Try jest IGNOROWANY (albo odwrotnie: On Error Resume Next wyłącza przechwytywanie przez Try). Nie można łączyć obu stylów w jednej procedurze. Dodatkowo On Error Resume Next pomija błąd i idzie dalej, więc kod kontynuuje z niezainicjalizowanymi wartościami — najczęstsze źródło „cichych” błędów. Reguła: w nowym kodzie wyłącznie Try/Catch/Finally (strukturalna obsługa), a informacje o błędzie czytaj z obiektu WYJĄTKU (ex.Message, ex.StackTrace), nie z Err.Description. Jeśli On Error musi zostać (stary kod), ogranicz go do jednej procedury i natychmiast sprawdzaj Err.Number.',
             expect='On Error to obsługa niestrukturalna obejmująca całą procedurę i wyklucza się z Try/Catch. W nowym kodzie: tylko Try/Catch, informacje z obiektu wyjątku.'),
        Task(key='postgres-h-autovacuum-blokada', domain='postgres', difficulty=3, tags=["edge"],
             title='PostgreSQL: autovacuum a blokady (H)',
             prompt='Migracja ALTER TABLE na dużej tabeli czeka godzinami na blokadę. Co ją trzyma i jak uniknąć czekania?',
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ['transakcj', 'vacuum', 'blokuj'],
                 ['access exclusive', 'wyklucza wszystko', 'kolejce'],
                 ['lock_timeout', 'lock timeout', 'statement_timeout'],
                 ['pg_stat_activity', 'pg_locks', 'pg_blocking_pids', 'która sesja', 'ktora sesja'],
             ]), [r'autovacuum[^.]{0,100}trzyma blokade, dopoki nie skonczy']),
             solution='ALTER TABLE wymagające ACCESS EXCLUSIVE czeka na konfliktującą blokadę. Sprawdź pg_blocking_pids(), pg_stat_activity i pg_locks: przyczyną może być długa transakcja lub ręczny VACUUM. Zwykły autovacuum jest zwykle przerywany przy żądaniu konfliktującej blokady; pracownik zapobiegający wraparound stanowi wyjątek i nie jest przerywany w ten sposób. Ustaw lock_timeout i ponawiaj migrację poza szczytem, by ograniczyć kolejkę. Nie zakładaj jednej przyczyny bez diagnostyki.',
             expect='Zidentyfikuj faktyczną blokadę; zwykły autovacuum może zostać przerwany, anti-wraparound nie; lock_timeout i diagnostyka.'),
        Task(key='orm-h-lazy-w-petli', domain='orm', difficulty=3, tags=["edge", "statyczna"],
             title='ORM: leniwe ładowanie w pętli (H)',
             prompt='Raport iterujący po 500 zamówieniach i odczytujący zamowienie.Klient.Nazwa działa minuty. Co się dzieje i jak to naprawić w dwóch różnych stylach?',
             max_tokens=900,
             evaluator=must_have([
                 ['n+1', 'n + 1', 'n plus jeden'],
                 ['zapytan', 'query', 'select'],
                 ['join', 'eager', 'fetch', 'include', 'strategi'],
                 ['projekcj', 'select new', 'tylko potrzebn', 'dto'],
             ]),
             solution='To klasyczny problem N+1: pierwsze zapytanie pobiera 500 zamówień, a każde odwołanie do Klienta wywołuje OSOBNE zapytanie — łącznie 501 rund do bazy. Leniwe ładowanie (lazy loading) nie wie o pętli, więc nie może zoptymalizować całości. Naprawa w stylu ORM: EAGER loading / Include (EF), joinedload (SQLAlchemy), JOIN FETCH (Hibernate) — jedno zapytanie z JOIN-em. Naprawa w stylu zapytań: PROJEKCJA — pobierz od razu select new { zamowienie.Id, zamowienie.Klient.Nazwa } (albo odpowiednik DTO), czyli tylko potrzebne kolumny w jednym zapytaniu. Projekcja jest zwykle lepsza: nie ładuje całych encji, nie tworzy setek obiektów w kontekście i nie grozi tożsamością obiektów. Diagnostyka: włącz logowanie SQL (EF: LogTo, Hibernate: show_sql) — 501 zapytań widać natychmiast.',
             expect='Problem N+1: 501 zapytań zamiast jednego. Naprawa: eager loading (Include/joinedload/JOIN FETCH) albo projekcja do DTO z jednym SELECT.'),
        Task(key='ef-h-zmiana-sledzenia', domain='entityframework', difficulty=3, tags=["edge", "statyczna"],
             title='EF Core: encja poza kontekstem a Update (H)',
             prompt='Encja wczytana w innym kontekście i przekazana do Update nadpisuje wszystkie kolumny, także te niezmienione. Jak temu zapobiec?',
             max_tokens=900,
             evaluator=must_have([
                 ['db set.update', 'db_set_update', 'oznacza całą encję', 'oznacza cala encje', 'lost update'],
                 ['sledz', 'śledz', 'track'],
                 ['attach', 'stan', 'modified', 'unchanged'],
                 ['ismodified', 'konkretn', 'wlasciwosci', 'właściwości', 'entry('],
             ]),
             solution='DbSet.Update oznacza CAŁĄ encję jako Modified (albo dodaje, jeśli nie ma klucza), więc UPDATE obejmuje WSZYSTKIE kolumny — także te, których nikt nie zmienił. Jeśli encja pochodzi z innego kontekstu (albo z żądania HTTP), jej wartości mogą być nieaktualne i NADPISZĄ cudze zmiany (klasyczny „lost update”). Rozwiązania: (1) wczytaj encję w TYM kontekście i zmień tylko potrzebne właściwości — EF wyśle UPDATE tylko zmienionych kolumn; (2) Attach + jawne ustawienie stanu: entry.Property(x => x.Nazwa).IsModified = true, reszta zostaje Unchanged; (3) przy współbieżności dodaj token współbieżności ([Timestamp]/rowversion) — UPDATE z warunkiem na wersję zgłosi konflikt zamiast nadpisać. Uwaga na AsNoTracking przy odczycie: encja nie jest śledzona, więc późniejszy Update na niej to właśnie ten przypadek.',
             expect='Update oznacza CAŁĄ encję jako Modified i nadpisuje wszystkie kolumny (lost update). Rozwiązanie: wczytaj w kontekście i zmień właściwości, albo Attach + IsModified na wybranych, plus token współbieżności.'),
        Task(key='sqlite-h-wal-a-wiele-procesow', domain='sqlite', difficulty=3, tags=["edge"],
             title='SQLite: WAL a wielu piszących (H)',
             prompt='Po włączeniu WAL baza nadal zgłasza „database is locked” przy dwóch procesach piszących. Co jest prawdą o WAL i jak to rozwiązać?',
             max_tokens=900,
             evaluator=must_have([
                 ['jeden pisarz', 'jeden piszący', 'jednego pisarza', 'serializuje', 'serializuj'],
                 ['czytelnicy', 'czytac', 'czytać', 'czytelnik'],
                 ['busy_timeout', 'busy timeout', 'timeout'],
                 ['kolejk', 'kolejkuj', 'jeden pisarz w aplikacji', 'sprobuj ponownie', 'spróbuj ponownie'],
             ]),
             solution='WAL zmienia tylko tyle, że CZYTELNICY nie blokują się wzajemnie ani nie blokują pisarza — ale PISARZY może być nadal tylko JEDEN naraz. SQLite serializuje zapisy globalnie (zamek na poziomie bazy), więc dwa procesy piszące zawsze będą się wykluczać; WAL sprawia, że zamiast natychmiastowego błędu można chwilę poczekać. Rozwiązania: ustaw busy_timeout (np. 5000 ms), żeby zamiast od razu błędu baza czekała na zwolnienie zamka; KOLEJKUJ zapisy w jednym procesie (wzorzec jednego pisarza, reszta wysyła zadania przez kolejkę); używaj krótkich transakcji (nie trzymaj otwartej transakcji podczas I/O). Dodatkowa pułapka: WAL nie działa na wszystkich systemach plików (np. sieciowych) i wymaga, by procesy miały dostęp do katalogu z plikami -wal i -shm. Przy dużej współbieżności zapisu SQLite po prostu nie jest właściwym wyborem.',
             expect='WAL nie pozwala na wielu PISARZY — zapisy są nadal serializowane; daje czytelnikom równoległość. Rozwiązanie: busy_timeout, kolejka zapisów w jednym procesie, krótkie transakcje.'),
        Task(key='kotlin-h-rozszerzenie-a-czlonek', domain='kotlin', difficulty=3, tags=["edge"],
             title='Kotlin: funkcja rozszerzająca a metoda klasy (H)',
             prompt='Funkcja rozszerzająca fun String.rozszerz() nie jest wywoływana, bo klasa ma własną metodę o tej nazwie. Jaki mechanizm decyduje o wyborze i jak to działa przy rzutowaniu?',
             max_tokens=900,
             evaluator=must_have([
                 ['statyczn', 'statycznie', 'w czasie kompilacji', 'kompilacj'],
                 ['czlon', 'człon', 'metoda klasy', 'wygrywa'],
                 ['dynamiczn', 'wirtualn'],
                 ['nie da się ich przesłonić', 'nie da sie ich przeslonic', 'interfejsu', 'metodami domyślnymi'],
             ]),
             solution='Funkcje rozszerzające są ROZWIĄZYWANE STATYCZNIE: kompilator wybiera je na podstawie typu ZMIENNEJ, a nie obiektu w czasie wykonania. Jeśli klasa ma CZŁONEK o tej samej nazwie i zgodnej sygnaturze, CZŁONEK zawsze WYGRYWA — rozszerzenie jest wtedy cieniem i nigdy się nie wywoła. Co więcej, rozszerzenia nie są metodami wirtualnymi: nie da się ich przesłonić, a przy rzutowaniu zmiennej na inny typ wywoła się INNE rozszerzenie (albo żadne), mimo że obiekt jest ten sam. To różni je od interfejsów z metodami domyślnymi. Praktyka: nie nazywaj rozszerzeń tak samo jak istniejących członków; jeśli potrzebujesz polimorfizmu, użyj INTERFEJSU, a nie rozszerzenia. Uwaga na Any. — rozszerzenie na Any nie zadziała na wartościach nullowalnych bez Any?.',
             expect='Rozszerzenia są statyczne i przegrywają z metodą klasy o tej samej nazwie; nie są wirtualne, więc rzutowanie zmienia wybór. Do polimorfizmu użyj interfejsu.'),
        Task(key='android-h-obrot-a-viewmodel', domain='android', difficulty=3, tags=["edge", "statyczna"],
             title='Android: obrót ekranu a utrata stanu (H)',
             prompt='Po obrocie ekranu wprowadzony tekst znika, choć EditText ma zapisany stan. Co decyduje o odtworzeniu i kiedy ViewModel jest lepszy?',
             max_tokens=900,
             evaluator=must_have([
                 ['niszczy i odtwarza activity', 'cykl życia', 'cykl zycia'],
                 ['odtworz', 'recreat', 'niszcz', 'wyniszcz'],
                 ['onsaveinstancestate', 'saveinstancestate', 'instancestate', 'bundle'],
                 ['savedstatehandle', 'przeżywa zmianę konfiguracji', 'przezywa zmiane konfiguracji'],
             ]),
             solution='Przy zmianie konfiguracji (obrót, zmiana języka, tryb ciemny) system NISZCZY i ODTWARZA Activity — to nie jest błąd, a normalny cykl życia. Stan interfejsu przechowuje się w onSaveInstanceState (Bundle), a EditText z android:id robi to automatycznie; pola bez id albo dane własne trzeba zapisać RĘCZNIE. Bundle jest jednak mały i przetrwa tylko odtworzenie procesu — nie nadaje się na duże dane ani na stan biznesowy. ViewModel przeżywa zmianę konfiguracji (jest przywiązany do Activity do czasu jej definitywnego zakończenia) i nadaje się do logiki oraz danych z sieci, ale NIE przeżywa zabicia procesu — do tego jest SavedStateHandle. Reguła: Bundle na ulotny stan widoku, ViewModel na stan ekranu, baza/dysk na trwałe dane.',
             expect='Obrót niszczy i odtwarza Activity: stan widoku ratuje onSaveInstanceState/Bundle, stan ekranu — ViewModel (przeżywa odtworzenie, nie zabicie procesu), trwałe dane — dysk.'),
        Task(key='androidsdk-h-uprawnienie-a-poziom', domain='androidsdk', difficulty=3, tags=["edge", "statyczna"],
             title='Android SDK: uprawnienie a poziom API (H)',
             prompt='Aplikacja działa na Androidzie 12, a na 13 nie widzi plików, choć ma uprawnienie do pamięci. Jaki mechanizm się zmienił?',
             max_tokens=900,
             evaluator=must_have([
                 ['api 33', 'poziomie api', 'poziom api', 'roz dzielone', 'rozdzielone'],
                 ['granularn', 'drobnoziarnist', 'medi'],
                 ['read_media_images', 'read_external_storage', 'granularne'],
                 ['sprawdz', 'sprawdź', 'runtime', 'w czasie dzialania', 'w czasie działania'],
             ]),
             solution='To możliwa, lecz nie jedyna przyczyna: dla aplikacji z targetSdk co najmniej API 33 na Androidzie 13 dostęp do mediów innych aplikacji wymaga granularnych READ_MEDIA_IMAGES, READ_MEDIA_VIDEO lub READ_MEDIA_AUDIO zamiast READ_EXTERNAL_STORAGE. Sprawdź targetSdk, rodzaj i właściciela pliku oraz zgodę runtime; sam system Android 13 nie dowodzi tej diagnozy. Dla dokumentów rozważ SAF, dla wybranych zdjęć Photo Picker, a dla starszych targetów sprawdź reguły zgodności.',
             expect='Dla targetSdk API 33+ i mediów innych aplikacji użyj granularnych READ_MEDIA_* i zgody runtime. Sprawdź typ pliku; SAF/Photo Picker to alternatywy.'),
        Task(key='wniosk-h-swiadomy-blad', domain='wnioskowanie', difficulty=3, tags=["edge"],
             title='Wnioskowanie: błąd świadka a prawda (H)',
             prompt='Świadek zeznaje z 90% pewnością, ale wiadomo, że w 5% przypadków myli się w kierunku, który zawsze sprzyja oskarżonemu. Czy zeznanie jest mocnym dowodem?',
             max_tokens=900,
             evaluator=reject_specific_claim(must_have([
                 ['nie da się', 'nie da sie', 'nie można ustalić', 'nie mozna ustalic', 'za mało danych', 'za malo danych'],
                 ['jednostronn', 'stronnicz'],
                 ['warunkow', 'stosunek wiarygodności', 'stosunek wiarygodnosci', 'likelihood', 'hipotez'],
                 ['kalibrac', 'skalibrowan', 'częstoś', 'czestos', 'prior'],
             ]), [r"jednostronny blad oznacza,? ze zeznanie[^.]{0,45}bezwartosciowe"]),
             solution='Nie da się rozstrzygnąć z samych danych. Jednostronny kierunek błędu nie oznacza braku informacji. Potrzebne są warunkowe prawdopodobieństwa zeznania przy winie i niewinności, by obliczyć stosunek wiarygodności; do oceny prawdopodobieństwa winy potrzebna jest też częstość wyjściowa. Deklarowane 90% pewności nie musi być skalibrowaną trafnością. Przykład: wśród 500 niewinnych wszyscy otrzymują korzystne zeznanie, a wśród 500 winnych otrzymuje je 50; wszystkie 50 błędów sprzyja oskarżonemu i stanowi 5% ogółu. Stosunek wiarygodności na korzyść niewinności wynosi tu 1 / 0,1 = 10, choć istnieje jednostronny błąd.',
             expect='Nie da się ustalić siły dowodu: potrzebne są prawdopodobieństwa warunkowe i interpretacja pewności; jednostronny błąd sam nie oznacza braku informacji.'),
        Task(key='bledy-h-retry-bez-backoff', domain='bledy', difficulty=3, tags=["edge"],
             title='Błędy: ponawianie bez odstępu (H)',
             prompt='Usługa odpowiada błędem 503 i ma tysiąc klientów ponawiających natychmiast. Co się stanie i jak zbudować poprawne ponawianie?',
             max_tokens=900,
             evaluator=must_have([
                 ['burza', 'storm', 'zalew', 'lawin', 'retry storm'],
                 ['backoff', 'ods', 'opóźnien', 'opoznien', 'wykładnicz', 'wykladnicz'],
                 ['jitter', 'losow'],
                 ['limit', 'budżet', 'circuit', 'przestan', 'przestań'],
             ]),
             solution='Natychmiastowe ponawianie przez wszystkich klientów tworzy BURZĘ PONOWIEŃ (retry storm): usługa po błędzie dostaje natychmiast drugie tyle żądań, więc nigdy nie wychodzi z przeciążenia — awaria się utrwala, zamiast się skończyć. Poprawne ponawianie ma cztery elementy: (1) BACKOFF — odstęp rosnący WYKŁADNICZO (1 s, 2 s, 4 s…); (2) JITTER — losowa składowa, żeby klienci nie ponawiali w tej samej chwili (bez tego wszyscy wracają synchronicznie); (3) LIMIT prób i całkowitego czasu — po którym błąd jest zgłaszany, a nie ponawiany w nieskończoność; (4) ponawiaj TYLKO błędy przejściowe (503, timeout) i tylko operacje IDEMPOTENTNE. Do tego CIRCUIT BREAKER po stronie klienta: gdy błędy są masowe, przestań wołać na chwilę, żeby dać usłudze wstać.',
             expect='Burza ponowień dusi usługę. Poprawnie: wykładniczy backoff + jitter + limit prób i czasu + ponawianie tylko błędów przejściowych i idempotentnych; circuit breaker.'),
        Task(key='anomalie-h-sezonowosc-podwojna', domain='anomalie', difficulty=3, tags=["edge"],
             title='Anomalie: dwie sezonowości naraz (H)',
             prompt='Detektor progowy zgłasza skok co tydzień i co miesiąc, ale po usunięciu trendu alarmy nie znikają. Co przeoczono i jak to modelować?',
             max_tokens=900,
             evaluator=must_have([
                 ['tygodniowa i miesięczna', 'tygodniowa i miesieczna', 'dwie sezonowości', 'dwie sezonowosci'],
                 ['stl', 'cechami kalendarzowymi', 'reszta', 'resztach'],
                 ['sezonow', 'okres', 'cykl'],
                 ['dwie', 'dwóch', 'obu', 'kilka sezonowości', 'kilku sezonow'],
             ]),
             solution='W danych są DWIE (albo więcej) SEZONOWOŚCI NARAZ: TYGODNIOWA i MIESIĘCZNA (a przy danych godzinowych także dobowa). Usunięcie samego trendu nie usuwa cykliczności, więc detektor dalej widzi „skoki” — tyle że są to normalne wahania cyklu, nie anomalie. Modelowanie: rozkład na składniki (trend + sezonowość tygodniowa + sezonowość miesięczna + reszta), np. STL albo regresja z cechami cyklicznymi (dzień tygodnia, dzień miesiąca, ewentualnie harmoniczne sin/cos). Dopiero RESZTA (obserwacja − trend − sezonowości) jest podstawą progu. Dodatkowa pułapka: tydzień i miesiąc nie są wielokrotnościami, więc proste „wyrównanie co 7 dni” rozjeżdża się z kalendarzem — trzeba używać cech kalendarzowych. Inna pułapka: anomalia może być w SAMEJ sezonowości (np. zmiana wzorca tygodniowego po wdrożeniu) — wtedy trzeba porównywać profil sezonowy między okresami.',
             expect='Są dwie sezonowości (tygodniowa i miesięczna) — sam trend tego nie usuwa. Rozłóż szereg na trend + oba cykle (STL lub cechy kalendarzowe) i proguj na resztach.'),
        Task(key='wzorce-h-singleton-a-watki', domain='wzorce', difficulty=3, tags=["edge"],
             title='Wzorce: singleton a bezpieczeństwo wątków (H)',
             prompt='Singleton z leniwą inicjalizacją w wielu wątkach tworzy DWIE instancje. Jaki wzorzec i jaka konstrukcja języków to rozwiązują?',
             max_tokens=900,
             evaluator=must_have([
                 ['wyścig', 'wyscig', 'null', 'sprawdzenie', 'równocześ', 'rownoczes'],
                 ['lock', 'synchroniz', 'blokad', 'lazy<t>', 'holder', 'konstruktorze statycznym', 'pole inicjalizowane raz'],
             ]),
             solution='Wyścig między sprawdzeniem null a utworzeniem pozwala wątkom stworzyć dwie instancje. Bezpieczne rozwiązanie: cały odczyt i inicjalizację chronić jedną blokadą lock; konstruktor jest prywatny. Alternatywnie użyć Lazy<T> w trybie bezpiecznym wątkowo lub holdera. Double-checked locking wymaga właściwej semantyki publikacji i pamięci dla danego języka.',
             expect='Wyścig sprawdzenia i utworzenia; poprawny lock na całym dostępie albo bezpieczny Lazy<T>/holder.'),
        Task(key='algorytmika-h-zachlanne-nie-optymalne', domain='algorytmika', difficulty=3, tags=["edge"],
             title='Algorytmika: zachłanność nie jest optymalna (H)',
             prompt='Masz nieograniczoną liczbę monet o nominałach 1, 3 i 4. Znajdź dowolną całkowitą kwotę od 1 do 100, dla której wybieranie za każdym razem największej monety nieprzekraczającej reszty daje więcej monet niż inny rozkład. Podaj trzy linie: `Kwota: <liczba>`, `Zachłannie: <nominały>`, `Lepiej: <nominały>`. Wypisz każdą monetę osobno; nominały oddziel plusami albo przecinkami.',
             max_tokens=900,
             evaluator=_kontrprzyklad_monet,
             solution='Kwota: 6\nZachłannie: 4 + 1 + 1\nLepiej: 3 + 3'),
        Task(key='probabilistyka-h-powrot-do-poczatku', domain='probabilistyka', difficulty=3, tags=["edge"],
             title='Probabilistyka: powrót do początku (H)',
             prompt='Błądzenie losowe po liczbach całkowitych startuje z 0. Z jakim prawdopodobieństwem KIEDYŚ wróci do 0 i ile to trwa w oczekiwaniu?',
             max_tokens=900,
             evaluator=must_have([
                 ['jeden', '1 ', 'pewnosc', 'pewność', '100%'],
                 ['nieskonczon', 'nieskończon'],
                 ['dlug', 'dług', 'wolno', 'logarytm'],
                 ['dwuwymiar', '2d', 'trójwymiar', '3d', 'wymiar'],
             ]),
             solution='W jednym wymiarze symetryczne błądzenie losowe wraca do punktu startu z prawdopodobieństwem JEDEN (pewność), ale OCZEKIWANY CZAS POWROTU jest NIESKOŃCZONY — z prawdopodobieństwem 1 wrócisz, tylko nie ma skończonej średniej. Typowy czas (mediana) rośnie jak kwadrat liczby kroków, a prawdopodobieństwo, że do kroku n nie wrócisz, maleje jak 1/√n — bardzo WOLNO. To wyjaśnia, dlaczego „na pewno wróci” nie znaczy „wróci szybko”. W DWÓCH wymiarach też wracasz z prawdopodobieństwem 1, ale w TRZECH wymiarach już nie (ok. 34%) — to twierdzenie Pólyi. Praktyczny wniosek dla symulacji: test „czy proces wróci” trzeba zamykać limitem kroków, a nie czekaniem na powrót, i raportować odsetek powrotów w limicie.',
             expect='W 1D wracasz z prawdopodobieństwem 1, ale oczekiwany czas powrotu jest nieskończony (typowo rośnie jak n²). W 2D też 1; w 3D już nie (≈34%).'),
        Task(key='wiedza-h-skala-richtera', domain='wiedza', difficulty=3, tags=["edge"],
             title='Wiedza: skala Richtera a energia (H)',
             prompt='Trzęsienie o magnitudzie 7 ma ile razy więcej energii niż o magnitudzie 5? Podaj liczbę i wyjaśnij, skąd się bierze.',
             max_tokens=900,
             evaluator=must_have([
                 ['tysiąc', 'tysiące', 'tysiecy', 'tysięcy'],
                 ['32', '31,6', '31.6', 'trzydzieści'],
                 ['logarytmiczn', 'logarytm', 'podstawa'],
                 ['amplitud', '10 razy', 'dziesięć razy', 'dziesiec razy'],
             ]),
             solution='Skala Richtera jest LOGARYTMICZNA: różnica jednej jednostki magnitudy to 10 RAZY większa AMPLITUDA drgań, ale 31,6 razy (10^1,5) więcej ENERGII. O dwa stopnie (7 vs 5) amplituda rośnie 100 razy, a energia — 31,6² ≈ 1000 razy, czyli około TYSIĄC razy (dokładnie 10³ = 1000). To dlatego magnituda 7 jest katastrofą, a 5 — odczuwalnym wstrząsem: intuicja liniowa myli się tu o rzędy wielkości. Uwaga na terminologię: „magnituda” to nie to samo co „intensywność” (skala Mercallego, odczucia i zniszczenia w danym miejscu zależą też od głębokości i gruntu).',
             expect='Około 1000 razy (10³): skala jest logarytmiczna — 1 stopień to 10× amplituda, ale 31,6× energia; 2 stopnie to 100× amplituda i ~1000× energia.'),
        Task(key='kod-h-limit-a-strumien', domain='kod', difficulty=3, tags=["edge"],
             title='Kod: limit a strumień danych (H)',
             prompt='Funkcja czytająca strumień robi pętlę while (linia = czytaj()) bez limitu i pamięć rośnie. Co jest przyczyną i jak zbudować bezpieczne przetwarzanie?',
             max_tokens=900,
             evaluator=must_have([
                 ['przyrostowo', 'wyników pośrednich', 'wynikow posrednich', 'nieskończonym'],
                 ['bufor', 'calosc', 'całego pliku', 'cały plik', 'w pamieci', 'w pamięci'],
                 ['strumieniowe', 'linia po linii', 'kawałek po kawałku', 'kawalek po kawalku'],
                 ['backpressure', 'presja', 'wolniejszy konsument', 'ogranicz predkosc', 'ogranicz prędkość'],
             ]),
             solution='Czytanie „wszystkiego naraz” trzyma w PAMIĘCI CAŁY plik (albo cały strumień w buforach), więc przy dużych danych pamięć rośnie bez ograniczeń — a przy źródle nieskończonym (log, socket) proces nigdy się nie kończy. Poprawnie: przetwarzaj PRZYROSTOWO (linia po linii, KAWAŁEK po kawałku) i nie gromadź wyników pośrednich. Do tego BACKPRESSURE: jeśli konsument jest wolniejszy od producenta, trzeba zwolnić czytanie (albo ograniczyć kolejkę), a nie buforować w nieskończoność — inaczej pamięć rośnie mimo „streamingu”. Elementy: limit rozmiaru rekordu (żeby jedna ogromna linia nie wywróciła procesu), limit czasu, obsługa zerwanego połączenia i zamykanie w finally/using. Reguła ogólna: NIGDY nie zakładaj, że dane zmieszczą się w pamięci — przetwarzanie strumieniowe jest domyślne, nie opcjonalne.',
             expect='Brak limitu i buforowanie całości: pamięć rośnie, źródło nieskończone nigdy się nie kończy. Przetwarzaj przyrostowo, dodaj backpressure, limity rekordu i czasu.'),
        Task(key='debug-h-blad-tylko-po-restarcie', domain='debug', difficulty=3, tags=["edge"],
             title='Debug: błąd tylko po restarcie (H)',
             prompt='Testy przechodzą, aplikacja działa, ale po pierwszym restarcie zgłasza błąd inicjalizacji. Co jest najbardziej prawdopodobną przyczyną i jak to znaleźć?',
             max_tokens=900,
             evaluator=must_have([
                 ['kolejności inicjalizacji', 'kolejnosci inicjalizacji', 'statyczne inicjalizatory'],
                 ['stan', 'wspoldzielon', 'współdzielon', 'cache', 'globaln'],
                 ['log', 'dziennik', 'sledz', 'śledź', 'trace'],
                 ['reprodukcj', 'odtworz', 'odtwórz', 'start od zera', 'zimny'],
             ]),
             solution='Skoro błąd występuje TYLKO po restarcie, a nie w testach, to najbardziej prawdopodobna przyczyna jest w KOLEJNOŚCI INICJALIZACJI albo w stanie, który w testach był już ustawiony: (1) zależność między komponentami — coś używa obiektu, zanim ten został utworzony (statyczne inicjalizatory, moduły ładowane w innej kolejności); (2) WSPÓŁDZIELONY STAN lub CACHE, który w ciepłym procesie już istniał, a na zimno jest pusty; (3) konfiguracja wczytywana leniwie — pierwszy test ją ustawił. Metoda: odtwórz ZIMNY START (nowy proces, czysty katalog, świeża baza) i włącz możliwie szczegółowe LOGOWANIE z czasem oraz identyfikatorem wątku; porównaj kolejność zdarzeń między przebiegiem ciepłym i zimnym. Warto też sprawdzić, czy testy nie dzielą stanu między sobą (kolejność wykonania zmienia wynik) — to ten sam błąd w innym miejscu.',
             expect='Błąd zależy od kolejności inicjalizacji albo od ciepłego stanu/cache, którego testy już nie tworzą. Odtwórz zimny start, porównaj logi kolejności, sprawdź dzielony stan między testami.'),
        Task(key='dane-h-filtr-na-wymiarze', domain='dane', difficulty=3, tags=["edge"],
             title='Dane: filtr na wymiarze a liczba wierszy (H)',
             prompt='Raport sprzedaży po filtrze „klienci z Warszawy” pokazuje MNIEJ wierszy, ale suma kwot jest większa niż bez filtra. Jak to możliwe?',
             max_tokens=900,
             evaluator=_filtr_kwoty_eval(),
             solution='Kwoty mogą być ujemne, np. zwrot lub korekta: Warszawa 100, Kraków -90. Bez filtra dwa wiersze dają sumę 10; filtr usunął ujemną kwotę i zostawił jeden wiersz oraz sumę 100. Jeśli wszystkie kwoty są nieujemne, sam filtr identycznego zbioru po złączeniu nie może zwiększyć sumy. Wtedy sprawdź, czy zmieniło się zapytanie lub JOIN: inny join może powielać fakty wskutek wielu wersji wymiaru. Porównaj plany, klucze i liczności; nie traktuj COUNT(DISTINCT id) jako automatycznej naprawy błędnej sumy.',
             expect='Ujemne kwoty usunięte przez filtr mogą podwyższyć sumę; przy nieujemnych kwotach sam filtr tego nie zrobi, więc zbadaj zmiany zapytania i złączeń.'),
        Task(key='prog-h-float-w-kluczu', domain='programowanie', difficulty=3, tags=["edge"],
             title='Programowanie: liczba zmiennoprzecinkowa w kluczu (H)',
             prompt='Słownik po kluczu 0.1 + 0.2 nie znajduje wpisu dodanego pod kluczem 0.3. Dlaczego i czego użyć zamiast tego?',
             max_tokens=900,
             evaluator=must_have([
                 ['0.30000000000000004', 'binarnie', 'reprezentacji', 'porównuje bity', 'porownuje bity'],
                 ['binarn', 'zmiennoprzecink', 'float', 'double', 'reprezentacj'],
                 ['decimal', 'dziesietn', 'dziesiętn', 'ułamek dziesiętny', 'integer', 'grosz'],
                 ['nie uzywaj', 'nie używa', 'nie nadaje', 'haszowan', 'hash'],
             ]),
             solution='Liczby zmiennoprzecinkowe są zapisane BINARNIE, więc 0,1 i 0,2 nie mają dokładnej reprezentacji — ich suma to 0.30000000000000004, a nie 0.3. Haszowanie liczb zmiennoprzecinkowych porównuje BITY, więc klucz się nie zgadza, mimo że „matematycznie” powinno. Reguła: NIGDY nie używaj float/double jako klucza słownika, identyfikatora ani wartości do porównania na równość. Rozwiązania: (1) Decimal z jawną precyzją (kwoty pieniężne!), (2) liczby CAŁKOWITE w najmniejszej jednostce (GROSZE, centy), (3) przy porównywaniu — tolerancja (abs(a-b) < eps), a nie ==. To ten sam problem, co „suma nie wychodzi do zera” — błąd zaokrąglenia kumuluje się i zależy od kolejności dodawania. W bazach danych odpowiednikiem jest typ NUMERIC/DECIMAL.',
             expect='0.1 + 0.2 to binarnie 0.30000000000000004 — hasz klucza się nie zgadza. Nie używaj float jako klucza: Decimal albo liczby całkowite w groszach, a porównania z tolerancją.'),
        Task(key='mat-h-kolejnosc-dzialan-potegi', domain='matematyka', difficulty=3, tags=["edge"],
             title='Matematyka: potęga a minus (H)',
             prompt='Ile wynosi −3² oraz (−3)²? Podaj obie wartości i wyjaśnij różnicę w zapisie.',
             max_tokens=900,
             evaluator=_minus_potegi,
             solution='−3² = −9, bo POTĘGOWANIE jest SILNIEJSZE od minusa: wyrażenie czyta się jako −(3²) = −(9). Natomiast (−3)² = 9, bo NAWIAS obejmuje całą liczbę ze znakiem, więc podnosimy do kwadratu −3. Różnica jest wyłącznie w ZAPISIE, a nie w matematyce — ale prowadzi do poważnych błędów w kodzie i arkuszach: w wielu językach `-3**2` też daje −9 (Python: −9), a `pow(-3, 2)` daje 9. Reguła: minus przed potęgą dotyczy WYNIKU potęgowania, chyba że nawias zmienia kolejność. To pierwszeństwo operatorów: potęgowanie wiąże silniej niż jednoargumentowy minus.',
             expect='−3² = −9 (potęgowanie silniejsze od minusa), (−3)² = 9 (nawias obejmuje znak).'),
        Task(key='pl-h-strona-bierna-podmiot', domain='polski', difficulty=3, tags=["edge"],
             title='Polski: podmiot w stronie biernej (H)',
             prompt='W zdaniu „Został wybrany na przewodniczącego” wskaż podmiot i wyjaśnij, kto wykonuje czynność. Dlaczego zdanie nie mówi tego wprost?',
             max_tokens=900,
             evaluator=must_have([
                 ['końcówka', 'końcówki', 'osoba, o której mowa', 'forma domyślna'],
                 ['stron', 'biern'],
                 ['nie mówi', 'nie wskazuje', 'pomija', 'wykonawc'],
                 ['brak', 'nie ma', 'nie podano', 'anonimow'],
             ]),
             solution='Podmiotem jest osoba, o której mowa — w formie DOMYŚLNEJ, bo końcówka „został” wskazuje rodzaj męski, ale samego rzeczownika w zdaniu nie ma. Zdanie jest w STRONIE BIERNEJ: czynność (wybranie) jest przedstawiona z punktu widzenia tego, kogo dotyczy, a WYKONAWCA — czyli kto wybierał (zarząd, walne zgromadzenie) — jest POMINIĘTY. To najważniejsza funkcja strony biernej w tekstach urzędowych: pozwala mówić o skutku bez wskazania odpowiedzialnego. Dlatego w analizie zdań trzeba rozróżnić podmiot (kto został wybrany) od wykonawcy (kto wybierał) — w stronie biernej to NIE TA SAMA osoba, a przy braku dopełnienia wykonawczego („przez kogo”) wykonawcy po prostu BRAK.',
             expect='Podmiot domyślny (on — ten, kogo wybrano); zdanie w stronie biernej pomija WYKONAWCĘ, więc nie wiadomo, kto wybierał.'),
        Task(key='xml-h-cdata-a-encje', domain='xml', difficulty=3, tags=["edge"],
             title='XML: CDATA a encje (H)',
             prompt='W dokumencie XML treść zawiera znak < oraz &. Jak zapisać ją poprawnie w dwóch sposobach i czego NIE wolno wewnątrz CDATA?',
             max_tokens=900,
             evaluator=must_have([
                 ['![cdata', 'sekcja cdata', 'cdata['],
                 ['&lt;', '&amp;', 'encj'],
                 [']', ']]', 'nie wolno', 'zakończen'],
                 ['nie parsowan', 'bez parsowania', 'dosłown', 'doslown', 'surow'],
             ]),
             solution='Dwa sposoby: (1) ENCJE znaków — `<` zapisujemy jako `&lt;`, a `&` jako `&amp;` (podobnie `&gt;`, `&quot;`, `&apos;`); (2) sekcja CDATA — `<![CDATA[ treść ]]`, w której parser NIE PARSOWANIA zawartości, czyli traktuje ją DOSŁOWNIE (surowy tekst). Ograniczenie CDATA jest jedno i twarde: wewnątrz NIE WOLNO umieścić sekwencji zamykającej `]]>` — bo to natychmiast kończy sekcję, a dalsza treść staje się zwykłym XML-em (zwykle skończy się błędem składni). Dlatego CDATA nie nadaje się do treści, która może zawierać dowolny fragment XML. Encje są bezpieczniejsze, ale trzeba je poprawnie zakodować; encje liczbowe (`&#60;`) działają zawsze. Uwaga na pułapkę: `&` musi być zawsze zakodowany jako `&amp;`, nawet gdy wygląda nieszkodliwie.',
             expect='Encje (`&lt;`, `&amp;`) albo sekcja CDATA (treść bez parsowania); w CDATA nie wolno umieścić `]]>`, bo natychmiast zamyka sekcję.'),
        Task(key='stat-h-srednia-a-mediana-dochnen', domain='statystyka', difficulty=3, tags=["edge"],
             title='Statystyka: średnia a mediana (H)',
             prompt='W firmie 9 osób zarabia po 4 tys. zł, a prezes 40 tys. zł. Ile wynosi średnia, ile mediana i która lepiej opisuje „typowe” wynagrodzenie?',
             max_tokens=900,
             evaluator=_srednia_mediana_wyplat,
             solution='Średnia wynosi 7600 zł: (9 × 4000 + 40 000) / 10. Mediana wynosi 4000 zł: po posortowaniu piąta i szósta pensja są równe 4000 zł. Mediana lepiej opisuje typowe wynagrodzenie, bo tyle zarabia dziewięć z dziesięciu osób, a wysoka pensja prezesa podnosi średnią.',
             expect='Średnia 7600 zł, mediana 4000 zł. „Typowe” wynagrodzenie lepiej opisuje mediana — jest odporna na wartość skrajną (pensję prezesa).'),
        Task(key='alg-h-zlozonosc-amortyzowana', domain='algorytmy', difficulty=3, tags=["edge"],
             title='Algorytmy: złożoność amortyzowana (H)',
             prompt='Operacja append na liście dynamicznej raz kosztuje O(n), a raz O(1). Dlaczego mówi się, że koszt amortyzowany to O(1), i kiedy to przestaje być prawdą?',
             max_tokens=900,
             evaluator=must_have([
                 ['suma kosztów', 'suma kosztow', 'łączny koszt', 'laczny koszt'],
                 ['podwojen', 'dwukrotn', 'rozszerz', 'rozszerzen'],
                 ['gwarantowanym czasie', 'gwarantowany czas', 'skok', 'czasie rzeczywistym'],
                 ['rzadk', 'rzadko', 'pamięc', 'pamiec', 'wstawianie w środek', 'wstawianie w srodek'],
             ]),
             solution='Lista dynamiczna przy braku miejsca alokuje nowy, większy bufor (typowo PODWOJENIE) i przepisuje wszystkie elementy — pojedyncza operacja kosztuje wtedy O(n). Ale takie przepisanie zdarza się RZADKO: po n operacjach łączny koszt przepisywania to 1 + 2 + 4 + … + n < 2n, więc średnio na operację przypada O(1) — i to jest koszt AMORTYZOWANY. To nie to samo co najgorszy przypadek: pojedyncza operacja nadal może kosztować O(n), co ma znaczenie w systemach czasu rzeczywistego (tam taki „skok” jest niedopuszczalny — używa się wtedy struktury o gwarantowanym czasie, np. listy powiązanej z pulą węzłów albo bufora o stałym rozmiarze). Przestaje być prawdą przy operacjach WSTAWIANIA W ŚRODEK (O(n) zawsze, bo trzeba przesunąć resztę) oraz gdy pamięć jest ograniczona i alokacja nowego bufora zawodzi — wtedy „amortyzacja” nie ma z czego oddać.',
             expect='Amortyzowany O(1), bo podwojenia zdarzają się rzadko (suma kosztów < 2n). Najgorszy przypadek to nadal O(n); nie dotyczy to wstawiania w środek, które jest O(n) zawsze.'),
        Task(key='ds-h-tablica-mieszajaca-kolizje', domain='struktury_danych', difficulty=3, tags=["edge"],
             title='Struktury danych: kolizje a czas (H)',
             prompt='Tablica mieszająca z 10 000 elementów i 10 000 kubełków działa szybko, a po dodaniu 100 000 elementów operacje zwalniają. Jaki parametr o tym decyduje i co go naprawia?',
             max_tokens=900,
             evaluator=must_have([
                 ['wspolczynnik', 'współczynnik', 'load factor', 'wypełnien', 'wypelnien'],
                 ['kolizj', 'kubełk', 'kubelk'],
                 ['rehash', 'przebudow', 'powiększ', 'powieksz'],
                 ['o(1)', 'stały', 'staly', 'amortyzowan'],
             ]),
             solution='Decyduje WSPÓŁCZYNNIK WYPEŁNIENIA: liczba elementów podzielona przez liczbę kubełków. Przy założeniu, że wszystkie dodane klucze są nowe, a liczba kubełków bez zmian, po dodaniu 100 000 do 10 000 mamy 110 000 / 10 000 = 11. W hashowaniu z łańcuchami oznacza to średnio 11 elementów na kubełek, nie 11 w każdym. Większe obciążenie sprzyja dłuższym łańcuchom KOLIZJI. REHASH do większej tablicy zmniejsza obciążenie; jakość hash i rozkład kluczy również są istotne, a zmiana rozmiaru nie zawsze rozwiąże zły rozkład. O(1) AMORTYZOWANYM jest typowym oczekiwanym kosztem przy odpowiednich założeniach, nie gwarancją dla każdej tablicy.',
             expect='Współczynnik wypełnienia (load factor); po przekroczeniu progu operacje schodzą z O(1) przez kolizje. Naprawa: rehash/powiększenie tablicy (albo lepsza funkcja mieszająca).'),
        Task(key='mvvm-h-komenda-a-stan', domain='mvvm', difficulty=3, tags=["edge", "statyczna"],
             title='MVVM: komenda a stan (H)',
             prompt='Przycisk polecenia jest aktywny, gdy brakuje wymaganych danych. Co jest brakujące w implementacji i jak powiązać dostępność ze stanem?',
             max_tokens=900,
             evaluator=must_have([
                 ['canexecute', 'canexecute'],
                 ['raisecanexecutechanged', 'canexecutechanged', 'powiadom', 'notyfikacj'],
                 ['wlasciwosc', 'właściwości', 'properc', 'stanu'],
                 ['viewmodel', 'model widoku'],
             ]),
             solution='Wzorzec polecenia ma DWIE części: `Execute` (co zrobić) i `CanExecute` (czy wolno). Jeśli przycisk jest aktywny mimo braku danych, to znaczy, że `CanExecute` zwraca zawsze true (albo nie jest podłączone do WŁAŚCIWOŚCI stanu). Poprawnie: `CanExecute` czyta właściwości `ViewModelu` (np. `CzyFormularzPoprawny`), a po każdej zmianie tych właściwości trzeba wywołać `RaiseCanExecuteChanged`, żeby widok ponownie zapytał o dostępność — bez tego przycisk zostaje w starym stanie. W WPF `CommandManager` odświeża to przy interakcji użytkownika, ale to zawodne (nie reaguje na zmiany z kodu), więc jawne powiadamianie jest regułą. Dodatkowo warto walidować dane W `ViewModel` (`INotifyDataErrorInfo`) i pokazywać błąd, zamiast tylko wyłączać przycisk — wyłączony przycisk bez wyjaśnienia jest mylący.',
             expect='Brakuje poprawnego `CanExecute` opartego na właściwościach stanu i wywołania `RaiseCanExecuteChanged` po każdej zmianie — inaczej przycisk zostaje w starym stanie.'),
        Task(key='nhibernate-h-sesja-a-lazy', domain='nhibernate', difficulty=3, tags=["edge", "statyczna"],
             title='NHibernate: sesja a leniwe ładowanie (H)',
             prompt='Po zamknięciu sesji odczyt właściwości nawigacyjnej rzuca LazyInitializationException. Jakie są przyczyny i jak to rozwiązać bez wyłączania leniwości globalnie?',
             max_tokens=900,
             evaluator=must_have([
                 ['lazyinitializationexception', 'wymaga otwartej sesji', 'otwartej transakcji'],
                 ['zostały już zamknięte', 'zostały juz zamkniete'],
                 ['hibernate.initialize', 'pobierz dane eager', 'eager w miejscu'],
                 ['dto', 'projekcj', 'select new', 'transakcj'],
             ]),
             solution='Leniwe ładowanie wymaga OTWARTEJ sesji: kolekcja jest ładowana dopiero przy pierwszym odwołaniu, a jeśli sesja (i transakcja) zostały już zamknięte, NHibernate nie ma jak wysłać zapytania — stąd LazyInitializationException. Rozwiązania bez globalnego wyłączania leniwości: (1) pobierz dane EAGER w miejscu, gdzie sesja jest otwarta — `Fetch`/`Join` w zapytaniu albo `Hibernate.Initialize(kolekcja)`; (2) użyj PROJEKCJI do DTO (`Select new`) — wtedy pobierasz dokładnie potrzebne kolumny i żadna kolekcja nie musi być ładowana; (3) obejmij pracę TRANSKAKCJĄ (wzorzec „sesja na żądanie” z transakcją wokół całej operacji) i zwracaj DTO, nie encje. Antywzorce: wyłączanie leniwości globalnie (spowalnia wszystko i ładuje niepotrzebne dane) oraz `OpenSession` na czas wyświetlania widoku (trzyma połączenie i ukrywa problem N+1).',
             expect='Leniwe ładowanie potrzebuje OTWARTEJ sesji; po jej zamknięciu nie ma jak dociągnąć kolekcji. Rozwiązania: Fetch/Join lub Hibernate.Initialize, projekcja do DTO, transakcja obejmująca operację.'),
    ]
    register(zadania)
