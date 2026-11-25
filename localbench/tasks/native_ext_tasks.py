"""Zadania z REALNYM wykonaniem: PostgreSQL 18 (PGlite/WASM) i Kotlin (kotlinc + JVM).

Te dwie dziedziny nie są „statyczne”: odpowiedź jest naprawdę uruchamiana.
Brak node/PGlite albo kotlinc => ToolchainMissing => zadanie pominięte (nie 0 pkt).

Uwaga o RLS w PGlite: `CREATE POLICY` działa, ale PGlite łączy się jako superuser
(omija RLS), więc zadania o RLS sprawdzają **treść polityki** statycznie, a nie efekt.
"""
from __future__ import annotations

from . import Task, register
from ..static_eval import must_have


def _rls_owner_policy(text: str, reference: str = '') -> tuple[float, str]:
    """Konserwatywna kontrola typowej składni; NIE wykonuje SQL ani nie dowodzi RLS."""
    import re
    original = text or ''
    # SQL comments cannot provide executable statements, but they may contain
    # the requested natural-language explanation. Keep both views separate.
    body = re.sub(r'/\*.*?\*/|--[^\n]*', '', original, flags=re.S)
    # PostgreSQL folds *unquoted* identifiers to lower case; quoted names are
    # case-sensitive and must refer to the actual lower-case table/column.
    # Scope remains a narrow static recognizer, not SQL name resolution.
    schema = r'(?:public|"(?-i:public)")'
    table = r'(?:' + schema + r'\s*\.\s*)?(?:dokumenty|"(?-i:dokumenty)")'
    column = r'(?:wlasciciel|"(?-i:wlasciciel)")'
    policy_name = r'(?:"[\w]+"|[\w]+)'
    alter = list(re.finditer(r'(?i)\bALTER\s+TABLE\s+(?:ONLY\s+)?' + table + r'\s+ENABLE\s+ROW\s+LEVEL\s+SECURITY\s*;', body))
    policies = list(re.finditer(r'(?i)\bCREATE\s+POLICY\s+' + policy_name + r'\s+ON\s+' + table + r'(?=\s)[^;]*;', body))
    if len(alter) != 1 or len(policies) != 1:
        return 0.0, 'wymagane jedno ALTER TABLE i jedna polityka na dokumenty'
    # Po poprawnym ENABLE/CREATE nie może następować instrukcja wyłączająca
    # RLS lub zmieniająca/usuwająca politykę. To wciąż kontrola składni kilku
    # jawnych form, nie wykonanie SQL ani ogólny parser (dynamiczne SQL i inne
    # sposoby zmiany uprawnień nie są tu rozstrzygane).
    unsafe = (
        r'\bALTER\s+TABLE\s+(?:ONLY\s+)?' + table + r'\s+DISABLE\s+ROW\s+LEVEL\s+SECURITY\b',
        r'\b(?:ALTER|DROP)\s+POLICY\s+(?:IF\s+EXISTS\s+)?' + policy_name + r'\s+ON\s+' + table + r'(?![\w])',
    )
    if any(re.search(p,body,flags=re.I) for p in unsafe):
        return 0.0, 'dodatkowa instrukcja może wyłączyć RLS lub zmienić/usunąć politykę'
    if alter[0].start() > policies[0].start():
        return 0.0, 'najpierw ENABLE, potem CREATE POLICY'
    policy = policies[0].group()
    pat = (r'(?is)^\s*CREATE\s+POLICY\s+' + policy_name + r'\s+ON\s+' + table
           + r'\s+(?:AS\s+PERMISSIVE\s+)?(?:FOR\s+(?:SELECT|ALL)\s+)?(?:TO\s+PUBLIC\s+)?USING\s*\(\s*'
           + r'(?:' + column + r'\s*=\s*current_user|current_user\s*=\s*' + column + r')'
           + r'\s*\)\s*;\s*$')
    predicate = bool(re.fullmatch(pat, policy))
    from ..util import fold_diacritics
    normal=fold_diacritics(original.lower())
    default_deny = bool(re.search(r'default\s+deny|domysln\w*[^.\n]{0,60}(?:brak|odmow|zablok)|bez\s+polityk\w*[^.\n]{0,60}(?:nikt|brak|odmow|nie\s+(?:wid|zobacz))', normal))
    # Nie uznajemy samej nazwy mechanizmu, kiedy odpowiedź jawnie i bez
    # sprostowania zaprzecza jego obowiązywaniu. To lista kilku konstrukcji,
    # nie ogólne rozumienie negacji ani rozróżnianie wszystkich cytatów.
    denial=re.compile(r'\b(?:(?:nie\s+(?:ma|obowiazuje|zachodzi)|brak)\s+(?:tu\s+)?default\s+deny|default\s+deny\s+(?:nie\s+(?:obowiazuje|zachodzi|dziala)|jest\s+(?:bledn\w*|falszyw\w*)))\b')
    false_deny=False
    for m in denial.finditer(normal):
        prefix=normal[max(0,m.start()-35):m.start()]
        if re.search(r'(?:nieprawda|falsz|nie\s+jest\s+prawda)\s*[,,:]?\s*(?:ze\s+)?$',prefix):
            continue
        false_deny=True
    ok = predicate and default_deny and not false_deny
    return (1.0 if ok else 0.0), f'predykat wlasciciel=current_user={predicate} | default deny={default_deny} | jawne zaprzeczenie={false_deny}'

# --------------------------------------------------------------- dane do zadań
SKLEP_SETUP = """
CREATE TABLE klienci (
    id      int PRIMARY KEY,
    imie    text NOT NULL,
    miasto  text
);
CREATE TABLE zamowienia (
    id         int PRIMARY KEY,
    klient_id  int REFERENCES klienci(id),
    kwota      numeric(10,2) NOT NULL,
    data       date NOT NULL
);
INSERT INTO klienci VALUES (1,'Ala','Warszawa'), (2,'Bob','Kraków'), (3,'Cyril',NULL);
INSERT INTO zamowienia VALUES
    (10, 1, 100.00, '2026-01-05'),
    (11, 1, 250.00, '2026-02-10'),
    (12, 2,  50.00, '2026-02-11'),
    (13, 2, 400.00, '2026-03-01');
"""

# --------------------------------------------------------------- KOTLIN
KOTLIN_MAIN = '''fun main() {
    val liczby = listOf(3, 8, 1, 6, 2)
    println(liczby.sorted().joinToString(","))
    println(liczby.sum())
}
'''


def fill() -> None:
    register([
        # =========================================================== KOTLIN
        Task(key="kt-podstawy", domain="kotlin", kind="kotlin", difficulty=1,
             title="Kotlin: lista, sortowanie, sumowanie (banalne)",
             prompt=("Napisz w Kotlinie program, który dla listy `[3, 8, 1, 6, 2]` wypisze "
                     "dwie linie: elementy posortowane rosnąco, oddzielone przecinkami, "
                     "a potem ich sumę."),
             max_tokens=400,
             expected_stdout=["1,2,3,6,8", "20"],
             expect="1,2,3,6,8\n20",
             solution=KOTLIN_MAIN),

        Task(key="kt-dane-dane-klasa", domain="kotlin", kind="kotlin", difficulty=2,
             title="Kotlin: data class i filtrowanie",
             prompt=("Napisz program w Kotlinie: `data class Produkt(val nazwa: String, val cena: Double)`, "
                     "lista trzech produktów (chleb 4.5, maslo 7.25, mleko 3.0). Wypisz nazwy tych, "
                     "których cena jest większa niż 4.0 — jedna linia, oddzielone przecinkami, "
                     "w kolejności z listy."),
             max_tokens=450,
             expected_stdout=["chleb,maslo"],
             expect="chleb,maslo",
             solution='''data class Produkt(val nazwa: String, val cena: Double)

fun main() {
    val produkty = listOf(
        Produkt("chleb", 4.5),
        Produkt("maslo", 7.25),
        Produkt("mleko", 3.0)
    )
    println(produkty.filter { it.cena > 4.0 }.joinToString(",") { it.nazwa })
}'''),

        Task(key="kt-null-safety", domain="kotlin", kind="kotlin", difficulty=2,
             title="Kotlin: null safety i Elvis",
             prompt=("Napisz program, który dla `val a: String? = null` oraz `val b: String? = \"kot\"` "
                     "wypisze dwie linie: długość `a` z użyciem bezpiecznego wywołania i wartością "
                     "zastępczą `-1`, potem długość `b` (bez wartości zastępczej, ale z typem nie-null)."),
             max_tokens=700,
             expected_stdout=["-1", "3"],
             expect="-1\n3",
             solution='''fun main() {
    val a: String? = null
    val b: String? = "kot"
    println(a?.length ?: -1)
    println(requireNotNull(b).length)
}'''),

        Task(key="kt-pulapka-equals", domain="kotlin", kind="kotlin", difficulty=2,
             tags=["edge"],
             title="Kotlin: pułapka == vs === na napisach",
             prompt=("Napisz program, który utworzy dwa napisy o tej samej treści (`val a = \"abc\"`, "
                     "`val b = String(charArrayOf('a','b','c')`), a następnie wypisze trzy linie: "
                     "wynik `a == b`, wynik `a === b` i długość `a`."),
             max_tokens=450,
             expected_stdout=["true", "false", "3"],
             expect="true\nfalse\n3",
             solution='''fun main() {
    val a = "abc"
    val b = String(charArrayOf('a', 'b', 'c'))
    println(a == b)
    println(a === b)
    println(a.length)
}'''),

        Task(key="kt-when-wyrazenie", domain="kotlin", kind="kotlin", difficulty=1,
             title="Kotlin: when jako wyrażenie",
             prompt=("Napisz program z funkcją `ocena(punkty: Int): String`, która zwraca "
                     "`\"celujacy\"` dla >= 90, `\"dobry\"` dla >= 70, `\"dostateczny\"` dla >= 50, "
                     "inaczej `\"ndst\"`. Wypisz wynik dla 95 i 60, każdy w osobnej linii."),
             max_tokens=450,
             expected_stdout=["celujacy", "dostateczny"],
             kotlin_test_code='''object __LocalbenchOcenaProbe {
    @JvmStatic fun main(args: Array<String>) {
        for (n in listOf(-1, 0, 49, 50, 51, 69, 70, 71, 89, 90, 91, 100)) {
            println(ocena(n))
        }
    }
}''',
             expect="celujacy\ndostateczny",
             solution='''fun ocena(punkty: Int): String = when {
    punkty >= 90 -> "celujacy"
    punkty >= 70 -> "dobry"
    punkty >= 50 -> "dostateczny"
    else -> "ndst"
}

fun main() {
    println(ocena(95))
    println(ocena(60))
}'''),

        Task(key="kt-mapa-grupowanie", domain="kotlin", kind="kotlin", difficulty=3,
             title="Kotlin: groupBy i liczenie",
             prompt=("Masz listę słów: `[\"ala\", \"kot\", \"ala\", \"pies\", \"kot\", \"ala\"]`. "
                     "Wypisz pary `slowo=liczba` posortowane malejąco po liczbie, a przy równej "
                     "liczbie rosnąco po słowie — jedna linia, oddzielona spacjami."),
             max_tokens=500,
             expected_stdout=["ala=3 kot=2 pies=1"],
             expect="ala=3 kot=2 pies=1",
             solution='''fun main() {
    val slowa = listOf("ala", "kot", "ala", "pies", "kot", "ala")
    val wynik = slowa.groupingBy { it }.eachCount()
        .entries
        .sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })
        .joinToString(" ") { "${it.key}=${it.value}" }
    println(wynik)
}'''),

        Task(key="kt-pulapka-listof-var", domain="kotlin", kind="kotlin", difficulty=3,
             tags=["edge", "struktury"],
             title="Kotlin: pułapka mutowalności listy",
             prompt=("Napisz program: `val a = mutableListOf(1, 2, 3)`, `val b = a`, "
                     "`b.add(4)`. Wypisz `a.size`, potem `a == b`, potem zawartość `a` "
                     "oddzieloną przecinkami. Wyjaśnij w komentarzu, dlaczego tak jest."),
             max_tokens=1150,
             expected_stdout=["4", "true", "1,2,3,4"],
             expect="4\ntrue\n1,2,3,4",
             solution='''fun main() {
    val a = mutableListOf(1, 2, 3)
    val b = a          // ta sama instancja, nie kopia
    b.add(4)
    println(a.size)    // 4, bo a i b to ten sam obiekt
    println(a == b)
    println(a.joinToString(","))
}'''),

        # ========================================================= POSTGRES
        Task(key="pg-podstawy-select", domain="postgres", kind="postgres", difficulty=1,
             title="PostgreSQL: SELECT z filtrem i sortowaniem",
             prompt=("W tabeli `klienci(id, imie, miasto)` wypisz `imie` klientów, którzy mają "
                     "miasto różne od NULL, posortowanych rosnąco po `imie`. Zwróć samo zapytanie SQL."),
             max_tokens=300,
             sql_setup=SKLEP_SETUP,
             sql_expected=[("Ala",), ("Bob",)],
             expect="SELECT imie FROM klienci WHERE miasto IS NOT NULL ORDER BY imie;",
             solution="SELECT imie FROM klienci WHERE miasto IS NOT NULL ORDER BY imie"),

        Task(key="pg-pulapka-null", domain="postgres", kind="postgres", difficulty=2,
             tags=["edge"],
             title="PostgreSQL: pułapka NULL w porównaniu",
             prompt=("W tabeli `klienci(id, imie, miasto)` jeden klient ma `miasto = NULL`. "
                     "Ile wierszy zwróci `SELECT count(*) FROM klienci WHERE miasto <> 'Warszawa'`? "
                     "Zwróć zapytanie SELECT, które poda poprawną liczbę klientów **nie** z Warszawy, "
                     "łącznie z tymi bez miasta. Wynik ma być jedną liczbą."),
             max_tokens=350,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(2,)],
             expect="2 — bo `NULL <> 'Warszawa'` daje NULL (nie TRUE). Trzeba "
                    "`WHERE miasto <> 'Warszawa' OR miasto IS NULL` albo `WHERE miasto IS DISTINCT FROM 'Warszawa'`.",
             solution="SELECT count(*) FROM klienci WHERE miasto IS DISTINCT FROM 'Warszawa'"),

        Task(key="pg-agregacja-having", domain="postgres", kind="postgres", difficulty=2,
             title="PostgreSQL: GROUP BY + HAVING",
             prompt=("W tabelach `klienci` i `zamowienia(klient_id, kwota)` wypisz `imie` oraz sumę "
                     "kwot zamówień dla klientów, których suma przekracza 200, posortowane malejąco "
                     "po sumie. Kolumny wyniku: `imie`, `suma`."),
             max_tokens=400,
             sql_setup=SKLEP_SETUP + "\nINSERT INTO klienci VALUES (4, 'Ala', 'Lodz');\nINSERT INTO zamowienia VALUES (14, 4, 300.00, '2026-04-01');\n",
             sql_expected=[("Bob", 450.00), ("Ala", 350.00), ("Ala", 300.00)],
             expect="SELECT k.imie, sum(z.kwota) AS suma FROM klienci k "
                    "JOIN zamowienia z ON z.klient_id = k.id GROUP BY k.id, k.imie "
                    "HAVING sum(z.kwota) > 200 ORDER BY suma DESC;",
             solution="""
SELECT k.imie, sum(z.kwota) AS suma
FROM klienci k
JOIN zamowienia z ON z.klient_id = k.id
GROUP BY k.id, k.imie
HAVING sum(z.kwota) > 200
ORDER BY suma DESC
"""),

        Task(key="pg-window-function", domain="postgres", kind="postgres", difficulty=3,
             title="PostgreSQL: funkcja okna (narastająca suma)",
             prompt=("Dla tabeli `zamowienia(id, kwota, data)` wypisz `id`, `kwota` oraz narastającą "
                     "sumę kwot (`suma_narastajaca`) w kolejności po `id`. Posortuj wynik po `id`."),
             max_tokens=700,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(10, 100.00, 100.00), (11, 250.00, 350.00),
                           (12, 50.00, 400.00), (13, 400.00, 800.00)],
             expect="SELECT id, kwota, sum(kwota) OVER (ORDER BY id) AS suma_narastajaca "
                    "FROM zamowienia ORDER BY id;",
             solution="""
SELECT id, kwota, sum(kwota) OVER (ORDER BY id) AS suma_narastajaca
FROM zamowienia
ORDER BY id
"""),

        Task(key="pg-generate-series", domain="postgres", kind="postgres", difficulty=2,
             title="PostgreSQL: generate_series i filtr",
             prompt=("Wypisz liczby parzyste z zakresu 1–10 włącznie, każdą w osobnym wierszu, "
                     "w kolumnie `n`, rosnąco. Skorzystaj z `generate_series`. Wynik to 5 wierszy."),
             max_tokens=300,
             sql_setup="",
             pg_require_series=True,
             sql_required_columns={0: "n"},
             sql_expected=[(2,), (4,), (6,), (8,), (10,)],
             expect="SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n;",
             solution="SELECT n FROM generate_series(1, 10) AS n WHERE n % 2 = 0 ORDER BY n"),

        Task(key="pg-pulapka-limit-offset", domain="postgres", kind="postgres", difficulty=2,
             tags=["edge"],
             title="PostgreSQL: pułapka LIMIT bez ORDER BY",
             prompt=("Chcesz „3 najdroższe zamówienia”. Kolega napisał "
                     "`SELECT id, kwota FROM zamowienia LIMIT 3`. Wyjaśnij jednym zdaniem, dlaczego "
                     "to nie gwarantuje najdroższych, i podaj poprawne zapytanie zwracające 3 wiersze. "
                     "Zwróć samo zapytanie SQL (z ORDER BY DESC)."),
             max_tokens=400,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(13, 400.00), (11, 250.00), (10, 100.00)],
             expect="LIMIT bez ORDER BY zwraca dowolne wiersze (kolejność nieokreślona). "
                    "Poprawnie: SELECT id, kwota FROM zamowienia ORDER BY kwota DESC LIMIT 3;",
             solution="SELECT id, kwota FROM zamowienia ORDER BY kwota DESC LIMIT 3"),

        Task(key="pg-typ-jsonb", domain="postgres", kind="postgres", difficulty=3,
             title="PostgreSQL: jsonb i operator ->>",
             prompt=("Tabela `zdarzenia(id int, dane jsonb)` z wierszem "
                     "`(1, '{\"typ\":\"login\",\"czas\":12}')`. Wypisz `typ` z JSON-a jako tekst "
                     "w kolumnie `typ` oraz `czas` jako liczbę całkowitą w kolumnie `czas`. "
                     "Jedna linia wyniku."),
             max_tokens=350,
             sql_setup="""
CREATE TABLE zdarzenia (id int, dane jsonb);
INSERT INTO zdarzenia VALUES (1, '{"typ":"login","czas":12}');
""",
             sql_expected=[("login", 12)],
             sql_required_columns={0: "typ", 1: "czas"},
             pg_required_types={0: (25, 1043), 1: (20, 21, 23)},
             expect="SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia;",
             solution="SELECT dane->>'typ' AS typ, (dane->>'czas')::int AS czas FROM zdarzenia"),

        Task(key="pg-rls-statycznie", domain="postgres", kind="text", difficulty=3,
             tags=["statyczna", "edge"],
             title="PostgreSQL: RLS — polityka dopasowana do użytkownika",
             prompt=("Tabela `dokumenty(id, wlasciciel text, tresc text)` ma być odfiltrowana na "
                     "poziomie bazy tak, aby każdy widział wyłącznie własne wiersze. Napisz dwa "
                     "polecenia SQL: pierwsze włącza mechanizm bezpieczeństwa wierszy, drugie "
                     "definiuje regułę dopuszczającą wiersze, gdzie kolumna `wlasciciel` równa się "
                     "aktualnemu użytkownikowi sesji. Wyjaśnij, jaki jest stan domyślny po samym "
                     "włączeniu mechanizmu."),
             max_tokens=450,
             evaluator=_rls_owner_policy,
             expect="ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY; CREATE POLICY wlasciciel_polityka "
                    "ON dokumenty FOR SELECT USING (wlasciciel = current_user); Sam ENABLE nic nie "
                    "przefiltruje — bez polityki obowiązuje default deny dla ról podlegających RLS, "
                    "a superuser/owner i tak RLS omija.",
             solution="ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n"
                      "CREATE POLICY wlasciciel_select ON dokumenty FOR SELECT USING (wlasciciel = current_user);\n"
                      "Samo ENABLE włącza default deny dla użytkowników podlegających RLS. "
                      "Właściciel tabeli zwykle omija RLS, podobnie jak superuser i role BYPASSRLS; "
                      "polityka USING decyduje, które wiersze są widoczne pozostałym."),

        Task(key="pg-pulapka-count-null", domain="postgres", kind="postgres", difficulty=2,
             tags=["edge"],
             title="PostgreSQL: count(*) vs count(kolumna)",
             prompt=("W tabeli `klienci(id, imie, miasto)` jeden wiersz ma `miasto = NULL`. "
                     "Wypisz jedną linię z dwiema kolumnami: `wszyscy` = liczba wszystkich klientów "
                     "oraz `z_miastem` = liczba klientów mających niepuste miasto."),
             max_tokens=300,
             sql_setup=SKLEP_SETUP,
             sql_expected=[(3, 2)],
             expect="SELECT count(*) AS wszyscy, count(miasto) AS z_miastem FROM klienci;",
             solution="SELECT count(*) AS wszyscy, count(miasto) AS z_miastem FROM klienci"),
    ])
