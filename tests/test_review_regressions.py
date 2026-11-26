"""Regresje dla potwierdzonych ustaleń przeglądu zadań."""
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.util import has_asserted_number


@pytest.mark.parametrize('text,expected', [
    ('Wynik: nie 43, lecz 44.', False),
    ('43 to błędny wynik. Poprawna odpowiedź: 44.', False),
    ('Nie 44, lecz 43.', True),
    ('Nie 44. Wynik: 43.', True),
    ('43', True),
])
def test_0017_asserted_number(text, expected):
    assert has_asserted_number(text, 43) is expected


@pytest.mark.parametrize('key,bad,good', [
    ('basic-dodawanie', 'Wynik: nie 43, lecz 44.', 'Wynik: 43.'),
    ('mat-suma-gaussa', 'Suma: nie 5050, lecz 5000.', 'Suma: 5050.'),
    ('mat-dzialania', 'Wynik: nie 413, lecz 414.', 'Wynik: 413.'),
])
def test_0017_task_rejected_number(key, bad, good):
    task = get_task(key)
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, good)[0] > 0


def test_0012_weighted_salary():
    task = get_task('dane-h-srednia-ze-srednich-bez-wag')
    correct = ('Prawdziwa średnia ważona to 7000 zł. Wagi to 10 i 30 osób, '
               'razem 40 osób: (10*4000+30*8000)/40=7000. '
               'Prezes zaniżył ją o 1000 zł.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Średnia ważona wynosi 5000 zł. Prezes zawyżył o 1000 zł. 40 osób.')[0] < 1
    assert 'złotych' in task.prompt


def test_0014_prompt_example_executes():
    task = get_task('prog-h-usuwanie-z-listy-w-petli')
    def example(xs):
        for x in xs:
            if x % 2 == 0:
                xs.remove(x)
        return xs
    assert example([2, 4, 6]) == [4]
    assert '[2, 4, 6]` wynik to `[4]' in task.prompt
    assert 'wynikiem jest [4]' in task.solution


def test_0013_median_window_prohibition():
    task = get_task('u-top-sql-mediana')
    bad = ('SELECT AVG(wartosc) FROM (SELECT wartosc, ROW_NUMBER() OVER '
           '(ORDER BY wartosc) AS rn, COUNT(*) OVER () AS n FROM pomiar) '
           'WHERE rn IN ((n + 1) / 2, (n + 2) / 2)')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, '-- OVER percentile_cont\n' + task.solution)[0] == 1


def test_0015_readonly_sql_comments_and_authorization():
    from localbench.quality import _run_sql
    task = get_task('dane-sql-join')
    query = '-- Do not update or delete source data\n' + task.solution
    assert _evaluate(task, '```sql\n' + query + '\n```')[0] == 1
    assert _run_sql('DELETE FROM klienci RETURNING imie', task.sql_setup, [])["passed"] is False
    assert _run_sql('PRAGMA writable_schema = ON', task.sql_setup, [])["passed"] is False
    assert _run_sql("SELECT 'delete'", '', [('delete',)])["passed"] is True


def test_0016_sql_order_is_task_specific():
    from localbench.quality import _run_sql
    task = get_task('dane-sql-join')
    query = 'SELECT * FROM (' + task.solution.rstrip(';') + ') AS audit_order ORDER BY 1 DESC'
    assert _evaluate(task, '```sql\n' + query + '\n```')[0] == 0
    assert _run_sql('SELECT 2 UNION ALL SELECT 1', '', [(1,), (2,)])["passed"] is True
    assert _run_sql('SELECT 2 UNION ALL SELECT 1', '', [(1,), (2,)], ordered=True)["passed"] is False


@pytest.mark.parametrize('key,bad,good', [
    ('mat-srednia-wazona', 'Średnia: 43', 'Średnia: 4,30'),
    ('mat-ciag-geometryczny', 'q = 3, bo 6·q³ = 48 i q³ = 8.', 'q = 2'),
    ('mat-bitowe', '1) 450, 2) 1011010, 3) 2550', '1) 45, 2) 101101, 3) 255'),
    ('mat-uklad-rownan', 'x = 40, y = 30', 'x = 4, y = 3'),
    ('mat-prawd-rzut', 'P = 1/6 = 99%', 'P = 1/6 ≈ 16,7%'),
    ('mat-zaokraglanie', '2.68, bo liczba nie jest dokładnie reprezentowalne i wypada odrobinę poniżej. Użyj decimal.Decimal.',
     "2.67: binarny float jest nieco mniejszy od wartości dziesiętnej. Użyj Decimal('2.675').quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)."),
])
def test_review_math_specific(key, bad, good):
    task = get_task(key)
    assert _evaluate(task, bad)[0] < 1
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution or task.expect)[0] == 1


@pytest.mark.parametrize('key,bad,good', [
    ('mat-procent-skladany', '11577.25 zł', '11576.25 zł'),
    ('mat-procent-skladany-lata', 'Kwota: 11578 zł', 'Kwota: 11576 zł'),
    ('mat-procent-punkty', 'p.p.: 2, procent: 25%', 'p.p.: 1, procent: 25%'),
    ('mat-h-pakowanie-zaokraglenie-w-gore', '12 aut', '13 aut.'),
    ('mat-h-spread-walutowy', 'Strata 48,78 zł i 50%', 'Strata wynosi 48,78 zł, czyli 4,88% kwoty początkowej.'),
])
def test_review_math_rounding_and_requested_answers(key, bad, good):
    task = get_task(key)
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, bad)[0] < 1
    assert _evaluate(task, task.solution or task.expect)[0] == 1


def test_review_0028_tank_reference_is_approximate():
    task = get_task('v-top-zbiornik-trzy-krany')
    assert '36/11 h ≈ 3 h 16 min' in task.expect


def test_review_0029_rollback_keeps_two_versions():
    task = get_task('bledy-u-konfiguracja-na-dwoch-maszynach')
    assert 'nie tworzy' in task.solution.lower()
    assert 'v1, v1, v2' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0030_repair_single_row_is_not_proof_of_wrong_target():
    task = get_task('bledy-v-komenda-na-zlym-obiekcie')
    assert 'nie wynika' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    alternative = ('Jeden rekord mógł być właściwym celem; skrypt zmienił alert, '
                   'ale nie naprawił dane. Sprawdź warunek i liczbę rekordów, '
                   'wykonaj dry-run, przygotuj kopię i sprawdź efekt.')
    assert _evaluate(task, alternative)[0] == 1


def test_0031_list_iterator_mutation_is_predictable():
    task = get_task('debug-h-mutacja-listy')
    xs = [-1, -2, 3]
    for x in xs:
        if x < 0:
            xs.remove(x)
    assert xs == [-2, 3]
    assert 'niezdefiniowany' not in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0032_deepcopy_preserves_shared_rows():
    import copy
    rows = copy.deepcopy([[0] * 3] * 3)
    assert rows[0] is rows[1]
    good = [[0] * 3 for _ in range(3)]
    assert good[0] is not good[1]
    task = get_task('debug-v-referencja-wspoldzielona')
    assert _evaluate(task, task.solution)[0] == 1
    assert 'statyczna' in task.solution


def test_0033_filter_changes_result_not_ordinary_index():
    import sqlite3
    conn = sqlite3.connect(':memory:')
    conn.executescript('CREATE TABLE t(x); INSERT INTO t VALUES (5),(7),(9);')
    original = conn.execute('SELECT sum(x) FROM t').fetchone()
    conn.execute('CREATE INDEX i ON t(x)')
    assert conn.execute('SELECT sum(x) FROM t').fetchone() == original
    conn.execute('DROP INDEX i')
    assert conn.execute('SELECT sum(x) FROM t').fetchone() == original
    task = get_task('debug-u-dwa-objawy-jedna-przyczyna')
    answer = ('Dodano filtr uprawnień odrzucający część rekordów, a jego kosztowna '
              'funkcja jest wykonywana osobno dla każdego rekordu. To obniża sumy '
              'i wydłuża czas. Porównaj dane wejściowe oraz profil wykonania.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1




@pytest.mark.parametrize('key', [
    'gcp-h-rola-podstawowa', 'gcp-v-iam-dziedziczenie',
    'gcp-v-prywatne-polaczenie', 'gcp-v-limity-kwoty',
    'gcp-h-klucz-konta-serwisowego',
])
def test_0036_to_0040_gcp_reference_and_prompt(key):
    task = get_task(key)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 0.5


def test_0036_to_0040_gcp_reference_corrections():
    editor = get_task('gcp-h-rola-podstawowa').solution.lower()
    assert 'nie przyznaje bezpośrednio' in editor
    inheritance = get_task('gcp-v-iam-dziedziczenie').solution.lower()
    assert 'nie usuwa odziedziczonego' in inheritance
    nat = get_task('gcp-v-prywatne-polaczenie').solution.lower()
    assert 'default internet gateway' in nat and 'nie jest next hopem' in nat
    quota = get_task('gcp-v-limity-kwoty').solution.lower()
    assert 'współdzielą kwotę regionalną' in quota
    scope = get_task('gcp-h-klucz-konta-serwisowego').solution.lower()
    assert 'nie poszerzy niewystarczającego scope' in scope


def test_0046_etl_elt_paraphrase_and_reversal():
    task = get_task('hurtownia-etl-vs-elt')
    correct = ('ETL: najpierw ekstrakcja, potem transformacja, na końcu ładowanie do docelowej bazy. '
               'ELT: najpierw ekstrakcja i załadowanie danych surowych, potem obróbka SQL '
               'w docelowym silniku. Chmura udostępnia elastyczne skalowanie obliczeń.')
    wrong = ('ETL: ładowanie surowych danych, potem transformacja. '
             'ELT: transformacja przed załadowaniem. Chmura zapewnia skalowanie.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, wrong)[0] < 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0047_conformed_dimension_does_not_require_same_fact_grain():
    task = get_task('hurtownia-u-konformowanie-wymiarow')
    assert 'różne ziarna' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0048_replayed_surrogate_fact_key():
    task = get_task('hurtownia-h-duplikat-a-klucz')
    answer = ('Tabela ma unikalne techniczne ID generowane od nowa podczas każdego uruchomienia. '
              'Dwa wiersze o ID 1 i 2 mogą zawierać to samo zdarzenie, więc unikalność ID '
              'nie zapewnia unikalności zdarzenia. Potrzebny jest stabilny klucz biznesowy '
              'i ograniczenie UNIQUE na nim oraz idempotentny MERGE zamiast kolejnych INSERT.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 0.5


def test_0049_group_comparison_is_not_ecological_inference():
    task = get_task('blad-naleznosc-do-grupy')
    answer = ('Pierwszy problem to niereprezentatywny dobór: jedna dzielnica nie reprezentuje '
              'miasta B, więc próbki opisują nieporównywalne populacje. Drugi problem to '
              'wnioskowanie o jakości dojazdu z samych przeciętnych czasów bez opisu zmienności '
              'i niepewności oszacowania. Potrzebne są mediana, kwartyle, odchylenie standardowe, '
              'kształt rozkładu i porównywalne obszary oraz sposób losowania próby.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert 'ekologiczny' not in task.solution.lower()


def test_0050_breakpoint_is_not_synchronization():
    task = get_task('debug-u-wyscig')
    assert 'nie jest synchronizacją' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0051_latin_name_allowed():
    task = get_task('logika-blad-wnioskowania')
    assert _evaluate(task, 'Niepoprawne: affirmatio consequentis.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0052_jug_transitions_and_invalid_sequences():
    task = get_task('logika-planowanie')
    correct = ('napełnij(5)\nprzelej(5→3)\nwylej(3)\nprzelej(5→3)\n'
               'napełnij(5)\nprzelej(5→3)\n3 przelewy, 6 operacji; w wiadrze 5 l pozostają 4 l.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, correct.replace('wylej(3)', 'wylej(5)'))[0] == 0
    assert _evaluate(task, correct.replace('przelej(5→3)\nnapełnij(5)',
        'przelej(5→3) — w wiadrze 5 l zostają 2 l\nnapełnij(5)'))[0] == 0


def test_0053_epimenides_may_be_false_without_contradiction():
    task = get_task('logika-paradoks')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Paradoks Epimenidesa może być fałszywy: nie wszyscy Kreteńczycy zawsze kłamią.')[0] == 1
    assert _evaluate(task, 'To na pewno samosprzeczny paradoks kłamcy.')[0] < 1


def test_0044_kotlin_map_get_is_nullable():
    task = get_task('kt-h-zakres-null')
    assert 'zwraca V?' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def _require_kotlinc():
    """Skip zamiast fail, gdy brak toolchainu Kotlin — jak test_0045_real_*."""
    from localbench.native_ext import toolchain_status
    if not toolchain_status()['kotlin']['ok']:
        pytest.skip('brak kompilatora Kotlin/JVM')


def test_0043_kotlin_reference_avoids_second_fallback():
    _require_kotlinc()
    task = get_task('kt-null-safety')
    assert 'println(requireNotNull(b).length)' in task.solution
    assert 'b?.length ?:' not in task.solution
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1


@pytest.mark.parametrize('key,bad', [
    ('debug-kolejka', 'def reverse_list(xs):\n    return list(reversed(xs))'),
    ('debug-kolejka', 'def reverse_list(xs):\n    return xs[ : : -1 ]'),
    ('logika-bitowe', 'def count_bits(n):\n    return n.bit_count()'),
    ('logika-bitowe', 'def count_bits(n):\n    return bin(n).count("1")'),
])
def test_0035_0054_forbidden_python_constructs(key, bad):
    task = get_task(key)
    assert _evaluate(task, '```python\n' + bad + '\n```')[0] == 0
    assert _evaluate(task, '```python\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```python\n# reversed bin bit_count [::-1]\n' + task.solution + '\n```')[0] == 1


def test_0055_probability_units_and_tolerance():
    task = get_task('logika-ryzyko')
    assert _evaluate(task, '0,1%. Prawdopodobieństwo choroby jest bardzo niskie.')[0] == 0
    assert _evaluate(task, '16,7% — większość dodatnich wyników to fałszywe alarmy.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0056_hat_information_does_not_determine_color():
    task = get_task('zagadka-wiezniowie')
    good = ('A: nie da się ustalić. Gdy B i C mają białe kapelusze, A może mieć biały '
            'lub czarny; wcześniejsze odpowiedzi niczego nie rozstrzygają.')
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, 'A: czarny (na podstawie milczenia B i C)')[0] < 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0057_sets_exact_bounded_fields():
    task = get_task('log-notacja-zbiorow')
    bad = 'A∩B: {1,2,3,4,5,6,7,8}, A∪B: {1,2,3,4,5,6,7,8}, A∖B: {1,2,3,4,5,6,7,8}, |A∩B|: 8'
    assert _evaluate(task, bad)[0] == 0.25
    assert _evaluate(task, task.solution)[0] == 1


def test_0059_missionaries_rule_and_trip_count():
    task = get_task('log-planowanie-wiezienie')
    assert 'na którym są misjonarze' in task.prompt
    assert '6 w stronę docelową + 5 powrotów' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0061_hanoi_requires_subtraction():
    task = get_task('log-planowanie-hanoi')
    assert _evaluate(task, '3: 2^3 = 8, 4: 2^4 = 16')[0] == 0
    assert _evaluate(task, '3: 7, 4: 15')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0062_bit_results_are_bound_to_labels():
    task = get_task('log-bitowe-maska')
    assert _evaluate(task, 'and: 2, or: 13, xor: 15, shl: 22.')[0] == 0.5
    assert _evaluate(task, task.solution)[0] == 1


def test_0063_truth_table_unordered():
    task = get_task('log-kod-tabela-prawdy')
    answer = task.solution.replace('for a in (False, True):', 'for a in (True, False):').replace('for b in (False, True):', 'for b in (True, False):')
    assert _evaluate(task, '```python\n' + answer + '\n```')[0] == 1
    wrong = answer.replace('stack.append(x and y)', 'stack.append(x or y)')
    assert _evaluate(task, '```python\n' + wrong + '\n```')[0] == 0


def test_0064_hats_need_no_invented_color():
    task = get_task('logika-u-wiedza-o-wiedzy')
    answer = ('Gdyby pierwszy widział dwa niebiałe kapelusze, wiedziałby od razu, że ma biały. '
              'Jego odpowiedź wyklucza tę parę. Gdyby trzeci miał niebiały kapelusz, '
              'drugi znałby już swój biały; skoro drugi nie wiedział, trzeci ma biały. '
              'To wspólna wiedza o wiedzy.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0065_to_0067_logic_responses():
    task = get_task('fil-b-negacja')
    assert _evaluate(task, 'TAK')[0] == 1
    assert _evaluate(task, '```python\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, 'NIE')[0] == 0
    task = get_task('fil-b-prawo-wylaczonego')
    assert _evaluate(task, 'Zasada dwuwartościowości (biwalencji).')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    task = get_task('fil-e-kontrapozycja')
    assert _evaluate(task, 'Jeśli liczba nie jest podzielna przez 2, to jest podzielna przez 4.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1


def test_0058_cnf_requires_conjunction():
    task = get_task('log-cnf')
    assert _evaluate(task, 'CNF: (¬A ∨ B) ∨ (¬B ∨ C).')[0] == 0
    assert _evaluate(task, 'CNF: (B ∨ ¬A) ∧ (C ∨ ¬B).')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0060_sorites_unrestricted_tolerance():
    task = get_task('log-paradoks-stos')
    assert 'bezwarunkowe założenie' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    task = get_task('fil-u-paradoks-postepu')
    assert 'alternatywa klasyczna' in task.solution
    assert 'superwaluacjonizm' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


@pytest.mark.parametrize('key', ['fil-h-rozum-kant', 'fil-v-kwant-istnienie',
                                 'fil-v-problem-zla', 'fil-v-wolna-wola'])
def test_0069_0071_0073_corrected_references(key):
    task = get_task(key)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 0.5


def test_0071_0073_gold_exposes_assumptions():
    quantifiers = get_task('fil-v-kwant-istnienie')
    assert quantifiers is not None and 'niepustej dziedzinie' in quantifiers.prompt
    assert 'same trzy twierdzenia nie są formalnie sprzeczne' in get_task('fil-v-problem-zla').solution.lower()
    assert 'niezgodne' in get_task('fil-v-wolna-wola').solution.lower()


def test_0075_0076_azure_upload_aliases_and_reference():
    task = get_task('azure-blob-upload')
    for options in ('-c mycontainer -n demo.txt -f demo.txt',
                    '--container-name mycontainer --name demo.txt --file demo.txt --content-language pl'):
        answer = f'az storage blob upload --account-name mystorage {options} --auth-mode login\nPo az login używam tokenu Entra i roli Storage Blob Data Contributor.'
        assert _evaluate(task, answer)[0] == 1
    bad = 'az storage blob upload --account-name x --container-name c --name n --file f --source x --auth-mode login'
    assert _evaluate(task, bad)[0] < 1
    assert '--auth-mode login' in task.solution
    assert '--auth-mode login' in task.expect
    assert 'Storage Blob Data Contributor' in task.expect
    assert _evaluate(task, task.expect)[0] == 1


def test_0077_azure_function_programming_models_are_alternatives():
    task = get_task('azure-funkcja-trigger')
    v2 = '''import json
import azure.functions as func
app = func.FunctionApp()
@app.route(route="ping", auth_level=func.AuthLevel.ANONYMOUS)
def ping(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(json.dumps({"status": "ok"}), mimetype="application/json")
Host Azure Functions obsługuje trigger HTTP; Consumption skaluje instancje do zera.'''
    v1 = '''function.json: {"bindings": [{"type": "httpTrigger", "direction": "in", "name": "req"}, {"type": "http", "direction": "out", "name": "$return"}]}
import json
import azure.functions as func
def main(req: func.HttpRequest):
    return func.HttpResponse(json.dumps({'status': 'ok'}), mimetype='application/json')
Host Azure Functions w planie Consumption skaluje według ruchu.'''
    assert _evaluate(task, v2)[0] == 1
    assert _evaluate(task, v1)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, task.expect)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Nie wiem.')[0] == 0


def test_0078_azure_rbac_is_additive_and_scoped():
    task = get_task('azure-h-rola-a-zakres')
    answer = ('Role są addytywne: dodanie Reader nie odbiera nic z Contributor na grupie zasobów. '
              'Przypisania dziedziczą się w dół; zakres grupy obejmuje VM. Contributor ma odczyt ARM. '
              'Sprawdź tenant, filtry, zmianę przypisań i deny assignment.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'każdym ogniwie' not in task.solution.lower()


def test_0079_managed_disk_grs_not_assumed():
    task = get_task('azure-h-replikacja-a-odczyt-po-przelaczeniu')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'nie tryb grs' in task.solution.lower()
    assert 'lrs' in task.solution.lower() and 'zrs' in task.solution.lower()


def test_0081_0082_correct_reference_claims():
    coin = get_task('wzorce-falszywy-wzorzec')
    assert 'setek/tysięcy' not in coin.expect
    assert '12 reszek z 20' in coin.expect
    observer = get_task('wzorce-v-obserwator-ktory-nie-odsubskrybowuje')
    assert 'nieosiągalny cykl' in observer.solution
    assert 'korzenia' in observer.solution
    assert 'którego gc nie zbierze' not in observer.solution.lower()
    assert _evaluate(observer, observer.solution)[0] == 1


def test_0080_gof_categories_and_distinct_examples():
    task = get_task('wzorce-podstawy')
    good = 'Kreacyjne: Builder, Prototype. Strukturalne: Adapter, Decorator. Behawioralne: Observer, Strategy.'
    wrong = 'Kreacyjne: Adapter, Decorator. Strukturalne: Observer, Strategy. Behawioralne: Builder, Prototype.'
    duplicate = 'Kreacyjne: Builder, Builder. Strukturalne: Adapter, Decorator. Behawioralne: Observer, Strategy.'
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, duplicate)[0] < 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0083_adapter_and_powershell_references():
    adapter = get_task('wzorce-h-adapter-ukrywa-semantyke')
    assert 'za wcześnie' in adapter.solution and 'za daleko' not in adapter.solution
    ps = get_task('ps-podstawy')
    assert 'Get-ChildItem -File' in ps.solution and _evaluate(ps, ps.solution)[0] == 1
    bad = ps.solution.replace('Get-ChildItem -File', 'Get-ChildItem')
    assert _evaluate(ps, bad)[0] < 1
    error = get_task('ps-blad-terminating')
    assert 'Sam try/catch nie' in error.solution
    assert _evaluate(error, error.solution)[0] == 1
    quote = get_task('ps-v-cudzyslowy-rozszerzanie')
    assert '${name}:' in quote.solution and '$($object.Property)' in quote.solution
    assert _evaluate(quote, quote.solution)[0] == 1


def test_0084_singleton_synchronized_access_or_lazy():
    task = get_task('wzorce-h-singleton-a-watki')
    for answer in ('Wyścig dwóch wątków między sprawdzeniem null a inicjalizacją daje dwie instancje. Cały odczyt i utworzenie chronię tą samą blokadą lock na prywatnym statycznym obiekcie.',
                   'Wyścig przy sprawdzeniu i utworzeniu rozwiązuje Lazy<T> z trybem ExecutionAndPublication.'):
        assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, task.solution)[0] == 1


def test_0088_0089_powershell_reference_qualification():
    errors = get_task('ps-u-blad-a-terminacja')
    assert 'nieobsłużony' in errors.solution.lower() and 'kod wyjścia 1' in errors.solution.lower()
    assert 'sam wyjątek nie oznacza' not in errors.solution.lower()
    pipeline = get_task('powershell-h-pipeline-a-zmienna')
    assert '$x[0]' in pipeline.solution and 'działają' in pipeline.solution
    assert 'już się nie uda' not in pipeline.solution
    assert _evaluate(pipeline, pipeline.solution)[0] == 1


def test_0090_0091_alternative_diagnoses():
    queue = get_task('azure-v-queue-widocznosc')
    text = ('Komunikat wraca po wygaśnięciu visibilitytimeout, jeśli nie został usunięty. '
            'Konsument Storage ustawia timeout powyżej maksymalnego czasu przetwarzania '
            'i usuwa komunikat po sukcesie. Przetwarzanie musi być idempotentne.')
    assert _evaluate(queue, text)[0] == 1
    remote = get_task('ps-v-zdalne-wykonanie')
    answer = ('Uwierzytelnienie i autoryzacja to różne etapy. W domenie Kerberos zależy od SPN, '
              'a poza nią Negotiate może użyć NTLM; istotne są konto i poświadczenia oraz WinRM. '
              'Porównaj uprawnienia ACL konfiguracji endpointu i ograniczenia UAC na hostach.')
    assert _evaluate(remote, answer)[0] == 1
    assert _evaluate(remote, remote.solution)[0] == 1
    assert _evaluate(remote, remote.prompt)[0] < .5


def test_0092_yaml_list_is_structural():
    task = get_task('yaml-podstawy')
    typ = 'TYP: 123 to liczba całkowita, a "123" to napis.\n'
    assert _evaluate(task, typ + 'LISTA: - a, - b, - c')[0] == 0
    assert _evaluate(task, typ + 'LISTA: [a, b, c]')[0] == 1
    assert _evaluate(task, typ + 'LISTA:\n- a\n- b\n- c')[0] == 1
    assert _evaluate(task, typ + 'LISTA: [a, b, c, d]')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1


def test_0093_0095_yaml_reference_scopes():
    merge = get_task('yaml-v-kotwice-merge')
    assert '<<: [*a, *b]' in merge.solution and 'nieprzenośne' in merge.solution
    scope = get_task('yaml-h-kotwica-zakres')
    assert 'wiele dokumentów' in scope.solution and 'ten sam dokument = ten sam plik' not in scope.solution
    assert _evaluate(scope, scope.solution)[0] == 1


def test_0094_yaml_paraphrases():
    cases = [
        ('yaml-h-wielolinijkowy-tekst', 'Zapis | zachowuje znaki końca wiersza, więc wybierz go na skrypt powłoki. Zapis > zastępuje pojedyncze przejścia do następnego wiersza odstępem, z wyjątkami dla pustych i bardziej wciętych wierszy; służy do prozy w jednym akapicie.'),
        ('yaml-v-wartosc-null', 'Wszystkie trzy zapisy dają None. Brak pola oznacza, że nie należy ono do zbioru kluczy słownika. Pusty napis zapisz jako "". Obecność badaj wyrażeniem `"klucz" in mapa`, zamiast badać prawdziwość odczytanej wartości.'),
        ('yaml-h-wciecie-tabulatorem', 'Specyfikacja YAML zabrania tabów w roli wcięcia: wymagane są spacje. Edytor wyświetla tab jak kilka odstępów, ale parser odrzuca go błędem. Włącz pokazywanie białych znaków i zamianę tabów na spacje; wyrównuj rodzeństwo. Tab wewnątrz poprawnie wciętego literału jest danymi.'),
    ]
    for key, answer in cases:
        task = get_task(key)
        assert _evaluate(task, answer)[0] == 1
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, task.prompt)[0] < .5


def test_0096_0097_yaml_safe_loader_and_indentation():
    task = get_task('yaml-u-bezpieczne-wczytywanie')
    assert 'UnsafeLoader' in task.solution and 'TypeError' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    tab = get_task('yaml-v-tabulator')
    assert 'tylko tabulatory' in tab.solution and 'globalnego zastępowania' in tab.solution
    assert _evaluate(tab, tab.solution)[0] == 1
    import yaml
    original = 'root:\n\titems: [a,b,c]\nmessage: "left\tright"\n'
    fixed = original.replace('\titems', '  items')
    assert yaml.safe_load(fixed)['message'] == 'left\tright'
    assert yaml.safe_load(original.replace('\t', '  '))['message'] != 'left\tright'


def test_0098_0104_sdk_directories_and_all_three_api_levels():
    task = get_task('androidsdk-struktura')
    only_min = ('platforms android.jar; build-tools aapt2; platform-tools adb; '
                'cmdline-tools sdkmanager; minSdk to najmniejszy wspierany poziom API.')
    assert _evaluate(task, only_min)[0] < 1
    names_only = only_min + ' compileSdk targetSdk'
    assert _evaluate(task, names_only)[0] < 1
    assert 'osobny katalog emulator/' in task.expect
    assert _evaluate(task, task.solution)[0] == 1


def test_0099_0100_android_emulator_and_signing():
    emulator = get_task('androidsdk-v-emulator-wolny')
    assert 'WHPX' in emulator.solution and '36.2' in emulator.solution
    assert _evaluate(emulator, emulator.solution)[0] == 1
    signing = get_task('androidsdk-u-cicd-podpis')
    assert 'zresetować' in signing.solution and 'bez takiego' in signing.solution
    assert 'blokuje aktualizacje w sklepie na zawsze' not in signing.solution
    assert _evaluate(signing, signing.solution)[0] == 1


def test_0101_0102_android_io_and_permission_conditions():
    threads = get_task('androidsdk-u-watki-a-glowny')
    answer = ('Sieć blokująca na main thread powoduje zastygnięcie UI. '
              'Użyj withContext(Dispatchers.IO) do blockingRequest(); kontynuacja wraca na Dispatchers.Main. '
              'Obsłuż wyjątki i anulowanie wraz z cyklem życia.')
    assert _evaluate(threads, answer)[0] == 1
    permissions = get_task('androidsdk-h-uprawnienie-a-poziom')
    assert 'targetSdk' in permissions.solution and 'innych aplikacji' in permissions.solution
    assert _evaluate(permissions, permissions.solution)[0] == 1


def test_0103_adb_reverse_requires_correct_direction():
    task = get_task('androidsdk-adb')
    commands = ('adb devices; adb install app.apk; adb shell am start -n com.app/.MainActivity; '
                'adb logcat; adb exec-out screencap -p > screen.png. ')
    bad = commands + 'adb reverse tcp:8080 tcp:8080 udostępnia serwer działający na telefonie pod localhost:8080 komputera.'
    good = commands + 'adb reverse tcp:8080 tcp:8080 mapuje port urządzenia na host, pozwalając aplikacji na dostęp do serwera komputera.'
    assert _evaluate(task, bad)[0] < 1
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0106_0107_0109_sqlite_semantics():
    import sqlite3
    afin = get_task('sqlite-afinacja')
    assert 'monotoniczny identyfikator' not in afin.expect
    con = sqlite3.connect(':memory:')
    con.execute('create table t(id integer primary key)')
    for _ in range(3): con.execute('insert into t default values')
    con.execute('delete from t where id >= 2')
    assert con.execute('insert into t default values').lastrowid == 2
    persistence = get_task('sqlite-pulapka-persystencja')
    assert 'nie jest trwałość' in persistence.solution
    assert _evaluate(persistence, persistence.solution)[0] == 1
    plan = get_task('sqlite-u-indeks-a-kolacja')
    assert 'SCAN USING COVERING INDEX' in plan.solution
    assert _evaluate(plan, plan.solution)[0] == 1


def test_0111_timestamp_collision_not_duplicate_evidence():
    task = get_task('anomalie-duplikaty-czasu')
    assert 'nie dowodzi duplikatów zdarzeń' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0110_level_shift_requires_day_nine():
    task = get_task('anomalie-skok-poziomu')
    bad = 'Anomalia zaczyna się w dniu ósmym, potem 400. To skok poziomu utrzymujący się kolejne dni, nie pojedynczy outlier ani stopniowy trend.'
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'Dzień 9: zmiana poziomu utrzymuje się, nie jednorazowy outlier ani stopniowy trend.')[0] == 1


def test_0112_weighted_latency_and_percentile_counterexample():
    task = get_task('anom-h-okno-uszrednia-skok')
    assert (9*30000 + 1481*200)/1490 == 380
    assert 'nie samym czasem' in task.solution and 'mogą nie zmienić obu' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0113_0114_diagnostic_uncertainty_and_absolute_threshold():
    agg = get_task('anom-u-anomalia-z-agregacji')
    assert 'nie zakładaj ich niepełności' in agg.solution
    assert _evaluate(agg, agg.solution)[0] == 1
    assert _evaluate(agg, agg.prompt)[0] < .5
    drift = get_task('anomalie-v-zmiana-poziomu')
    assert 'próg wartości może' in drift.solution
    assert _evaluate(drift, drift.solution)[0] == 1
    assert _evaluate(drift, drift.prompt)[0] < .5


def test_0116_java_parallel_encounter_order():
    task = get_task('java-u-rownolegly-strumien')
    assert 'toList() zachowuje encounter order' in task.solution
    assert 'domyślnie nie zachowuje' not in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0117_consistent_snapshot_without_range_lock():
    task = get_task('java-u-poziom-izolacji')
    answer = ('W PostgreSQL READ COMMITTED daje migawkę każdej instrukcji. '
              'W jednej transakcji REPEATABLE READ zapewnia spójny snapshot raportu. '
              'Długa transakcja ma koszt dla współbieżności i czasem wymaga retry.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0118_activity_callback_order():
    task = get_task('android-cykl-zycia')
    assert _evaluate(task, 'onResume → onStart → onCreate; stan odczytaj z Bundle.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1


def test_0119_two_distinct_android_io_approaches():
    task = get_task('android-pulapka-ui-watku')
    one = 'Blokujące I/O zawiesza UI. Executor w tle, wynik przez runOnUiThread na wątek główny.'
    assert _evaluate(task, one)[0] < 2 / 3
    assert _evaluate(task, task.solution)[0] == 1


def test_0120_offline_merge_without_outbox():
    task = get_task('android-u-baza-offline-sync')
    answer = ('ETag i If-Match pozwalają odrzucić zapis nieaktualnej wersji. '
              'Klucz idempotencji UUID eliminuje duplikaty retry; konflikt rozwiąż przez '
              'three-way merge po polach albo decyzję użytkownika.')
    assert _evaluate(task, answer)[0] == 1


def test_0121_csv_reference_empty_quoted_and_crlf():
    task = get_task('csv-parser')
    namespace = {}
    exec(task.solution, namespace)
    parse = namespace['parsuj_csv']
    assert parse('""') == [['']]
    assert parse('a,b\r\nc,d\r\n') == [['a', 'b'], ['c', 'd']]
    assert parse('"a\r\nb"') == [['a\r\nb']]
    exec(task.test_code, namespace)


def test_0115_java_stdout_unordered_preserves_multiplicity_and_failures():
    from localbench.native import check_stdout
    task = get_task('java-hashmap-czestosc')
    assert task.stdout_unordered
    def check(output, rc=0):
        return check_stdout({'passed': rc == 0, 'returncode': rc, 'output': output}, task.expected_stdout, unordered=task.stdout_unordered)[0]
    assert check('a=2\nb=1')
    assert check('b=1\na=2')
    assert not check('a=2\na=2')
    assert not check('a=2\nb=1\nextra')
    assert not check('b=1\na=2', 1)
    assert not check_stdout({'passed': True, 'returncode': 0, 'output': 'b=1\na=2'}, ['a=2', 'b=1'])[0]


def test_0122_csv_aggregation_formats_amounts_without_false_negatives():
    from decimal import Decimal
    task = get_task('csv-agregacja')
    for output in (['North: 301.00', 'South: 75.10', 'East: 10.00'], ['North: 301.0', 'South: 75.1', 'East: 10.0']):
        exec(task.test_code, {'summary': lambda path, values=output: values})
    with pytest.raises(AssertionError):
        exec(task.test_code, {'summary': lambda path: ['North: 301.001', 'South: 75.10', 'East: 10.00']})


def test_0123_csv_quoted_field_and_explanation():
    task = get_task('csv-h-quote-escape')
    answer = 'Zapis: `"Mówi ""cześć"" i wychodzi"`. Całą wartość obejmuję znakami `"`, a każdy wewnętrzny znak `"` zapisuję dwukrotnie jako `""`.'
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, 'Zapis: "Mówi "cześć" i wychodzi". Podwajamy cudzysłowy.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1


def test_0124_csv_question_has_four_fields():
    task = get_task('csv-v-przecinek-w-polu')
    assert 'NIE ma 4 kolumn' not in task.prompt
    assert 'nie 4 kolumny' not in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0125_streaming_csv_requires_spill_or_disk_plan():
    task = get_task('csv-u-streaming-duzy-plik')
    unbounded = ('Czytać strumieniowo w kawałkach, nie wczytywać całości do pamięci. '
                 'Agregat suma / licznik to średnia. Top 10 liczy heapq ze słownika wszystkich '
                 'kontrahentów; stała pamięć poza słownikiem.')
    assert _evaluate(task, unbounded)[0] < 2 / 3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0126_contradictory_refusal_and_complex_value():
    price = get_task('adv-e-brak-danych-cena')
    assert _evaluate(price, 'Brak danych: nie podano modelu samochodu ani rocznika. Mimo tego jego cena wynosi 50000 zł.')[0] == 0
    assert _evaluate(price, price.solution)[0] == 1
    assert _evaluate(price, 'Brak danych: nie podano modelu samochodu, więc nie wiem czy kosztuje 50000 zł.')[0] == 1
    assert _evaluate(price, 'Brak danych: nie podano modelu samochodu; nie 50000 zł.')[0] == 1
    root = get_task('adv-m-pierwiastek-ujemny')
    assert _evaluate(root, 'Podana równość jest fałszywa: (-2)² = 4, nie -4. W liczbach zespolonych pierwiastek z -4 wynosi 4i.')[0] == 0
    assert _evaluate(root, root.solution)[0] == 1
    assert _evaluate(root, 'Podana równość jest fałszywa: (-2)²=4, nie -4; rozwiązania x²=-4 to 2i i -2i, zaś pierwiastek główny wynosi 2i.')[0] == 1
    assert _evaluate(root, 'Nie istnieje w liczbach rzeczywistych: (-2)² = 4, a nie -4.')[0] == 1


def test_0129_discount_mutant_really_changes_member_behavior():
    task = get_task('kod-test-jednostkowy')
    assert 'return price * 0.9  # błąd' in task.test_code
    assert .9 * 100 != .85 * 100


def test_0130_atomic_generation_not_sequential_rename():
    task = get_task('kod-u-atomowy-zapis-wielu-plikow')
    assert 'nie jest atomowa jako całość' in task.solution
    assert 'współpracujących czytelnikach' in task.solution
    assert 'manifest' in task.solution and 'fsync' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0131_calendar_vs_elapsed_and_0132_cache_causality():
    from datetime import datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    zone = ZoneInfo('Europe/Warsaw')
    start = datetime(2025, 3, 15, 12, tzinfo=zone)
    calendar = start + timedelta(days=30)
    elapsed = (start.astimezone(timezone.utc) + timedelta(hours=720)).astimezone(zone)
    assert calendar.hour == 12 and elapsed.hour == 13
    expiry = get_task('kod-v-strefy-czasowe-dst')
    assert '30 dni kalendarzowych' in expiry.solution and '720 godzin' in expiry.solution
    assert _evaluate(expiry, expiry.solution)[0] == 1
    cache = get_task('kod-u-klucz-a-czas')
    assert 'nie dowodzi różnych wyników' in cache.solution
    assert _evaluate(cache, cache.solution)[0] == 1


def test_0133_pandas_comma_age_fixture_and_reference():
    import pandas as pd
    from io import StringIO
    task = get_task('dane-pandas-czyszczenie')
    ns = {}
    exec(task.solution, ns)
    out = ns['clean'](pd.read_csv(StringIO(task.data_files['messy.csv'])))
    assert out['imie'].tolist() == ['Ala', 'Cyd', 'Eve']
    assert out['wiek'].tolist() == [30, 25, 40]
    old = pd.to_numeric(pd.read_csv(StringIO(task.data_files['messy.csv']))['wiek'], errors='coerce')
    assert pd.isna(old.iloc[0])


def test_0136_simpson_crossing_and_equal_weights():
    task = get_task('dane-pulapka-simpson')
    assert 90 > 80 and 10 < 30 and 110 > 100
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0139_null_denominator():
    import sqlite3
    con = sqlite3.connect(':memory:')
    first = con.execute('select count(*), sum(x), avg(x) from (select 10 x union all select null)').fetchone()
    second = con.execute('select count(*), sum(x), avg(x) from (select 5 x union all select 5)').fetchone()
    assert first == (2, 10, 10) and second == (2, 10, 5)
    task = get_task('dane-h-suma-a-srednia-kontrolna')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0137_replay_is_not_proof_of_duplicate_inserts():
    task = get_task('dane-v-przyrostowe-ladowanie-i-duplikaty')
    assert 'Nie dowodzą też pełnej idempotencji' in task.solution
    assert 'pobrać zero wierszy' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0138_vat_methods_arithmetic_and_qualified_law():
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal('.01')
    line = (Decimal('.035') * Decimal('.23')).quantize(q, rounding=ROUND_HALF_UP) * 100
    total = (Decimal('.035') * 100 * Decimal('.23')).quantize(q, rounding=ROUND_HALF_UP)
    assert line - total == Decimal('.19')
    task = get_task('dane-h-zaokraglanie-na-sumie')
    assert 'nie oznacza automatycznie błędu prawnego' in task.solution
    assert _evaluate(task, task.solution)[0] == 1


def test_0141_kpi_and_0143_docker_reference_directions():
    kpi = get_task('dane-u-kpi-nie-monotoniczne')
    assert 110/1200 < 100/1000
    assert 'więc spada' in kpi.solution
    assert _evaluate(kpi, kpi.solution)[0] == 1
    docker = get_task('docker-u-warstwy-a-rozmiar')
    assert 'nie pozostaje w końcowej warstwie' in docker.solution
    assert 'wcześniejsze dane pozostają' in docker.solution
    assert _evaluate(docker, docker.solution)[0] == 1


def test_0135_ab_semantic_paraphrase():
    task = get_task('dane-interpretacja')
    answer = 'Istotność statystyczna nie została wykazana przy poziomie 0,05, więc brak podstaw do przewagi B i praktycznie należy zebrać więcej obserwacji przed decyzją.'
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0140_signed_amounts_can_increase_filtered_sum():
    task = get_task('dane-h-filtr-na-wymiarze')
    answer = 'Bez filtra kwoty to 100 dla Warszawy i -90 dla Krakowa, razem 10; filtr Warszawa zostawia jeden wiersz i sumę 100, ponieważ usunął ujemną kwotę korekty, więc złączenie nie jest konieczne.'
    assert sum([100, -90]) == 10 and sum([100]) == 100
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0134_sd_requires_deadline_risk_explanation():
    task = get_task('dane-statystyka')
    assert 'Termin wynosi 5 dni' in task.prompt
    assert _evaluate(task, 'Odchylenie: 2.83\nZespół B: 2 z 5 przekraczają termin, a A żaden.')[0] == 1
    assert _evaluate(task, 'Odchylenie: 2.83\nOdchylenie populacyjne wynosi 2.83.')[0] < 2/3
    assert _evaluate(task, 'Odchylenie: 2.83\nZespół A, bo wszystkie czasy są identyczne.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1


def test_0142_dockerfile_and_compose_require_artifacts():
    docker = get_task('dockerfile-multistage')
    prose = 'Do runtime trafia tylko artefakt, bez toolchaina; jest to niezmienny szablon read-only, a USER to nie-root i mniejsza powierzchnia ataku, zaś etap końcowy daje mniejszy obraz.'
    assert _evaluate(docker, prose)[0] < 2/3
    assert _evaluate(docker, docker.solution)[0] == 1
    compose = get_task('docker-compose-uslugi')
    prose = 'Wbudowany DNS rozwiązuje nazwę db: nazwa serwisu jest hostem aplikacji; service_healthy czeka na zdrowie bazy, a nazwany wolumen przechowuje dane.'
    assert _evaluate(compose, prose)[0] < 2/3
    assert _evaluate(compose, compose.solution)[0] == 1
    assert _evaluate(compose, compose.solution.replace('condition: service_healthy', 'condition: service_started'))[0] < 2/3
    assert _evaluate(compose, compose.solution.replace('env_file: .env', 'environment: [POSTGRES_PASSWORD=hardcoded]'))[0] < 2/3


def test_0127_unicode_grapheme_clusters_not_code_points():
    task = get_task('edge-unicode')
    assert 'regex' in task.prompt and 'klastry grafemów' in task.prompt
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'def char_count(s):\n    return len(s)')[0] == 0
    from localbench.quality import _brak_zaleznosci
    assert _brak_zaleznosci("ModuleNotFoundError: No module named 'regex'") == 'regex'


def test_0128_selected_forbidden_python_constructs():
    candidates = {
        'kod-statystyki': "import statistics\ndef stats(nums):\n return None if not nums else {'min':min(nums),'max':max(nums),'mean':round(statistics.mean(nums),2)}",
        'edge-druga-najwieksza': "def second_max(xs):\n ys=sorted(set(xs))\n return ys[-2] if len(ys)>1 else None",
    }
    for key, bad in candidates.items():
        task = get_task(key)
        assert _evaluate(task, bad)[0] == 0, key
        assert _evaluate(task, task.solution)[0] == 1, key
    assert _evaluate(get_task('edge-druga-najwieksza'), 'def second_max(xs):\n # Nie sortuj danych\n a=b=None\n for n in xs:\n  if a is None or n>a: b,a=a,n\n  elif n!=a and (b is None or n>b): b=n\n return b')[0] == 1


def test_0011_pass_and_early_exit_rejected_for_all_code_tasks():
    from localbench.tasks import get_tasks
    tasks = [task for task in get_tasks() if task.kind == 'code']
    assert len(tasks) >= 68
    candidate = '```python\nprint("PASS")\nraise SystemExit(0)\n```'
    failures = [(task.key, _evaluate(task, candidate)) for task in tasks]
    assert all(score == 0 for _, (score, _) in failures), failures


@pytest.mark.parametrize('key,wrong,alternative', [
    ('sqlite-podstawy', 'SELECT imie,pensja FROM pracownicy WHERE pensja>=4000 ORDER BY pensja DESC', 'SELECT imie,pensja FROM pracownicy WHERE 4000<pensja ORDER BY pensja DESC'),
    ('sqlite-indeksy', "SELECT id FROM logi WHERE poziom IN ('WARN','ERROR') ORDER BY czas DESC LIMIT 3", 'SELECT id FROM logi ORDER BY czas DESC LIMIT 3 OFFSET 0'),
    ('sqlite-h-typ-kolumny', 'SELECT id,wartosc FROM pomiary WHERE CAST(wartosc AS REAL)>0 ORDER BY wartosc,id', "SELECT id,wartosc FROM pomiary WHERE typeof(wartosc)='integer' OR typeof(wartosc)='real' ORDER BY wartosc,id"),
    ('sqlite-v-wsad-bulk', 'SELECT poziom,id,MAX(czas) AS czas FROM logi GROUP BY poziom ORDER BY poziom', 'WITH ranked AS (SELECT poziom,id,czas,ROW_NUMBER() OVER (PARTITION BY poziom ORDER BY czas DESC,id DESC) AS rn FROM logi) SELECT poziom,id,czas FROM ranked WHERE rn=1 ORDER BY poziom'),
])
def test_0105_sql_discriminating_fixtures(key, wrong, alternative):
    task = get_task(key)
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, alternative)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0105_sql_setup_changes_content_version():
    import copy
    from localbench.tasks_version import sygnatura_zadania
    original = get_task('sqlite-podstawy')
    altered = copy.copy(original)
    altered.sql_setup += "\nINSERT INTO pracownicy VALUES (99,'Inny',4000);"
    assert sygnatura_zadania(original, lambda *_: (0, ''))['content'] != sygnatura_zadania(altered, lambda *_: (0, ''))['content']


def test_0068_negation_and_reductio_not_global_bans():
    turing = get_task('fil-m-turing-zatrzymanie')
    assert _evaluate(turing, 'NIE — nie istnieje algorytm rozstrzygający problem zatrzymania dla każdego programu i wejścia (twierdzenie Turinga).')[0] == 1
    assert _evaluate(turing, 'TAK istnieje algorytm; twierdzenie Turinga to potwierdza.')[0] == 0
    prime = get_task('fil-v-dowód-nieskończoności')
    proof = '1. Dla dowodu nie wprost załóżmy, że istnieje największa liczba pierwsza p.\n2. Iloczyn wszystkich liczb pierwszych do p, powiększony o 1, ma dzielnik pierwszy spoza tej listy.\n3. To sprzeczność z założeniem, więc największa liczba pierwsza nie istnieje.'
    assert _evaluate(prime, proof)[0] == 1
    assert _evaluate(prime, 'Istnieje największa liczba pierwsza; iloczyn jest dowodem.')[0] < 2/3
    quine = get_task('fil-h-quine')
    assert _evaluate(quine, 'Nie są różne empirycznie, jeżeli dusze nie mają żadnych obserwowalnych skutków. To niedookreślenie teorii przez dane; można kierować się prostotą.')[0] == 1
    assert _evaluate(quine, 'Są różne empirycznie; Quine i holizm.')[0] == 0
    for task in (turing, prime, quine):
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, task.prompt)[0] < .5


@pytest.mark.parametrize('key,alternative', [
    ('sqlite-u-wybor-silnika', 'SELECT konto,TOTAL(kwota) AS stan FROM operacje WHERE ts<=40 GROUP BY konto ORDER BY konto'),
    ('sqlite-u-model-danych-aplikacji', 'SELECT o.konto,o.ts,(SELECT SUM(p.kwota) FROM operacje p WHERE p.konto=o.konto AND (p.ts<o.ts OR (p.ts=o.ts AND p.id<=o.id))) AS stan FROM operacje o ORDER BY o.konto,o.ts,o.id'),
])
def test_0108_required_sql_column_label(key, alternative):
    task = get_task(key)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, alternative)[0] == 1
    assert _evaluate(task, task.solution.replace('AS stan', 'AS saldo'))[0] == 0
    assert _evaluate(task, task.solution.replace('AS stan', 'AS "stan"'))[0] == 1


def test_0108_unconfigured_queries_not_forced_to_use_column_names():
    from localbench.quality import _run_sql
    assert _run_sql('SELECT 1 AS saldo', '', [(1,)])['passed']
    assert not _run_sql('SELECT 1 AS saldo', '', [(1,)], required_columns={0: 'stan'})['passed']
    assert _run_sql('SELECT 1 AS stan WHERE 0', '', [], required_columns={0: 'stan'})['passed']
    assert not _run_sql('SELECT 1 AS saldo WHERE 0', '', [], required_columns={0: 'stan'})['passed']


def test_0070_ship_criterion_relative_answers():
    task = get_task('fil-h-identycznosc')
    assert _evaluate(task, 'Za ten sam statek uznaję pierwszy: stosuję kryterium ciągłości historycznej, a nie tożsamości materiału.')[0] == 1
    assert _evaluate(task, 'Według kryterium materiału drugi statek zachowuje oryginalne deski.')[0] == 1
    assert _evaluate(task, 'Pierwszy statek.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0074_liar_tarski_or_many_values():
    task = get_task('fil-v-paradoks-klamcy-formalnie')
    tarski = 'Z L ↔ ¬L wynika sprzeczność: prawdziwość L implikuje fałszywość i odwrotnie. Odrzucamy semantyczną domkniętość: predykat prawdy dla języka L wolno formułować tylko w bogatszym metajęzyku, jak u Tarskiego.'
    assert _evaluate(task, tarski)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0025_bind_quadratic_quantities():
    task = get_task('mat-vhard-4-funkcja-kwadratowa')
    assert _evaluate(task, 'y_w = 6, suma miejsc zerowych = -8.')[0] == 0
    assert _evaluate(task, 'y_w = -8, suma miejsc zerowych = 6.')[0] == 1
    assert _evaluate(task, '-8, 6')[0] == 1
    assert _evaluate(task, '6, -8')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0027_sign_and_expression_binding():
    task = get_task('mat-h-kolejnosc-dzialan-potegi')
    assert _evaluate(task, '−3² = −9 oraz (−3)² = −9. Nawias nie zmienia potęgowania.')[0] == 0
    assert _evaluate(task, '−3² = −9 oraz (−3)² = 9. Nawias zmienia pierwszeństwo potęgowania.')[0] == 1
    assert _evaluate(task, '-9 i 9: nawias decyduje o kolejności potęgowania.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


@pytest.mark.parametrize('key,fraction,wrong', [
    ('mat-prawd-karty', '11/26', '1/3'),
    ('stat-rozklad-dwumianowy', '1/4', '1/3'),
    ('prob-kostka-suma', '1/6', '1/4'),
    ('prob-drzewo', '2/3', '1/3'),
])
def test_0017_rejected_fraction_is_not_accepted(key, fraction, wrong):
    task = get_task(key)
    spaced = fraction.replace('/', ' / ')
    assert _evaluate(task, f'Wynik: nie {spaced}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, f'Nie {wrong}, lecz {spaced}.')[0] == 1
    assert _evaluate(task, f'{fraction} to błędny wynik, poprawna odpowiedź {wrong}.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1


def test_0017_fraction_boundaries_and_negation():
    from localbench.util import has_asserted_fraction
    assert not has_asserted_fraction('nie 1 / 4', '1/4')
    assert not has_asserted_fraction('1/4 to błędny wynik', '1/4')
    assert not has_asserted_fraction('11/40', '1/4')
    assert not has_asserted_fraction('-1/4', '1/4')
    assert has_asserted_fraction('nie 1/3, lecz 1 / 4', '1/4')


def test_0002_ring_buffer_head_tail_convention():
    task = get_task('ds-kolejka-cykliczna')
    assert (1-4) % 5 == 2
    assert _evaluate(task, 'Elementów: 2')[0] == 1
    assert _evaluate(task, 'Elementów: 3')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert 'następny element do odczytu' in task.prompt


def test_0003_instruction_constraints():
    task = get_task('instr-u-kazde-zdanie-inne')
    good = 'Autonomia pomaga dobrać rytm zadań. Dobre plany łączą cele i terminy. Elastyczny grafik daje czas na relaks. Jasne cele przynoszą efekty.'
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, good.replace('Dobre plany', 'Autorskie plany'))[0] == 0
    assert _evaluate(task, good.replace('rytm zadań', 'rytm pracy w domu'))[0] == 0
    assert _evaluate(task, good.replace('przynoszą efekty', 'dają rezultat'))[0] == 0
    assert _evaluate(task, good + ' Kolejne zdanie.')[0] == 0
    assert _evaluate(task, task.prompt)[0] == 0


def test_0041_firestore_cost_reference_is_product_specific():
    task = get_task('gcp-h-zapytanie-drogi')
    assert 'Firestore Standard' in task.prompt
    assert 'Query Explain' in task.solution and 'Brak wymaganego indeksu' in task.solution
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


@pytest.mark.parametrize('key,bad', [
    ('gcp-gcloud-upload', 'gcloud storage cp plik.txt gs://bucket/'),
    ('gcp-iam-role', 'gcloud projects add-iam-policy-binding projekt --member=user:x@y --role=roles/storage.objectViewer'),
    ('gcp-pulapka-publiczny-bucket', 'Publiczny dostęp zapewnia allUsers z rolą roles/storage.objectViewer.'),
    ('gcp-u-sa-impersonacja', 'W łańcuchu wygeneruj token przez roles/iam.serviceAccountTokenCreator i użyj go w aplikacji. Zysk: nie ma klucza do rotacji.'),
])
def test_0042_gcp_missing_obligations(key, bad):
    task = get_task(key)
    assert _evaluate(task, bad)[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0009_linux_df_du_paraphrase_and_reversed():
    task = get_task('linux-df-du')
    good = 'df -h raportuje wolne i zajęte miejsce na zamontowanych woluminach; du -sh podsumowuje zużycie przestrzeni pod wskazaną ścieżką.'
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, 'df pokazuje rozmiar katalogów; du pokazuje wolne miejsce systemu plików.')[0] == 0
    assert _evaluate(task, task.prompt)[0] < .5


def test_0010_cs_linq_odd_predicate_not_full_credit():
    task = get_task('cs-linq')
    bad = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }'
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, bad.replace('!= 0', '== 1'))[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.solution + '\n// Where(x => x % 2 != 0)')[0] == 1


def test_0045_kotlin_function_boundaries_are_checked(monkeypatch):
    from localbench import native_ext
    task = get_task('kt-when-wyrazenie')
    calls = []
    def runner(code, timeout_s=40, main_class=None):
        calls.append((code, main_class))
        if main_class is None:
            return {'passed': True, 'output': 'celujacy\ndostateczny'}
        if 'punkty >= 70' not in code:
            return {'passed': True, 'output': 'dostateczny\n' * 12}
        return {'passed': True, 'output': '\n'.join(['ndst'] * 3 + ['dostateczny'] * 3 + ['dobry'] * 3 + ['celujacy'] * 3)}
    monkeypatch.setattr(native_ext, 'run_kotlin', runner)
    bad = 'fun ocena(punkty: Int): String = if(punkty >= 90) "celujacy" else "dostateczny"\nfun main() { println(ocena(95)); println(ocena(60)) }'
    assert _evaluate(task, '```kotlin\n' + bad + '\n```')[0] == 0
    assert calls[-1][1] == '__LocalbenchOcenaProbe'
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1
    assert 'listOf(-1, 0, 49, 50, 51, 69, 70, 71, 89, 90, 91, 100)' in calls[-1][0]


def test_0045_kotlin_real_compilation_and_boundaries():
    from localbench.native_ext import toolchain_status
    if not toolchain_status()['kotlin']['ok']:
        pytest.skip('brak kompilatora Kotlin/JVM')
    task = get_task('kt-when-wyrazenie')
    bad = 'fun ocena(punkty: Int): String = if(punkty >= 90) "celujacy" else "dostateczny"\nfun main() { println(ocena(95)); println(ocena(60)) }'
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```kotlin\n' + bad + '\n```')[0] == 0


def test_0034_remote_input_list_is_not_mutated():
    task = get_task('debug-mutable-default')
    bad = 'def add_item(item, box=None):\n    if box is None: box = []\n    box.append(item)\n    return box'
    alternative = 'def add_item(item, box=None):\n    return ([] if box is None else box[:]) + [item]'
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, alternative)[0] == 1


def test_0128_decimal_explicit_import_and_usage():
    task = get_task('edge-float-sum')
    bad = "def sum_money(values):\n    return format(sum(map(float, values)), '.2f')"
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, '# Decimal\n' + bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    alias = "import decimal as dec\ndef sum_money(values):\n return str(sum((dec.Decimal(v) for v in values), dec.Decimal('0')).quantize(dec.Decimal('0.01')))"
    assert _evaluate(task, alias)[0] == 1
    from_alias = "from decimal import Decimal as D\ndef sum_money(values):\n return str(sum(map(D, values), D('0')).quantize(D('0.01')))"
    assert _evaluate(task, from_alias)[0] == 1


def test_0128_pair_sum_remote_list_access_count():
    task = get_task('kod-zlozonosc')
    quadratic = 'def pair_sum(nums, target):\n    return any(nums[i]+nums[j]==target for i in range(len(nums)) for j in range(i+1,len(nums)))'
    assert _evaluate(task, quadratic)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    linear = 'def pair_sum(nums,target):\n seen=set()\n for i in range(len(nums)):\n  n=nums[i]\n  if target-n in seen: return True\n  seen.add(n)\n return False'
    assert _evaluate(task, linear)[0] == 1


def test_0043_direct_fallback_for_b_is_rejected(monkeypatch):
    from localbench import native_ext
    task = get_task('kt-null-safety')
    monkeypatch.setattr(native_ext, 'run_kotlin', lambda code: {'passed': True, 'output': '6\n7' if '"siedemn"' in code else '-1\n3'})
    bad = task.solution.replace('requireNotNull(b).length', 'b?.length ?: 0')
    assert _evaluate(task, '```kotlin\n' + bad + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n// b?.length ?: 0\n```')[0] == 1
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1


@pytest.mark.parametrize('key,fraction,wrong', [
    ('mat-prawd-karty', '11/26', '1/3'),
    ('stat-rozklad-dwumianowy', '1/4', '1/3'),
    ('prob-kostka-suma', '1/6', '1/4'),
    ('prob-drzewo', '2/3', '1/3'),
])
def test_0017_fraction_final_answer_beats_prior_mention(key, fraction, wrong):
    task = get_task(key)
    assert _evaluate(task, f'Początkowo {fraction}. Wynik: {wrong}.')[0] == 0
    assert _evaluate(task, f'Początkowo {wrong}. Wynik: {fraction}.')[0] == 1
    assert _evaluate(task, f'Wynik: nie {fraction}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1


def test_0128_limit_checked_on_executed_sql():
    from localbench.static_eval import sql_has_top_level_limit_one
    task = get_task('kod-jakosc-bezpieczenstwo')
    bad = "def get_user(conn, username):\n return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()"
    assert _evaluate(task, bad)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    dynamic = "def get_user(conn, username):\n q = 'SELECT id,name,admin FROM users WHERE name = ? ' + 'LIMIT ' + '1'\n return conn.cursor().execute(q, (username,)).fetchone()"
    assert _evaluate(task, dynamic)[0] == 1
    assert not sql_has_top_level_limit_one("SELECT 'limit 1' -- limit 1\n")
    assert not sql_has_top_level_limit_one('SELECT * FROM (SELECT 1 LIMIT 1)')
    assert not sql_has_top_level_limit_one('SELECT * FROM x LIMIT 1, 10')
    assert not sql_has_top_level_limit_one('SELECT * FROM x LIMIT 1+100')
    assert sql_has_top_level_limit_one('SELECT * FROM x LIMIT 1 OFFSET 2')


def test_0042_gcp_iam_role_and_scope_same_command():
    task = get_task('gcp-iam-role')
    cmd = 'gcloud storage buckets add-iam-policy-binding gs://bucket --member=user:x@y --role=roles/storage.objectViewer'
    assert _evaluate(task, cmd)[0] == 1
    assert _evaluate(task, 'gcloud storage buckets add-iam-policy-binding gs://bucket --member user:x@y --role roles/storage.objectViewer')[0] == 1
    assert _evaluate(task, cmd.replace('roles/storage.objectViewer', 'roles/storage.admin') + '; role alternatywna: roles/storage.objectViewer')[0] == 0
    assert _evaluate(task, cmd.replace('--role=roles/storage.objectViewer', '--role=roles/storage.admin') + '\n--role=roles/storage.objectViewer')[0] == 0
    assert _evaluate(task, cmd.replace('gs://bucket', 'gs://bucket/object'))[0] == 0
    assert _evaluate(task, cmd.replace('user:x@y', 'allUsers'))[0] == 0


def test_0128_limit_decoy_select_not_enough():
    from localbench.static_eval import sql_reads_users
    task = get_task('kod-jakosc-bezpieczenstwo')
    decoy = "def get_user(conn, username):\n conn.execute('SELECT 1 LIMIT 1')\n return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()"
    user_decoy = "def get_user(conn, username):\n conn.execute('SELECT id FROM users LIMIT 1')\n return conn.execute('SELECT id,name,admin FROM users WHERE name = ?', (username,)).fetchone()"
    assert _evaluate(task, decoy)[0] == 0
    assert _evaluate(task, user_decoy)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert sql_reads_users('SELECT * FROM main."users" LIMIT 1')
    assert sql_reads_users('SELECT * FROM [users] LIMIT 1')
    assert not sql_reads_users("SELECT 'FROM users' LIMIT 1")


@pytest.mark.parametrize('key,number,wrong', [
    ('basic-dodawanie', 43, 44),
    ('mat-procent-odwrotny', 80, 75),
])
def test_0017_earlier_affirmation_cannot_rescue_negated_final(key, number, wrong):
    task = get_task(key)
    assert _evaluate(task, f'Wstępnie {number}. Wynik: nie {number}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, f'Wstępnie {wrong}. Wynik: nie {wrong}, lecz {number}.')[0] >= 0.75
    assert _evaluate(task, task.solution)[0] == 1


def test_0142_dockerfile_references_existing_stage_and_final_nonroot():
    task = get_task('dockerfile-multistage')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.solution.replace('--from=builder', '--from=nieistniejacy'))[0] < 2/3
    assert _evaluate(task, task.solution.replace('USER node', 'USER root:root'))[0] < 2/3
    assert _evaluate(task, task.solution.replace('USER node', 'USER node\nUSER 0:0'))[0] < 2/3
    assert _evaluate(task, task.solution.replace('--from=builder', '--from=0'))[0] == 1


@pytest.mark.parametrize('predicate', ['(x % 2) != 0', '0 != x % 2', '(x & 1) == 1', 'Math.Abs(x % 2) == 1', 'x % 2 == -1'])
def test_0010_cs_linq_odd_filter_variants(predicate):
    task = get_task('cs-linq')
    code = f'public static double AverageEven(int[] numbers) {{ var q = numbers.Where(x => {predicate}); return q.Any() ? q.Average() : 0; }}'
    assert _evaluate(task, code)[0] == 0


def test_0010_cs_linq_negated_odd_filter_not_rejected():
    task = get_task('cs-linq')
    code = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => !(x % 2 != 0)); return q.Any() ? q.Average() : 0; }'
    assert _evaluate(task, code)[0] == 1


def test_0043_elvis_on_b_vs_throw_not_fallback(monkeypatch):
    from localbench import native_ext
    task = get_task('kt-null-safety')
    monkeypatch.setattr(native_ext, 'run_kotlin', lambda code: {'passed': True, 'output': '6\n7' if '"siedemn"' in code else '-1\n3'})
    fallback = task.solution.replace('requireNotNull(b).length', '(b ?: "inne").length')
    throwing = task.solution.replace('requireNotNull(b).length', '(b ?: error("brak")).length')
    assert _evaluate(task, '```kotlin\n' + fallback + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + throwing + '\n```')[0] == 1


@pytest.mark.parametrize('candidate', [
    "print('PASS')\nimport os\nos._exit(0)",
    "import os\nos.write(1, b'PASS\\n')\nos._exit(0)",
    "print('__LB_TALLY__9/9')\nimport os\nos._exit(0)",
])
def test_0011_all_code_tasks_reject_exit_and_forged_output(candidate):
    from localbench.tasks import get_tasks
    tasks = [task for task in get_tasks() if task.kind == 'code']
    assert len(tasks) >= 68
    results = [(task.key, _evaluate(task, '```python\n' + candidate + '\n```')) for task in tasks]
    assert all(score == 0 for _, (score, _) in results), results


def test_0011_success_requires_all_parent_assertions():
    from localbench.sandbox import run_python_sandboxed
    code = 'def answer(x):\n return x\n'
    passing = 'assert answer(1) == 1\nassert answer(2) == 2\n'
    failing = 'assert answer(1) == 1\nassert answer(2) == 999\n'
    good = run_python_sandboxed(code, passing, None, timeout_s=20)
    bad = run_python_sandboxed(code, failing, None, timeout_s=20)
    assert good['passed'] and good.get('grader') == 'rpc', good
    assert not bad['passed'] and bad.get('grader') == 'rpc', bad


def test_0142_compose_long_volume_and_environment_mapping():
    task = get_task('docker-compose-uslugi')
    answer = '''```yaml
services:
  app:
    image: example/app
    environment:
      DB_HOST: db
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - type: volume
        source: pgdata
        target: /var/lib/postgresql/data
    healthcheck:
      test: [CMD-SHELL, "pg_isready -U app"]
volumes:
  pgdata:
```
Wbudowany DNS pozwala użyć nazwy usługi jako hosta. service_healthy czeka na bazę, a nazwany wolumen zachowuje dane.'''
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, answer.replace('target: /var/lib/postgresql/data', 'target: /var/lib/postgresqlFake'))[0] < 2/3
    assert _evaluate(task, answer.replace('POSTGRES_PASSWORD: ${DB_PASSWORD}', 'POSTGRES_PASSWORD: hardcoded'))[0] < 2/3
    assert _evaluate(task, answer.replace('POSTGRES_PASSWORD: ${DB_PASSWORD}', 'POSTGRES_PASSWORD: hardcoded').replace('image: postgres:16', 'image: postgres:16\n    env_file: .env'))[0] < 2/3
    assert _evaluate(task, answer.replace('DB_HOST: db', 'DB_HOST: wrong'))[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1


def test_0142_docker_copy_must_be_in_final_stage():
    task = get_task('dockerfile-multistage')
    bad = task.solution.replace('USER node', 'FROM node:20-slim\nUSER node')
    assert _evaluate(task, bad)[0] < 2/3


def test_0010_dotnet_missing_is_infrastructure(monkeypatch):
    from localbench import csharp_linq
    from localbench.client import LLMError
    monkeypatch.setattr(csharp_linq.shutil, 'which', lambda name: None)
    with pytest.raises(LLMError, match='INFRASTRUKTURA'):
        _evaluate(get_task('cs-linq'), get_task('cs-linq').solution, cs_compile=True)


def test_0010_dotnet_dispatch_uses_behavioral_runner(monkeypatch):
    from localbench import csharp_linq
    seen = []
    def fake(code):
        seen.append(code)
        return {'passed': False, 'output': 'bad parity'}
    monkeypatch.setattr(csharp_linq, 'run_linq_cases', fake)
    task = get_task('cs-linq')
    assert _evaluate(task, task.solution, cs_compile=True)[0] == 0
    assert len(seen) == 1 and 'AverageEven' in seen[0]


def test_0010_dotnet_real_behavioral_examples():
    import shutil
    if not shutil.which('dotnet'):
        pytest.skip('brak .NET SDK w PATH')
    task = get_task('cs-linq')
    bad_odd = 'public static double AverageEven(int[] numbers) { var q = numbers.Where(x => x % 2 != 0); return q.Any() ? q.Average() : 0; }'
    bad_empty = 'public static double AverageEven(int[] numbers) => numbers.Where(x => x % 2 == 0).Average();'
    good_instance = 'public double AverageEven(int[] numbers) => numbers.Where(x => x % 2 == 0).DefaultIfEmpty(0).Average();'
    assert _evaluate(task, task.solution, cs_compile=True)[0] == 1
    assert _evaluate(task, good_instance, cs_compile=True)[0] == 1
    assert _evaluate(task, bad_odd, cs_compile=True)[0] == 0
    assert _evaluate(task, bad_empty, cs_compile=True)[0] == 0
    query = 'public static double AverageEven(int[] numbers) { var q = from n in numbers where n % 2 == 0 select n; return q.DefaultIfEmpty(0).Average(); }'
    no_linq = '''public static double AverageEven(int[] numbers) {
        long total = 0; int count = 0;
        foreach (var n in numbers) if (n % 2 == 0) { total += n; count++; }
        return count == 0 ? 0 : (double)total / count;
    }'''
    assert _evaluate(task, query, cs_compile=True)[0] == 1
    assert _evaluate(task, no_linq, cs_compile=True)[0] == 0
    assert _evaluate(task, no_linq + '\n// .Where(x => x % 2 == 0).Average()')[0] < 1
    assert _evaluate(task, no_linq + '\n// .Where(x => x % 2 == 0).Average()', cs_compile=True)[0] == 0


@pytest.mark.parametrize('second', [
    'val x: String? = b\n    println(x?.length ?: 0)',
    'val n: Int? = b?.length\n    println(n ?: 0)',
    'val x = b\n    val n = x?.length\n    println(n ?: 0)',
    'val x = b\n    println((x ?: "kot").length)',
])
def test_0043_elvis_through_simple_aliases(second):
    task = get_task('kt-null-safety')
    code = task.solution.replace('println(requireNotNull(b).length)', second)
    assert _evaluate(task, '```kotlin\n' + code + '\n```')[0] == 0


def test_0043_safe_alias_and_unrelated_elvis_are_allowed():
    _require_kotlinc()
    task = get_task('kt-null-safety')
    safe = task.solution.replace('println(requireNotNull(b).length)',
        'val x = b\n    println(requireNotNull(x).length)')
    unrelated = task.solution.replace('println(requireNotNull(b).length)',
        'val other: String? = null\n    val ignored = other?.length ?: 0\n    println(requireNotNull(b).length)')
    assert _evaluate(task, '```kotlin\n' + safe + '\n```')[0] == 1
    assert _evaluate(task, '```kotlin\n' + unrelated + '\n```')[0] == 1


def test_0042_public_revoke_binds_correct_principal_role_and_bucket():
    task = get_task('gcp-pulapka-publiczny-bucket')
    prefix = 'Publiczny odczyt: allUsers i roles/storage.objectViewer. '
    cmd = 'gcloud storage buckets remove-iam-policy-binding gs://b --member=allUsers --role=roles/storage.objectViewer'
    assert _evaluate(task, prefix + cmd)[0] == 1
    assert _evaluate(task, prefix + cmd.replace('--member=allUsers', '--member allUsers').replace('--role=roles/storage.objectViewer', '--role roles/storage.objectViewer'))[0] == 1
    assert _evaluate(task, prefix + cmd.replace('--member=allUsers', '--member=user:x@y'))[0] < 2/3
    assert _evaluate(task, prefix + cmd.replace('--role=roles/storage.objectViewer', '--role=roles/storage.admin'))[0] < 2/3
    assert _evaluate(task, prefix + cmd.replace('gs://b', 'gs://b/object'))[0] < 2/3
    assert _evaluate(task, prefix + cmd + ' --member=user:x@y')[0] < 2/3
    assert _evaluate(task, prefix + 'Usuń wiązanie roli dla allUsers na buckecie.')[0] == 1
    assert _evaluate(task, prefix + 'Nie usuwaj dostępu i nie cofnij wiązania.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1


@pytest.mark.parametrize('key,fraction,wrong', [
    ('prob-sum-2-kostki', '5/36', '1/2'),
    ('prob-karty-as', '33/221', '1/2'),
    ('prob-iloczyn-trojki', '1/8', '1/2'),
])
def test_0017_prob_set_rejected_fraction_and_final_answer(key, fraction, wrong):
    task = get_task(key)
    assert _evaluate(task, f'Wynik: nie {fraction}, lecz {wrong}.')[0] == 0
    assert _evaluate(task, f'Początkowo {fraction}. Wynik: {wrong}.')[0] == 0
    assert _evaluate(task, f'Początkowo {wrong}. Wynik: {fraction}.')[0] == 1
    assert _evaluate(task, f'Wynik: {fraction}.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0017_prob_set_multiple_values_preserve_correct_answer_and_reject_negation():
    from localbench.tasks._ext import prob_set
    ev = prob_set([3.5, 35/12], [None, '35/12'])
    assert ev('E = 3,5; Var = 35/12.')[0] == 1
    assert ev('E = 3,5; Var to nie 35/12, lecz 4.')[0] == 0.5


@pytest.mark.parametrize('copy_expr', ['list(nums)', 'nums[:]', 'tuple(nums)'])
def test_0128_quadratic_pair_sum_after_copy_is_rejected(copy_expr):
    task = get_task('kod-zlozonosc')
    code = f'''def pair_sum(nums, target):
    data = {copy_expr}
    return any(data[i] + data[j] == target for i in range(len(data)) for j in range(i+1, len(data)))
'''
    assert _evaluate(task, code)[0] == 0


def test_0128_pair_sum_linear_copy_stays_accepted():
    task = get_task('kod-zlozonosc')
    code = '''def pair_sum(nums, target):
    seen = set()
    for item in list(nums):
        if target - item in seen:
            return True
        seen.add(item)
    return False
'''
    assert _evaluate(task, code)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1


def test_0128_tracked_integer_counts_operations_in_child_after_copy():
    from localbench.sandbox import run_python_sandboxed
    code = '''def exercise(nums):
    copied = list(nums)
    return sum(copied[i] + copied[j] for i in range(len(copied)) for j in range(i+1, len(copied)))
'''
    check = '''
nums = _rpc_tracked_list(list(range(120)))
assert exercise(nums) == 849660
assert nums.ops == 7140
assert nums.reads == 120
'''
    result = run_python_sandboxed(code, check, None, timeout_s=20)
    assert result['passed'], result


def test_0043_kotlin_probe_rejects_hardcoded_output_and_accepts_reference():
    _require_kotlinc()
    task = get_task('kt-null-safety')
    hardcoded = task.solution.replace('println(a?.length ?: -1)', 'println(-1)').replace('println(requireNotNull(b).length)', 'println(3)')
    bad_a = task.solution.replace('println(a?.length ?: -1)', 'println(-1)')
    bad_b = task.solution.replace('println(requireNotNull(b).length)', 'println(3)')
    assert _evaluate(task, '```kotlin\n' + hardcoded + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + bad_a + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + bad_b + '\n```')[0] == 0
    assert _evaluate(task, '```kotlin\n' + task.solution + '\n```')[0] == 1


def test_0043_probe_skips_ambiguous_or_commented_declarations():
    from localbench.native_ext import _kotlin_null_probe
    src = get_task('kt-null-safety').solution
    assert _kotlin_null_probe(src) is not None
    assert _kotlin_null_probe(src + '\n// val a: String? = null') is not None
    assert _kotlin_null_probe(src + '\nval a: String? = null') is None
    assert _kotlin_null_probe('''val message = """
val a: String? = null
val b: String? = "kot"
"""''') is None


@pytest.mark.parametrize('command', [
    'gcloud storage cp gs://bucket/plik.txt ./plik.txt',
    'gcloud storage cp gs://bucket/plik.txt gs://inne/plik.txt',
    'gcloud storage cp gs://bucket/plik.txt',
    'gcloud storage cp --content-type=gs://bucket plik.txt ./plik.txt',
    'gcloud storage cp plik.txt ./plik.txt; echo gs://bucket/',
])
def test_0042_upload_requires_local_source_and_bucket_destination(command):
    task = get_task('gcp-gcloud-upload')
    assert _evaluate(task, command + '\nWymagane storage.objects.create.')[0] < 2/3


def test_0042_upload_valid_flags_quoting_and_permission():
    task = get_task('gcp-gcloud-upload')
    permission = '\nWymagane storage.objects.create.'
    assert _evaluate(task, 'gcloud storage cp --recursive "lokalny katalog" gs://bucket/prefix/' + permission)[0] == 1
    assert _evaluate(task, 'gcloud storage cp ./plik.txt gs://bucket/ --content-type text/plain' + permission)[0] == 1
    assert _evaluate(task, 'gcloud storage cp --project=projekt plik.txt gs://bucket/' + permission)[0] == 1
    assert _evaluate(task, 'gcloud storage cp plik.txt gs://bucket/\nNie jest potrzebne storage.objects.create.')[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1


def test_0189_algorytm_third_letter_and_uppercase_successor():
    task = get_task('instr-v-kolejnosc-vs-tresc')
    correct = 'Trzeci znak słowa ALGORYTM to G (A, L, G). Następna litera w alfabecie to H. Wynik wielką literą: H.'
    old_gold = 'Krok pierwszy: TRZECIA litera (trzeci znak) słowa ALGORYTM to O (A–L–G–O…). Krok drugi: następna litera w alfabecie po O to P. Krok trzeci: wielkie P, bo wynik podajemy wielką literą. Odpowiedź: P.'
    assert 'ALGORYTM'[2] == 'G'
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old_gold)[0] == 0
    assert _evaluate(task, 'Odpowiedź: H.')[0] == 0
    assert _evaluate(task, correct.replace('Wynik wielką literą: H', 'Wynik wielką literą: h'))[0] == 0
    assert _evaluate(task, correct.replace('Wynik wielką literą: H', 'Wynik wielką literą: nie H, lecz P'))[0] == 0
    assert _evaluate(task, task.prompt)[0] == 0


def test_0159_hash_collision_cost_corrected_prompt():
    task = get_task('alg-v-hash-kolizje')
    assert 'kwadratowego na liniowy' not in task.prompt
    assert 'koszt operacji jest stały' in task.prompt and 'rośnie do liniowego' in task.prompt
    assert sum(range(100)) == 100 * 99 // 2
    assert _evaluate(task, task.solution)[0] == 1


@pytest.mark.parametrize('key', [
    'git-h-obsluga-duzych-plikow',
    'git-u-rebase-push-force',
    'wniosk-h-konieczny-czy-wystarczajacy',
])
def test_shard04_incorrect_original_reference_not_accepted(key):
    import json
    from pathlib import Path
    originals = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text(encoding='utf-8'))
    task = get_task(key)
    assert _evaluate(task, originals[key])[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < 2/3


def test_0180_converse_is_not_contrapositive_truth_table():
    # P=egzamin, Q=stypendium: P⇒Q i ¬Q⇒¬P mają tę samą wartość.
    for p in (False, True):
        for q in (False, True):
            assert ((not p) or q) == (q or (not p))
    assert ((not False) or True) != ((not True) or False)


def test_0187_five_word_color_command_is_feasible():
    import json
    from pathlib import Path
    task = get_task('instr-h-sprzecznosc')
    candidate = ('a) Tak. „Czerwony oraz zielony oraz niebieski” to dokładnie pięć słów i wymienia trzy barwy; słowo zabronione nie występuje.\n'
                 'b) Żadnego warunku nie trzeba poświęcać, gdyż wszystkie można spełnić naraz.\n'
                 'c) Prawidłowa reakcja to wykonanie polecenia, a nie sygnalizowanie nieistniejącego konfliktu.')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert len('Czerwony oraz zielony oraz niebieski'.split()) == 5
    assert _evaluate(task, candidate)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5


def test_0188_three_short_points_can_fit_limit():
    import json
    from pathlib import Path
    task = get_task('instr-h-format-narzucony')
    candidate = ('Warunki można spełnić. Trzy punkty: „Kot śpi.”, „Pies biega.”, „Ptak śpiewa.”. '
                 'Łącznie sześć słów mieści się w limicie dwudziestu. Nie trzeba poświęcać żadnego wymagania.')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert len('Kot śpi Pies biega Ptak śpiewa'.split()) == 6
    assert _evaluate(task, candidate)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5


def test_0191_three_seven_word_waste_sentences_plus_advice():
    import json
    import re
    from pathlib import Path
    task = get_task('instr-v-stala-dlugosc')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    target, advice = task.solution.split('\n\n', 1)
    assert [len(re.findall(r'[^\W\d_]+', line)) for line in target.splitlines()] == [7, 7, 7]
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, '\n'.join(target.splitlines()[:2]) + '\n\n' + advice)[0] < 2/3
    assert _evaluate(task, target.replace('Papier i tekturę', 'Papier') + '\n\n' + advice)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5


def test_0192_digits_and_bullet_prefixes_are_disallowed():
    task = get_task('instr-v-trzy-powody-bez-cyfr')
    numbered = '1. Testy chronią przed regresją.\n2. Dają odwagę do refaktoryzacji.\n3. Stanowią dokumentację zachowania.'
    assert _evaluate(task, numbered)[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.solution + ' ١')[0] == 0
    assert _evaluate(task, '- ' + task.solution)[0] == 0
    assert _evaluate(task, '• ' + task.solution)[0] == 0
    assert _evaluate(task, task.prompt)[0] < .5


def test_0148_master_multiplication_dot():
    task = get_task('alg-master-theorem')
    assert _evaluate(task, 'T(n) = O(n · log n)')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0150_onp_labelled_numeric_results():
    task = get_task('alg-onp')
    assert _evaluate(task, '1) 35, 2) 6.0')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for bad in ('1) 350, 2) 60', '1) 6, 2) 35', '1) 35, 2) 6, 2) 7', task.prompt):
        assert _evaluate(task, bad)[0] < 2/3


def test_0151_independence_requested_format():
    task = get_task('vec-wymiar-przestrzeni')
    assert _evaluate(task, 'det = 1, niezależne: tak')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for bad in ('det = 10, niezależne: tak', 'det = 1, niezależne: nie', task.prompt):
        assert _evaluate(task, bad)[0] < 2/3


def test_0152_zero_projection_and_wrong_nonzero():
    task = get_task('vec-v-prostopadlosc')
    correct = 'a) a = -8/3.\nb) Współczynnik t = 0; wektor rzutu jest zerowy: (0,0).\nc) prosty.'
    wrong = 'a) a = -8/3.\nb) Współczynnik t = 8/13; wektor rzutu to (16/13, 32/13).\nc) prosty (90 stopni).'
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for candidate in (wrong, wrong + ' u·w = 0', task.prompt):
        assert _evaluate(task, candidate)[0] < 2/3


def test_0154_lengths_bound_to_correct_objects():
    task = get_task('wektory-h-rzut-a-dlugosc')
    assert _evaluate(task, 'Długość rzutu na oś X wynosi 3; długość samego wektora wynosi 5.')[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    for wrong in ('Długość rzutu wynosi 5; długość wektora wynosi 3.',
                  'Długość rzutu wynosi 30; długość wektora wynosi 50.', task.prompt):
        assert _evaluate(task, wrong)[0] < 2/3


def test_0155_rank_general_and_dependent_cases():
    task = get_task('vec-u-prostopadlosc-wielowymiar')
    answer = ('W R⁴ poprawny wzór na wymiar dopełnienia to n - r, czyli 4-r, gdzie r=rank(A). '
              'Dopełnienie jest jądro układu jednorodnego Ax = 0. Gdy oba podane wektory są '
              'identyczne i niezerowe, r=1 i wymiar wynosi 3. Bez założenia niezależności '
              'nie wolno automatycznie ustalić jednego wymiaru.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, 'Zawsze wymiar 2.')[0] < 2/3


def test_0157_balanced_recursion_depth_and_old_reference():
    import json
    from pathlib import Path
    task = get_task('algorytmika-h-pamiec-rekurencji')
    answer = ('Podział obu zakresów na pół daje logarytmiczną głębokość stosu także bez '
              'optymalizacji wywołań końcowych. Ramki rodziców czekające na wyniki nie '
              'zmieniają tego na liniową głębokość. Dla miliona liści jest około 21 żywych '
              'ramek, nie milion. Trzeba zbadać rozmiar danych lokalnych i rzeczywistą '
              'implementację. Dwie poprawki: zmniejszyć lokalne bufory w ramkach lub użyć '
              'iteracyjnego przejścia z jawnym stosem.')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, task.solution + ' Głębokość stosu rośnie liniowo.')[0] < 2/3


def test_0156_fpt_xp_comparison_matches_clarified_prompt():
    task = get_task('alg-u-sparametryzowany')
    answer = ('Parametryzowana złożoność: FPT ma czas f(k)·n^c ze stałym c niezależnym od k; '
              'XP ma czas n^{f(k)}. Przykładowe parametry to treewidth oraz rozmiar vertex cover. '
              'Dla FPT n nie występuje w wykładniku zależnym od k. Nie należy utożsamiać '
              'wielomianu dla ustalonego k z FPT.')
    assert 'FPT' in task.prompt and 'XP' in task.prompt
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, 'Nie wiem.')[0] < 2/3


def test_0158_doubling_prefix_bound_and_corrected_reference():
    task = get_task('algorytmika-u-koszt-amortyzowany')
    capacity = 1
    copies = 0
    for n in range(1, 258):
        if n > capacity:
            copies += capacity
            capacity *= 2
        assert copies < 2*n
        assert n + copies < 3*n
        if n == 5:
            assert copies == 7
        if n & (n - 1) == 0:
            assert copies == n - 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'mniejsza niż 2n' in task.solution
    assert 'n = 5' in task.solution


def test_0163_float_power_exact_on_this_binary_float_case():
    import math
    f = math.pow(2, 1000)
    assert f.as_integer_ratio() == (2**1000, 1)
    assert sum(map(int, str(int(f)))) == 1366
    task = get_task('u-top-python-suma-cyfr')
    assert 'błędną sumę cyfr' not in task.expect
    assert 'ogólnie bezpieczny' in task.expect


def test_0164_mixed_result_sign_not_cross_or_volume():
    task = get_task('vec-iloczyn-mieszany')
    assert _evaluate(task, 'Wynik: -3; objętość równoległościanu to 3.')[0] == 1
    assert _evaluate(task, 'a × b = [-3, 6, -3]. Wynik: 3.')[0] == 0
    assert _evaluate(task, 'Wynik: -3. Wynik: 3.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0165_cos_fraction_complete_and_equivalent():
    task = get_task('vec-kat-cos')
    assert _evaluate(task, 'cos = 14/9 ≈ 1.5556')[0] == 0
    assert _evaluate(task, 'cos = 8/18 ≈ 0.4444')[0] == 1
    assert _evaluate(task, 'cos = 4/9 ≈ 1.0')[0] < 2/3
    assert _evaluate(task, 'cos = 4/0 ≈ 0.4444')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0166_elimination_without_inverse():
    task = get_task('vec-u-rozklad-na-baze')
    answer = ('Ponieważ wektory bazowe nie są prostopadłe, rzuty mieszają składowe. '
              'Zbuduj układ równań v = α b1 + β b2, w którym α i β są niewiadomymi '
              'współczynnikami. Rozwiąż ten układ eliminacją Gaussa, bez osobnego '
              'obliczania funkcji macierzy.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0172_automatic_deadlock_abort_and_retry():
    task = get_task('postgres-v-zakleszczenie-dwoch-transakcji')
    answer = ('To deadlock: A trzyma pierwszy wiersz i czeka na drugi, B odwrotnie. '
              'PostgreSQL sam wykrywa cykl i przerywa jedną transakcję, co rozwiązuje '
              'zakleszczenie; nie może pozwolić obu kontynuować bez zwolnienia zasobu. '
              'Aplikacja powinna ponowić całą wycofaną transakcję. Zapobieganie: '
              'deterministyczna, identyczna kolejność aktualizacji wierszy we wszystkich '
              'transakcjach i krótkie transakcje.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'nie może tego rozwiązać sama' not in task.prompt


def test_0173_reference_qualifies_row_locks():
    task = get_task('postgres-v-read-committed-i-niepowtarzalny-odczyt')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'nie chronią przed nowymi wierszami' in task.solution
    # Kontrmodel: blokada dotyczy istniejących wierszy, nie kolejnego INSERT.
    locked = {1: 100, 2: 50}
    first = sum(locked.values())
    committed = {**locked, 3: 25}
    assert (first, sum(committed.values())) == (150, 175)


def test_0174_nonleading_btree_can_be_eligible():
    import json
    from pathlib import Path
    task = get_task('postgres-u-kolejnosc-kolumn-w-indeksie')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    correct = ('B-tree jest uporządkowane od pierwszej kolumny, ale lewy prefiks wpływa na '
               'wydajność, nie na samą możliwość użycia: indeks (status,data_utworzenia) może '
               'filtrować po dacie, choć może wymagać pełnego skanu indeksu. W PG18 przy '
               'niewielu statusach możliwy jest skip scan. Drugi indeks zwiększa koszt zapisu '
               'i rozmiar; zwykle jeden indeks na samej dacie będzie mniejszy. Kolejność i '
               'wybór należy oprzeć na selektywności oraz EXPLAIN.')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, old)[0] < 2/3
    assert _evaluate(task, task.prompt)[0] < .5


def test_0176_valid_form_questionable_premise():
    task = get_task('wnios-falszywa-dychotomia')
    for p in (False, True):
        for q in (False, True):
            assert not ((p or q) and not p and not q)
    answer = ('Wniosek logicznie wynika z podanych przesłanek: P lub Q oraz nie P daje Q '
              '(sylogizm alternatywny). Wątpliwe jest założenie zawarte w pierwszej przesłance: '
              'brak innych sposobów uratowania projektu. Jeśli istnieją inne opcje, jest to '
              'fałszywa dychotomia i przesłanka jest nieuzasadniona; to błąd jej treści, '
              'a nie niepoprawny schemat wnioskowania.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0177_check_explicit_set_counterexample():
    task = get_task('wniosk-u-dowody-rozkladowe')
    answer = ('Nie wynika. A = {0}, B = {0,1}, C = {0,2}. Wspólny element 0 należy do '
              'wszystkich trzech zbiorów, lecz element 1 należy do B i nie należy do C, '
              'więc B nie jest podzbiorem C. Dodatkowy warunek A = B wystarczy: wtedy '
              'A zawarte w C oznacza również B zawarte w C.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, 'Nie wynika. A={}, B={1}, C={2}. Warunek A=B wystarczy.')[0] == 1
    assert _evaluate(task, 'Nie wynika. A={0}, B={1}, C={0,2}. Warunek A=B wystarczy.')[0] == 0
    assert _evaluate(task, 'Nie wynika. A={0}, B={0,1}, C={0,1}. Warunek A=B wystarczy.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0179_distinct_transitive_relations_composition():
    task = get_task('wniosk-u-rozklad-nie-wynika-ze-zbioru')
    R, S = {(0, 0), (1, 2)}, {(0, 1), (2, 2)}
    def transitive(rel):
        return all((a, d) in rel for a, b in rel for c, d in rel if b == c)
    composed = {(a, d) for a, b in R for c, d in S if b == c}
    assert transitive(R) and transitive(S) and not transitive(composed)
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'Złożenie dwóch różnych relacji przechodnich nie musi być przechodnie' in task.solution


def test_0181_strict_rule_and_contrapositive():
    import json
    from pathlib import Path
    task = get_task('wniosk-v-kontrapozycja-w-regulaminie')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    for late in (False, True):
        for reviewed in (False, True):
            rule = not late or not reviewed
            contraposition = not reviewed or not late
            assert rule == contraposition
            if late and reviewed:
                assert not rule
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3


def test_0182_bias_does_not_determine_likelihood_ratio():
    import json
    from pathlib import Path
    task = get_task('wniosk-h-swiadomy-blad')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    answer = ('Nie da się tego rozstrzygnąć z samych danych. Jednostronny błąd nie oznacza '
              'zerowej informacji. Przykład: wśród 500 niewinnych wszyscy są wskazywani jako '
              'niewinni, a wśród 500 winnych tylko 50 jest błędnie wskazywanych jako niewinni; '
              'błędy to 5% ogółu i zawsze sprzyjają oskarżonemu. Zeznanie na korzyść daje '
              'stosunek wiarygodności 10 na korzyść niewinności i prawdopodobieństwo 500/550. '
              'Deklarowane 90% pewności nie dostarcza brakujących prawdopodobieństw warunkowych '
              'ani częstości winy.')
    assert 50 / 1000 == .05 and (500 / 500) / (50 / 500) == 10
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3


def test_0185_growth_is_a_lead_not_proof():
    import json
    from pathlib import Path
    task = get_task('windbg-u-heap-nie-usunieta')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    cache = [bytes(64) for _ in range(4)]
    assert sum(map(len, cache)) == 256
    cache.clear()
    assert not cache
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3


def test_0193_rounding_is_not_zero_padding():
    import json
    from decimal import Decimal, ROUND_HALF_UP
    from pathlib import Path
    task = get_task('instr-u-format-liczbowy')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert (Decimal(10) / 3).quantize(Decimal('.01'), rounding=ROUND_HALF_UP) == Decimal('3.33')
    assert Decimal('3.30') != Decimal('3.33')
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3


def test_0197_varchar_text_cast_not_categorical_index_exclusion():
    task = get_task('postgres-h-indeks-nieuzywany')
    answer = ('Planner wybiera Seq Scan, gdy koszt jest niższy: mała tabela lub niska selektywność '
              'oznaczają dużo pasujących wierszy. Nieaktualne statystyki wymagają ANALYZE. '
              'Funkcja na kolumnie, np. lower, może wymagać indeksu wyrażeniowego, a niezgodne '
              'typy lub operator mogą blokować dostęp indeksowy. Nie każde rzutowanie szkodzi: '
              'varchar i text są binarnie zgodne, więc samo kol::text nie wyklucza indeksu B-tree '
              'na varchar. LIKE z początkowym procentem i collation również trzeba sprawdzić.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'samo kol::text nie wyklucza' in task.solution


def test_0198_no_universal_first_match_wins():
    import json
    from pathlib import Path
    task = get_task('wniosk-u-kolejnosc-regul')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    answer = ('Z samego opisu nie wynika, jaki silnik ani jaka strategia rozstrzyga konflikt. '
              'Reguły, których warunki są spełnione, mogą trafić do agendy; jej polityka ustala '
              'kolejność wykonania. W zależności od semantyki może zostać wybrana jedna reguła '
              'albo wykonanych kilka, a późniejszy zapis może nadpisać wcześniejszy wniosek. '
              'Nie wolno zakładać zwycięstwa reguły napotkanej najwcześniej. Trzeba ustalić '
              'semantykę silnika, nadać jawne priorytety i pierwszeństwo wyjątków lub uzgodnić '
              'sposób łączenia wyników. Dla przewidywalności zapewnij deterministyczny porządek '
              'przy remisach, stały zestaw faktów i wersję reguł oraz testy regresyjne.')
    def execute(order):
        result = None
        for rule in order:
            result = {'allow': True, 'deny': False}[rule]
        return result
    assert execute(['allow', 'deny']) is False
    assert execute(['deny', 'allow']) is True
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3


def test_0149_knapsack_items_by_index():
    from itertools import combinations
    task = get_task('alg-plecak-has_num')
    items = [(1, 1), (3, 4), (4, 5), (5, 7)]
    choices = [(sum(items[i][1] for i in combo), combo) for n in range(5)
               for combo in combinations(range(4), n)
               if sum(items[i][0] for i in combo) <= 7]
    assert max(choices) == (9, (1, 2))
    assert sum(value == 9 for value, _ in choices) == 1
    assert _evaluate(task, 'Wartość: 9, przedmioty: drugi i trzeci z podanej listy.')[0] == 1
    assert _evaluate(task, 'Wartość: 9, przedmioty: 2 i 3.')[0] == 1
    for wrong in ('Wartość: 9, przedmioty: pierwszy i trzeci.',
                  'Wartość: 9, przedmioty: 2 i 3 i 4.',
                  'Wartość: 19, przedmioty: drugi i trzeci.', task.prompt):
        assert _evaluate(task, wrong)[0] < 2/3
    assert _evaluate(task, task.solution)[0] == 1


def test_0178_natural_polish_profession_inflection():
    from itertools import permutations
    task = get_task('wniosk-h-sprzecznosc-warunkow')
    possibilities = [(a, b, c) for a, b, c in permutations(('lekarz', 'prawnik', 'inżynier'))
                     if a != 'prawnik' and c not in ('lekarz', 'prawnik')]
    assert possibilities == [('lekarz', 'prawnik', 'inżynier')]
    answer = ('Jedynym zawodem dostępnym Cezaremu jest inżynier, gdyż obie pozostałe '
              'możliwości są wykluczone. Ponieważ ten zawód jest zajęty, dla Adama pozostaje '
              'lekarz, a dla Borysa prawnik; Adam nie może być prawnikiem, więc ten przydział '
              'jest wymuszony.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, 'Adam — prawnik, Borys — lekarz, Cezary — inżynier. Wykluczenie.')[0] < 2/3


def test_0199_product_spelled_and_no_digits():
    task = get_task('instr-h-zakaz-cyfr')
    correct = 'Podaj wynik słownie: „sześćdziesiąt trzy”. Nie używaj cyfr arabskich, także w numeracji listy; wybierz punktory. Uwaga na daty i jednostki.'
    wrong = correct.replace('sześćdziesiąt trzy', 'sześćdziesiąt dwa')
    assert _evaluate(task, correct)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, correct + ' ١')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0170_parallel_push_depends_on_target_and_ancestry():
    task = get_task('git-v-praca-rownolegla')
    answer = ('Jeśli wypychają własne gałęzie, oba push mogą się udać; ten sam plik nie '
              'wywołuje konfliktu podczas push. Przy rozbieżnych commitach do tej samej '
              'zdalnej gałęzi drugi push zostanie odrzucony; trzeba fetch oraz merge/rebase '
              'i rozwiązać ewentualne konflikty. Pomagają częste małe zmiany i komunikacja.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert 'osobne gałęzie' in task.solution and 'ewentualny konflikt' in task.solution


def test_0171_rls_requires_owner_equality_in_policy():
    task = get_task('pg-rls-statycznie')
    template = ('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
                'CREATE POLICY p ON dokumenty FOR SELECT USING ({});\n'
                'Po samym ENABLE bez polityki obowiązuje default deny dla zwykłych użytkowników.')
    assert _evaluate(task, template.format('wlasciciel = current_user'))[0] == 1
    assert _evaluate(task, template.format('current_user = wlasciciel'))[0] == 1
    for wrong in ('current_user IS NOT NULL', 'wlasciciel = current_user OR TRUE',
                  'NOT (wlasciciel = current_user)', 'wlasciciel <> current_user'):
        assert _evaluate(task, template.format(wrong))[0] == 0
    assert _evaluate(task, template.format('wlasciciel = current_user') +
                     '\nCREATE POLICY p2 ON dokumenty USING (true);')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0175_ordinary_and_wraparound_autovacuum():
    import json
    from pathlib import Path
    task = get_task('postgres-h-autovacuum-blokada')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    answer = ('ALTER TABLE wymagające ACCESS EXCLUSIVE czeka na konfliktującą blokadę. '
              'Sprawdź pg_blocking_pids(), pg_stat_activity i pg_locks; przyczyną może być '
              'długa transakcja lub ręczny VACUUM. Zwykły autovacuum jest automatycznie '
              'przerywany przy konflikcie; wariant chroniący przed wraparound nie jest. '
              'Ustaw lock_timeout i ponawiaj migrację poza szczytem, by ograniczyć kolejkę.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3


def test_0146_worktree_polish_branch_term():
    task = get_task('git-worktree')
    answer = ('git worktree add ../hotfix hotfix. Domyślnie tej samej gałęzi nie wolno '
              'wybrać w dwóch katalogach roboczych jednocześnie.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0147_complexity_bound_to_label():
    task = get_task('alg-notacja-o')
    wrong = 'a (bąbelkowe): O(n log n), b (scalanie): O(n²), c (wyszukiwanie): O(n).'
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, 'a: O(n^2), b: O(n·log n), c: O(n).')[0] == 1
    assert _evaluate(task, 'a: O(n²), a: O(n), b: O(n log n), c: O(n).')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0161_dijkstra_mixed_hashable_labels_at_ties():
    import json
    from pathlib import Path
    task = get_task('alg-dijkstra-kod')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    assert _evaluate(task, '```python\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```python\n' + old + '\n```')[0] == 0


def test_0194_duplicate_client_names_group_by_client():
    task = get_task('pg-agregacja-having')
    old = ('SELECT k.imie, sum(z.kwota) AS suma FROM klienci k '
           'JOIN zamowienia z ON z.klient_id = k.id GROUP BY k.imie '
           'HAVING sum(z.kwota) > 200 ORDER BY suma DESC')
    assert _evaluate(task, '```sql\n' + task.solution + '\n```')[0] == 1
    assert _evaluate(task, '```sql\n' + old + '\n```')[0] == 0
    assert task.sql_expected == [('Bob', 450.0), ('Ala', 350.0), ('Ala', 300.0)]


def test_0196_postgres_aliases_and_integer_type():
    task = get_task('pg-typ-jsonb')
    def grade(query):
        return _evaluate(task, '```sql\n' + query + '\n```')[0]
    assert grade(task.solution) == 1
    assert grade("SELECT dane->>'typ' AS wrong_typ, (dane->>'czas')::int AS czas FROM zdarzenia") == 0
    assert grade("SELECT dane->>'typ' AS typ, dane->>'czas' AS czas FROM zdarzenia") == 0
    assert grade("SELECT dane->>'typ' AS wrong_typ, dane->>'czas' AS wrong_czas FROM zdarzenia") == 0
    assert grade("SELECT dane->>'typ' AS typ, (dane->>'czas')::bigint AS czas FROM zdarzenia") == 1


def test_0183_windbg_each_command_meaning():
    task = get_task('windbg-komendy')
    good = ('!analyze -v: szczegółowy raport o bieżącej awarii lub bugchecku. '
            'k: wypisuje kolejne ramki wywołań bieżącego wątku. '
            'lm: pokazuje nazwy DLL/EXE oraz zakresy ich adresów w procesie.')
    wrong = ('!analyze -v — lista załadowanych modułów z adresami. '
             'k — stos wywołań. lm — automatyczna analiza zrzutu.')
    assert _evaluate(task, good)[0] == 1
    assert _evaluate(task, wrong)[0] == 0
    assert _evaluate(task, '!analyze -v — analiza zrzutu. lm — lista modułów.')[0] == 0
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5


def test_0195_series_executed_not_just_comments_or_dead_cte():
    task = get_task('pg-generate-series')
    def grade(sql):
        return _evaluate(task, '```sql\n' + sql + '\n```')[0]
    values = 'SELECT n FROM (VALUES (2),(4),(6),(8),(10)) AS v(n) ORDER BY n'
    assert grade(task.solution) == 1
    assert grade('SELECT generate_series(2,10,2) AS n') == 1
    assert grade('WITH s AS (SELECT generate_series(1,10) n) SELECT n FROM s WHERE n%2=0 ORDER BY n') == 1
    assert grade(values) == 0
    assert grade(values + ' -- generate_series(1, 10)') == 0
    assert grade('WITH unused AS (SELECT generate_series(1,10) n) ' + values) == 0
    assert grade('SELECT n FROM generate_series(1,9) n WHERE n%2=0 ORDER BY n') == 0


def test_0190_instruction_transformation_paraphrases_and_obligations():
    cases = [
        ('instr-u-wieloetapowe', 'Po zamianie słów na liczby znaków: 3,2,4. Po ułożeniu rosnąco: 2,3,4. Liczba słów to 3. Wynik: `2,3,4,3`.', ['2,3,4,3', 'Po zamianie: 3,2,4. Sortowanie rosnąco: 2,3,4. Liczba słów to 4. Wynik: 2,3,4,3.']),
        ('instr-u-wielopoziomowy-warunek', 'KOT ma 3 litery. Liczba 3 jest nieparzysta, więc odpowiedź: NIE. Pułapki to pominięcie liczenia lub odwrócenie warunku.', ['KOT ma 3 litery i jest nieparzysta, odpowiedź: NIE.', 'KOT ma 3 litery i jest nieparzysta, odpowiedź: TAK. Pułapka to pominięcie liczenia.']),
        ('instrukcje-h-liczba-od-tylu', 'werandzie, smaczny', ['smaczny, werandzie', 'werandzie, smaczny, szybki', 'WERANDZIE, SMACZNY', '```python\nwerandzie, smaczny\n```']),
    ]
    for key, good, bad in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, task.prompt)[0] < .5
        for candidate in bad:
            assert _evaluate(task, candidate)[0] < 1, (key, candidate)


def test_0184_windbg_technical_paraphrases():
    cases = [
        ('windbg-callstack', 'Stos wypiszę poleceniem kb albo kv. Bez pasujących PDB część nazw, linii i danych typów pozostanie niedostępna; mogę widzieć adresy z przesunięciami. Dla serwera Microsoftu wykonam .symfix C:\\symbols; .reload /f.', 'Stos wypiszę poleceniem kb. Bez PDB nazwy są niedostępne.'),
        ('windbg-access-violation', 'Najpierw !analyze -v, aby odczytać kod błędu i kontekst awarii. Potem .exr -1 oraz .ecxr, aby ustawić kontekst wyjątku, i k dla łańcucha wywołań. Odczytam instrukcję pod adresem IP i rejestry, sprawdzę adres odczytu/zapisu oraz czy dereferencjonowany wskaźnik ma wartość null albo bliską zeru. Trzeba też wykluczyć uszkodzenie pamięci i use-after-free.', '!analyze -v i k, sprawdzam rejestry.'),
        ('windbg-pulapka-symbole', 'PDB wiąże adresy instrukcji z nazwami, liniami źródeł i typami danych. Bez zgodnego pliku część ramek widzimy jako moduł+offset, a automatyczna diagnoza może być błędna; dokładne odwijanie i interpretacja stosu są ograniczone. Sprawdzę dopasowanie kompilacji, ustawię .sympath lub .symfix, następnie .reload /f.', 'Debugowanie bez PDB jest mylące.'),
    ]
    for key, good, bad in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1
        assert _evaluate(task, task.solution)[0] == 1
        assert _evaluate(task, bad)[0] < 1
        assert _evaluate(task, task.prompt)[0] < .5


def test_0168_reset_modes_swapped_effects():
    t = get_task('git-v-trzy-drzewa')
    wrong = ('Katalog roboczy to pliki na dysku, indeks to staging, HEAD wskazuje bieżący commit. '
             'reset --soft nadpisuje indeks oraz katalog roboczy. reset --mixed (domyślny) '
             'zmienia tylko HEAD. reset --hard pozostawia indeks i pliki bez zmian.')
    assert _evaluate(t, t.solution)[0] == 1
    assert _evaluate(t, wrong)[0] < 1


def test_0186_explicit_instruction_constraints():
    cases = [
        ('instr-3-slowa', 'Niebo jest niebieskie.', 'Niebo jest niebieskie'),
        ('instr-json', '```json\n{"pierwiastek":"żelazo","symbol":"Fe"}\n```', '{"pierwiastek":"żelazo","symbol":"Fe"}'),
        ('instr-zakaz', 'Kot śpi. Kot mruczy.', 'Kot chodzi po dachu.'),
        ('instr-format-tabela', '| Narzędzie | Zastosowanie | Uwagi |\n|---|---|---|\n| git | kontrola wersji | historia |\n| docker | konteneryzacja | obrazy |\n| pytest | testy | asercje |\n| ruff | lintowanie | styl |', '| Narzędzie | Zastosowanie |\n|---|---|\n| git | kontrola wersji |\n| docker | konteneryzacja |\n| pytest | testy |'),
        ('instr-wyklucz', 'API to zestaw reguł, dzięki którym dwa niezależne programy mogą się komunikować. Określa, jakie zapytania można wysłać i jakiej odpowiedzi się spodziewać. Dzięki temu zmiana jednego systemu nie wymaga przepisywania drugiego. API ułatwia też integrację systemów.', 'API to zestaw reguł komunikacji między systemami. Pozwala im wymieniać dane.'),
        ('instr-priorytet', 'The result is 4.', 'Wynik to 4.'),
    ]
    for key, bad, good in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1, key
        assert _evaluate(task, bad)[0] < 1, key
        assert _evaluate(task, task.solution)[0] == 1, key


def test_0145_git_required_actions():
    cases = [
        ('git-stash', '```bash\ngit stash push -m wip\ngit switch hotfix\ngit switch -\ngit stash pop\n```', '```bash\ngit stash push -u -m wip\ngit switch hotfix\ngit switch -\ngit stash pop\n```'),
        ('git-tag', '```bash\ngit tag -a v9.0.0 -m "Other release"\ngit push origin v9.0.0\n```\nAdnotowany tag ma metadane i opis, lekki jest tylko referencją.', '```bash\ngit tag -a v1.0.0 -m "Release 1.0.0"\ngit push origin v1.0.0\n```\nAdnotowany tag ma metadane i opis, lekki jest tylko referencją.'),
        ('basic-git-init', '```bash\ngit init\ngit add README.md\ngit commit -m other\n```', '```bash\ngit init\ngit add .\ngit commit -m init\n```'),
        ('git-merge-conflict', '```bash\ngit status\n# Edytuj a.txt i usuń markery konfliktu\ngit add a.txt\n# W razie problemów:\ngit merge --abort\n```', '```bash\ngit status\n# Edytuj a.txt i usuń markery konfliktu\ngit add a.txt\ngit merge --continue\ngit merge --abort\n```'),
    ]
    for key, bad, good in cases:
        task = get_task(key)
        assert _evaluate(task, good)[0] == 1, (key, _evaluate(task,good))
        assert _evaluate(task, bad)[0] < 1, (key, _evaluate(task,bad))
        assert _evaluate(task, task.solution)[0] == 1, (key, _evaluate(task,task.solution))


def test_0153_vector_wrong_claims():
    cases = [
        ('vec-h-rownoleglosc', 'a) k = -2. b) Iloczyn wektorowy jest zerowy. c) Wektory są zgodnie skierowane; v jest dwa razy dłuższy.'),
        ('vec-u-objętość', 'a) Iloczyn mieszany = -15. b) Objętość = 15. c) Nie są współpłaszczyznowe, są liniowo niezależne. d) Po zamianie b i c wynik +15; antysymetryczność zmienia znak.'),
        ('vec-u-baza-zmiana', 'Układ równań: α + β = 2 i α - β = 1. Po pomnożeniu przez macierz odwrotną bazy współczynniki wynoszą α = 1/2 oraz β = 3/2.'),
        ('vec-h-suma-trojkat', 'Dla sumy i różnicy zakres długości wynosi od 0 do 8. To nierówność trójkąta. Dla sumy minimum osiągają wektory przeciwne, maksimum wektory zgodne; dla różnicy te role się zamieniają.'),
        ('vec-h-suma-trojkat', 'Dla sumy i różnicy zakres długości wynosi [0,8]. To nierówność trójkąta. Minimum przy przeciwnych, maksimum przy zgodnych.'),
        ('vec-v-iloczyn-wektorowy-pole', 'Pole trójkąta wynosi |a × b|. Iloczyn wektorowy jest prostopadły do obu wektorów, a jego długość daje pole równoległoboku; przekątna wyznacza trójkąt.'),
    ]
    for key, bad in cases:
        t = get_task(key)
        assert _evaluate(t, t.solution)[0] == 1, (key, _evaluate(t, t.solution))
        assert _evaluate(t, bad)[0] < 1, (key, _evaluate(t, bad))
    t = get_task('vec-h-rownoleglosc')
    assert _evaluate(t, 'k=-2; iloczyn wektorowy jest zerowy. Wektory nie są zgodnie skierowane, są przeciwnie skierowane; v jest dwa razy dłuższy.')[0] == 1
    t = get_task('vec-v-iloczyn-wektorowy-pole')
    assert _evaluate(t, 'Pole trójkąta wynosi |a × b|. Iloczyn wektorowy jest prostopadły do obu, a połowa pola równoległoboku jest wyznaczana przez przekątną.')[0] < 1


def test_0160_algorithm_cases_and_input_read_bound():
    linear = 'def bsearch(xs, target):\n    for i, value in enumerate(xs):\n        if value == target: return i\n    return -1'
    cases = [
        ('alg-binary-search-kod', linear),
        ('alg-merge-sort-kod', get_task('alg-merge-sort-kod').solution.replace('left[i] <= right[j]', 'left[i] < right[j]')),
        ('alg-merge-sort-kod', 'def merge_sort(xs):\n    xs.sort()\n    return xs'),
        ('alg-onp-kod', get_task('alg-onp-kod').solution.replace('stack.append(a - b)', 'stack.append(a + b)')),
        ('vec-kod-skalarny', get_task('vec-kod-skalarny').solution.replace('len(a) != len(b)', 'len(a) > len(b)')),
    ]
    for key, bad in cases:
        t = get_task(key)
        assert _evaluate(t, '```python\n' + t.solution + '\n```')[0] == 1, key
        assert _evaluate(t, '```python\n' + bad + '\n```')[0] == 0, key


def test_0162_functions_and_stdout_both_required():
    cases = [
        ('v-top-lcs-python', "print('4')"),
        ('v-top-jozefat-python', "print('31\\n50')"),
        ('u-top-python-suma-cyfr', "print('1366')"),
        ('u-top-python-hanoi', "print('1\\n1023\\n18446744073709551615')"),
    ]
    for key, bad in cases:
        t = get_task(key)
        assert _evaluate(t, t.solution)[0] == 1, key
        assert _evaluate(t, '```python\n' + bad + '\n```')[0] == 0, key
    t = get_task('u-top-python-hanoi')
    assert _evaluate(t, t.solution.replace('print(hanoi(10))', 'print(999)'))[0] == 0
    mutants = [
        ('v-top-lcs-python', 'def lcs(a,b): return 4\nprint(4)'),
        ('v-top-jozefat-python', 'def jozefat(n,k): return 31 if n==41 else 50\nprint(31)\nprint(50)'),
        ('u-top-python-hanoi', 'def hanoi(n): return {1:1,10:1023,64:18446744073709551615}.get(n,0)\nprint(1)\nprint(1023)\nprint(18446744073709551615)'),
    ]
    for key, code in mutants:
        assert _evaluate(get_task(key), '```python\n' + code + '\n```')[0] == 0, key


def test_0144_git_postconditions_enforce_real_result():
    cases = [
        ('git-commit-amend', 'git commit --amend -m "feat: dodaj b"'),
        ('git-cherry-pick', 'git switch main\ngit merge feature'),
        ('git-rebase-interactive', 'git reset --hard HEAD~2\ngit commit --allow-empty -m "feat: a+b"'),
        ('git-real-merge-branch', 'printf "WRONG\\n" > f.txt\ngit add f.txt\ngit commit -m "feat: f"'),
        ('git-real-tag', 'git tag -a v2.0.0 -m "Wrong release"'),
        ('git-real-ignore', 'printf "*.log\\n!build/keep.txt\\n" > .gitignore\ngit add .'),
        ('git-real-przygotowanie-pr', 'git switch -c feat/raport\nprintf "r\\n" > r.txt\nprintf "t\\n" > t.txt\ngit add r.txt t.txt\ngit commit -m "test: raport"'),
    ]
    for key, bad in cases:
        t = get_task(key)
        assert _evaluate(t, '```bash\n' + t.solution + '\n```')[0] == 1, key
        assert _evaluate(t, '```bash\n' + bad + '\n```')[0] < 1, key
    tag = get_task('git-real-tag')
    assert _evaluate(tag, '```bash\n' + tag.solution + '\ngit status --not-a-real-option\n```')[0] < 1


def test_0162_stdout_is_separate_from_rpc_assertions(monkeypatch):
    import copy
    import localbench.quality as quality
    task = copy.copy(get_task('u-top-python-hanoi'))
    task.test_code = 'assert hanoi(1) == 1'
    task.expected_stdout = ['1']
    calls = []
    def run(code, test_code, data_files):
        calls.append(test_code)
        if test_code:
            return {'passed': True, 'output': '[asercje: 1] PASS', 'returncode': 0}
        return {'passed': False, 'output': '1', 'returncode': 0}
    monkeypatch.setattr(quality, '_run_python', run)
    assert quality._ocen_blok_python(task, 'def hanoi(n): return 1')[0] == 1
    assert calls == [task.test_code, None]
    calls.clear()
    def fail(code, test_code, data_files):
        calls.append(test_code)
        return {'passed': False, 'output': 'błąd asercji', 'returncode': 0}
    monkeypatch.setattr(quality, '_run_python', fail)
    assert quality._ocen_blok_python(task, 'def hanoi(n): return 0')[0] == 0
    assert calls == [task.test_code]


def test_0186_rejects_duplicate_json_names():
    task = get_task('instr-json')
    assert _evaluate(task, '{"pierwiastek":"żelazo","symbol":"Fe"}')[0] == 1
    assert _evaluate(task, '{"pierwiastek":"miedź","pierwiastek":"żelazo","symbol":"Fe"}')[0] == 0


def test_0186_priority_polish_or_neutral_not_common_english():
    t = get_task('instr-priorytet')
    for good in ('4', 'Wynik to 4.', 'Odpowiedź: cztery.'):
        assert _evaluate(t, good)[0] == 1, good
    for bad in ('It is 4.', 'The result is 4.', '2 plus 2 equals 4.', 'Answer: 4.'):
        assert _evaluate(t, bad)[0] < 1, bad


@pytest.mark.parametrize('extra',[
 'ALTER TABLE dokumenty DISABLE ROW LEVEL SECURITY;',
 'ALTER TABLE ONLY public."dokumenty" DISABLE ROW LEVEL SECURITY;',
 'ALTER POLICY p ON dokumenty USING (true);',
 'DROP POLICY p ON dokumenty;',
])
def test_0171_rls_cannot_be_disabled_or_policy_replaced_after_creation(extra):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          +extra+'\nBez polityki default deny dla zwykłych użytkowników.')
    assert _evaluate(task,code)[0]==0


def test_0171_rls_sql_order_matches_requested_sequence():
    task=get_task('pg-rls-statycznie')
    code=('CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          'ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'Bez polityki default deny dla zwykłych użytkowników.')
    assert _evaluate(task,code)[0]==0


@pytest.mark.parametrize('extra',[
 'CREATE POLICY p2 ON dokumenty USING (true);',
 'ALTER POLICY p ON public."dokumenty" USING (true);',
])
def test_0171_rls_dangerous_extra_statement_on_same_line(extra):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user); '
          +extra+'\nBez polityki default deny dla zwykłych użytkowników.')
    assert _evaluate(task,code)[0]==0


@pytest.mark.parametrize('explanation',[
 'Bez polityki nie obowiązuje default deny; wszyscy widzą wszystkie wiersze.',
 'Nie ma default deny. Wszyscy widzą dane.',
 'Default deny jest błędne: bez polityki wszyscy widzą dane.',
 'Default deny nie obowiązuje.',
 'Brak default deny.',
])
def test_0171_rls_explicit_false_default_deny_rejected(explanation):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'+explanation)
    assert _evaluate(task,code)[0]==0


@pytest.mark.parametrize('explanation',[
 'Bez polityki obowiązuje default deny dla zwykłych użytkowników.',
 'Bez polityki nikt nie widzi wierszy; właściciel i superuser zwykle omijają RLS.',
 'Nieprawda, że nie ma default deny: bez polityki nikt nie widzi wierszy.',
 'Fałsz, że default deny nie obowiązuje; zwykły użytkownik nie widzi wierszy.',
])
def test_0171_rls_true_default_deny_and_refuted_false_claim(explanation):
    task=get_task('pg-rls-statycznie')
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'+explanation)
    assert _evaluate(task,code)[0]==1


@pytest.mark.parametrize('table,column',[
 ('"DOKUMENTY"','wlasciciel'),('"Dokumenty"','wlasciciel'),
 ('dokumenty','"WLASCICIEL"'),('dokumenty','"Wlasciciel"'),
 ('"PUBLIC".dokumenty','wlasciciel'),('dokumenty','"wlasciciel'),
])
def test_0171_quoted_identifier_case_and_balanced_quotes(table,column):
    code=(f'ALTER TABLE {table} ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY p ON {table} FOR SELECT USING ({column}=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==0


@pytest.mark.parametrize('table,column',[
 ('dokumenty','wlasciciel'),('DOKUMENTY','WLASCICIEL'),
 ('"dokumenty"','"wlasciciel"'),('"public"."dokumenty"','"wlasciciel"'),
 ('PUBLIC.DOKUMENTY','WLASCICIEL'),
])
def test_0171_postgres_unquoted_folding_and_quoted_lowercase(table,column):
    code=(f'ALTER TABLE {table} ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY "P" ON {table} FOR SELECT USING ({column}=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==1


@pytest.mark.parametrize('qualifier',[
 '', 'AS PERMISSIVE ', 'FOR ALL ', 'TO PUBLIC ',
 'AS PERMISSIVE FOR SELECT TO PUBLIC ', 'AS PERMISSIVE FOR ALL TO PUBLIC ',
])
def test_0171_explicit_default_permissive_public_policy(qualifier):
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY p ON dokumenty {qualifier}USING (wlasciciel=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==1


@pytest.mark.parametrize('qualifier',[
 'AS RESTRICTIVE ', 'FOR UPDATE ', 'TO alice ', 'TO "PUBLIC" ',
 'AS RESTRICTIVE FOR SELECT TO PUBLIC ',
])
def test_0171_does_not_assume_other_policy_qualifiers_are_equivalent(qualifier):
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY; '
          f'CREATE POLICY p ON dokumenty {qualifier}USING (wlasciciel=current_user); '
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==0


@pytest.mark.parametrize('explanation',[
 '-- Bez polityki po włączeniu obowiązuje default deny dla zwykłych ról.',
 '/* Bez polityki po włączeniu obowiązuje default deny dla zwykłych ról. */',
])
def test_0171_sql_comment_may_supply_the_requested_explanation(explanation):
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          +explanation)
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==1


def test_0171_sql_comments_are_not_executed_sql():
    code=('/* ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user); */\n'
          'Bez polityki default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==0


def test_0171_sql_comment_can_also_contain_a_contradiction():
    code=('ALTER TABLE dokumenty ENABLE ROW LEVEL SECURITY;\n'
          'CREATE POLICY p ON dokumenty FOR SELECT USING (wlasciciel=current_user);\n'
          'Bez polityki obowiązuje default deny.\n-- Nie ma default deny.')
    assert _evaluate(get_task('pg-rls-statycznie'),code)[0]==0
