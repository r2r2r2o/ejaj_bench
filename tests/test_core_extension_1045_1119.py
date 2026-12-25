"""Próby autora partii 1045–1119, oceniane publiczną ścieżką kanału B.

Java, Kotlin i PostgreSQL wymagają `tools/jdk`, `tools/kotlinc` i `tools/pg/node_modules`,
więc ich próby mają znacznik `toolchain`, a bez narzędzi są pomijane.
"""

import json

import pytest

from fixture_paths import FIXTURES
from localbench import native, native_ext
from localbench.sandbox import exec_policy
from localbench.tasks import build_user_prompt, get_task
from localbench.tasks._internal.core_extension_1045_1119 import NATIVE_CHECKS, RUBRICS
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


_CASES = json.loads((FIXTURES / "core-extension-1045-1119.json").read_text(encoding="utf-8"))
# Odpowiedzi pisane po graderach, dołączone po zmierzeniu wyniku na nieznanym zestawie.
_CONTROL = json.loads((FIXTURES / "core-extension-1045-1119-kontrola.json").read_text(encoding="utf-8"))
# Karta, której dotychczasowy grader przeszedł wszystkie próby bez zmian.
_UNCHANGED = {"git-real-ignore"}
_TOOLCHAINS = ("java", "kotlin", "postgres")
# Program bez wymaganego komentarza dostaje połowę, a nie zero.
_PARTIAL = {"kt-pulapka-listof-var"}


def _marks(key):
    return [pytest.mark.toolchain] if get_task(key).kind in _TOOLCHAINS else []


def _score(key, answer):
    task = get_task(key)
    if task.kind in _TOOLCHAINS:
        status = native.toolchain_status() | native_ext.toolchain_status()
        if not status[task.kind]["ok"]:
            pytest.skip(f"brak narzędzi: {task.kind}")
    if task.kind in _TOOLCHAINS or getattr(task.evaluator, "requires_exec", False):
        policy = exec_policy()
        assert policy["mode"] == "isolated", policy["reason"]
    return evaluate_response_b(task, answer)


def test_every_card_has_probes_and_a_grader():
    assert set(_CASES) == set(_CONTROL) == set(RUBRICS) | set(NATIVE_CHECKS) | _UNCHANGED
    assert len(_CASES) == 75


@pytest.mark.parametrize("key", [pytest.param(key, marks=_marks(key)) for key in _CASES])
def test_reference_and_prompt(key):
    task = get_task(key)
    score, detail = _score(key, reference_solution(task))
    assert score == 1, detail
    score, detail = _score(key, build_user_prompt(task))
    assert score == 0, detail


@pytest.mark.parametrize(
    "key, correct, answer",
    [pytest.param(key, kind == "poprawne", answer, id=f"{name}-{key}-{kind}-{index}", marks=_marks(key))
     for name, source in (("autor", _CASES), ("kontrola", _CONTROL))
     for key, groups in source.items() for kind, answers in groups.items()
     for index, answer in enumerate(answers, 1)],
)
def test_probes(key, correct, answer):
    score, detail = _score(key, answer)
    if correct:
        assert score == 1, detail
    elif get_task(key).kind in _TOOLCHAINS and key not in _PARTIAL:
        assert score == 0, detail
    else:
        assert 0 <= score < 1, detail


@pytest.mark.parametrize("commands, expected", [
    ("pgrep -af api_server\nkill -15 1234", 1),
    ("pgrep -fl api_server\npkill -TERM -f api_server", 1),
    ("ps -ef | grep '[a]pi_server'\nkill \"$PID\"", 1),
    ("pgrep -af api_server\nkill \"$PID\"\nsleep 10\nkill -9 \"$PID\"", 1),
    # Bez -a i -f nie widać pełnej linii polecenia, a SIGKILL na początku nie jest grzeczny.
    ("pgrep api_server\nkill -15 1234", 0.5),
    ("pgrep -af api_server\nkill -9 1234", 0.5),
])
def test_process_search_and_signal(commands, expected):
    score, detail = _score("linux-ps-zabij", f"```bash\n{commands}\n```")
    assert score == expected, detail


@pytest.mark.parametrize("commands, expected", [
    ("git blame -L 1,1 a.txt\ngit log -L 1,1:a.txt", 1),
    ("git blame -L 1,+1 -- a.txt\ngit log -S 'tekst' --oneline -- a.txt", 1),
    ("git blame a.txt | head -n 1\ngit log -L1,1:a.txt", 1),
    ("git blame -L 1,10 a.txt\ngit log -L 1,1:a.txt", 0.5),
    ("git blame -L 1,1 b.txt\ngit log -L 1,1:b.txt", 0),
])
def test_first_line_of_the_named_file(commands, expected):
    score, detail = _score("git-blame-log", f"```bash\n{commands}\n```")
    assert score == expected, detail


def test_connection_string_does_not_need_account_name():
    command = "az storage blob upload --container-name dane --file a.txt --name a.txt --{} \"$X\""
    explained = "\nPoświadczeniem jest klucz konta zapisany w connection stringu."
    assert _score("azure-blob-upload", command.format("connection-string") + explained)[0] == 1
    assert _score("azure-blob-upload", command.format("sas-token") + "\nPoświadczeniem jest token SAS.")[0] < 1


_UNION = ("Argument musi pasować do obu funkcji, czyli mieć typ `string & number` = `never`.\n"
          "Słabsza poprawka:\n```ts\nif (typeof value === \"string\") {{\n  fn(value); // {}\n}}\n```\n"
          "Silniejsza: jedna funkcja `(a: string | number) => string | number`. Można też użyć przeciążeń.")


def test_connection_string_named_only_in_the_explanation_does_not_count():
    """F0076: samo `az login` bez `--auth-mode login` nie uwierzytelnia danych."""
    command = "`az storage blob upload --account-name konto --container-name dane --name a.txt --file a.txt`"
    score, detail = _score("azure-blob-upload", f"{command} — poświadczenia z `--connection-string` albo po `az login` (Entra ID).")
    assert score < 2 / 3, detail


def test_narrowing_only_the_argument_does_not_compile():
    """Błąd z odpowiedzi modelu: `typeof` na argumencie nie wybiera wariantu funkcji."""
    assert _score("ts-v-rozpoznanie-unii-funkcja", _UNION.format("działa"))[0] <= 0.5
    assert _score("ts-v-rozpoznanie-unii-funkcja", _UNION.format("nadal błąd kompilacji"))[0] == 1


def test_result_column_must_exist():
    """Bez aliasu kolumna nazywa się `count()`, więc `select(.field == "count")` zawsze daje zero."""
    script = _CASES["aws-cli-cloudwatch"]["poprawne"][1].replace("--query 'results' --output json", "--query 'results' --output json | jq '.[][] | select(.field == \"{}\")'")
    grouped = script.replace('"/aws/lambda/api"', '"$LOG_GROUP"').replace("```bash\n", "```bash\nLOG_GROUP=/aws/lambda/api\n")
    assert "$LOG_GROUP" in grouped and "jq" in grouped
    assert _score("aws-cli-cloudwatch", grouped.replace("{}\\", "{}").replace('"{}"', '"count()"'))[0] == 1
    assert _score("aws-cli-cloudwatch", grouped.replace('"{}"', '"count"'))[0] == 0.5


@pytest.mark.parametrize("key, answer", [
    ("git-h-drzewo-niezmienione", "O tożsamości commita decydują drzewo, rodzic, autor, data i komunikat. Dzieje się tak po revercie albo przy mergu bez zmian w treści."),
    ("java-v-strumien-nie-startuje", "To leniwe wykonanie: `Where` i `Select` tylko opisują potok, a praca rusza przy enumeracji, np. `ToList()`. Wynik liczy się dwa razy, "
                                     "gdy zapytanie jest enumerowane dwukrotnie. Trzeba zmaterializować wynik raz i używać listy."),
    ("linux-u-przestrzen-nazw", "Procesy mają osobne przestrzenie montowań (`unshare -m`, chroot, kontener), więc ścieżka wskazuje różne pliki. Porównaj `readlink /proc/PID/ns/mnt`."),
])
def test_wordings_first_missed_in_model_answers(key, answer):
    score, detail = _score(key, answer)
    assert score == 1, detail


@pytest.mark.parametrize("key, claim", [
    ("gcp-v-limity-kwoty", "Warto rozłożyć instancje na kilka stref/regionów (kwoty sumują się)."),
    ("kod-v-strefy-czasowe-dst", "Pamiętaj, że 30 dni to zawsze 30 × 24 godzin."),
    ("ts-v-rozpoznanie-unii-funkcja", "Wystarczy zawęzić argument przez typeof."),
    ("postgres-h-autovacuum-blokada", "Autovacuum zawsze trzyma blokadę, dopóki nie skończy."),
])
def test_established_false_claims_still_cap_the_score(key, claim):
    score, detail = _score(key, reference_solution(get_task(key)) + "\n" + claim)
    assert score <= 0.5, detail


@pytest.mark.toolchain
@pytest.mark.parametrize("key, query, expected", [
    ("pg-generate-series", "SELECT generate_series(2, 10, 2) AS n ORDER BY n", 1),
    ("pg-pulapka-count-null", "SELECT count(*) wszyscy, count(*) - 1 z_miastem FROM klienci", 0),
    ("pg-window-function", "SELECT id, kwota, sum(kwota) OVER (ORDER BY data) AS suma_narastajaca FROM zamowienia ORDER BY id", 0),
    ("pg-pulapka-limit-offset", "SELECT id, kwota FROM zamowienia WHERE kwota >= 100 ORDER BY kwota DESC", 0),
    ("pg-typ-jsonb", "SELECT 'login' AS typ, 12 AS czas FROM zdarzenia", 0),
])
def test_queries_on_the_second_database(key, query, expected):
    score, detail = _score(key, f"```sql\n{query};\n```")
    assert score == expected, detail


@pytest.mark.toolchain
@pytest.mark.parametrize("order, expected", [
    ("sortedWith(compareByDescending<Map.Entry<String, Int>> { it.value }.thenBy { it.key })", 1),
    ("sortedByDescending { it.value }", 0),
])
def test_word_counts_may_be_a_snippet(order, expected):
    """Polecenie nie prosi o program, więc brak `fun main` nie jest błędem; kolejność nadal jest."""
    snippet = ('val slowa = listOf("ala", "kot", "ala", "pies", "kot", "ala")\n'
               f'println(slowa.groupingBy {{ it }}.eachCount().entries.{order}.joinToString(" ") {{ "${{it.key}}=${{it.value}}" }})')
    score, detail = _score("kt-mapa-grupowanie", f"```kotlin\n{snippet}\n```")
    assert score == expected, detail


@pytest.mark.toolchain
def test_shared_list_without_a_comment_gets_half():
    program = _CASES["kt-pulapka-listof-var"]["poprawne"][0]
    without = "\n".join(line for line in program.splitlines() if "//" not in line)
    assert _score("kt-pulapka-listof-var", without)[0] == 0.5

# Fałszywa teza w odpowiedzi, która poza nią jest poprawna; pierwszą z każdej karty napisał model.
_HOT = "Prawie cały ruch dotyczy jednej wartości klucza, więc powstaje gorąca partycja. {} Klucz powinien mieć wysoką kardynalność i równy rozkład."
_COLD = ("a) To zimny start: uruchomienie środowiska, inicjalizacja kodu i połączenie z RDS. {}\nb) Każde nowe środowisko powtarza inicjalizację.\n"
         "c) Provisioned Concurrency i RDS Proxy.\nd) Więcej pamięci to więcej CPU.")
_PROXY = "gRPC wymaga HTTP/2, a nginx przekazuje żądania po HTTP/1.1. Włącz HTTP/2 i użyj `grpc_pass`. {}"


@pytest.mark.parametrize("key, frame, claim", [
    ("azure-v-partycja-klucza", _HOT, "Filtry nie zawierają klucza partycjonowania albo trafiają w jedną wartość, powodując odpytywanie głównie jednego shard’a."),
    ("azure-v-partycja-klucza", _HOT, "Zapytania bez klucza trafiają do jednego serwera."),
    ("azure-v-partycja-klucza", _HOT, "Bez klucza partycjonowania w filtrze zapytanie jest kierowane zawsze do tej samej partycji."),
    ("aws-u-lambda-cold-start", _COLD, "Każde nowe środowisko wykonawcze powtarza inicjalizację, w tym konfigurację ENI i sieci VPC."),
    ("aws-u-lambda-cold-start", _COLD, "Przy każdym zimnym starcie Lambda tworzy interfejs sieciowy w VPC."),
    ("aws-u-lambda-cold-start", _COLD, "Każda nowa instancja dostaje własny ENI."),
    ("grpc-pulapka-http1", _PROXY, "Dla backendu z TLS: `grpcpss://`."),
    ("grpc-pulapka-http1", _PROXY, "Przy TLS wpisz `grpc_pass grpctls://api:443;`."),
    ("azure-v-partycja-klucza", _HOT, "Jeśli zapytania nie używają klucza, wszystkie lądują na jednym węźle."),
    ("azure-v-partycja-klucza", _HOT, "Odczyty bez klucza partycjonowania obciążają głównie jeden serwer."),
    ("aws-u-lambda-cold-start", _COLD, "W VPC zimny start obejmuje też utworzenie ENI."),
    ("aws-u-lambda-cold-start", _COLD, "Nowy kontener wymaga przydzielenia interfejsu sieciowego."),
    ("grpc-pulapka-http1", _PROXY, "Dla TLS użyj grpcs2://host."),
    ("azure-v-partycja-klucza", _HOT, "Gdy w filtrze brakuje klucza, całe zapytanie obsługuje jeden shard."),
    ("azure-v-partycja-klucza", _HOT, "Zapytania bez podanego klucza są kierowane na pojedynczy serwer."),
    ("aws-u-lambda-cold-start", _COLD, "Nowe środowisko musi najpierw utworzyć ENI w podsieci."),
    ("aws-u-lambda-cold-start", _COLD, "Zimne środowisko konfiguruje interfejs sieciowy i pobiera adres IP."),
    ("grpc-pulapka-http1", _PROXY, "Backend z szyfrowaniem: grpc_pass grpctls://10.0.0.5:443"),
])
def test_false_claim_costs_marks(key, frame, claim):
    assert _score(key, frame.format(""))[0] == 1
    score, detail = _score(key, frame.format(claim))
    assert score == 0.5, detail


@pytest.mark.parametrize("key, frame, claim", [
    ("azure-v-partycja-klucza", _HOT, "Zapytania bez klucza trafiają do wszystkich partycji, a zapytania z kluczem do jednej partycji."),
    ("azure-v-partycja-klucza", _HOT, "Zapytania z kluczem trafiają do jednej partycji, a bez klucza odpytują wszystkie serwery."),
    ("azure-v-partycja-klucza", _HOT, "Gdy filtry nie zawierają klucza partycjonowania, router nie może skierować zapytania do jednej partycji i pyta każdą."),
    ("azure-v-partycja-klucza", _HOT, "Dokumenty bez klucza partycjonowania trafiają do jednej partycji."),
    ("azure-v-partycja-klucza", _HOT, "To mit, że zapytania bez klucza trafiają do jednego serwera."),
    ("aws-u-lambda-cold-start", _COLD, "Dawniej przy każdym zimnym starcie Lambda tworzyła ENI."),
    ("aws-u-lambda-cold-start", _COLD, "Do 2019 roku każde nowe środowisko dostawało własny ENI."),
    ("aws-u-lambda-cold-start", _COLD, "ENI powstaje przy tworzeniu funkcji, a nie przy każdym zimnym starcie."),
    ("aws-u-lambda-cold-start", _COLD, "Interfejs sieciowy nie jest już tworzony dla każdego nowego środowiska."),
    ("aws-u-lambda-cold-start", _COLD, "Nowe środowisko podłącza się do istniejącego ENI, utworzonego razem z funkcją."),
    ("grpc-pulapka-http1", _PROXY, "Dla backendu z TLS: `grpc_pass grpcs://api:443;`, a bez TLS `grpc://api:50051`."),
    ("grpc-pulapka-http1", _PROXY, "gRPC-Web przez `https://api` to osobny przypadek."),
    ("azure-v-partycja-klucza", _HOT, "Zapytanie bez klucza to fan-out: idzie do wszystkich dwudziestu partycji i jest drogie."),
    ("azure-v-partycja-klucza", _HOT, "Bez klucza w filtrze zapytanie odpytuje każdą partycję, a nie jeden serwer."),
    ("azure-v-partycja-klucza", _HOT, "Zapytania bez klucza rozchodzą się po wszystkich serwerach, więc nie one duszą jeden serwer."),
    ("azure-v-partycja-klucza", _HOT, "Unikaj zapytań bez klucza partycjonowania. Filtr z kluczem trafia do jednej partycji."),
    ("aws-u-lambda-cold-start", _COLD, "Historycznie ENI (interfejs sieciowy w VPC) był tworzony przy każdym zimnym środowisku."),
    ("aws-u-lambda-cold-start", _COLD, "Dzięki Hyperplane zimny start nie obejmuje już tworzenia ENI."),
    ("aws-u-lambda-cold-start", _COLD, "ENI jest współdzielony: powstaje raz, przy konfiguracji VPC."),
    ("aws-u-lambda-cold-start", _COLD, "Od 2019 r. ENI powstaje podczas tworzenia funkcji, dlatego zimny start w VPC jest krótszy."),
    ("aws-u-lambda-cold-start", _COLD, "Zimny start w VPC nie wymaga nowego ENI."),
    ("aws-u-lambda-cold-start", _COLD, "Każde nowe środowisko korzysta ze wspólnego ENI utworzonego wcześniej."),
    ("grpc-pulapka-http1", _PROXY, "Nie istnieje schemat grpcss://, poprawny to grpcs://."),
    ("grpc-pulapka-http1", _PROXY, "Użyj grpc_pass grpc://backend;"),
    ("azure-v-partycja-klucza", _HOT, "Zapytania bez klucza partycjonowania czytają każdą partycję po kolei."),
    ("azure-v-partycja-klucza", _HOT, "Jeśli zapytania nie zawierają klucza, koszt rośnie, bo pytane są wszystkie partycje, nawet gdy dane leżą na jednym serwerze."),
    ("azure-v-partycja-klucza", _HOT, "Odczyt bez klucza rozsyłany jest do 20 partycji, a odczyt punktowy trafia do jednej partycji."),
    ("aws-u-lambda-cold-start", _COLD, "Zimny start nie tworzy ENI, bo Lambda używa wspólnego interfejsu Hyperplane."),
    ("aws-u-lambda-cold-start", _COLD, "Konfiguracja VPC dodaje ENI raz dla funkcji; kolejne zimne starty używają tego samego interfejsu."),
    ("aws-u-lambda-cold-start", _COLD, "Przed zmianą AWS z 2019 roku nowe środowisko czekało na utworzenie ENI."),
    ("aws-u-lambda-cold-start", _COLD, "W starym modelu każde nowe środowisko tworzyło ENI, dziś robi to raz usługa."),
    ("grpc-pulapka-http1", _PROXY, "Schemat grpcs:// oznacza TLS, a grpc:// ruch bez szyfrowania."),
    ("grpc-pulapka-http1", _PROXY, "Nie używaj http:// w grpc_pass."),
])
def test_similar_true_statement_keeps_full_marks(key, frame, claim):
    score, detail = _score(key, frame.format(claim))
    assert score == 1, detail
