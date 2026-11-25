"""Etap 28 — partia 8: H/V/U do 4/4/4 (json, llm, logo, rest, typescript, vbnet, winforms).

Zasady (wyuczone na partiach 1–7):
  * grupa `must_have` to FRAZA-KONKLUZJA, nigdy słowo z promptu,
  * H = 4 grupy, V = 5, U = 6,
  * wynik liczbowy NIE MOŻE być w prompcie (jeśli jest — oceniamy kroki, nie liczbę),
  * `solution` musi trafiać we WSZYSTKIE grupy dosłownie (uwaga na odmianę!),
  * prompt pyta o relację/wynik, nigdy o nazwę pojęcia, które jest w grupach.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have, reject_specific_claim


def _octagon(text: str) -> tuple[float, str]:
    """logo-h-wielokat-wewnetrzny (F0454): kod + KOMENTARZ z poprawnym skrętem.

    135° to kąt wewnętrzny, 45° to skręt żółwia (rt albo lt). Literał 45 z kodu
    nie liczy się jako komentarz; komentarz głoszący skręt 135° tnie wynik ×0,5.
    """
    import re as _re

    low = (text or "").lower()
    if len(low.strip()) < 3:
        return 0.0, "pusta odpowiedź"
    score = 0.0
    if "to osmiokat" in low:
        score += 0.2
    if "repeat 8" in low or "8 [" in low:
        score += 0.2
    if _re.search(r"\b(rt|right|lt|left)\s+45\b", low):
        score += 0.2
    if "fd :bok" in low or "forward :bok" in low:
        score += 0.2
    _kom = " ".join(_ln.split(";", 1)[1] for _ln in low.splitlines() if ";" in _ln)
    _zly = bool(_re.search(
        r"(skrę\w*|skre\w*|obró\w*|obro\w*|turn)(\s+\w+){0,2}\s*"
        r"(o\s+|to\s+|wynosi\s+|jest\s+|=)?\s*135\b", _kom))
    if _zly:
        return round(score * 0.5, 2), "komentarz głosi skręt 135° (KARA×0,5)"
    _kom_ok = ("45" in _kom and (
        any(_c in _kom for _c in ("skrę", "skre", "obró", "obro", "turn", "żółw", "zolw"))
        or _re.search(r"\brt\b|\blt\b", _kom)))
    if _kom_ok:
        score += 0.2
    return round(score, 2), f"kod={score - (0.2 if _kom_ok else 0):.1f} | komentarz={'ok' if _kom_ok else 'NIE'}"


def fill() -> None:
    zadania = [

        # ═══════════════════════════════════════════════════════════════ JSON ══
        Task(key="json-h-pointer", domain="json", difficulty=3, tags=["edge", "statyczna"],
             title="JSON Pointer i escapowanie",
             prompt=(
                 "Wskaż, co zwróci odwołanie do dokumentu `{\"a/b\": 1, \"m~n\": 2, \"c\": {\"d\": 3}}` "
                 "ścieżką prowadzącą do klucza zawierającego ukośnik, a potem do klucza z tyldą. "
                 "Wyjaśnij regułę zapisu i powiedz, czego NIE wolno pomylić z tą notacją."
             ),
             max_tokens=550,
             evaluator=must_have([
                 ["a~1b", "~1", "escape"],
                 ["~0", "~0n", "tyld"],
                 ["odwrotna kolejno", "najpierw ~1", "~1 przed ~0", "kolejność"],
                 ["jsonpath", "xpath", "kropk"],
             ]),
             solution=(
                 "Klucz zawierający ukośnik zapisujemy z escapowaniem: `a/b` → `a~1b`, więc "
                 "wskaźnik `/a~1b` zwraca 1. Tyldę escapuje się jako `~0` (klucz `m~n` → `m~0n`, "
                 "wskaźnik `/m~0n` zwraca 2). Kolejność ma znaczenie: NAJPIERW zamieniamy `~` na "
                 "`~0`, a potem `/` na `~1`, bo odwrotna kolejność zepsułaby wynik. Tego zapisu "
                 "nie wolno mylić z JSONPath ani XPath — Pointer jest zwykłą ścieżką z ukośnikami, "
                 "bez kropkowej notacji i bez filtrów."
             ),
             expect="~1 dla ukośnika, ~0 dla tyldy, najpierw ~0 potem ~1; to nie JSONPath."),

        Task(key="json-v-merge-patch-null", domain="json", difficulty=4,
             title="Merge Patch: null, rekurencja i tablice",
             prompt=(
                 "Dokument docelowy: `{\"a\": {\"x\": 1, \"y\": 2}, \"b\": [1, 2]}`. Łatka: "
                 "`{\"a\": {\"x\": null}, \"b\": [3], \"c\": 5}`. Opisz krok po kroku, jak zmieni się "
                 "dokument, i wyjaśnij, dlaczego łatka NIE realizuje wszystkich oczekiwań intuicji."
             ),
             max_tokens=650,
             # F0481: „null usuwa" tylko jako wartość POLA w obiekcie łatki —
             # null na ROOT zastępuje cały dokument, a w tablicy-podmianie
             # zostaje zwykłym elementem.
             evaluator=reject_specific_claim(must_have([
                 ["rekurencyjnie", "łączy", "zagnieżdż"],
                 ["y\": 2", "y\":2", "\"y\"", "y pozostaje", "y zostaje"],
                 ["tablic", "array jest warto", "całkowicie zast", "zastępowan"],
                 ["c\": 5", "\"c\"", "nowy klucz"],
                 ["null usuwa", "usunięcie klucza", "usuwa klucz"],
                 ["root", "korzeń", "korzen", "cały dokument", "caly dokument",
                  "zostaje elementem", "elementem tablicy", "w tablicy"],
             ]), ["null nigdy", "null zawsze usuwa", "zawsze usuniecie",
                   "zawsze usunięcie", "kazdy null usuwa", "każdy null usuwa"]),
             solution=(
                 "Patch przetwarzamy REKURENCYJNIE, klucz po kluczu. Dla `a` zagnieżdżony obiekt "
                 "łączy się z istniejącym: `x` ustawione na null, więc klucz `x` znika, a `y` "
                 "pozostaje równe 2. Dla `b` łatka podaje tablicę, a tablica jest wartością "
                 "atomową — cały array zostaje więc całkowicie zastąpiony przez `[3]`. Klucz `c` "
                 "nie istniał, więc powstaje nowy klucz `c: 5`. Zakres reguły: null usuwa klucz "
                 "tylko jako wartość POLA w obiekcie łatki. Dwa wyjątki: null na ROOT zastępuje "
                 "CAŁY DOKUMENT (nie usuwa wszystkiego po kolei), a null wewnątrz tablicy "
                 "będącej podmienianą wartością ZOSTAJE ELEMENTEM tej tablicy."
             ),
             expect="Rekurencyjne łączenie, null usuwa klucz, tablica jest zastępowana w całości."),

        Task(key="json-u-jsonl-stream", domain="json", difficulty=5,
             title="JSON Lines: walidacja i częściowe parsowanie",
             prompt=(
                 "Plik ma 10 mln linii w formacie JSON Lines. Linia 5 000 000 jest ucięta w połowie "
                 "obiektu, a linia 7 000 001 zawiera tabulator w środku napisu. Zaproponuj "
                 "przetwarzanie strumieniowe, które nie wczyta pliku do pamięci i wskaże problemy."
             ),
             max_tokens=1250,
             evaluator=must_have([
                 ["iteracji linii", "linia po linii", "streaming", "strumieniow"],
                 ["try/except", "json.loads", "jsondecodeerror", "parsowan"],
                 ["pomij", "zapis do pliku błęd", "log"],
                 ["numer linii", "index", "licznik"],
                 ["json lines", "jsonl", "jeden obiekt na lini"],
                 ["newline", "\\n", "splitlines", "znak końca linii"],
             ]),
             solution=(
                 "Przetwarzanie idzie w ITERACJI LINII po jednej (streaming, np. `for line in fh`), "
                 "a każdą linię parsujemy pojedynczo w `try/except json.JSONDecodeError`. Błąd nie "
                 "przerywa pracy: linię POMIJAMY i zapisujemy do pliku błędów razem z jej NUMEREM "
                 "(licznik). Format JSON Lines wymaga, by jeden obiekt zajmował dokładnie jedną "
                 "linię, więc tabulator w środku napisu jest legalny tylko jako escape `\\t` — surowy "
                 "tabulator trzeba wykryć. Ucięcie w połowie obiektu złapie parser; różnicę "
                 "zrobi też rozbijanie po `newline` (splitlines), nie po spacji."
             ),
             expect="Iteracja linii, try/except na JSONDecodeError, pomijanie + numer linii."),

        # ════════════════════════════════════════════════════════════════ LLM ══
        Task(key="llm-h-rozgrzewka-prefill", domain="llm", difficulty=3, tags=["edge", "statyczna"],
             title="Prefill, dekodowanie i wąskie gardło pamięci",
             prompt=(
                 "Zapytanie ma 4000 tokenów wejścia i 500 tokenów wyjścia. Wyjaśnij, dlaczego czas "
                 "odpowiedzi nie rośnie liniowo z długością wejścia tak samo jak z długością wyjścia, "
                 "i wskaż, co ogranicza przepustowość na karcie z małą pamięcią."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["prefill", "faza wstępn", "przetwarzanie promptu"],
                 ["równolegl", "równoległ", "parallel", "jednym przebiegu"],
                 ["dekodowan", "generacj", "token po tokenie", "autoregres"],
                 ["przepustowosc pamieci", "memory bandwidth", "waskim gardlem"],
                 ["kv cache", "pamięć cache", "rozmiar batcha", "batch"],
             ]),
             solution=(
                 "Wejście liczy się w fazie PREFILL: wszystkie 4000 tokenów przetwarzane są "
                 "RÓWNOLEGLE w jednym przebiegu macierzowym, więc koszt jest duży, ale liczony raz. "
                 "Wyjście powstaje w DEKODOWANIU: 500 osobnych kroków, każdy zależny od "
                 "poprzedniego, więc czas rośnie liniowo z liczbą tokenów i to jest wolniejsza faza. "
                 "Przy małej pamięci wąskim gardłem jest PRZEPUSTOWOŚĆ PAMIĘCI — każdy krok musi "
                 "wczytać wagi i KV CACHE, a nie moc obliczeniowa. Dlatego większy batch podnosi "
                 "wykorzystanie karty, dopóki pamięć pozwala."
             ),
             expect="Prefill równoległy vs dekodowanie sekwencyjne; wąskie gardło = bandwidth."),

        Task(key="llm-v-tool-calling", domain="llm", difficulty=4,
             title="Function calling: kiedy model zawodzi",
             prompt=(
                 "Asystent ma wybierać między dwoma narzędziami: wyszukiwaniem w bazie wiedzy i "
                 "kalkulatorem. W 30% przypadków wybiera złe narzędzie, choć opisy są poprawne. "
                 "Podaj diagnozę i trzy środki zaradcze, w tym jeden dotyczący samego wyboru narzędzia."
             ),
             max_tokens=650,
             evaluator=must_have([
                 ["opis narzędzi", "description", "opis funkcji", "schemat parametr"],
                 ["kilka narzędzi", "za dużo narzędzi", "liczba narzędzi", "zawęzi", "ogranicz"],
                 ["walidacj", "schema", "json schema", "sprawdza argument"],
                 ["fallback", "odmow", "eskalacj", "pytanie do użytkownika", "dopyt"],
                 ["rutowani", "router", "klasyfikator", "dwa etapy", "najpierw wybierz"],
             ]),
             solution=(
                 "Problemem może być słabe rozpoznanie intencji i błędny wybór narzędzia mimo "
                 "poprawnych opisów. Zastosuj zewnętrzny router intencji, dobierz model na podstawie "
                 "ewaluacji wyboru narzędzia na oznaczonym zbiorze i wymuś tool_choice na podstawie "
                 "decyzji routera. Sprawdź macierz pomyłek i zmierz skuteczność zmian."
             ),
             expect="Możliwy błąd rozpoznania intencji; trzy środki, w tym kontrola wyboru narzędzia."),

        Task(key="llm-u-rag-ewaluacja", domain="llm", difficulty=5,
             title="RAG: pomiar retrievalu i generacji osobno",
             prompt=(
                 "Zespół zmienił model embeddingów w systemie RAG. Odpowiedzi stały się gorsze, "
                 "ale nikt nie wie, czy zawinił retriever, czy generator. Zaprojektuj pomiar, "
                 "który to rozdzieli, i wskaż, jakiego błędu w interpretacji uniknąć."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["recall@k", "recall", "trafność retrievalu", "hit rate"],
                 ["kontekst", "chunk", "dokument źródłow", "cytowan"],
                 ["osobno", "rozdziel", "dwa etapy", "niezależn"],
                 ["złudzenie", "pozorna poprawa", "confident", "halucynacj", "nadmierna pewno"],
                 ["zbiór testowy", "golden", "oznaczon", "adnotacj", "label"],
                 ["mr", "mean reciprocal rank", "ndcg", "ranking"],
             ]),
             solution=(
                 "Mierzymy OSOBNO dwa etapy. Retriever: RECALL@k i MRR (albo nDCG) na zbiorze "
                 "testowym z oznaczonymi dokumentami źródłowymi — czy właściwy fragment w ogóle "
                 "wchodzi do KONTEKSTU. Generator: ocena odpowiedzi przy podanym, poprawnym "
                 "kontekście (i osobno przy złym). Dopiero porównanie tych dwóch liczb mówi, gdzie "
                 "jest regresja. Pułapka interpretacyjna: model może dawać odpowiedzi o POZORNEJ "
                 "poprawie — płynniejsze, ale bez pokrycia w kontekście (nadmierna pewność, "
                 "halucynacja), jeśli mierzy się tylko płynność. Chunkowanie też trzeba trzymać "
                 "stałe, inaczej zmiana modelu embeddingów miesza się ze zmianą podziału."
             ),
             expect="Recall@k/nDCG osobno od oceny generatora; pułapka płynności."),

        # ═══════════════════════════════════════════════════════════════ LOGO ══
        Task(key="logo-h-wielokat-wewnetrzny", domain="logo", difficulty=3, tags=["edge", "statyczna"],
             title="Logo: kąt wewnętrzny a obrót żółwia",
             prompt=(
                 "Napisz procedurę `osmiokat :bok`, która rysuje ośmiokąt foremny o boku `:bok`. "
                 "W komentarzu podaj, ile wynosi kąt skrętu żółwia."
             ),
             max_tokens=450,
             evaluator=lambda t, _=(""): _octagon(t),
             solution=(
                 "to osmiokat :bok\n"
                 "  repeat 8 [fd :bok rt 45]\n"
                 "end\n\n"
                 "; Kąt wewnętrzny ośmiokąta foremnego to 135 stopni, więc żółw skręca o 45 (180 - 135)."
             ),
             expect="repeat 8 [fd :bok rt 45], kąt skrętu 45."),

        Task(key="logo-v-dwiesciezny-prostokat", domain="logo", difficulty=4,
             title="Logo: rekurencyjna spirala z malejącym krokiem",
             prompt=(
                 "Napisz procedurę `schodki :n :bok`, która dla :n = 0 nic nie rysuje, a dla "
                 ":n > 0 rysuje odcinek i wywołuje się z mniejszym licznikiem oraz zmienionym "
                 "bokiem, za każdym razem skręcając o 90 stopni. Wywołaj ją tak, by powstała "
                 "spirala z 6 odcinków (przy stałym boku powstałby kwadrat, nie spirala)."
             ),
             max_tokens=650,
             # F0455: stały :bok w rekurencji domyka kwadrat po 4 odcinkach i go
             # odtwarza — spirala wymaga zmiany długości boku w każdym wywołaniu.
             # Rekurencja ze stałym bokiem (bez operatora po :bok) to błędna teza.
             evaluator=reject_specific_claim(must_have([
                 ["to schodki", "schodki"],
                 ["if :n > 0", "if 0 < :n", "if :n &gt; 0"],
                 ["schodki :n - 1"],
                 ["rt 90", "right 90"],
                 ["schodki 6", "schodki 6 50", "schodki 6 60", "schodki 6 100"],
                 ["forward :bok", "fd :bok"],
                 [":bok -", ":bok +", ":bok *", ":bok /", "bok - 10", "bok + 10",
                  "make \"bok", "zmniejsz", "skróć", "skroc", "krótszy", "krotszy",
                  "dłuższy", "dluzszy", "maleje", "malej", "rośnie", "rosnie"],
             ]), [r"schodki\s+:n\s*-\s*1\s+:bok(?!\s*[-+*/])"]),
             solution=(
                 "to schodki :n :bok\n"
                 "  if :n > 0 [\n"
                 "    fd :bok\n"
                 "    rt 90\n"
                 "    schodki :n - 1 :bok - 10\n"
                 "  ]\n"
                 "end\n\n"
                 "schodki 6 60"
             ),
             expect="Rekurencja z warunkiem :n > 0, obrót 90, bok maleje o 10 (60..10), wywołanie schodki 6 60."),

        Task(key="logo-u-gwiazda-zmienna", domain="logo", difficulty=5,
             title="Logo: gwiazda z licznikiem i zmienną długości",
             prompt=(
                 "Napisz program, który rysuje 5 kolejnych boków gwiazdy pięcioramiennej "
                 "(skręt 144°) o rosnących długościach. Użyj zmiennej i policz, ile odcinków "
                 "powstanie. Wyjaśnij w komentarzu, czy żółw wróci dokładnie do punktu "
                 "startu i dlaczego."
             ),
             max_tokens=1350,
             # F0455: przy STAŁYM skręcie 144° i rosnących bokach powrót do startu
             # jest niemożliwy (domknięcie pentagramu wymaga równych boków) —
             # stara grupa premiowała obietnicę „wraca do punktu startu”.
             # Obietnica powrotu to błędna teza (strażnik chroni „NIE wróci”).
             evaluator=reject_specific_claim(must_have([
                 ["repeat 5", "5 ["],
                 ["make", "set"],
                 ["rt 144", "right 144", "144"],
                 ["fd :", "forward :", "fd :d"],
                 ["5", "pięć"],
                 ["nie wróci", "nie wraca", "nie domyka", "nie domknie",
                  "nie zamyka", "niemożliw", "rzut", "wypadkowa", "nierówne",
                  "nierowne", "różne długości", "rozne dlugosci"],
             ]), [r"wraca do punktu startu", r"wroci do punktu startu",
                   r"wraca do startu", r"wroci do startu",
                   r"figura domknieta", r"gwiazda domknieta", r"domyka sie",
                   r"punkt startu osiagalny", r"zamknieta",
                   r"wraca dokladnie do punktu startu"]),
             solution=(
                 "make \"d 50\n"
                 "repeat 5 [\n"
                 "  fd :d\n"
                 "  rt 144\n"
                 "  make \"d :d + 10\n"
                 "]\n\n"
                 "; Powstanie 5 odcinków (repeat 5). Żółw NIE WRÓCI do punktu startu:\n"
                 "; przy stałym skręcie 144° domknięcie wymaga równych boków (symetria\n"
                 "; pentagramu), a rosnące długości dają niezerową wypadkową — rzut sumy\n"
                 "; wektorów na kierunek pierwszego boku nie znika. Odpowiedź: 5 odcinków."
             ),
             expect="repeat 5, rt 144, zmienna :d; 5 odcinków."),

        # ═══════════════════════════════════════════════════════════════ REST ══
        Task(key="rest-h-idempotencja-patch", domain="rest", difficulty=3, tags=["edge", "statyczna"],
             title="PATCH, PUT i klucz idempotencji",
             prompt=(
                 "Klient ponawia zapis po timeoucie: raz przez `PUT` z pełnym zasobem, raz przez "
                 "`POST` z nagłówkiem `Idempotency-Key`. Opisz efekt każdego ponowienia i wskaż, co "
                 "się stanie, jeśli serwer zgubi ślad pierwszego żądania."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["nadpis", "zastępuje", "ten sam stan"],
                 ["duplikat", "utworzy nowy zasób", "kolejny zasób"],
                 ["zapamiętan", "pamięta pierwsze", "rejestr", "cache odpowiedzi"],
                 ["409", "konflikt", "odrzuc"],
             ]),
             solution='PUT jest IDEMPOTENTNY: ponowienie z tym samym ciałem NADPISUJE zasób tym samym stanem, więc drugi raz nic nie zmienia. POST bez zabezpieczenia nie jest idempotentny — ponowienie utworzy NOWY ZASÓB, czyli DUPLIKAT, bo serwer nie wie, że to ten sam klient. Z nagłówkiem Idempotency-Key serwer ZAPAMIĘTUJE pierwsze żądanie w REJESTRZE i zwraca zapisaną odpowiedź, nie tworząc nic nowego. Jeśli ślad zginie (restart, brak trwałości), ochrona znika i duplikat powstaje; bezpieczniej dodatkowo odrzucić konflikt starego klucza kodem 409.',
             expect="PUT nadpisuje, POST duplikuje; klucz idempotencji zapamiętany."),

        Task(key="rest-v-etag-slaby", domain="rest", difficulty=4,
             title="ETag: słaby vs silny i Vary",
             prompt=(
                 "Serwer zwraca `ETag: W/\"v1\"` oraz `Vary: Accept-Encoding`. Klient używa tego "
                 "ETaga w warunku zapisu. Wyjaśnij, dlaczego to zestawienie jest ryzykowne i co "
                 "trzeba zmienić, by warunkowy zapis był bezpieczny."
             ),
             max_tokens=1150,
             # F0491: słaby walidator NIE PRZECHODZI porównania silnego — zgodny
             # serwer ODRZUCA taki If-Match (412), a nie „przepuszcza mimo zmiany".
             evaluator=reject_specific_claim(must_have([
                 ["słab", "weak", "w/"],
                 ["bajt", "byte", "identyczn", "znak w znak"],
                 ["if-match", "if-match"],
                 ["silny", "strong"],
                 ["vary", "accept-encoding", "kompresj", "gzip"],
                 ["odrzuc", "412", "precondition", "nie przejdzie", "odmówi"],
             ]), ["warunek przejdzie", "przejdzie mimo", "lost update",
                   "utraconej aktualizacji", "utracona aktualizacja",
                   "nadpisze sie nawzajem", "przepuszcza mimo zmiany"]),
             solution=(
                 "ETag ze słabym walidatorem (W/) oznacza, że zasób jest równoważny SEMANTYCZNIE, "
                 "ale nie musi być identyczny BAJT W BAJT — a `If-Match` wymaga porównania SILNEGO. "
                 "Konsekwencja przy zgodnym serwerze: warunek ze słabym walidatorem NIE PRZEJDZIE "
                 "i serwer go ODRZUCI (412 Precondition Failed) — zapisy będą się sypać, zamiast "
                 "być cicho akceptowane. Naprawa: do warunkowego zapisu wysyłać SILNY ETag. Drugi "
                 "problem to `VARY: Accept-Encoding`: ten sam zasób może przyjść w innej KOMPRESJI, "
                 "więc każda reprezentacja (gzip i tożsamość) potrzebuje WŁASNEGO silnego walidatora, "
                 "inaczej klient porówna wersje z różnych reprezentacji."
             ),
             expect="Słaby ETag nie przechodzi If-Match (412); Vary wymaga osobnych silnych walidatorów."),

        Task(key="rest-u-rate-limit-budzet", domain="rest", difficulty=5,
             title="Limit szybkości: budżet, nagłówki i 429",
             prompt=(
                 "API dopuszcza 1000 żądań na minutę na klucz, ale klienci raportują nagłe serie "
                 "odrzuceń mimo niskiego średniego ruchu. Wyjaśnij mechanizm i zaprojektuj "
                 "zachowanie klienta."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["oken", "token bucket", "dziur", "leaky"],
                 ["burst", "seria", "pik", "nagły"],
                 ["429", "too many requests", "odrzuc"],
                 ["retry-after", "retry after"],
                 ["backoff", "wykładnicz", "jitter", "losow"],
                 ["rozproszon", "wiele instancji", "współdzielon", "kilku węzł"],
             ]),
             solution=(
                 "Rozbieżność bierze się z OKRESOWOŚCI: limit liczy się w oknie, a klient potrafi "
                 "wysłać całą SERIĘ (burst, pik) na początku okna i wyczerpać BUDŻET — token bucket "
                 "pozwala na chwilowy nadmiar, ale potem odrzuca. Poprawna obsługa po stronie "
                 "klienta: respektować `Retry-After`, przy 429 czekać i ponawiać z WYKŁADNICZYM "
                 "BACKOFFEM plus losowy JITTER, żeby nie zsynchronizować ponowień. Kluczowe przy "
                 "wielu instancjach: budżet musi być WSPÓŁDZIELONY (jeden licznik rozproszony), "
                 "inaczej każda instancja osobno wyczerpuje limit i sumarycznie przekraczacie pulę."
             ),
             expect="Burst wyczerpuje okno; Retry-After, backoff+jitter, wspólny licznik."),

        # ═════════════════════════════════════════════════════════ TYPESCRIPT ══
        Task(key="ts-h-satisfies", domain="typescript", difficulty=3, tags=["edge", "statyczna"],
             title="TypeScript: `satisfies` zamiast adnotacji",
             prompt=(
                 "Masz `const cfg = { retries: 3, mode: 'fast' }`. Chcesz, by klucze były "
                 "sprawdzone względem typu, ale typy wartości pozostały zawężone do literałów. "
                 "Napisz deklarację i wyjaśnij, czego nie da się osiągnąć samą adnotacją typu."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["satisfies", "satisfies Record", "satisfies{"],
                 ["literal", "literał", "3", "fast"],
                 ["szersz", "szerszy typ", "number", "string"],
                 ["adnotacj", "annotat", ": record", "typing"],
                 ["utrac", "gubi", "traci", "rozszerz"],
             ]),
             solution=(
                 "const cfg = { retries: 3, mode: 'fast' } as const satisfies Record<string, number | string>;\n\n"
                 "Adnotacja `: Record<string, number | string>` sprawdza klucze, ale ROZSZERZA typy "
                 "wartości do szerszego `number`/`string` i traci informację, że `mode` to "
                 "dokładnie literał 'fast'. `satisfies` weryfikuje zgodność bez UTRATY zawężenia: "
                 "`cfg.mode` pozostaje literałem 'fast', a `cfg.retries` liczbą 3. Samo `as const` "
                 "bez `satisfies` nie sprawdzi zgodności z typem."
             ),
             expect="satisfies zachowuje literały; adnotacja je rozszerza."),

        Task(key="ts-v-rozpoznanie-unii-funkcja", domain="typescript", difficulty=4,
             title="TypeScript: unia funkcji i rozdzielenie parametrów",
             prompt=(
                 "Typ `type Fn = ((a: string) => string) | ((a: number) => number)`. Ktoś chce "
                 "wywołać wartość tego typu argumentem `string | number`. Wyjaśnij, dlaczego "
                 "kompilator odmawia, i zaproponuj dwie poprawki o różnej sile."
             ),
             max_tokens=650,
             # F0473: zawężenie SAMEGO argumentu nic nie daje — po `typeof x ===
             # 'string'` funkcja nadal może być tą liczbową (iloczyn możliwości:
             # string × number-fn). Trzeba zawęzić PARĘ (funkcja + argument).
             evaluator=reject_specific_claim(must_have([
                 ["kontrawariant", "contra", "parametr", "przyjmuje"],
                 ["przecięcie", "intersection", "&"],
                 ["pary", "parze", "parę", "dyskrymin", " tag", "tagowan", "razem",
                  "jednocześnie", "jednoczesnie", "równocześn", "rownooczesn",
                  "oba naraz", "i funkcję, i argument", "i funkcje, i argument"],
                 ["przeciążeni", "overload", "sygnatur"],
                 ["nigdy", "never", "niemożliw"],
                 ["bezpiecz", "sound", "unsound", "rzutowan", "as any", "as unknown"],
             # Wzorce BEZ diakrytyków (body jest foldowane, wzorce nie).
             ]), ["wystarczy zawez", "wystarczy sprawdz", "wystarczy typeof",
                   "sam argument wystarczy", "samo zawezenie argumentu",
                   "typeof x === .string. rozwiaz", "straznik typu rozwiaz"]),
             solution=(
                 "Parametry funkcji są KONTRAWARIANTNE: skoro wartość może przyjąć tylko string, "
                 "nie wolno podać liczby i odwrotnie — argument typu `string | number` nie pasuje "
                 "do żadnej gałęzi unii. Pułapka: zawężenie SAMEGO ARGUMENTU (`typeof x === "
                 "'string'`) NIC NIE DAJE — funkcja to osobna, nieotagowana wartość i po "
                 "sprawdzeniu argumentu nadal może być tą liczbową; iloczyn możliwości zawiera "
                 "parę string × number-fn. Poprawka silna: zawęzić PARĘ RAZEM — dyskryminowana "
                 "para (funkcja + argument z TAGIEM) albo jedna sygnatura przyjmująca oba typy "
                 "z rozdzieleniem wewnątrz. Poprawka słabsza: PRZECIĘCIE typów funkcji (OVERLOAD "
                 "sygnatur), które przyjmie oba argumenty — ale wewnątrz implementacja i tak "
                 "musi rozdzielić przypadki, bo parametr jest wtedy niemożliwy do obsłużenia "
                 "bez sprawdzenia (typ `never`). Trzecie wyjście, rzutowanie przez `as`, jest "
                 "UNSOUND i psuje bezpieczeństwo typów."
             ),
             expect="Kontrawariancja; zawężenie pary (nie samego argumentu) lub overload; rzutowanie unsound."),

        Task(key="ts-u-strukturalne-rownanie", domain="typescript", difficulty=5,
             title="TypeScript: typowanie strukturalne i klasy",
             prompt=(
                 "Dwie klasy mają identyczne pola widoczne na zewnątrz, ale część składowych ukryto "
                 "modyfikatorem dostępu. Czy wartość jednej da się użyć tam, gdzie oczekuje się "
                 "drugiej? Opisz regułę języka i skutki dla dublerów używanych w miejscu prawdziwych "
                 "obiektów."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["strukturalnie", "structural", "kształt"],
                 ["prywatn", "private", "#"],
                 ["nominaln"],
                 ["kompatybiln", "zgodn", "przypisywal"],
                 ["mock", "dubler", "zaślepk"],
                 ["dziedzicz", "extends", "pochodn"],
             ]),
             solution=(
                 "TypeScript porównuje typy STRUKTURALNIE — liczy się KSZTAŁT, a nie nazwa klasy, "
                 "więc dwie klasy o tych samych publicznych składowych są wzajemnie "
                 "KOMPATYBILNE i można je przypisać. Wyjątek: składowe PRYWATNE (i `#pola`) muszą "
                 "pochodzić z tej samej deklaracji (z relacji DZIEDZICZENIA przez `extends`), "
                 "inaczej typy przestają być zgodne. To odróżnia TS od języków NOMINALNYCH jak C# "
                 "czy Java. W praktyce łatwo zrobić MOCK o pasującym kształcie i podmienić go w "
                 "teście bez implementowania całej klasy — ale taki mock nie przejdzie, gdy pole "
                 "jest prywatne, bo wtedy wymagane jest prawdziwe dziedziczenie."
             ),
             expect="Strukturalnie tak, ale prywatne pola wymagają tej samej deklaracji."),

        # ══════════════════════════════════════════════════════════════ VBNET ══
        Task(key="vb-h-option-strict", domain="vbnet", difficulty=3, tags=["edge", "statyczna"],
             title="VB.NET: Option Strict i zawężanie typów",
             prompt=(
                 "Plik VB.NET ma na górze `Option Strict Off`. Kod przypisuje wynik funkcji "
                 "zwracającej `Object` do zmiennej `Integer` i działa, dopóki nie trafi tam napis. "
                 "Wyjaśnij, co się wtedy stanie i jak to naprawić."
             ),
             max_tokens=600,
             evaluator=must_have([
                 ["invalidcastexception", "invalidcast", "cast"],
                 ["konwersj", "conversion", "cint", "ctype"],
                 ["opcja strict", "option strict on", "strict on"],
                 ["późn", "late bind", "wczesn", "early bind"],
                 ["runtime", "w czasie wykonania", "wykonani"],
             ]),
             solution=(
                 "Przy `Option Strict Off` kompilator wstawia KONWERSJĘ w czasie wykonania "
                 "(late binding), więc błąd nie wychodzi przy kompilacji — dopiero w RUNTIME "
                 "pojawia się `InvalidCastException`, gdy w Object jest napis. Naprawa: włączyć "
                 "`Option Strict On` (early binding, sprawdzanie w kompilacji) i jawnie konwertować "
                 "przez `CInt`/`CType`/`Integer.TryParse`, obsługując przypadek niepowodzenia. "
                 "Wtedy błąd typu widać od razu, a nie po wdrożeniu."
             ),
             expect="InvalidCastException w runtime; Option Strict On + jawna konwersja."),

        Task(key="vb-v-idisposable-sr", domain="vbnet", tags=["statyczna"], difficulty=4,
             title="VB.NET: IDisposable, Using i wyjątek w Dispose",
             prompt=(
                 "Klasa trzyma otwarty strumień i zwalnia go ręcznie, bez pomocy kompilatora. "
                 "Samo zwolnienie kończy się wyjątkiem, a obiekt powstał wewnątrz bloku obsługi "
                 "błędów. Opisz skutki i popraw implementację."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["using", "użyj bloku using", "instrukcja using"],
                 ["dispose", "zwolnij", "zwalnia"],
                 ["finally", "try finally", "gwarancj"],
                 ["gcfinalize", "finaliz", "destruktor", "suppressfinalize"],
                 ["wyjątek", "rzuca", "przerwan", "wyciek"],
                 ["idempotentn", "wielokrotn", "disposed", "flaga"],
             ]),
             solution=(
                 "Bez `Using` zwolnienie zależy od tego, czy ktoś wywoła `Dispose` — a jeśli "
                 "metoda rzuca WYJĄTEK w środku, sterowanie idzie do `Finally`/`Catch` i zasób "
                 "może nigdy nie zostać zwolniony (WYCIEK). Poprawnie: `Using ... End Using`, "
                 "które gwarantuje wywołanie przez `Finally`. W samej implementacji: trzymać flagę "
                 "`disposed` (metoda ma być IDEMPOTENTNA przy wielokrotnym wywołaniu), nie rzucać "
                 "z `Dispose`, wołać `GC.SuppressFinalize(Me)`, a zwalnianie pól robić w `Finally`."
             ),
             expect="Using = Finally; flaga disposed, brak wyjątków, SuppressFinalize."),

        Task(key="vb-u-lambda-domkniecie", domain="vbnet", tags=["statyczna"], difficulty=5,
             title="VB.NET: domknięcie pętli i modyfikacja zmiennej",
             prompt=(
                 "W pętli `For i As Integer = 1 To 3` tworzysz trzy lambdy `Sub() Console.WriteLine(i)` "
                 "i wywołujesz je po zakończeniu pętli. Powiedz, co zostanie wypisane i dlaczego "
                 "wynik zależy od języka."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["domknięc", "closure", "przechwyt"],
                 ["4", "cztery"],
                 ["jej zakończeniu", "po pętli", "wszystkie tę samą"],
                 ["kopia", "nowa zmienna", "każdej iteracji", "per iteration"],
                 ["c#", "java", "inny język", "różni"],
                 ["zmienn", "shared", "wspóln"],
             ]),
             solution=(
                 "Lambdy tworzą DOMKNIĘCIE (closure) i przechwytują ZMIENNĄ, nie jej wartość. "
                 "Ponieważ VB.NET trzyma jedną zmienną sterującą pętlą, po jej zakończeniu ma ona "
                 "wartość 4 — więc wszystkie trzy lambdy wypiszą to samo: 4. Wynik zależy od "
                 "języka: C# od wersji 5 tworzy dla `foreach` KOPIĘ per iteracja i wypisałby 1, 2, "
                 "3, a Java ma podobnie zmienną efektywnie finalną. W VB rozwiązanie to lokalna "
                 "kopia w ciele pętli (`Dim j = i`) — każda iteracja dostaje własną ZMIENNĄ, "
                 "więc lambdy przechwytują różne obiekty."
             ),
             expect="Wypisze 4,4,4 — domknięcie trzyma zmienną, nie wartość; kopia w ciele pętli."),

        # ══════════════════════════════════════════════════════════ WINFORMS ══
        Task(key="winforms-h-invoke-async", domain="winforms", difficulty=3, tags=["edge", "statyczna"],
             title="WinForms: Invoke, BeginInvoke i async/await",
             prompt=(
                 "Metoda obsługi zdarzenia robi `await Task.Run(...)`, a po await aktualizuje "
                 "kontrolkę. Raz działa, raz rzuca wyjątek. Wyjaśnij, od czego to zależy, i podaj "
                 "poprawny wzorzec."
             ),
             max_tokens=1050,
             evaluator=must_have([
                 ["synchronizationcontext", "kontekst synchronizacji", "context"],
                 ["powrót", "wraca", "kontynuacj", "wznawian"],
                 ["configureawait", "configureawait(false)"],
                 ["invoke", "begininvoke", "invokeasync"],
                 ["wątek ui", "wątku interfejsu", "wątku główn", "ui thread"],
             ]),
             solution=(
                 "Po `await` kontynuacja wraca na ten sam KONTEKST SYNCHRONIZACJI, w którym "
                 "uruchomiono metodę. Jeśli metoda startowała na WĄTKU UI, powrót jest na wątek UI "
                 "i aktualizacja kontrolki jest legalna. Jeśli użyto `ConfigureAwait(False)` albo "
                 "metodę wywołano z wątku tła, kontynuacja leci na wątku puli i pojawia się "
                 "`InvalidOperationException`. Poprawnie: nie używać `ConfigureAwait(False)` w "
                 "kodzie UI, a gdy nie ma wyjścia — wracać przez `Invoke`/`BeginInvoke` lub "
                 "`InvokeAsync`. Sprawdzać też `IsHandleCreated`, żeby nie wywołać na zamkniętym "
                 "formularzu."
             ),
             expect="SynchronizationContext wraca na UI; ConfigureAwait(false) psuje; Invoke."),

        Task(key="winforms-v-bindinglist", domain="winforms", tags=["statyczna"], difficulty=4,
             title="WinForms: BindingList i powiadomienia o zmianie",
             prompt=(
                 "`DataGridView` podpięty do `List<T>` nie odświeża się po dodaniu elementu. "
                 "Wyjaśnij przyczynę i podaj dwa rozwiązania o różnym zakresie zmian."
             ),
             max_tokens=1150,
             evaluator=must_have([
                 ["list<t>", "lista nie", "brak powiadomień", "nie zgłasza"],
                 ["ibindinglist", "bindinglist"],
                 ["resetbindings", "currencymanager.refresh"],
             ]),
             solution=("List<T> nie zgłasza ListChanged po dodaniu wiersza. Mała zmiana: "
                       "użyj BindingSource i po zmianie wywołaj BindingSource.ResetBindings(false), "
                       "ewentualnie CurrencyManager.Refresh. Większa: BindingList<T> / IBindingList "
                       "zgłasza zmiany listy automatycznie. Dla zmian właściwości elementów potrzebne "
                       "mogą być ich powiadomienia INotifyPropertyChanged; modyfikuj powiązanie na "
                       "wątku UI. Samo DataGridView.Refresh tylko odmalowuje kontrolkę, a samo "
                       "INotifyCollectionChanged nie zastępuje IBindingList w WinForms."),
             expect="List<T> nie zgłasza ListChanged; BindingSource.ResetBindings(false) lub CurrencyManager.Refresh; alternatywnie BindingList/IBindingList."),

        Task(key="winforms-u-layout-dpi", domain="winforms", tags=["statyczna"], difficulty=5,
             title="WinForms: DPI, AutoScaleMode i układ kotwiczony",
             prompt=(
                 "Aplikacja ma działać poprawnie na monitorach o różnym zagęszczeniu pikseli i przy "
                 "zmianie rozdzielczości. Kontrolki są ustawione ręcznie przez współrzędne i wymiary, "
                 "a formularz ma wyłączone automatyczne dopasowywanie. Opisz, co pęknie i jak "
                 "zaprojektować układ."
             ),
             max_tokens=750,
             evaluator=must_have([
                 ["autoscalemode", "autoscale", "dpi"],
                 ["anchor", "dock", "tablelayoutpanel", "flowlayoutpanel"],
                 ["location", "size", "ręczn", "współrzędn"],
                 ["permonitor", "per monitor", "świadom", "dpi awareness"],
                 ["skalowan", "rozmiar czcionk", "font"],
                 ["przycinan", "nachodz", "ucieka", "nie mieści"],
             ]),
             solution=(
                 "Przy `AutoScaleMode = None` formularz nie skaluje niczego, więc przy wyższym DPI "
                 "kontrolki pozycjonowane ręcznie przez `Location`/`Size` będą za małe — tekst się "
                 "PRZYCINA albo kontrolki na siebie NACHODZĄ. Poprawnie: ustawić "
                 "`AutoScaleMode = Dpi` (albo Font), korzystać z `Anchor`/`Dock` oraz "
                 "`TableLayoutPanel`/`FlowLayoutPanel`, a nie ze współrzędnych. Dla wielu monitorów "
                 "potrzebne są manifesty PER MONITOR DPI AWARENESS — inaczej system skaluje okno "
                 "bitmapowo i obraz się rozmywa. Rozmiary czcionek i marginesy liczyć w jednostkach "
                 "skalowanych (SKALOWANIE od bieżącego DPI), nie w stałych pikselach."
             ),
             expect="AutoScaleMode None = brak skalowania; Anchor/Dock/TableLayoutPanel, PerMonitor DPI."),

    ]
    register(zadania)
