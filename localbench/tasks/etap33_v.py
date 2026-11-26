"""Etap 33 — część 2: trzecie zadanie V w siedemnastu dziedzinach.

Poziom V = `difficulty=4` (zob. `compute_level`). Etap 30 zostawił w tych
dziedzinach po dwa zadania V; etap 33 podnosi minimum do trzech.

Tematy nie powtarzają 295 istniejących zadań V:

  rozumowanie      — zdanie prawdziwe, ale bezużyteczne (dobór próby)
  kod              — strefa czasowa w datach, których nie ma
  dane             — uśrednianie metryki z nierównych okresów
  programowanie    — wyścig przy sprawdzaniu i tworzeniu pliku
  fizyka           — praca przy rozciąganiu sprężyny (całka, nie F·s)
  prawdopodob.     — kowariancja a zależność
  macierze         — rząd macierzy a rozwiązywalność
  c                — scanf i niezainicjalizowana zmienna
  cpp              — kolejność inicjalizacji pól w konstruktorze
  python           — parametr domyślny vs argument w wywołaniu rekurencyjnym
  postgres         — izolacja read committed i niepowtarzalny odczyt
  entityframework  — Include i filtrowanie po stronie serwera
  wnioskowanie     — z fałszu wynika wszystko
  bledy            — log bez czasu (monotoniczny zegar)
  anomalie         — detekcja na danych przeliczonych wstecz
  wzorce          — fabryka zwracająca współdzielony singleton
  probabilistyka   — wariancja sumy a korelacja

Te same reguły, co w części 1: grupa `must_have` nie może trafiać w słowa
promptu, a rozwiązanie musi zawierać słowo z każdej grupy.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def _cov_zero(text: str) -> tuple[float, str]:
    """prawd-v-kowariancja-zero (F0436): kontrprzykład niezależny od skali nośnika.

    Symetryczna trójka {-a, 0, a} z Y = X² daje cov = 0 przy pełnej zależności
    dla KAŻDEGO a ≠ 0 (E[X] = E[X³] = 0 z symetrii) — kanoniczne {-1,0,1} było
    tylko przykładem. Grupa nośnika to regex z backreferencją, nie literał.
    """
    import re as _re

    low = (text or "").lower().replace("−", "-")
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    score = 0.0
    if any(_c in low for _c in ("kowariancja", "kowariancji", "cov")):
        score += 0.2
    if any(_c in low for _c in ("brak związku liniow", "brak zwiazku liniow",
                                "tylko brak", "pociąga za sobą", "pociaga za soba",
                                "ale nie odwrotnie", "nie wynika", "nie implikuje",
                                "jedynie brak")) or (_re.search(r"p\s*\(y[^)]*\|[^)]*\)\s*=", low)
                                    and _re.search(r"p\s*\(y[^)|]*\)\s*=", low)):
        score += 0.2
    if "liniow" in low:
        score += 0.2
    # symetryczna trójka -a, 0, a (dowolna skala, separatory , ; i, nawiasy)
    if (_re.search(r"-(\d+(?:[.,]\d+)?)\s*[,;]\s*0\s*[,;]\s*\1\b", low)
            or _re.search(r"-(\d+(?:[.,]\d+)?)\s+i\s+0\s+i\s+\1\b", low)):
        score += 0.2
    if any(_c in low for _c in ("kwadrat", "nieliniow", "x²", "x^2", "y = x",
                                "y=x", "znając", "znajac", "zdeterminowan",
                                "warunkow", "p(y", "p (y")):
        score += 0.2
    return round(score, 2), f"cov-zero: {score:.1f}"


def _wariancja_sumy(text: str, reference: str = '') -> tuple[float, str]:
    import re
    from ..util import fold_diacritics

    body = fold_diacritics((text or '').lower()).translate(str.maketrans('−–—', '---', '*`$'))
    formula = bool(re.search(
        r'\b2\s*[·×*]?\s*(?:cov\s*\(|kowariancj\w*)|\b13\s*\+\s*12\s*[·×*]?\s*(?:ρ|\\?rho\b)', body,
    ))
    zero = (r'(?:(?:zerow\w*|brak)\s+kowariancj\w*|(?:kowariancj\w*|cov\s*\([^)]*\))'
            r'\s*(?:=|wynosi|jest|to)?\s*(?:\bzer\w*|0\b)|(?:ρ|\\?rho)\s*=\s*0\b)')
    condition = bool(re.search(rf'\b13\b[^.!?;\n]{{0,100}}{zero}|{zero}[^.!?;\n]{{0,100}}\b13\b', body))
    ranges = re.findall(r'\bzakres\b[^.!?;\n\d-]{0,40}(-?\d+)\s*(?:[,;\-]|do)\s*(-?\d+)\b', body)
    bounds = bool(re.search(r'(?<![\w-])(?:od\s+1\s+do\s+25|\[\s*1\s*[,;]\s*25\s*\]|1\s*-\s*25)(?!\d)', body))
    bounds = bounds and all(pair == ('1', '25') for pair in ranges)
    risk = bool(re.search(
        r'\b(?:dywersyfik\w*|korelacj\w*)\b[^.!?;\n]{0,90}\b(?:obniz\w*|zmniejsz\w*|malej\w*)'
        r'|\bryzyko\s+(?:malej\w*|spada\w*)[^.!?;\n]{0,65}\bkorelacj\w*', body,
    ))
    unqualified = any(
        not re.search(r'\b(?:tylko|gdy|jesli|jezeli|przy|o ile|warunkowo)\b', claim)
        for claim in re.findall(r'\bstudent\s+ma\s+racje\b([^.!?;\n]*)', body)
    )
    always = re.search(r'(?<!nie )\bzawsze\s+(?:wynosi\s+)?13\b|\b13\s+niezaleznie\s+od\s+korelacj\w*', body)
    score = 0.2 * formula + 0.4 * condition + 0.2 * bounds + 0.2 * risk
    if unqualified or always:
        score = min(score, 0.5)
    return score, f'wzór={formula} | warunek dla 13={condition} | zakres={bounds} | ryzyko={risk}'


def fill() -> None:
    zadania = [
        # ═════════════════════════════════════════════════════════ ROZUMOWANIE ══
        Task(key="rozum-v-zdanie-prawdziwe-ale-bezuzyteczne", domain="rozumowanie",
             difficulty=4,
             title="Rozumowanie: prawdziwe zdanie, z którego nic nie wynika (V)",
             prompt=(
                 "Firma ogłasza: „90% naszych klientów poleca nas znajomym”. Ankieta została "
                 "rozdana na konferencji branżowej uczestnikom, którzy wypełnili ją w zamian za "
                 "bon do kawiarni; odpowiedziało 120 z 4000 klientów.\n\n"
                 "Zdanie jest prawdziwe. Wyjaśnij, dlaczego nie mówi nic o ogóle klientów, "
                 "i wskaż dwa różne mechanizmy zaburzające wynik."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["próba", "proba", "próbk", "probk", "reprezentatyw"],
                 ["samowyb", "samo-wyb", "zgłosili się", "zglosili sie", "kto chciał", "kto chcial",
                  "nie losow", "ochotnicz"],
                 ["konferencj", "uczestnic", "branżow", "branzow", "środowisk", "srodowisk"],
                 ["3%", "120", "4 000", "4000", "niewielk", "mała część", "mala czesc", "niski odsetek",
                  "niska stop"],
                 ["systematyczn", "obciąż", "obciaz", "stronnicz", "nie jest reprezentatywn"],
             ]),
             solution=(
                 "Zdanie jest prawdziwe o tych, którzy odpowiedzieli — i tylko o nich. Problem "
                 "jest w doborze PRÓBY, a nie w arytmetyce: 120 z 4000 to 3%, więc nawet gdyby "
                 "wszystko było w porządku, przedział ufności byłby szeroki, a wynik obciążony. "
                 "Dwa niezależne mechanizmy: (1) SAMOWYBÓR (błąd ochotniczy) — ankietę "
                 "wypełniają ci, którzy mają silniejszą opinię, zwykle skrajną, a zadowoleni "
                 "z biegłym kontaktem klienci po prostu ignorują formularz; (2) dobór ŚRODOWISKOWY "
                 "— respondenci to UCZESTNICY KONFERENCJI BRANŻOWEJ, czyli ludzie zawodowo "
                 "zainteresowani tematem i mocniej zaangażowani w produkt, a nie typowi klienci "
                 "reprezentatywni dla całej bazy. Bon do kawiarni dokłada trzeci mechanizm: "
                 "zachęta przyciąga osoby, które wypełnią ankietę dla nagrody, bez względu na "
                 "opinię. Skutek jest SYSTEMATYCZNY, nie losowy — dlatego nie da się go "
                 "„poprawić” zwiększeniem liczby odpowiedzi: więcej osób z tego samego grona "
                 "wzmacnia obciążenie zamiast je zmniejszać. Zdanie „90% klientów poleca” jest "
                 "więc nadużyciem: poprawna wersja brzmi „90% z 120 uczestników konferencji, "
                 "którzy wypełnili ankietę”."
             ),
             expect="Próba nie jest reprezentatywna: samowybór + środowisko konferencyjne; 3% "
                    "odpowiedzi, obciążenie systematyczne."),

        # ═══════════════════════════════════════════════════════════════════ KOD ══
        Task(key="kod-v-daty-ktorych-nie-ma", domain="kod",
             difficulty=4,
             title="Kod: harmonogram gubi zadania raz w roku (V)",
             prompt=(
                 "Zadanie cykliczne ma się wykonywać codziennie o 02:30 czasu lokalnego. "
                 "Harmonogram jest generowany raz na kwartał, jako lista dat w UTC, i zapisywany "
                 "do bazy. Raz w roku niektóre zadania nie wykonują się wcale, a raz w roku "
                 "wykonują się dwa razy. Logi nie pokazują błędu. Wyjaśnij, co się dzieje."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["czas letni", "czasu letniego", "letni", "zimowy"],
                 ["przesunięcie zegar", "przesuniecie zegar", "przeskok", "przeskakuje",
                  "przesuwa zegar"],
                 ["nie istnieje", "nie ma takiej", "nie wystąpi", "nie występuje", "nie wystepuje",
                  "wiosn"],
                 ["dwukrotnie", "powtarza się", "powtarza sie", "duplikat", "drugie wykonanie"],
                 ["timezone", "stre", "zoneinfo", "iana", "reguł"],
             ]),
             solution=(
                 "Winny jest CZAS LETNI i to, że harmonogram liczy daty z góry, w UTC, na cały "
                 "kwartał. Przy przejściu na CZAS LETNI zegar przeskakuje z 02:00 na 03:00, "
                 "więc godzina 02:30 po prostu NIE ISTNIEJE tej nocy — żaden moment lokalny jej "
                 "nie odpowiada i zadanie zaplanowane na tę datę wypada z listy. Przy powrocie "
                 "na CZAS ZIMOWY zegar cofa się z 03:00 na 02:00, więc 02:30 występuje DWA RAZY "
                 "i jeśli daty są liczone jako kolejne wartości UTC, zadanie odpala DWUKROTNIE — "
                 "stąd podwójne wykonanie i brak jakiegokolwiek błędu w logach, bo z punktu "
                 "widzenia systemu wszystko jest poprawne. Do tego dochodzi to, że harmonogram "
                 "jest generowany na KWARTAŁ z góry: reguły zmiany czasu na kolejny kwartał "
                 "mogą się zmienić (rządy modyfikują je z kilkumiesięcznym wyprzedzeniem), a "
                 "przeliczone już daty UTC zostają w bazie i nie reagują. Poprawne podejście: "
                 "przechowywać regułę („codziennie 02:30 w strefie Europe/Warsaw”), a nie "
                 "wyliczone daty, i przeliczać przy każdym uruchomieniu z aktualnej bazy stref "
                 "IANA (zoneinfo, strefa z bazy zamiast stałego offsetu). Godzinę 02:30 trzeba "
                 "dodatkowo zdefiniować jawnie: „pierwsze wystąpienie” albo „przesunąć na 03:00, "
                 "gdy nie istnieje”. Bez tej decyzji każda implementacja jest tylko pozornie "
                 "poprawna."
             ),
             expect="Zmiana czasu: 02:30 nie istnieje przy przejściu na letni, występuje dwa razy "
                    "przy powrocie; trzymać regułę w strefie, nie daty UTC."),

        # ════════════════════════════════════════════════════════════════ DANE ══
        Task(key="dane-v-srednia-z-nierownych-okresow", domain="dane",
             difficulty=4,
             title="Dane: średnia dobowa z nierównych przedziałów (V)",
             prompt=(
                 "Masz logi zmian sprzedaży dla dwóch sklepów, ale każdy wpis obejmuje inny "
                 "przedział czasu (od 1 do 9 godzin) i podaje tylko sumę sprzedaży w tym "
                 "przedziale. Zespół policzył „średnią sprzedaż” jako średnią z tych sum "
                 "i wnioskuje, że sklep A sprzedaje więcej. Sklep A ma jednak mniej wpisów, "
                 "a każdy obejmuje krótszy czas. Jak policzyć poprawnie i dlaczego obecny wynik "
                 "jest mylący?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["na godzin", "za godzin", "na jednostk", "tempo", "stawk", "prędkoś", "predkos"],
                 ["suma czas", "łączny czas", "laczny czas", "czasu trwania", "godzin"],
                 ["ważon", "wazon", "wag"],
                 ["dłuższ", "dluzsz", "krótsz", "krotsz", "większ", "wieksz", "mniej wpisów",
                  "mniej wpisow"],
                 ["iloraz", "dziel", "podziel", "stosunek", "proporcj"],
             ]),
             solution=(
                 "Trzeba policzyć TEMPO, czyli sprzedaż NA JEDNOSTKĘ CZASU, a nie średnią z sum. "
                 "Poprawnie: zsumować sprzedaż wszystkich wpisów sklepu i podzielić przez ŁĄCZNY "
                 "CZAS trwania tych wpisów (suma godzin) — dopiero taki ILORAZ jest porównywalny "
                 "między sklepami. Obecny wynik jest mylący z dwóch powodów. Po pierwsze, "
                 "sumy obejmują różne PRZEDZIAŁY: wpis za 9 godzin ma z definicji większą sumę "
                 "niż wpis za godzinę, więc sklep z DŁUŻSZYMI wpisami wypada lepiej, choć wcale "
                 "nie sprzedaje szybciej. Po drugie, sklep A ma MNIEJ WPISÓW, więc jego wynik "
                 "jest bardziej podatny na przypadek — średnia z kilku liczb jest niestabilna. "
                 "Liczenie średniej z sum to w istocie średnia WAŻONA, w której każdy wpis ma "
                 "wagę proporcjonalną do swojego czasu, ale ukrytą i niekontrolowaną: jeśli "
                 "długie wpisy przypadają na godziny szczytu, wynik jest zawyżony. Właściwa "
                 "metoda to suma/suma_czasu (albo średnia z temp per wpis, jeśli wpisy są "
                 "porównywalne), a przy porównaniu sklepów trzeba jeszcze sprawdzić, czy wpisy "
                 "pokrywają te same pory dnia i dni tygodnia. Reguła: zanim porównasz sumy, "
                 "sprawdź, czy mianowniki są takie same."
             ),
             expect="Liczyć tempo (suma / łączny czas), a nie średnią z sum; dłuższe wpisy zawyżają."),

        # ═══════════════════════════════════════════════════════ PROGRAMOWANIE ══
        Task(key="prog-v-wyscig-przy-tworzeniu-pliku", domain="programowanie",
             difficulty=4,
             title="Programowanie: sprawdź, czy plik istnieje, i zapisz (V)",
             prompt=(
                 "Serwer obsługuje żądania równolegle. Przy imporcie sprawdza "
                 "`if not os.path.exists(sciezka): zapisz(plik)` i raz na kilkaset importów "
                 "kończy się wyjątkiem albo nadpisaniem cudzych danych. Oba procesy działają "
                 "poprawnie, a mimo to wynik jest zły. Wyjaśnij problem i podaj poprawkę, "
                 "która nie polega na dodaniu blokady w aplikacji."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["wyścig", "wyscig", "race", "okno czasowe", "między sprawdzeniem", "miedzy sprawdzeniem"],
                 ["atomow", "niepodzieln", "jedna operacj", "jądro", "jadro", "system"],
                 ["os.open", "o_excl", "o_creat", "tryb x", "open(.*x)", "'x'", "\"x\""],
                 ["fileexistserror", "już istnieje", "juz istnieje", "wyjątek", "wyjatek"],
                 ["nadpis", "utrat", "utrac", "uszkodz"],
             ]),
             solution=(
                 "To klasyczny WYŚCIG (race condition) w oknie czasowym MIĘDZY SPRAWDZENIEM a "
                 "zapisem: oba procesy widzą „nie ma pliku”, oba tworzą go i jeden NADPISUJE "
                 "dane drugiego, albo drugi dostaje błąd przy próbie zapisu. Sprawdzenie i "
                 "utworzenie muszą być ATOMOWE — jedną operacją, którą wykonuje JĄDRO SYSTEMU, "
                 "a nie dwiema, między którymi można się wcisnąć. Rozwiązania systemowe: "
                 "`os.open(sciezka, os.O_CREAT | os.O_EXCL | os.O_WRONLY)` — flaga O_EXCL "
                 "sprawia, że utworzenie zawodzi, jeśli plik już istnieje, i to w jednej "
                 "niepodzielnej operacji jądra; w Pythonie prościej: `open(sciezka, 'x')` "
                 "(TRYB X), który rzuca `FileExistsError` zamiast nadpisywać. Wtedy przegrany "
                 "proces dostaje WYJĄTEK i może poczekać, odczytać cudzy wynik albo wybrać inną "
                 "nazwę — czyli obsłużyć konflikt zamiast go tworzyć. Blokada w aplikacji "
                 "(mutex, `threading.Lock`) nie wystarcza, bo działa tylko w obrębie JEDNEGO "
                 "procesu: przy wielu procesach, maszynach albo restartach trzeba blokady "
                 "rozproszonej albo właśnie atomowości w systemie plików. To samo dotyczy "
                 "„sprawdź, czy użytkownik istnieje, i dodaj” — tam potrzebny jest UNIKALNY "
                 "indeks w bazie, nie warunek w kodzie."
             ),
             expect="TOCTOU: sprawdzenie i zapis muszą być atomowe — open z O_EXCL / tryb 'x' "
                    "i obsługa FileExistsError."),

        # ══════════════════════════════════════════════════════════════ FIZYKA ══
        Task(key="fiz-v-praca-przy-rozciaganiu-sprezyny", domain="fizyka",
             difficulty=4,
             title="Fizyka: praca przy rozciąganiu sprężyny to nie F·s (V)",
             prompt=(
                 "Żeby rozciągnąć sprężynę o 10 cm, trzeba użyć siły 20 N, a siła rośnie "
                 "proporcjonalnie do wydłużenia. Student liczy pracę jako 20 N · 0,1 m = 2 J. "
                 "Poprawny wynik jest dwa razy mniejszy. Wyjaśnij dlaczego i podaj wartość."
             ),
             max_tokens=850,
             evaluator=must_have([
                 ["1 j", "1 j", "1 dżul", "1 dzul", "0,5 · 20", "20 · 0,1 / 2", "połow", "polow"],
                 ["średni", "sredni", "przeciętn"],
                 ["całk", "pole pod", "polem", "pole trójkąta", "pole trojkata"],
                 ["kx", "k·x", "0,5 * k", "sprężyst", "sprezyst", "potencjaln"],
                 ["liniow", "proporcjonaln", "rośnie", "rosnie", "od zera"],
             ]),
             solution=(
                 "Praca nie wynosi F · s, bo siła NIE JEST STAŁA: rośnie od zera do 20 N. "
                 "Wzór W = F · s obowiązuje tylko dla siły o stałej wartości; tutaj trzeba "
                 "CAŁKOWAĆ (albo policzyć POLE POD wykresem siła–droga, czyli POLE TRÓJKĄTA "
                 "o podstawie 0,1 m i wysokości 20 N). Wynik to W = ½ · F · s = ½ · 20 · 0,1 = "
                 "1 J, a nie 2 J. Inaczej: praca równa się sile ŚREDNIEJ (10 N, bo siła rośnie "
                 "LINIOWO od ZERA do 20) pomnożonej przez drogę. Dla sprężyny o współczynniku k "
                 "siła wynosi k·x, więc energia POTENCJALNA SPRĘŻYSTOŚCI to Ep = ½ · k · x² — "
                 "i stąd bierze się ten współczynnik ½, którego student pominął. Błąd jest "
                 "typowy: wstawia się maksymalną siłę tak, jakby działała na całej drodze. Ta "
                 "sama pułapka czeka przy pompie, dźwigu i rozciąganiu liny — wszędzie, gdzie "
                 "opór rośnie wraz z przemieszczeniem. Warto zapamiętać proporcję: przy "
                 "liniowym wzroście siły od zera praca jest ZAWSZE POŁOWĄ iloczynu siły "
                 "końcowej i drogi."
             ),
             expect="W = ½·F·s = 1 J, bo siła rośnie liniowo od zera — całka/pole trójkąta."),

        # ═════════════════════════════════════════════════ PRAWDOPODOBIEŃSTWO ══
        Task(key="prawd-v-kowariancja-zero-nie-znaczy-niezaleznosci", domain="prawdopodobienstwo",
             difficulty=4,
             title="Prawdopodobieństwo: kowariancja 0 i mimo to zależność (V)",
             prompt=(
                 "Zmienna X ma rozkład symetryczny wokół zera, a Y = X². Student policzył "
                 "kowariancję i dostał 0, więc twierdzi, że X i Y są niezależne. Podaj "
                 "kontrprzykład liczbowy i wyjaśnij różnicę."
             ),
             max_tokens=900,
             evaluator=lambda t, _=(""): _cov_zero(t),
             solution=(
                 "Kowariancja zero mówi tylko, że między X i Y nie ma ZALEŻNOŚCI LINIOWEJ — nie "
                 "że nie ma żadnej. Kontrprzykład: X przyjmuje wartości −1, 0, 1 z "
                 "prawdopodobieństwem 1/3, a Y = X², czyli 1, 0, 1. Wtedy E[X] = 0, "
                 "E[Y] = 2/3, E[X·Y] = E[X³] = 0, więc KOWARIANCJA = E[XY] − E[X]E[Y] = 0. "
                 "A jednak zmienne są ze sobą ściśle związane: znając X, znasz Y dokładnie. "
                 "Niezależność byłaby prawdziwa tylko wtedy, gdyby P(Y = 1 | X = 1) = P(Y = 1), "
                 "a tu pierwsze wynosi 1, drugie 2/3. Różnica jest fundamentalna: NIEZALEŻNOŚĆ "
                 "oznacza, że rozkład jednej zmiennej nie zmienia się pod wpływem drugiej, "
                 "a zerowa kowariancja oznacza jedynie brak LINIOWEGO związku — zależność "
                 "NIELINIOWA (jak KWADRAT) jest z nią w pełni zgodna. Dlatego w praktyce zawsze "
                 "trzeba patrzeć na wykres rozrzutu, a nie tylko na macierz korelacji: pary "
                 "zmiennych z korelacją 0 mogą być całkowicie zdeterminowane. Wniosek do "
                 "zapamiętania: niezależność pociąga za sobą zerową kowariancję, ale NIE "
                 "odwrotnie."
             ),
             expect="Kowariancja 0 = brak związku liniowego. X ∈ {−1,0,1}, Y = X²: cov = 0, "
                    "a zależność pełna."),

        # ══════════════════════════════════════════════════════════════ MACIERZE ══
        Task(key="mac-v-rzad-a-istnienie-rozwiązania", domain="macierze",
             difficulty=4,
             title="Macierze: rząd mówi, czy rozwiązanie istnieje (V)",
             prompt=(
                 "Układ ma 3 równania i 3 niewiadome. Wyznacznik macierzy współczynników "
                 "wynosi 0, więc student ogłasza: „układ sprzeczny”. Kolega twierdzi, że układ "
                 "może mieć nieskończenie wiele rozwiązań. Kto ma rację i jak to rozstrzygnąć "
                 "bez rozwiązywania układu?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["rząd", "rzedu", "rząd", "rang"],
                 ["nieskończenie", "nieskonczenie", "nieskończon", "nieskonczon", "nieskończon"],
                 ["sprzeczn", "brak rozwiązań", "brak rozwiazan", "brak rozwiązania", "brak rozwiazania"],
                 ["dopisan", "dołącz", "dolacz", "rozszerzon", "uzupełnion", "uzupelnion"],
                 ["rz(a)", "rząd macierzy", "rząd macierzy", "porównaj rzędy", "porownaj rzedy",
                  "równa się rzędowi", "rowna sie rzedowi"],
             ]),
             solution=(
                 "Rację ma kolega: zerowy wyznacznik mówi tylko, że rozwiązanie nie jest "
                 "JEDNOZNACZNE, a nie że go nie ma. Rozstrzyga RZĄD macierzy A i RZĄD macierzy "
                 "ROZSZERZONEJ [A|b] (z DOPISANĄ kolumną wyrazów wolnych). Twierdzenie "
                 "Kroneckera–Capelliego: (1) jeśli rząd A < rząd [A|b], układ jest SPRZECZNY — "
                 "żadne rozwiązanie nie istnieje; (2) jeśli rzędy są RÓWNE i mniejszy od liczby "
                 "niewiadomych, rozwiązań jest NIESKOŃCZENIE wiele (n − r parametrów swobody); "
                 "(3) jeśli rząd równa się liczbie niewiadomych (tu 3), rozwiązanie jest "
                 "dokładnie jedno — ale to wyklucza zerowy wyznacznik, więc w tym zadaniu "
                 "zostają przypadki 1 i 2. Przykład na oba: równania x + y + z = 1, "
                 "2x + 2y + 2z = 2, 3x + 3y + 3z = 3 mają rząd 1 i rząd rozszerzonej też 1 — "
                 "nieskończenie wiele rozwiązań. Wystarczy zmienić trzeci wyraz wolny na 4: rząd "
                 "A = 1, rząd [A|b] = 2 — układ sprzeczny. Wniosek praktyczny: wyznacznik zero "
                 "to tylko sygnał „uważaj”, a nie diagnoza; przy macierzach niekwadratowych "
                 "wyznacznika w ogóle nie ma i rząd jest jedynym narzędziem."
             ),
             expect="Nie wiadomo bez rzędu: porównać rząd A i rząd [A|b]. Równe → nieskończenie "
                    "wiele; mniejszy → sprzeczny."),

        # ═══════════════════════════════════════════════════════════════════ C ══
        Task(key="c-v-scanf-i-niezainicjalizowana-zmienna", domain="c",
             difficulty=4,
             title="C: zmienna niezainicjalizowana wychodzi „przypadkiem” poprawna (V)",
             prompt=(
                 "Program czyta liczbę przez `scanf(\"%d\", &n)` i wypisuje `n`. Gdy użytkownik "
                 "wpisze tekst, program wypisuje jakąś liczbę — inną na różnych komputerach — "
                 "i działa dalej. Wersja z `-O2` wypisuje 0. Wyjaśnij, skąd bierze się liczba, "
                 "i jak to naprawić poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["wartość zwracan", "wartosc zwracan", "zwraca", "return", "wynik scanf"],
                 ["1", "jeden", "liczbę wczytanych", "liczbe wczytanych", "nie udało", "nie udalo"],
                 ["niezainicjalizowan", "niezainicjalizowan", "nie zainicjalizowan", "śmieci", "smieci",
                  "stos", "stosu"],
                 ["optymalizator", "optymalizacj", "undefinied", "undefined", "niezdefiniowan",
                  "niezdefiniowane zachowanie"],
                 # F0423: strażnik ze zwrotem (odczyt tylko po udanym przypisaniu)
                 # wystarcza — inicjalizacja to pas bezpieczeństwa, nie wymóg.
                 ["init", "= 0", "zeruj", "wyzeruj", "zainicjalizuj", "zainicjuj",
                  "strażnik", "straznik", "guard", "wcześniej zakończ", "wczesniej zakoncz",
                  "zwróć błąd", "zwroc blad", "nie czytaj", "nie odczytuj",
                  "tylko po udanym", "wyłącznie po udanej konwersji", "zdominowan"],
             ]),
             solution=(
                 "`scanf` nic nie wpisało, ale nikt nie sprawdził jego WYNIKU: funkcja ZWRACA "
                 "liczbę pomyślnie wczytanych pól i przy tekście zamiast liczby zwraca 0 — "
                 "a zmienna `n` zostaje NIEZAINICJALIZOWANA. Wypisuje więc to, co leżało na "
                 "STOSIE pod jej adresem: resztki po poprzednich wywołaniach, adresy, dowolne "
                 "ŚMIECI — stąd inna liczba na każdym komputerze. To NIEZDEFINIOWANE ZACHOWANIE, "
                 "a nie „losowa wartość”: kompilator z `-O2` może założyć, że zmienna została "
                 "przypisana, i „udowodnić”, że skoro ścieżka z `scanf` nie wykonała przypisania, "
                 "to… wypisać ZERO albo usunąć kod. Poprawka: sprawdzać wynik `scanf`, np. "
                 "`if (scanf(\"%d\", &n) != 1) { /* obsłuż błąd */ }` — dokładnie JEDEN wczytany "
                 "element oznacza sukces — i nie czytać `n` na ścieżce błędu (STRAŻNIK ze "
                 "zwrotem). Taki strażnik WYSTARCZA: inicjalizacja (`int n = 0;`, ZEROWANIE "
                 "przy deklaracji) to dodatkowy pas bezpieczeństwa, konieczny tylko gdyby "
                 "jakaś ścieżka czytała zmienną mimo nieudanego wczytania. Sama inicjalizacja "
                 "bez sprawdzenia wyniku ukrywa błąd. Liczy się zasada: każdy odczyt musi być "
                 "ZDOMINOWANY udanym przypisaniem. "
                 "Uwaga na `%d` przy zbyt dużej liczbie: przepełnienie też jest niezdefiniowane, "
                 "więc do wczytywania liczb od użytkownika lepiej użyć `fgets` + `strtol` "
                 "z kontrolą zakresu."
             ),
             expect="scanf zwraca liczbę wczytanych pól (0 przy tekście); zmienna zostaje ze "
                    "śmieciami ze stosu — sprawdzać wynik i inicjalizować."),

        # ═════════════════════════════════════════════════════════════════ C++ ══
        Task(key="cpp-v-kolejnosc-inicjalizacji-pol", domain="cpp",
             difficulty=4,
             title="C++: lista inicjalizacyjna w złej kolejności (V)",
             prompt=(
                 "Konstruktor wygląda tak:\n\n"
                 "```cpp\n"
                 "class Bufor {\n"
                 "    int pojemnosc_;\n"
                 "    std::vector<int> dane_;\n"
                 "public:\n"
                 "    Bufor(int n) : pojemnosc_(n), dane_(pojemnosc_) {}\n"
                 "};\n"
                 "```\n\n"
                 "Kompilator ostrzega o kolejności, ale kod się kompiluje i wektor ma losowy "
                 "rozmiar. Wyjaśnij mechanizm."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["kolejność", "kolejnosc", "kolejności", "kolejnosci"],
                 ["deklaracj", "deklaracji", "zadeklarowan", "w klasie", "w definicji"],
                 ["lista inicjalizacyjna", "listy inicjalizacyjnej", "inicjalizacyjn", "ini"],
                 ["niezainicjalizowan", "niezainicjalizowan", "śmieci", "smieci", "nieokreślon",
                  "nieokreslon", "przed"],
                 ["-wreorder", "wreorder", "reorder", "ostrzeżen", "ostrzezen"],
             ]),
             solution=(
                 "Pola są inicjalizowane w KOLEJNOŚCI DEKLARACJI w klasie, a nie w kolejności "
                 "zapisu na LIŚCIE INICJALIZACYJNEJ (inicjalizacyjn ini inicjalizacja zawsze po "
                 "deklaracji). Najpierw trzeba przeczytać KOD JAK NAPISANO: przy tej deklaracji "
                 "(`pojemnosc_` zadeklarowana PRZED `dane_`) kolejność jest POPRAWNA i żadne "
                 "ostrzeżenie nie dotyczy tego kodu — losowy rozmiar musiałby pochodzić z INNEJ "
                 "klasy, w której kolejność deklaracji i lista inicjalizacyjna się rozmijają. "
                 "Wariant błędny to:\n"
                 "  std::vector<int> dane_;\n  int pojemnosc_;\n"
                 "i wtedy `dane_(pojemnosc_)` czyta NIEZAINICJALIZOWANĄ składową — wartość jest "
                 "nieokreślona (ŚMIECI, PRZED gotowością), a wektor dostaje losowy rozmiar. "
                 "Rozwiązanie: ustawić pola w kolejności ich DEKLARACJI (albo zmienić kolejność "
                 "deklaracji tak, by zależała tylko od pól już gotowych) i włączyć OSTRZEŻENIE "
                 "`-Wreorder` (wskazuje tę rozbieżność REORDER). Zasada ogólna: na liście "
                 "inicjalizacyjnej wolno używać wyłącznie pól już zainicjalizowanych — czyli "
                 "tych zadeklarowanych wcześniej. Warto też używać inicjalizacji w miejscu "
                 "deklaracji (`int pojemnosc_ = 0;`) i czytać ostrzeżenia jako błędy "
                 "(`-Werror=reorder`)."
             ),
             expect="Pola inicjalizują się w kolejności deklaracji, nie listy; użycie "
                    "niezainicjalizowanego pola daje śmieci — -Wreorder."),

        # ══════════════════════════════════════════════════════════════ PYTHON ══
        Task(key="py-v-domyslny-argument-a-rekurencja", domain="python",
             difficulty=4,
             title="Python: akumulator jako argument domyślny w rekurencji (V)",
             prompt=(
                 "Funkcja rekurencyjna zbiera wyniki do listy przekazywanej jako argument z "
                 "wartością domyślną `[]`. Wersja, w której każdy poziom liczy wynik od nowa "
                 "przez złączenie, działa poprawnie. Po zmianie na dopisywanie elementu do "
                 "przekazanej listy i podawanie jej dalej kolejne uruchomienia zwracają dłuższe "
                 "wyniki, a różnica narasta. Wyjaśnij, co dokładnie spowodowała ta zmiana "
                 "i jak zapisać to poprawnie."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["mutable", "mutowaln", "współdzielon", "wspoldzielon", "jedna lista", "ten sam obiekt",
                  "ta sama lista"],
                 ["przy definicji", "w momencie definicji", "definicji funkcji", "dokładnie jeden",
                  "dokladnie jeden"],
                 ["append", "mutacj", "modyfikuj", "zmienia w miejscu", "w miejscu"],
                 ["nową listę", "nowa liste", "nowej listy", "kopia", "kopi", "nie mutuj"],
                 ["none", "niemutowaln", "niezmienn"],
             ]),
             solution=(
                 "Zmiana `acc + [x[0]]` na `acc.append(...)` zamieniła utworzenie NOWEJ LISTY na "
                 "MUTACJĘ istniejącej. Argument domyślny jest liczony JEDEN RAZ — w momencie "
                 "DEFINICJI funkcji — więc `[]` z nagłówka to jeden obiekt `list`, współdzielony "
                 "przez wszystkie wywołania bez podanego argumentu. `acc + [...]` tworzył NOWĄ "
                 "LISTĘ (operator + nie zmienia operandów), więc każdy poziom rekurencji "
                 "pracował na własnej kopii i oryginał zostawał pusty. `acc.append(...)` "
                 "MODYFIKUJE w miejscu (wpisuje element do TEJ SAMEJ LISTY), a ta lista jest "
                 "współdzielona między wywołaniami i między kolejnymi uruchomieniami funkcji — "
                 "stąd „coraz dłuższe listy”: każdy kolejny wynik zawiera wszystko, co zebrano "
                 "wcześniej, plus nowe elementy. To ta sama pułapka co `def f(x, acc=[])` w "
                 "każdym innym kontekście, tylko trudniejsza do zauważenia, bo w wersji z `+` "
                 "nikt jej nie widzi. Poprawki: (1) `def zbierz(x, acc=None)` i `if acc is None: "
                 "acc = []` w środku — NONE jako znacznik „nie podano”; (2) nie używać "
                 "akumulatora w ogóle: `return [x[0]] + zbierz(x[1:])` lub pętla. Zasada: "
                 "argument domyślny musi być NIEZMIENNY (None, 0, ""), a mutowalne obiekty "
                 "tworzy się w środku funkcji."
             ),
             expect="Domyślna lista tworzona raz przy definicji; append mutuje ją w miejscu. "
                    "Użyć None i utworzyć listę w środku."),

        # ════════════════════════════════════════════════════════════ POSTGRESQL ══
        Task(key="postgres-v-read-committed-i-niepowtarzalny-odczyt", domain="postgres",
             difficulty=4,
             title="PostgreSQL: ten sam SELECT dwa razy daje różne sumy (V)",
             prompt=(
                 "Transakcja czyta sumę sald, potem coś liczy przez kilka sekund i czyta sumę "
                 "ponownie — wynik jest inny. Poziom izolacji to READ COMMITTED (domyślny), "
                 "a aplikacja nie robi żadnych zapisów. Zespół twierdzi, że „transakcja powinna "
                 "widzieć spójny stan”. Wyjaśnij, co gwarantuje ten poziom i co zrobić, "
                 "żeby sumy były zgodne."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["zatwierdzon", "zatwierdzon", "commit", "zacommitowan"],
                 ["każde polecenie", "kazde polecenie", "każdego polecenia", "kazdego polecenia",
                  "statement", "nowy snapshot", "nową migawk", "nowa migawk"],
                 ["repeatable read", "powtarzaln", "snapshot", "migawk", "serializable"],
                 ["niepowtarzaln", "niepowtarzaln", "phantom", "fant"],
                 ["blokad", "lock", "for share", "emulacj", "poziom izolacji"],
             ]),
             solution=(
                 "READ COMMITTED pokazuje zatwierdzone dane z nowej migawki dla każdego "
                 "polecenia. Zatwierdzone zmiany między SELECT-ami mogą powodować "
                 "niepowtarzalny odczyt i fantomy. REPEATABLE READ zapewnia transakcji "
                 "stały snapshot, więc w tym scenariuszu dwie sumy są zgodne; przy "
                 "SERIALIZABLE należy być gotowym ponowić transakcję po błędzie. "
                 "Inną możliwością jest jedno zapytanie albo odpowiednia blokada tabeli "
                 "SHARE przed pierwszym odczytem, kosztem współbieżności. Same blokady "
                 "wierszy SELECT FOR SHARE nie chronią przed nowymi wierszami i nie "
                 "zapewniają stałej sumy bez dodatkowych założeń."
             ),
             expect="READ COMMITTED daje nowy snapshot na każde polecenie; stały snapshot zapewnia REPEATABLE READ. Blokady wierszy nie wykluczają nowych wierszy."),

        # ═════════════════════════════════════════════════ ENTITY FRAMEWORK ══
        Task(key="ef-v-include-i-filtrowanie-nawigacji", domain="entityframework",
             difficulty=4, tags=["statyczna"],
             title="EF Core: Include z filtrem daje niepełne dane (V)",
             prompt=(
                 "Zapytanie:\n\n"
                 "```csharp\n"
                 "var wynik = db.Zamowienia\n"
                 "    .Include(z => z.Pozycje.Where(p => p.Aktywna))\n"
                 "    .ToList();\n"
                 "```\n\n"
                 # F0407: filtrowane Include WPROWADZIŁO dopiero EF Core 5 (w 3.x brak
                 # wsparcia); w nowszych wynik zależy od trackera (fixup / loaded).
                 "Kod nie kompiluje się z tym Where w wersji 3, a w nowszych kompiluje się "
                 "i zwraca mniej danych niż oczekiwano, choć filtr wygląda na poprawny. "
                 "Wyjaśnij oba zachowania i podaj właściwe rozwiązanie."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["filtrowan", "filtrowane include", "filtered include", "where w include"],
                 ["wprowadził", "wprowadzil", "wprowadzone w 5", "od wersji 5",
                  "dopiero 5", "dopiero w 5", "wersja 5 wprowadza", "nowość w wersji 5",
                  "ef core 5 wspiera", "3.x", "wersji 3", "starsze nie"],
                 ["projekcj", "select", "dto"],
                 ["całej kolekcji", "calej kolekcji", "całą kolekcj", "cala kolekcj",
                  "wszystkie pozycje"],
                 ["asnotracking", "splitquery", "podzapytanie", "osobne zapytanie", "dwa zapytania"],
             ]),
             solution=(
                 "Są dwie rzeczy naraz. Filtrowane Include (`Where` w `Include`) WPROWADZIŁO "
                 "dopiero EF Core 5 — w 3.x i starszych `Include` przyjmował tylko proste "
                 "wyrażenie nawigacji, więc filtr się nie kompilował (brak wsparcia, nie wina "
                 "składni). Nowsze wersje filtr tłumaczą, ale wynik zależy od TRACKERA: filtr "
                 "działa na poziomie ładowania CAŁEJ KOLEKCJI — jeśli ta sama encja jest już "
                 "śledzona (np. wcześniej pobrana), fixup może dołożyć niepasujące śledzone "
                 "wiersze albo uznać nawigację za załadowaną i pominąć doładowanie; stąd dane "
                 "inne niż oczekiwane. Właściwe rozwiązanie: PROJEKCJA do DTO (`Select` "
                 "z anonimowym typem) — filtr siedzi w SQL i nie zależy od stanu kontekstu. "
                 "Gdy projekcja jest niemożliwa, filtrowane Include świadomie "
                 "(z `AsNoTracking()` i `AsSplitQuery()` przy wielu kolekcjach) i nie łączyć "
                 "tego z wcześniej śledzonymi encjami. Reguła: Include służy do ładowania "
                 "CAŁYCH relacji, a filtrowanie danych to zadanie projekcji."
             ),
             expect="Filtrowane Include WPROWADZIŁO EF Core 5 (w 3.x brak); wynik zależy od "
                    "trackera; właściwie projekcja Select do DTO."),

        # ═════════════════════════════════════════════════════════ WNIOSKOWANIE ══
        Task(key="wniosk-v-z-falszu-wynika-wszystko", domain="wnioskowanie",
             difficulty=4,
             title="Wnioskowanie: z fałszywego założenia wynika każde zdanie (V)",
             prompt=(
                 "Ktoś dowodzi: „Jeśli 2 + 2 = 5, to jestem królem”. Słuchacz oburza się, że to "
                 "bezsens. Wyjaśnij, dlaczego w logice klasycznej to zdanie jest PRAWDZIWE, "
                 "i jak to pogodzić z tym, że nie mówi nic użytecznego."
             ),
             max_tokens=900,
             evaluator=must_have([
                 ["implikacj", "implikacja", "implikacji"],
                 ["fałsz", "falsz", "fałszyw"],
                 ["prawdziw", "prawda"],
                 ["pusty", "vacuously", "w sposób próżny", "z definicji"],
                 ["tabel", "wartości logiczn", "wartosci logiczn", "0 → 1", "0 → 0", "fałsz →"],
             ]),
             solution=(
                 "W logice klasycznej IMPLIKACJA „p → q” jest fałszywa tylko w jednym przypadku: "
                 "gdy poprzednik jest PRAWDZIWY, a następnik FAŁSZYWY. Skoro „2 + 2 = 5” jest "
                 "FAŁSZEM, implikacja jest PRAWDZIWA niezależnie od tego, co stoi po prawej — "
                 "tak mówi TABELA WARTOŚCI logicznych, gdzie wiersz „fałsz → fałsz” daje "
                 "prawdę i „fałsz → prawda” też daje prawdę. Taką prawdę nazywa się PUSTĄ "
                 "(vacuously true): zdanie jest prawdziwe Z DEFINICJI, bo nie ma sytuacji, w "
                 "której mogłoby zawieść. To nie jest sztuczka — bez tej konwencji reguła "
                 "odrywania i cała matematyka przestałyby działać (np. twierdzenia o liczbach, "
                 "które nie istnieją, są prawdziwe w ten sposób). Praktyczna różnica: zdanie "
                 "jest prawdziwe jako implikacja, ale BEZUŻYTECZNE jako informacja — nic nie "
                 "mówi o świecie, bo jego założenie nigdy nie zachodzi. W sporze codziennym "
                 "ludzie używają implikacji w sensie przyczynowym („jeśli A, to Z POWODU A”), a "
                 "logika operuje tylko na prawdziwości — stąd nieporozumienie. Wniosek: z "
                 "FAŁSZYWEGO założenia wynika wszystko, więc dowód oparty na fałszywym "
                 "poprzedniku niczego nie dowodzi, choć formalnie jest poprawny."
             ),
             expect="Implikacja z fałszywym poprzednikiem jest zawsze prawdziwa (pusta prawda) — "
                    "tabela wartości, wiersze 0→0 i 0→1."),

        # ════════════════════════════════════════════════════════════════ BŁĘDY ══
        Task(key="bledy-v-zegar-monotoniczny-i-logi", domain="bledy",
             difficulty=4,
             title="Błędy: log z ujemnym czasem i zagubiona przyczyna (V)",
             prompt=(
                 "W logu zdarzeń jeden wpis ma czas wcześniejszy niż poprzedni, a inny różnicę "
                 "–3600 sekund. Aplikacja liczy czasy przez zegar systemowy, a serwery "
                 "synchronizują się przez NTP. Po awarii nie da się odtworzyć kolejności zdarzeń. "
                 "Wyjaśnij przyczynę i co zmienić, żeby kolejność była zawsze odtwarzalna."
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["przestaw", "przeskok", "korekt", "odchylen", "odchylenie"],
                 ["monotoniczn", "monotoniczn", "monotonic", "clock_gettime", "monotonic clock"],
                 ["zegar ścienny", "zegara ściennego", "zegarze ściennym", "wall clock", "wall-clock"],
                 ["uporządk", "uporzadk", "sekwencj", "licznik", "lamport"],
                 ["epoch", "nanosekund", "instant", "identyfikator zdarzenia", "numer"],
             ]),
             solution=(
                 "Wina leży w użyciu ZEGARA ŚCIENNEGO (systemowego) do pomiaru kolejności i "
                 "odstępów. Ten zegar nie jest monotoniczny: NTP może go PRZESTAWIĆ w obie "
                 "strony, żeby zsynchronizować serwer z czasem odniesienia, a przy dużym "
                 "odchyleniu robi to skokiem. Stąd ujemna różnica i wpisy „z przyszłości” — "
                 "czas się cofnął, a log tego nie wie. Do mierzenia upływu czasu i kolejności "
                 "służy ZEGAR MONOTONICZNY (`clock_gettime(CLOCK_MONOTONIC)` w C, `time."
                 "monotonic()` / `time.monotonic_ns()` w Pythonie, `System.nanoTime` w Javie): "
                 "jego wartości nigdy nie maleją i nie podlegają KOREKCIE NTP, więc różnice są "
                 "zawsze nieujemne. Ma jednak wadę: nie da się go porównać MIĘDZY maszynami ani "
                 "przeliczyć na datę. Dlatego potrzebne są oba elementy: (1) do KOLEJNOŚCI "
                 "własny LICZNIK (sekwencja) albo znacznik logiczny (Lamport), a do odstępów "
                 "zegar MONOTONICZNY; (2) do daty w logu zegar ścienny, ale traktowany tylko "
                 "jako informacja, niektórzy zapisują oba znaczniki (wall + monotonic + epoch "
                 "procesu). Jeśli kolejność ma być globalna, użyć identyfikatora zdarzenia z "
                 "SEKWENCJĄ i nazwą węzła, a nie porównywać czasów. Reguła: zegar ścienny mówi, "
                 "KIEDY to się stało; zegar monotoniczny mówi, JAK DŁUGO trwało; kolejność "
                 "zapewnia licznik i porządek w logu, nie zegar."
             ),
             expect="NTP przestawia zegar ścienny; do odstępów i kolejności zegar monotoniczny "
                    "plus licznik/sekwencja."),

        # ═════════════════════════════════════════════════════════════ ANOMALIE ══
        Task(key="anom-v-dane-przeliczone-wstecz", domain="anomalie",
             difficulty=4,
             title="Anomalie: dane przeliczane wstecz fałszują wykrywanie (V)",
             prompt=(
                 "Detektor anomalii działa na szeregu godzinowym pobieranym z hurtowni. Po "
                 "każdym przeliczeniu raportów hurtownia nadpisuje CAŁĄ historię skorygowanymi "
                 "wartościami (backfill). Detektor zgłasza dużo fałszywych alarmów w okolicach "
                 "granicy dnia i po każdym przeliczeniu. Model się nie zmienia. Co jest źle?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["uzupełnien", "uzupelnien", "przelicz", "nadpis"],
                 ["wersj", "migawk", "snapshot", "as-of", "jaka wersja"],
                 ["porównuj", "porownuj", "porównanie", "porownanie", "do poprzedni", "do poprzedni"],
                 ["przy granicy", "na granicy", "Granicy DNIA", "granicy dnia", "stref czasow"],
                 ["niezmienn", "niezmien", "zamro", "punkt odniesienia", "punkt odniesienia",
                  "stabiln"],
             ]),
             solution=(
                 "Detektor porównuje kolejne punkty szeregu, ale szereg się ZMIENIA pod nim — "
                 "HURTOWNIA NADPISUJE historię (backfill), więc „poprzednia wartość” jest inna "
                 "niż ta, którą detektor widział ostatnio. Przy każdym przeliczeniu raportów "
                 "powstaje sztuczny skok dokładnie tam, gdzie dane uzupełniono, a przy GRANICY "
                 "DNIA dane są najbardziej niekompletne (spóźnione zdarzenia, strefy czasowe, "
                 "ostatnie godziny), więc korekty są największe. Model jest bez winy — zmienia "
                 "się to, na czym pracuje. Poprawki wymagają myślenia o WERSJACH danych: "
                 "(1) zapisywać wraz z każdym punktem WERSJĘ (identyfikator przeliczenia, "
                 "znacznik zapisu, epoch) i liczyć anomalię między punktami z TEJ SAMEJ wersji; "
                 "(2) trzymać punkt ODNIESIENIA zamrożony — model powinien porównywać do "
                 "NIEWZGLĘDNIEJ historii, a BACKFILL nie może zmieniać danych użytych do "
                 "porównania; (3) wykrywać, że dana przyszła, a nie że się zmieniła — czyli "
                 "anomalia to zdarzenie w strumieniu, nie różnica między dwoma odczytami "
                 "hurtowni; (4) w razie potrzeby liczyć na MIGAWCE (snapshot) i porównywać "
                 "poziomy, a nie kolejne punkty. Wniosek ogólny: detektor wymaga STABILNEGO "
                 "punktu odniesienia; dane, które się przeliczają przy każdym raporcie, nadają "
                 "się do analizy, ale nie do porównań „poprzednio/teraz”."
             ),
             expect="Hurtownia nadpisuje historię; detektor musi być wersjowany/as-of i mieć "
                    "zamrożony punkt odniesienia, nie porównywać zmiennych punktów."),

        # ═══════════════════════════════════════════════════════════════ WZORCE ══
        Task(key="wzorce-v-fabryka-i-wspoldzielony-singleton", domain="wzorce",
             difficulty=4,
             title="Wzorce: fabryka zwraca ten sam obiekt pod dwoma nazwami (V)",
             prompt=(
                 "Aplikacja ma fabrykę tworzącą „nowe” połączenia do bazy według nazwy. Testy "
                 "przechodzą, ale na produkcji dwie różne nazwy obsługują tę samą sesję: "
                 "zamknięcie jednego połączenia psuje drugie, a transakcje zaczynają się "
                 "przeplatać. Fabryka korzysta z rejestru instancji (cache) zamiast tworzyć "
                 "obiekty. Co poszło nie tak i jak naprawić to w obu miejscach?"
             ),
             max_tokens=950,
             evaluator=must_have([
                 ["współdziel", "wspoldziel", "ten sam obiekt", "ta sama instancj", "jedna instancj",
                  "jednego obiektu"],
                 ["stan", "stanów", "stanu", "wspólny stan", "wspolny stan", "mutowaln"],
                 ["zakres", "scope", "per-request", "na żądanie", "na zadanie", "cykl życia",
                  "cykl zycia"],
                 ["kontrakt", "umow", "umowę", "gwarancj", "zakłada", "dokumentacj"],
                 ["nowe", "śwież", "swiez", "tworzy", "utwórz", "utworz"],
             ]),
             solution=(
                 "Fabryka obiecała w nazwie tworzenie NOWYCH obiektów, a zwraca WSPÓŁDZIELONE "
                 "instancje z rejestru (cache). Dwie nazwy wskazują TEN SAM OBIEKT, więc "
                 "zamknięcie połączenia przez pierwszego klienta psuje drugiego, a transakcje "
                 "przeplatają się, bo oba „połączenia” to jedna sesja ze WSPÓLNYM STANEM. To "
                 "złamanie KONTRAKTU fabryki: jeśli metoda nazywa się `UtwórzPołączenie`, "
                 "wołający ma prawo ZAKŁADAĆ, że dostaje świeży obiekt, który może zamknąć. "
                 "Testy nie wykryły problemu, bo działały sekwencyjnie i każdy zamykał wszystko "
                 "na końcu — współdzielenie nie miało jak zaboleć. Dwa poziomy naprawy: "
                 "(1) fabryka powinna respektować kontrakt i tworzyć NOWY obiekt (albo jawnie "
                 "zwracać z puli z jasną umową, że obiekt trzeba oddać, nie zamykać); "
                 "(2) cykl życia obiektów zależnych powinien być związany z ZAKRESEM (SCOPE) — "
                 "w aplikacjach webowych połączenie żyje tyle co ŻĄDANIE, nie tyle co proces. "
                 "Wzorzec „singleton w rejestrze” jest poprawny wyłącznie dla obiektów "
                 "NIEMUTOWALNYCH albo takich, które naprawdę mają być wspólne (konfiguracja, "
                 "logger, klient HTTP bez stanu). Reguła: wspólny obiekt i wspólny STAN to dwie "
                 "różne decyzje; jeśli obiekt ma stan (sesja, transakcja, bufor), nie wolno go "
                 "współdzielić przez przypadek."
             ),
             expect="Fabryka złamała kontrakt: współdzieli instancję i stan. Tworzyć nowe obiekty "
                    "lub wiązać cykl życia z zakresem."),

        # ═══════════════════════════════════════════════════════ PROBABILISTYKA ══
        Task(key="prob-v-wariancja-sumy-i-korelacja", domain="probabilistyka",
             difficulty=4,
             title="Probabilistyka: wariancja sumy to nie suma wariancji (V)",
             prompt=(
                 "Dwie zmienne mają wariancję 4 i 9. Student twierdzi, że wariancja ich sumy "
                 "wynosi 13. Kolega mówi, że może być 1, a może 25. Kto ma rację i co to mówi "
                 "o ryzyku portfela dwóch aktywów?"
             ),
             max_tokens=950,
             evaluator=_wariancja_sumy,
             solution=(
                 "Rację ma kolega: Var(X+Y) = 4 + 9 + 2·Cov(X,Y) = 13 + 12ρ, ponieważ "
                 "odchylenia standardowe wynoszą 2 i 3, a ρ jest korelacją. Wariancja wynosi 13 "
                 "tylko przy zerowej kowariancji; niezależność to warunek wystarczający, nie konieczny. "
                 "Zakres to od 1 do 25: dla ρ = −1 wariancja wynosi 1, a dla ρ = 1 wynosi 25. "
                 "Niższa korelacja obniża ryzyko względem pełnej korelacji dodatniej nawet wtedy, "
                 "gdy jest dodatnia: dla ρ = 0,5 wariancja wynosi 19. Przy korelacji ujemnej "
                 "wariancja spada poniżej sumy wariancji składników."
             ),
             expect="Var(X+Y) = 13 + 12ρ, czyli 13 tylko przy zerowej kowariancji. Zakres: [1, 25]. "
                    "Niższa korelacja obniża ryzyko względem ρ = 1."),
    ]
    register(zadania)
