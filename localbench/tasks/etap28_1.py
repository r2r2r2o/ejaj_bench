"""Etap 28 — uzupełnianie H/V/U w dziedzinach z 0/0/0 (partia 1).

Zasada różnicowania trudności (wymóg użytkownika: poziomy muszą REALNIE różnić
się trudnością, nie tylko etykietą). Skoro ocena jest progowa — „ile z N grup
trafione” — to różnicę robi:

  H (hard)        4 grupy   — żeby zaliczyć, trzeba powiedzieć 4 rzeczy trafnie;
                             typowo: jedna nietrywialna konsekwencja + termin.
  V (very hard)   5 grup    — dodatkowo JEDNA PUŁAPKA: dystraktor, który brzmi
                             poprawnie, ale jest błędny. Kto pójdzie na skróty,
                             traci grupę.
  U (ultra hard)  6 grup    — wieloetapowość: trzeba przeprowadzić rozumowanie
                             przez kilka kroków, a wynik kroku pośredniego jest
                             wymaganym fragmentem (nie da się „strzelić”).

To nie jest kosmetyka: przy 4 grupach model z ogólną wiedzą trafia 2-3,
przy 6 grupach — 2-3. Ta sama wiedza, inny próg. Dlatego U będzie trudniejsze
empirycznie, a nie tylko nominalnie.

Zasady, których pilnuje walidator i audyt:
  * każdy `solution` MUSI dać 1.0 (inaczej zadanie jest nierozwiązywalne),
  * bełkot, „nie wiem” i powtórzenie promptu MUSZĄ dać < 0,5,
  * grupy nie mogą mieć synonimów, które da się trafić przypadkiem (np. „0”),
  * prompt nie może zdradzać odpowiedzi.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def _xml_ns_eval(baza) -> "callable":
    """Bramka FAŁSZYWEGO POZYTYWU dla `xml-h-namespaces`.

    ZADANIE pyta „CZY a:t i b:t są w tej samej przestrzeni nazw?". Grupa z synonimem
    „tej samej przestrzeni" (przepisanym z pytania) trafiała także w PRZECZENIE:
    „nie znajdują się w tej samej przestrzeni nazw" dostawało punkt (detektory B4/B5).
    „ta sama przestrzeń" bez „nie" nie da się odróżnić samym wzorcem, bo `trafienie()`
    jest dopasowaniem podciągu — więc pytanie o sens rozstrzyga osobna bramka.

    Uzasadnienie, dlaczego to nie jest „kara za słowo »nie«": negacja jest tu
    odpowiedzią na CAŁE pytanie, a nie jednym fragmentem. Odpowiedź poprawna
    („tak, oba w `urn:x`, prefiks to alias — URI decyduje") nie potrzebuje
    przeczenia przy orzeczeniu tożsamości.
    """
    from ..static_eval import _norm

    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        body = _norm(text or "")
        sprzeczne = [
            "nie sa w tej samej", "nie znajduja sie w tej samej",
            "nie naleza do tej samej", "sa w roznych przestrzeniach",
            "sa w innych przestrzeniach", "rozne przestrzenie nazw",
        ]
        if any(s in body for s in sprzeczne):
            return 0.0, "odpowiedź twierdzi, że NIE są w tej samej przestrzeni (błędna)"
        return baza(text, _r)

    # Opakowanie MUSI przepisać `requires`: inwentaryzacja trudności
    # (`test_etap28_liczba_grup_rosnie_z_poziomem`) czyta listę grup
    # z ewaluatora, żeby sprawdzić, że H/V/U różnią się liczbą wymagań.
    _ev.requires = getattr(baza, "requires", None)  # type: ignore[attr-defined]
    return _ev



def _csv_quote_eval(baza):
    """Wymaga dokładnego pola i opisu cytowania oraz podwojenia znaków."""
    from ..util import fold_diacritics
    def _ev(text: str, _r: str = "") -> tuple[float, str]:
        raw = text or ""
        correct = '"Mówi ""cześć"" i wychodzi"' in raw
        body = fold_diacritics(raw.lower())
        wrapped = any(x in body for x in ("cudzyslow", "obejmuj", "otacz", "ujmuj", "cytow"))
        doubled = any(x in body for x in ("podwaj", "podwoj", "dwukrotn", "dwa cudzyslow", "zdublow"))
        if not correct:
            return 0.0, "wymagany dokładny zapis pola CSV"
        return (1.0, "ok") if wrapped and doubled else (0.5, "wyjaśnij cytowanie i podwojenie")
    _ev.requires = getattr(baza, "requires", None)
    return _ev

def fill() -> None:
    zadania = [

        # ══════════════════════════════════════════════════════════ CSV ══
        # H — 4 grupy: nietrywialne zachowanie csv.reader przy cudzysłowach
        Task(key="csv-h-quote-escape", domain="csv", difficulty=3, tags=["edge", "statyczna"],
             title="CSV: podwójny cudzysłów w polu (hard)",
             prompt=(
                 "Chcesz zapisać w CSV jedno pole o wartości: "
                 "`Mówi \"cześć\" i wychodzi`. Jak MA WYGLĄDAĆ ten fragment pliku? "
                 "Podaj dokładny zapis i wyjaśnij regułę."
             ),
             max_tokens=450,
             evaluator=_csv_quote_eval(must_have([
                 ["\"\"", 'podwojny cudzysłów', 'podwoic cudzysłów'],
                 ["cudzysłow", "cudzyslow"],
                 ["podwojenie", "podwoić", "podwoic", "dwa cudzysłowy", "dwa cudzyslowy", "zdublowan"],
                 ["rfc 4180", "rfc4180", "standard", "konwencj"],
             ])),
             solution=(
                 'Pole zapisujemy w cudzysłowach, a każdy cudzysłów w środku podwajamy: '
                 '"Mówi ""cześć"" i wychodzi". Reguła pochodzi z RFC 4180: cudzysłów '
                 'wewnątrz pola cytowanego jest reprezentowany przez dwa cudzysłowy.'
             ),
             expect="Pole w cudzysłowach + każdy wewnętrzny cudzysłów podwojony."),

        # V — 5 grup + pułapka: iloczyn kartezjański przy przecinku w cudzysłowie
        Task(key="csv-v-przecinek-w-polu", domain="csv", difficulty=4, tags=["statyczna"],
             title="CSV: przecinek w polu i rozjazd kolumn (very hard)",
             prompt=(
                 "Plik ma nagłówek `id,nazwa,opis` (3 kolumny). Wiersz danych wygląda tak:\n"
                 "`7,Ala,miła,spokojna`\n"
                 "Wyjaśnij, dlaczego parser widzi cztery pola mimo trzech kolumn w nagłówku. "
                 "Podaj, jak powinien wyglądać poprawny zapis."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["4 kolumn", "cztery kolumn", "4 pól", "cztery pola"],
                 ["rozdziel", "separator", "przecinek jest separatorem", "dzieli"],
                 ["w cudzysłow", "w cudzyslow", "zacytow", "ujm"],
                 ['"miła,spokojna"', "mil,spokojna", "w cudzysłowie", "w cudzyslowie"],
                 ["nie jest błęd", "parser ma rację", "poprawnie", "to nie błąd parsera"],
             ]),
             solution=(
                 'Parser widzi 4 pola: przecinek jest separatorem, więc '
                 '`miła,spokojna` rozpada się na dwa pola i wiersz ma 4 kolumny przy '
                 'nagłówku 3-kolumnowym. To NIE błąd parsera — plik jest źle zapisany. '
                 'Poprawnie — pole w cudzysłowach: `7,Ala,"miła,spokojna"`.'
             ),
             expect="4 pola zamiast 3 — przecinek w niecytowanym polu; poprawnie w cudzysłowach."),

        # U — 6 grup: wieloetapowe, wymaga policzenia i wykrycia pułapki Excel
        Task(key="csv-u-liczby-i-excel", domain="csv", difficulty=5, tags=["statyczna"],
             title="CSV: utrata precyzji i format liczb (ultra hard)",
             prompt=(
                 "Eksportujesz CSV z systemu. Kolumna `kwota` ma wartości jak `1.234,56` "
                 "(polski format, przecinek dziesiętny), a kolumna `id` wartości 16-cyfrowe.\n"
                 "a) Co się stanie, gdy plik otworzy Excel z ustawieniami angielskimi?\n"
                 "b) Dlaczego identyfikatory 16-cyfrowe są problemem i jaka jest granica?\n"
                 "c) Podaj dwie naprawy, które zachowują dane."
             ),
             max_tokens=700,
             evaluator=must_have([
                 ["tekst", "text", "ciąg znaków", "string"],
                 ["gubi", "traci", "obcina", "zaokrągl", "zaokragl"],
                 ["15 cyfr", "15 znaków", "2^53", "9007199254740992", "precyzj"],
                 ["notacj", "naukow", "1,23e+", "1.23e+"],
                 ["apostrof", "'", "cudzysłów", "cudzyslow", "jako tekst", "typ tekstowy"],
                 ["import", "kreator", "zewnętrzne dane", "zewnetrzne dane", "power query", "get data"],
             ]),
             solution=(
                 'a) Excel z ustawieniami angielskimi potraktuje `1.234,56` jako tekst '
                 '(kropka to separator tysięcy w PL) — kwota nie jest liczbą.\n'
                 'b) Excel trzyma liczby w double: dokładnie 15 cyfr znaczących, powyżej '
                 'tego zaokrągla. Identyfikatory 16-cyfrowe tracą cyfry na końcu i mogą '
                 'przejść w notację naukową (1,23E+15).\n'
                 'c) Naprawy: (1) poprzedzić apostrofem / zaimportować kolumnę jako tekst, '
                 '(2) użyć kreatora importu (Power Query / Dane zewnętrzne) i ustawić typ '
                 'kolumny ręcznie, zamiast otwierać plik dwuklikiem.'
             ),
             expect="Excel gubi precyzję powyżej 15 cyfr; naprawy: tekst/apostrof + kreator importu."),

        # ══════════════════════════════════════════════════════ HURTOWNIA ══
        Task(key="hurtownia-h-scd2", domain="hurtownia", difficulty=3, tags=["edge", "statyczna"],
             title="Hurtownia: SCD typ 2 (hard)",
             prompt=(
                 "Klient zmienił adres. W hurtowni chcesz zachować HISTORIĘ przypisań "
                 "klienta do adresu, żeby raporty za poprzednie lata pokazywały stary adres.\n"
                 "Opisz kolumny, które trzeba dodać do wymiaru, i jak oznaczyć aktualny wiersz."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["valid_from", "data od", "obowiązuje od", "obowiazuje od", "ważny od"],
                 ["valid_to", "data do", "obowiązuje do", "obowiazuje do", "ważny do"],
                 ["aktualn", "current", "bieżąc", "biezac", "null", "flag"],
                 ["klucz", "key", "surrogate", "naturaln"],
             ]),
             solution=(
                 'To SCD typ 2: do wymiaru dodajesz `valid_from` i `valid_to` (zakres '
                 'obowiązywania wiersza) oraz flagę `is_current` (albo `valid_to = NULL`). '
                 'Zmiana adresu zamyka stary wiersz (valid_to = dziś, is_current = 0) '
                 'i wstawia nowy. Klucz biznesowy (naturalny) się powtarza, więc wymiar '
                 'potrzebuje klucza technicznego (surrogate key) — inaczej fakt nie wskaże, '
                 'której wersji dotyczy.'
             ),
             expect="valid_from/valid_to + flaga is_current; klucz techniczny zamiast naturalnego."),

        Task(key="hurtownia-v-zmiana-wymiaru", domain="hurtownia", difficulty=4, tags=["statyczna"],
             title="Hurtownia: fakt a zmiana wymiaru (very hard)",
             prompt=(
                 "Fakt sprzedaży zapisano 1 marca, wskazując wiersz wymiaru klienta "
                 "z adresem A. W kwietniu klient zmienił adres na B (SCD typ 2).\n"
                 "Powiedz, jaki adres pokaże raport sprzedaży marcowej i DLACZEGO to "
                 "jest poprawne — oraz kiedy byłoby to BŁĘDNE."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["adres a", "stary adres", "a —", "a,"],
                 ["klucz", "surrogate", "wskazuj", "wskaźnik", "foreign key"],
                 ["snapshot", "stan na moment", "w momencie", "historyczn"],
                 ["restatement", "przelicz", "nadpis", "aktualizacj", "zmieni historię", "zmieni historie"],
                 ["bieżąc", "aktualny adres", "gdyby raport", "jeśli wymiar nadpisany"],
             ]),
             solution=(
                 'Raport pokaże adres A, bo fakt wskazuje klucz techniczny wiersza, '
                 'który obowiązywał w marcu — to poprawny obraz stanu na moment zdarzenia '
                 '(as-of join, snapshot). BŁĘDNE byłoby, gdyby raport pokazywał bieżący '
                 'adres B (bo wtedy nadpisywałby historię), albo gdyby wymiar działał '
                 'jak SCD typ 1 (nadpisywanie) — wtedy marcowa sprzedaż nagle zmieniłaby '
                 'przypisanie.'
             ),
             expect="Adres A z klucza technicznego faktu; błędem jest nadpisywanie (SCD1)."),

        Task(key="hurtownia-u-ziarno-faktu", domain="hurtownia", difficulty=5, tags=["statyczna"],
             title="Hurtownia: ziarno faktu i podwójne liczenie (ultra hard)",
             prompt=(
                 "Tabela faktów `sprzedaz` ma ziarno: jeden wiersz = jedna pozycja "
                 "dokumentu. Ktoś dołączył do niej tabelę `dokument` (nagłówek z kwotą "
                 "całkowitą) i zsumował kolumnę `kwota_dokumentu`.\n"
                 "a) Dlaczego wynik jest zawyżony? Podaj mechanizm.\n"
                 "b) Jak wykryć taki błąd na danych? Podaj konkretne zapytanie/liczbę.\n"
                 "c) Jak zbudować raport poprawnie?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["wielokrotn", "kilka razy", "tyle razy ile pozycji", "duplikacj"],
                 ["join", "złączeni", "zlaczeni", "dołączeni", "dolaczeni"],
                 ["count", "distinct", "liczba pozycji", "porównaj", "porownaj", "sume pozycji"],
                 ["nagłówk", "naglowk", "osobna tabela", "dimension", "osobn"],
                 ["pozycj", "na poziomie pozycji", "ziarno"],
                 ["agregacj", "grupowani", "grupując", "grupujac", "najpierw zsumuj"],
             ]),
             solution=(
                 'a) Dołączenie nagłówka do tabeli pozycji rozmnaża wiersz nagłówka przez '
                 'liczbę pozycji — kwota dokumentu jest liczona tyle razy, ile pozycji '
                 '(fan-out).\n'
                 'b) Wykrycie: porównaj `SUM(kwota_dokumentu)` z `SUM(kwota_pozycji)` '
                 'albo policz `COUNT(*)` vs `COUNT(DISTINCT id_dokumentu)` — jeżeli suma '
                 'po joinie jest wielokrotnością sumy z nagłówka, to fan-out.\n'
                 'c) Poprawnie: agreguj na poziomie ziarna (suma pozycji), a kwotę '
                 'nagłówka trzymaj w osobnej tabeli i łącz dopiero po agregacji; albo '
                 'użyj `SUM(DISTINCT ...)` tylko jeśli wiesz, że to bezpieczne.'
             ),
             expect="Fan-out nagłówka przez pozycje; wykrycie COUNT vs COUNT(DISTINCT); agregacja na ziarnie."),

        # ══════════════════════════════════════════════════════════ OLAP ══
        Task(key="olap-h-grupowanie-sets", domain="olap", difficulty=3, tags=["edge", "statyczna"],
             title="OLAP: GROUPING SETS (hard)",
             prompt=(
                 "Potrzebujesz jednego zapytania, które zwróci sprzedaż: (1) wg kraju "
                 "i roku, (2) tylko wg kraju, (3) tylko wg roku, (4) łącznie. "
                 "Podaj konstrukcję SQL, która to robi w JEDNYM przebiegu, i wyjaśnij, "
                 "czym różni się od UNION ALL."
             ),
             max_tokens=500,
             evaluator=must_have([
                 ["grouping sets", "grouping sets"],
                 ["union all", "union"],
                 ["jeden przebieg", "jedno przejście", "raz", "skan"],
                 ["rollup", "cube", "zbiór grup", "zbiory grup"],
             ]),
             solution=(
                 'Użyj `GROUP BY GROUPING SETS ((kraj, rok), (kraj), (rok), ())`. '
                 'W przeciwieństwie do `UNION ALL` czterech zapytań to jedno przejście '
                 'po danych (jeden skan), a nie cztery. `ROLLUP (kraj, rok)` dałby '
                 'hierarchię (kraj,rok) → (kraj) → (), ale nie da poziomu „tylko rok”, '
                 'dlatego tu potrzebne są jawne GROUPING SETS.'
             ),
             expect="GROUPING SETS z czterema zbiorami; jedno przejście vs cztery w UNION ALL."),

        Task(key="olap-v-filtr-przed-agregacja", domain="olap", difficulty=4, tags=["statyczna"],
             title="OLAP: WHERE vs HAVING i kolejność (very hard)",
             prompt=(
                 "Zapytanie: `SELECT kraj, SUM(kwota) FROM sprzedaz WHERE rok = 2024 "
                 "GROUP BY kraj HAVING SUM(kwota) > 1000`.\n"
                 "a) W której kolejności silnik je wykonuje i co to znaczy dla wydajności?\n"
                 "b) Co się stanie, jeśli warunek roku przeniesiesz do HAVING?\n"
                 "c) Dlaczego `HAVING kraj = 'PL'` jest złym pomysłem?"
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["where", "przed grupowaniem", "przed grupowan"],
                 ["having", "po grupowaniu", "po grupowan"],
                 ["nie może", "nie wolno", "błąd", "nie działa", "agregat"],
                 ["szybsz", "szybciej", "wydajniej", "mniej wierszy", "redukuj", "mniej danych"],
                 ["indeks", "sargable", "predykat"],
             ]),
             solution=(
                 'a) Silnik robi WHERE (filtrowanie wierszy) → GROUP BY → HAVING (filtrowanie '
                 'grup) → SELECT. WHERE działa przed grupowaniem, więc odrzuca wiersze '
                 'najwcześniej — dlatego jest SZYBSZY i może korzystać z indeksu.\n'
                 'b) Warunek roku w HAVING filtruje już zagregowane grupy — musiałbyś '
                 'dodać rok do GROUP BY, a i tak przetwarzasz wszystkie lata.\n'
                 'c) `HAVING kraj = ...` działa, ale niepotrzebnie — kraj nie jest '
                 'agregatem, więc należy do WHERE; w HAVING tracisz możliwość użycia '
                 'indeksu i czytelność.'
             ),
             expect="WHERE przed GROUP BY (szybciej, indeks), HAVING po; rok w HAVING = błąd/gorzej."),

        Task(key="olap-u-semi-additive", domain="olap", difficulty=5, tags=["statyczna"],
             title="OLAP: miary semi-additive (ultra hard)",
             prompt=(
                 "Masz tabelę faktów dzienną ze stanem magazynu (`stan`). Chcesz raport: "
                 "stan na koniec każdego miesiąca i średni stan w kwartale.\n"
                 "a) Dlaczego `SUM(stan)` za miesiąc jest bezsensowne?\n"
                 "b) Jak nazywa się taka miara i jak ją agregować w czasie?\n"
                 "c) Zapisz logikę SQL wyboru właściwego dnia miesiąca.\n"
                 "d) Czym różni się to od miary w pełni addytywnej?"
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["semi-additive", "póładatywn", "poladdatyw", "częściowo addytywn", "semmi", "nie jest w pełni"],
                 ["ostatni dzień", "koniec miesiąca", "max(data)", "ostatni stan"],
                 ["średnia", "avg", "uśrednij"],
                 ["po produkcie", "po magazynie", "po wymiarze", "w poprzek", "po wymiarach"],
                 ["suma", "addytywn", "kwota", "sprzedaż", "sprzedaz"],
                 ["nie sumuje", "nie można sumować", "nie mozna sumowac", "podwójne liczenie", "bezsensow", "bez znaczenia"],
             ]),
             solution=(
                 'a) Stan magazynu to liczba „na dany moment” — zsumowanie 30 dni daje '
                 'liczbę bez znaczenia (suma stanów, nie stan).\n'
                 'b) Miara semi-addytywna (semi-additive): można ją sumować po wymiarach (produkt, magazyn), '
                 'ale NIE po czasie. W czasie: bierzemy ostatnią wartość (koniec miesiąca) '
                 'i średnią z tych wartości za kwartał.\n'
                 'c) `WHERE data = (SELECT MAX(data) ... GROUP BY produkt, magazyn, miesiąc)` '
                 'lub `LAST_VALUE` w oknie / `QUALIFY ROW_NUMBER() OVER (PARTITION BY ... '
                 'ORDER BY data DESC) = 1`.\n'
                 'd) Miara w pełni addytywna (kwota sprzedaży) sumuje się po WSZYSTKICH '
                 'wymiarach, łącznie z czasem — dlatego `SUM(kwota)` za rok ma sens.'
             ),
             expect="Semi-additive: suma po wymiarach, ostatnia wartość po czasie; kontrast z addytywną."),

        # ══════════════════════════════════════════════════════════ XML ══
        Task(key="xml-h-namespaces", domain="xml", difficulty=3, tags=["edge", "statyczna"],
             title="XML: przestrzenie nazw (hard)",
             prompt=(
                 "Dokument ma `<root xmlns:a=\"urn:x\" xmlns:b=\"urn:x\"><a:t/><b:t/></root>`. "
                 "Czy elementy `a:t` i `b:t` są w tej samej przestrzeni nazw? "
                 "Uzasadnij i wyjaśnij rolę prefiksu."
             ),
             max_tokens=500,
             evaluator=_xml_ns_eval(must_have([
                 # B.2r (domknięcie B.5): grupa była synonimem PRZEPISANYM Z PYTAŃIA
                 # („tej samej przestrzeni") i trafiała w PRZECZENIU — odpowiedź
                 # „nie znajdują się w tej samej przestrzeni nazw" dostawała punkt
                 # (detektory B4 i B5). Teraz punkt daje TWIERDZENIE, że są w tej
                 # samej przestrzeni; zaprzeczenie celowo nie ma wariantu.
                 ["sa w tej samej przestrzeni", "sa w tej samej", "naleza do tej samej",
                  "tej samej przestrzeni nazw", "oba w przestrzeni urn:x",
                  "w tej samej przestrzeni nazw", "sa w przestrzeni nazw",
                  "naleza do przestrzeni nazw", "oba sa w przestrzeni",
                  "tak, oba", "tak - oba"],
                 # …ale sama deklaracja to za mało: musi być powód (URI, nie prefiks).
                 ["decyduje uri", "uri decyduje", "identyfikator decyduje", "nie prefiks",
                  "uri jest", "uri to", "identyfikuje przestrzen", "tozsamosci elementu"],
                 # Prefiks to ALIAS — inaczej niż w odpowiedzi 045256 („mają różne
                 # prefiksy, więc są w różnych przestrzeniach"), która jest błędna.
                 ["alias", "nazwa lokalna", "tylko skrót", "tylko skrot", "tylko etykiet"],
                 ["nie ma znaczenia dla tożsamości", "nieistotn", "dowolna nazwa",
                  "dowolny prefiks", "nazwa prefiksu nie"],
             ])),
             solution=(
                 'TAK — oba są w przestrzeni nazw `urn:x`, bo to URI decyduje o '
                 'przynależności, a nie prefiks. `a` i `b` to tylko aliasy; ten sam URI '
                 'pod dwiema nazwami. Prefiks jest lokalnym skrótem, jego nazwa nie ma '
                 'znaczenia dla tożsamości elementu.'
             ),
             expect="Tak — decyduje URI, prefiks to tylko alias."),

        Task(key="xml-v-xpath-os-pulapka", domain="xml", difficulty=4, tags=["statyczna"],
             title="XML: XPath i pułapka `//` (very hard)",
             prompt=(
                 "Masz dokument z zagnieżdżonymi sekcjami: `<doc><sec><sec><item/></sec>"
                 "</sec></doc>`.\n"
                 "a) Ile węzłów zwróci `//item`?\n"
                 "b) Czym różni się `//item` od `/doc/sec/sec/item`?\n"
                 "c) Dlaczego `//` jest kosztowne i kiedy jest konieczne?"
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["1", "jeden", "jednego"],
                 ["descendant", "potomek", "dowolnym poziomie", "gdziekolwiek"],
                 ["bezwzględn", "bezwzgledn", "dokładn", "dokladn", "od korzenia"],
                 ["skan", "cał", "cal", "koszt", "wolniejsz"],
                 ["nieznan", "nie wiadomo", "głębokoś", "glebokos", "struktur"],
             ]),
             solution=(
                 'a) Jeden — jest tylko jedno `item`.\n'
                 'b) `//item` to skrót od `/descendant-or-self::node()/child::item` — '
                 'szuka na DOWOLNYM poziomie; `/doc/sec/sec/item` to ścieżka bezwzględna '
                 'od korzenia, wymaga dokładnie tej struktury.\n'
                 'c) `//` musi przejść całe drzewo (skan), więc jest wolniejsze i nie '
                 'korzysta z indeksów; jest konieczne, gdy nie znasz głębokości albo '
                 'struktura jest zmienna.'
             ),
             expect="1 węzeł; // = dowolny poziom (kosztowny skan), ścieżka absolutna = dokładna."),

                Task(key="xml-u-xxe", domain="xml", difficulty=5, tags=["statyczna"],
             title="XML: diagnoza podatności parsera (ultra hard)",
             prompt=(
                 "Zespół zgłasza: „aplikacja przyjmuje XML od użytkownika i po wgraniu "
                 "pewnego pliku w odpowiedzi pojawiła się zawartość pliku konfiguracyjnego "
                 "serwera”. Parser ma włączone DTD.\n"
                 "Zdiagnozuj: (a) jak nazywa się klasa ataku, (b) przez jaki element "
                 "dokumentu XML następuje wstrzyknięcie, (c) jakiej dyrektywy użyto, "
                 "(d) jaka jedna zmiana w konfiguracji parsera zamyka całą klasę, "
                 "(e) dlaczego to nie jest to samo, co atak na pamięć przez rekurencyjne "
                 "definicje."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["xxe", "external entit", "encj"],
                 ["doctype", "dtd"],
                 ["system", "file:", "z zewnątrz", "zewnętrzn", "zewnetrzn"],
                 ["disallow-doctype-decl", "resolve_entities=false", "resolve_entities = false",
                  "wyłącz dtd", "wylacz dtd", "zakaz dtd", "wyłączyć dtd"],
                 ["billion laughs", "ekspansj", "wybuch pamięci", "wybuch pamieci", "dos"],
                 ["nie da się", "nie mozna", "wyłączenie encji", "wylaczenie encji", "to samo lekarstwo"],
             ]),
             solution=(
                 '(a) XXE — XML External Entity. (b) Wstrzyknięcie idzie przez encję '
                 'zdefiniowaną w DTD wewnętrznym dokumentu (`<!ENTITY ... SYSTEM "...">`), '
                 'którą parser podstawia w treści. (c) Użyto dyrektywy SYSTEM wskazującej '
                 'na plik lokalny — parser wczytał go i wstawił do dokumentu. '
                 '(d) Jedna zmiana: wyłączenie przetwarzania DTD '
                 '(`disallow-doctype-decl = true` w Javie, `resolve_entities=False` w lxml) '
                 '— bez DTD nie ma definicji encji. (e) Rekurencyjne encje wewnętrzne '
                 '(billion laughs) to atak na pamięć (DoS), a XXE to wyciek danych; '
                 'oba znikają po wyłączeniu encji — nie da się ich rozróżnić po objawie '
                 '"aplikacja się zawiesiła", dlatego blokuje się całą klasę.'
             ),
             expect="XXE: encja SYSTEM w DTD wstawia plik do dokumentu; wyłączyć DTD."),

    ]

    register(zadania)
