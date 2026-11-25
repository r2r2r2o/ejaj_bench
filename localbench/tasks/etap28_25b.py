"""Etap 28 — partia 10g, poprawka: zadania sqlite jako wykonywalny SQL.

Test `test_realne_dziedziny_nie_sa_statyczne` dopuszcza w sqlite tylko trzy
statyczne wyjątki (afinacja, :memory:, RLS w PostgreSQL), więc dziewięć zadań
z etap28_25 musi realnie się wykonać. Ten moduł nadpisuje je (klucze te same,
kind="sql", sql_setup/sql_expected) — rejestr nadpisuje wcześniejszą definicję.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def fill() -> None:
    zadania = [
        # ══════════════════════════════════════════════════════════ SQLITE H — realny SQL ══
        Task(key="sqlite-h-klucz-obcy-wylaczony", domain="sqlite", kind="sql", difficulty=3,
             tags=["edge"],
             title="SQLite: znaleźć sieroty po niewymuszonym kluczu obcym",
             prompt=(
                 "Powiazania sa zadeklarowane, ale egzekwowanie wylaczone, wiec w bazie zostaly "
                 "wiersze wskazujace na nieistniejacego rodzica. Wypisz `id` wierszy z tabeli "
                 "`dziecko`, ktore maja ustawione `rodzic_id`, ale nie ma takiego `id` w tabeli "
                 "`rodzic`. Posortuj rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE rodzic (id INTEGER PRIMARY KEY, nazwa TEXT);
CREATE TABLE dziecko (id INTEGER PRIMARY KEY, rodzic_id INTEGER REFERENCES rodzic(id), nazwa TEXT);
INSERT INTO rodzic VALUES (1,'A'),(2,'B');
INSERT INTO dziecko VALUES (1,1,'x'),(2,2,'y'),(3,99,'sierota'),(4,NULL,'bez rodzica');
""",
             sql_expected=[(3,)],
             expect="SELECT d.id FROM dziecko d WHERE d.rodzic_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM rodzic r WHERE r.id = d.rodzic_id) ORDER BY d.id;",
             solution="SELECT d.id FROM dziecko d WHERE d.rodzic_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM rodzic r WHERE r.id = d.rodzic_id) ORDER BY d.id"),

        Task(key="sqlite-h-typ-kolumny", sql_ordered=True, domain="sqlite", kind="sql", difficulty=3,
             tags=["edge"],
             title="SQLite: wybrać tylko wiersze z poprawnym typem wartości",
             prompt=(
                 "Kolumna `wartosc` w tabeli `pomiary` ma mieszane typy: czesc wierszy to liczby "
                 "(przechowywane jako integer albo real), czesc to tekst, jest tez wartosc pusta. "
                 "Wypisz `id` i `wartosc` wierszy, w ktorych `wartosc` jest przechowywana jako "
                 "liczba (integer albo real), posortowane rosnaco po `wartosc`, a przy rownych "
                 "wartosciach rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE pomiary (id INTEGER PRIMARY KEY, wartosc NUMERIC);
INSERT INTO pomiary VALUES (1,'10'),(2,10),(3,'12.5'),(4,'brak'),(5,NULL),(6,'3'),(7,'1e3'),(8,0),(9,-7);
""",
             sql_expected=[(9, -7), (8, 0), (6, 3.0), (1, 10.0), (2, 10.0), (3, 12.5), (7, 1000.0)],
             expect="SELECT id, wartosc FROM pomiary WHERE typeof(wartosc) IN ('integer','real') ORDER BY wartosc, id;",
             solution="SELECT id, wartosc FROM pomiary WHERE typeof(wartosc) IN ('integer','real') ORDER BY wartosc, id"),

        Task(key="sqlite-h-wspolbiezny-dostep", sql_ordered=True, domain="sqlite", kind="sql", difficulty=3,
             tags=["edge"],
             title="SQLite: najnowszy wpis na użytkownika",
             prompt=(
                 "Tabela `dziennik(id INTEGER PRIMARY KEY, uzytkownik TEXT, ts INTEGER)` zawiera "
                 "wpisy wielu uzytkownikow. Dla kazdego uzytkownika wypisz jego nazwe i `id` "
                 "najnowszego wpisu (najwieksze `ts`); przy rownej wartosci `ts` wybierz wieksze "
                 "`id`. Posortuj rosnaco po nazwie uzytkownika. Zwroc zapytanie SQL."
             ),
             max_tokens=600,
             sql_setup="""
CREATE TABLE dziennik (id INTEGER PRIMARY KEY, uzytkownik TEXT, ts INTEGER);
INSERT INTO dziennik VALUES (1,'ala',100),(2,'bob',100),(3,'ala',300),(4,'bob',300),(5,'ala',200),(6,'cyryl',50),(7,'bob',300);
""",
             sql_expected=[("ala", 3), ("bob", 7), ("cyryl", 6)],
             expect="SELECT d.uzytkownik, d.id FROM dziennik d WHERE d.id = (SELECT d2.id FROM dziennik d2 WHERE d2.uzytkownik = d.uzytkownik ORDER BY d2.ts DESC, d2.id DESC LIMIT 1) ORDER BY d.uzytkownik;",
             solution="SELECT d.uzytkownik, d.id FROM dziennik d WHERE d.id = (SELECT d2.id FROM dziennik d2 WHERE d2.uzytkownik = d.uzytkownik ORDER BY d2.ts DESC, d2.id DESC LIMIT 1) ORDER BY d.uzytkownik"),

        # ══════════════════════════════════════════════════════════ SQLITE V — realny SQL ══
        Task(key="sqlite-v-dane-na-dysku", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: różnice między dwiema wersjami tabeli",
             prompt=(
                 "Przed migracja dane skopiowano do tabeli `osoby_nowe`; teraz trzeba sprawdzic, "
                 "co sie nie zgadza. Wypisz `id` i `imie` wierszy, ktore sa w `osoby_stare`, a "
                 "brak ich w `osoby_nowe` (porownuj obie kolumny naraz), albo ktore wystepuja w "
                 "obu tabelach, ale z innym `imie`. Posortuj rosnaco po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE osoby_stare (id INTEGER PRIMARY KEY, imie TEXT);
CREATE TABLE osoby_nowe (id INTEGER PRIMARY KEY, imie TEXT);
INSERT INTO osoby_stare VALUES (1,'Ala'),(2,'Bob'),(3,'Cyril'),(4,'Dana');
INSERT INTO osoby_nowe VALUES (1,'Ala'),(2,'Robert'),(4,'Dana');
""",
             sql_expected=[(2, "Bob"), (3, "Cyril")],
             expect="SELECT id, imie FROM osoby_stare EXCEPT SELECT id, imie FROM osoby_nowe ORDER BY id;",
             solution="SELECT id, imie FROM osoby_stare EXCEPT SELECT id, imie FROM osoby_nowe ORDER BY id"),

        Task(key="sqlite-v-plan-zapytania", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: znaleźć konta niezgodne z zapisem operacji",
             prompt=(
                 "Tabela `konta(id, saldo)` powinna zgadzac sie z suma `kwota` z tabeli "
                 "`operacje(id_konta, kwota)`. Wypisz `id` kont, dla ktorych zapisane `saldo` "
                 "roznis sie od sumy operacji (konto bez operacji ma sume zero). Posortuj rosnaco "
                 "po `id`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE konta (id INTEGER PRIMARY KEY, saldo NUMERIC);
CREATE TABLE operacje (id INTEGER PRIMARY KEY, id_konta INTEGER, kwota NUMERIC);
INSERT INTO konta VALUES (1,150),(2,0),(3,40),(4,-5);
INSERT INTO operacje VALUES (1,1,100),(2,1,50),(3,2,-10),(4,2,10),(5,3,50);
""",
             sql_expected=[(3,), (4,)],
             expect="SELECT k.id FROM konta k LEFT JOIN operacje o ON o.id_konta = k.id GROUP BY k.id, k.saldo HAVING k.saldo <> COALESCE(SUM(o.kwota), 0) ORDER BY k.id;",
             solution="SELECT k.id FROM konta k LEFT JOIN operacje o ON o.id_konta = k.id GROUP BY k.id, k.saldo HAVING k.saldo <> COALESCE(SUM(o.kwota), 0) ORDER BY k.id"),

        Task(key="sqlite-v-wersja-bazy", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: wykryć duplikaty w zaimportowanych danych",
             prompt=(
                 "Po imporcie w tabeli `import_wiersze(id, email, ts)` sa powtorzone adresy. "
                 "Wypisz `email` wystepujace wiecej niz raz oraz liczbe jego wystapien, "
                 "posortowane malejaco po liczbie wystapien, a przy rownych liczbach rosnaco po "
                 "`email`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE import_wiersze (id INTEGER PRIMARY KEY, email TEXT, ts INTEGER);
INSERT INTO import_wiersze VALUES (1,'a@x.pl',10),(2,'b@x.pl',10),(3,'a@x.pl',20),(4,'c@x.pl',30),(5,'b@x.pl',20),(6,'a@x.pl',30);
""",
             sql_expected=[("a@x.pl", 3), ("b@x.pl", 2)],
             expect="SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC, email;",
             solution="SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC, email"),

        Task(key="sqlite-v-wsad-bulk", sql_ordered=True, domain="sqlite", kind="sql", difficulty=4,
             title="SQLite: najnowszy wpis w każdym poziomie logu",
             prompt=(
                 "Tabela `logi(id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER)` miesza wpisy "
                 "poziomow `INFO`, `WARN` i `ERROR`. Dla kazdego poziomu wypisz `poziom`, `id` i "
                 "`czas` wpisu o najwiekszym `czas`; przy rownym `czas` wybierz wieksze `id`. "
                 "Posortuj rosnaco po `poziom`. Zwroc zapytanie SQL."
             ),
             max_tokens=650,
             sql_setup="""
CREATE TABLE logi (id INTEGER PRIMARY KEY, poziom TEXT, czas INTEGER);
INSERT INTO logi VALUES (1,'INFO',100),(2,'ERROR',300),(3,'ERROR',200),(4,'WARN',400),(5,'ERROR',500),(6,'INFO',450),(7,'WARN',150),(8,'ERROR',500);
""",
             sql_expected=[("ERROR", 8, 500), ("INFO", 6, 450), ("WARN", 4, 400)],
             expect="SELECT poziom, id, czas FROM logi l WHERE id = (SELECT l2.id FROM logi l2 WHERE l2.poziom = l.poziom ORDER BY l2.czas DESC, l2.id DESC LIMIT 1) ORDER BY poziom;",
             solution="SELECT poziom, id, czas FROM logi l WHERE id = (SELECT l2.id FROM logi l2 WHERE l2.poziom = l.poziom ORDER BY l2.czas DESC, l2.id DESC LIMIT 1) ORDER BY poziom"),

        # ══════════════════════════════════════════════════════════ SQLITE U — realny SQL ══
        Task(key="sqlite-u-wybor-silnika", sql_ordered=True, sql_required_columns={1: "stan"}, domain="sqlite", kind="sql", difficulty=5,
             title="SQLite: stan konta na wskazany moment",
             prompt=(
                 "Tabela `operacje(id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER)` "
                 "zawiera historie wplat (kwoty dodatnie) i wyplat (ujemne). Wypisz `konto` i "
                 "stan konta (sume `kwota`) na moment `ts <= 40`, tylko dla operacji "
                 "uwzglednionych w tym zakresie, posortowane rosnaco po `konto`. Kolumne ze stanem "
                 "nazwij `stan`. Zwroc zapytanie SQL."
             ),
             max_tokens=800,
             sql_setup="""
CREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);
INSERT INTO operacje VALUES (1,'A',100,10),(2,'A',-30,20),(3,'B',50,15),(4,'A',20,40),(5,'B',-5,45),(6,'A',-60,50),(7,'B',10,60);
""",
             sql_expected=[("A", 90), ("B", 50)],
             expect="SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto;",
             solution="SELECT konto, SUM(kwota) AS stan FROM operacje WHERE ts <= 40 GROUP BY konto ORDER BY konto"),

        Task(key="sqlite-u-model-danych-aplikacji", sql_ordered=True, sql_required_columns={2: "stan"}, domain="sqlite", kind="sql", difficulty=5,
             title="SQLite: narastający stan konta po każdej operacji",
             prompt=(
                 "Tabela `operacje(id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER)` "
                 "to historia wplat i wyplat. Dla kazdej operacji wypisz `konto`, `ts` i stan "
                 "konta po jej zaksiemowaniu (narastajaca suma `kwota` w obrebie konta, liczac od "
                 "najstarszej operacji). Dla kazdego konta posortuj rosnaco po `ts`, a konta "
                 "rosnaco po nazwie. Kolumne ze stanem nazwij `stan`. Zwroc zapytanie SQL."
             ),
             max_tokens=800,
             sql_setup="""
CREATE TABLE operacje (id INTEGER PRIMARY KEY, konto TEXT, kwota NUMERIC, ts INTEGER);
INSERT INTO operacje VALUES (1,'A',100,10),(2,'A',-30,20),(3,'B',50,15),(4,'A',20,40),(5,'B',-5,45),(6,'A',-60,50),(7,'B',10,60);
""",
             sql_expected=[("A", 10, 100), ("A", 20, 70), ("A", 40, 90), ("A", 50, 30),
                           ("B", 15, 50), ("B", 45, 45), ("B", 60, 55)],
             expect="SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS stan FROM operacje ORDER BY konto, ts;",
             solution="SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS stan FROM operacje ORDER BY konto, ts"),

        # ══════════════════════════════════════════════════════════════════════════════════
        # Uzupełnienie brakującego U dla powershell (statyczne, tag wymagany testem)
        # ══════════════════════════════════════════════════════════════════════════════════
        Task(key="ps-u-obsluga-sytuacji-awaryjnej", domain="powershell", difficulty=5,
             tags=["statyczna"],
             title="PowerShell: co ma zrobić skrypt, gdy serwer nie odpowiada",
             prompt=(
                 "Skrypt wdrażający zatrzymuje się na pierwszym problemie z siecią i zostawia "
                 "środowisko w połowie zmienionym. Opisz, jak zaprojektować reakcję na awarie "
                 "kolejnych kroków i jak przywrócić spójny stan."
             ),
             max_tokens=800,
             evaluator=must_have([
                 ["ponów", "ponow", "ponawian", "retry", "prób", "prob", "odczek", "opóźnien", "opoznien"],
                 ["sprawdz", "weryfikacj", "kontrol", "potwierdz", "potwierdzen", "czy się udało", "czy sie udalo"],
                 ["przywróc", "przywroc", "cofn", "rollback", "wycofan", "kompensacj", "poprzedni stan"],
                 ["log", "raport", "kod wyjścia", "kod wyjscia", "komunikat", "zapis"],
                 ["zależnośc", "zaleznosc", "kolejnośc", "kolejnosc", "etap", "krok po kroku", "idempotentn"],
             ]),
             solution=(
                 "Reakcja na awarie: (1) PONAWIANIE z ODCZEKANIEM i rosnącym OPÓŹNIENIEM tylko "
                 "dla błędów przejściowych, z ograniczoną LICZBĄ PRÓB; (2) WERYFIKACJA po każdym "
                 "kroku — SPRAWDZENIE, czy efekt faktycznie wystąpił (POTWIERDZENIE stanu), a nie "
                 "tylko brak błędu; (3) KOMPENSACJA: każdy krok ma zdefiniowane PRZYWRÓCENIE "
                 "poprzedniego stanu (WYCOFANIE zmian), wykonywane w kolejności odwrotnej; (4) "
                 "LOG i RAPORT z jawnym KODEM WYJŚCIA i KOMUNIKATEM, który mówi, na którym KROKU "
                 "przerwano i co zostało zmienione. Projektowo: kroki powinny być IDEMPOTENTNE i "
                 "wykonywane w jawnej KOLEJNOŚCI ZALEŻNOŚCI, żeby wznowienie po awarii nie "
                 "dublowało efektów. Wniosek: skrypt nie może „paść w połowie” bez śladu — musi "
                 "albo doprowadzić do końca, albo wrócić do spójnego stanu i powiedzieć, gdzie "
                 "jest."
             ),
             expect="Ponawianie z opóźnieniem, weryfikacja efektu, kompensacja w odwrotnej kolejności, log i kod wyjścia, kroki idempotentne."),
    ]
    register(zadania)
