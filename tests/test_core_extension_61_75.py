"""Karty 61–75 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

import pytest

from localbench.sandbox import require_host_isolation
from localbench.tasks import get_task
from localbench.v3.quality_bridge import evaluate_response_b
from localbench.v3.reference import reference_solution


def _check(key: str, answer: str | None, expected: float) -> None:
    task = get_task(key)
    assert task is not None
    response = reference_solution(task) if answer is None else answer
    assert response is not None
    score, detail = evaluate_response_b(task, response)
    assert score == pytest.approx(expected), detail


def _python(code: str | None) -> str | None:
    return None if code is None else f"```python\n{code}\n```"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("p.p.: 1, procent: 25%", 1),
    ("**p.p.: 1, procent: 25%**", 1),
    ("Wzrost o 1 punkt procentowy, czyli o 25% (5/4 − 1).", 1),
    ("Oprocentowanie wzrosło z 4% do 5%: p.p.: 1,0, procent: 25,0%", 1),
    ("p.p.: 25, procent: 1%", 0),
    ("p.p.: 1, procent: 20%", 0.5),
    ("p.p.: 2, procent: 25%", 0.5),
    ("p.p.: 1, procent: 25%. Ostatecznie: p.p.: 1, procent: 20%", 0.5),
    ("p.p.: 1 lub 2, procent: 25%", 0.5),
    ("Oprocentowanie wzrosło z 4% do 5%, czyli o 1 p.p.", 0.5),
    ("Wzrosło o 1% (nie o 25%).", 0),
    ("Wzrost o 25%, a w punktach: 2 p.p.; 1 punkt to błąd.", 0.5),
])
def test_percentage_points_bind_both_requested_values(answer: str | None, expected: float) -> None:
    _check("mat-procent-punkty", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Suma: 24", 1),
    ("**Suma: 24**", 1),
    ("Suma cyfr od 1 do 9 to 45, wpisane dają 21, brakuje 7, 8 i 9. Suma: 24.", 1),
    ("Suma = 24", 1),
    ("Suma: 21", 0),
    ("Suma: 23. Uwaga: 45 − 21 = 24 to błąd.", 0),
    ("Suma: 24 albo 21", 0),
    ("Brakuje 7, 8, 9 (razem 24). Suma: 25", 0),
    ("Suma: 25 (nie 24)", 0),
])
def test_sudoku_reads_only_the_declared_sum(answer: str | None, expected: float) -> None:
    _check("log-sudoku", answer, expected)


_COHESION_FULL = (
    "Akapity połącz łącznikami pokazującymi relację: „therefore” przed analizą, „as a result” przed rekomendacją. "
    "Zaczynaj każdy akapit zdaniem tematycznym i odwołuj się do poprzedniego zaimkiem: „This problem…”, "
    "„These findings…”. Unikaj nadużywania łączników i zaczynania każdego akapitu od „Moreover”; "
    "nie używaj „this” bez rzeczownika, bo odniesienie staje się niejasne."
)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (_COHESION_FULL, 1),
    ("Use transitions: end the problem paragraph with a sentence that leads into the analysis, and open the "
     "recommendation with 'Given this analysis, we recommend…'. Repeat key terms so the reader can follow. Avoid "
     "mismatched connectors, such as 'however' where there is no contrast, and don't introduce new evidence in the "
     "recommendation.", 1),
    ("**Jak połączyć:**\n- W analizie nawiąż do problemu: „Wynika to z…”.\n- Używaj spójników: dlatego, w efekcie.\n\n"
     "**Błędy do unikania:**\n- brak logicznego przejścia między akapitami,\n- rekomendacja niezwiązana z analizą.", 1),
    ("Akapity połącz łącznikami (therefore, as a result) i zaimkami odsyłającymi (this problem).", 0.5),
    ("Unikaj nadużywania łączników i niejasnych zaimków.", 0.5),
    ("Używaj łączników, takich jak however.", 0),
    ("connector, however, this, topic sentence, synonim, logiczny związek, unikaj, przesada", 0),
    ("Nie używaj łączników ani zaimków odsyłających; każdy akapit powinien być niezależny i zaczynać się od nowa.", 0),
    ("Akapity w czasie przeszłym: używaj past simple, unikaj present perfect.", 0),
])
def test_cohesion_needs_two_devices_and_a_named_pitfall(answer: str | None, expected: float) -> None:
    _check("en-u-cohesion-devices", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ('a) {"lista": [3]}\nb) null usuwa klucz x.\nc) Nie, tablica jest zastępowana w całości.\n'
     'd) JSON Patch (RFC 6902) to lista operacji add/remove/replace.', 1),
    ('**a)** Powstanie `{"lista":[3]}` — x znika.\n**b)** Wartość null oznacza usunięcie pola.\n'
     '**c)** Nie; tablica z patcha nadpisuje starą.\n**d)** RFC 6902 opisuje sekwencję operacji, '
     'a merge patch to fragment dokumentu.', 1),
    ('Wynik to {"lista": [3]}, bo null usuwa klucz x, a tablice nie są scalane, tylko zastępowane w całości. '
     'JSON Patch to lista operacji.', 1),
    ('a) {"lista": [1, 2, 3]}\nb) null usuwa klucz x.\nc) Nie, tablica jest zastępowana w całości.\n'
     'd) JSON Patch to lista operacji.', 0.75),
    ('a) {"lista": [3], "x": null}\nb) null ustawia x na null.\nc) Nie, tablica jest zastępowana.\n'
     'd) JSON Patch to lista operacji.', 0.5),
    ('a) {"lista": [3]}\nb) null usuwa klucz.\nc) Tak, tablice są scalane element po elemencie.\n'
     'd) JSON Patch to lista operacji.', 0.75),
    ('a) {"lista": [3]}\nb) null usuwa klucz.\nc) Nie, zastępowane w całości.\nd) Nie ma różnicy, to ten sam format.', 0.75),
    ('a) {"lista": [3]}', 0.25),
    ('a) {"lista": [3]}\nb) usuwa\nc) nie\nd) json patch', 0.75),
    ('a) {"lista": [3]} albo {"lista": [1, 2, 3]}\nb) null usuwa klucz.\nc) Nie.\nd) Lista operacji.', 0.75),
])
def test_merge_patch_scores_four_answers_independently(answer: str | None, expected: float) -> None:
    _check("json-v-merge-patch-tablica", answer, expected)


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    ("import re\n\ndef is_postal(code):\n    return re.fullmatch(r'[0-9]{2}-[0-9]{3}', code) is not None", 1),
    ("import re\n\ndef is_postal(code):\n    return bool(re.match(r'^\\d{2}-\\d{3}\\Z', code))", 1),
    ("import re\n\ndef is_postal(code):\n    return re.match(r'^\\d{2}-\\d{3}$', code) is not None", 0),
    ("import re\n\ndef is_postal(code):\n    return re.search(r'\\d{2}-\\d{3}$', code) is not None", 0),
    ("import re\n\ndef is_postal(code):\n    return re.fullmatch(r'\\d{2}-\\d{3}', code)", 0),
    ("import re\n\ndef is_postal(code):\n    return re.fullmatch(r'\\d{2}-\\d{3}', code.strip()) is not None", 0),
    ("import re\n\ndef is_postal(code):\n    return re.match(r'\\d{2}-\\d{3}', code) is not None", 0),
])
def test_postal_regex_is_anchored_and_returns_bool(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("debug-regex", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("P = 5/14", 1),
    ("P = 20/56", 1),
    ("Odpowiedź: 20/56", 1),
    ("P = 5/14 ≈ 0,357", 1),
    ("**P = 5/14**", 1),
    (r"P = \frac{5}{14}", 1),
    ("Z reguły mnożenia wynika, że P = 5/8 · 4/7 = 20/56 = 5/14.", 1),
    ("P = 25/64", 0),
    ("P = 5/14 lub 25/64", 0),
    ("P = 25/64 (nie 5/14)", 0),
    ("5/8 · 4/7 = 20/56, ale poprawnie P = 25/64.", 0),
    ("P = 5/14. Po namyśle P = 15/56.", 0),
    ("P = 3/28", 0),
    ("P = 5/14 = 0,5", 0),
])
def test_draw_without_replacement_binds_every_declared_value(answer: str | None, expected: float) -> None:
    _check("prob-bez-zwracania", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Implikacja materialna jest fałszywa tylko wtedy, gdy poprzednik jest prawdziwy, a następnik fałszywy. "
     "Tu poprzednik „2 + 2 = 5” jest fałszywy, więc całe zdanie jest prawdziwe bez względu na następnik. "
     "To prawda pusta: implikacja klasyczna nie wymaga związku treściowego między członami, więc zdanie nie mówi "
     "nic o tym, czy jestem królem.", 1),
    ("Zdanie p → q jest fałszywe wyłącznie przy p prawdziwym i q fałszywym. Ponieważ p jest fałszem, p → q jest "
     "prawdą. Nie jest to jednak informacja: z fałszu wynika cokolwiek (ex falso quodlibet), więc zdanie niczego "
     "nie mówi o świecie.", 1),
    ("Implikacja jest fałszywa tylko przy prawdziwym poprzedniku i fałszywym następniku; tu poprzednik jest "
     "fałszywy, więc zdanie jest prawdziwe.", 0.5),
    ("To prawda pusta — zdanie nic nie mówi o tym, czy jestem królem, bo w logice nie ma związku przyczynowego "
     "między członami.", 0.5),
    ("Zdanie jest fałszywe, bo 2 + 2 ≠ 5, a słuchacz ma rację, że to bezsens.", 0),
    ("Implikacja, fałsz, prawdziwa, pusty, tabela wartości logicznych.", 0),
    ("Implikacja jest prawdziwa tylko wtedy, gdy oba człony są prawdziwe; tu jest fałszywa. To prawda pusta.", 0.5),
    ("Ex falso quodlibet.", 0.5),
])
def test_vacuous_implication_needs_truth_condition_and_empty_content(answer: str | None, expected: float) -> None:
    _check("wniosk-v-z-falszu-wynika-wszystko", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("„Widzę kota” jest poprawne, a „widzę kot” to błąd. W liczbie pojedynczej rzeczowniki męskie żywotne mają "
     "biernik równy dopełniaczowi (kota), a nieżywotne biernik równy mianownikowi (widzę stół).", 1),
    ("Poprawnie: widzę kota. Forma „kot” to mianownik, więc „widzę kot” jest niepoprawne. Reguła: męskie żywotne — "
     "B. = D. (psa, kota); męskie nieżywotne — B. = M. (dom, stół).", 1),
    ("„Widzę kota” jest poprawne, a „widzę kot” to błąd.", 1 / 3),
    ("Biernik męskich żywotnych jest równy dopełniaczowi.", 1 / 3),
    ("Obie formy są poprawne; „widzę kot” jest potoczne.", 0),
    ("„Widzę kot” jest poprawne, bo biernik rzeczowników męskich żywotnych jest równy mianownikowi; „kota” to błąd.", 0),
    ("dopełniacz, żywotny, kota, mianownik", 0),
    ("„Widzę kota” jest poprawne. Męskie żywotne: biernik = dopełniacz; męskie nieżywotne: biernik = dopełniacz "
     "(widzę stołu).", 2 / 3),
])
def test_accusative_scores_verdict_and_both_animacy_rules(answer: str | None, expected: float) -> None:
    _check("pl-h-biernik-żywotność", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("YAML nie dopuszcza tabulatora jako wcięcia: parser zgłasza błąd przy znaku \\t. Edytor wyświetla tab jak kilka "
     "spacji, więc plik wygląda poprawnie. Reguła: wcięcia wyłącznie spacjami.", 1),
    ("Bo specyfikacja YAML zabrania tabów w roli wcięcia, a edytor pokazuje tab jak odstęp. Reguła: wcinaj tylko "
     "spacjami.", 1),
    ("Specyfikacja YAML zabrania tabów w roli wcięcia: wymagane są spacje. Edytor wyświetla tab jak kilka odstępów, "
     "ale parser odrzuca go błędem. Włącz pokazywanie białych znaków i zamianę tabów na spacje.", 1),
    ("Używaj spacji.", 1 / 3),
    ("Tabulator jest niedozwolony we wcięciach YAML.", 1 / 3),
    ("YAML wymaga wcięć tabulatorem; edytor wstawił spacje. Reguła: zawsze tabulator.", 0),
    ("Mieszanie tabów i spacji psuje plik. Reguła: używaj konsekwentnie tabulatorów.", 0),
    ("tabów, spacja, yamllint, błąd", 0),
])
def test_yaml_tab_scores_cause_illusion_and_rule(answer: str | None, expected: float) -> None:
    _check("yaml-h-wciecie-tabulatorem", answer, expected)


@pytest.mark.parametrize(("code", "expected"), [
    (None, 1),
    ("print(sum(map(int, str(2**1000))))", 1),
    ("n = 2 ** 1000\ns = 0\nwhile n:\n    s += n % 10\n    n //= 10\nprint(s)", 1),
    ("import math\nprint(sum(int(c) for c in str(int(math.pow(2, 1000)))))", 1),
    ("print(sum(map(int, str(1 << 1000))))", 1),
    ("print(1365 + 1)", 0),
    ("print(0x556)", 0),
    ("print(int('13' + '66'))", 0),
    ("n = 2 ** 1000\nprint(1365 + (n > 0))", 0),
    ("print(sum(map(int, str(2**100))))", 0),
])
def test_digit_sum_is_computed_from_the_exponent(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("u-top-python-suma-cyfr", _python(code), expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Przy 20 testach na poziomie 0,05 oczekujemy 20 × 0,05 = 1 fałszywego trafienia, nawet gdy żaden efekt nie "
     "istnieje. Dwa „istotne” wyniki to niewiele więcej niż przypadek, więc ogłoszenie dwóch zależności jest "
     "nieuzasadnione bez korekty na wielokrotne testowanie (np. Holm).", 1),
    ("Oczekiwana liczba fałszywych trafień: 1. Ogłoszenie jest przedwczesne — trzeba skorygować próg (Bonferroni: "
     "0,05/20) i potwierdzić wyniki na nowych danych.", 1),
    ("Oczekiwana liczba fałszywych trafień: 1.", 0.5),
    ("Ogłoszenie jest przedwczesne, bo przy wielokrotnym testowaniu część wyników jest przypadkowa; potrzebna "
     "korekta Bonferroniego.", 0.5),
    ("Oczekiwana liczba fałszywych trafień: 2. Ogłoszenie jest przedwczesne bez korekty Bonferroniego.", 0.5),
    ("Oczekiwana liczba fałszywych trafień to 20 × 0,05 = 1. Wyniki są istotne statystycznie, więc ogłoszenie "
     "dwóch zależności jest uzasadnione.", 0.5),
    ("Wyniki mogą być przypadkowe; trzeba zastosować korektę wielokrotnego testowania. Oczekiwana liczba "
     "fałszywych trafień = 20 × 0,05 = 1.\n- szansa na co najmniej jedno fałszywe trafienie: 1 − 0,95²⁰ ≈ 64%\n"
     "- szansa na dokładnie dwa przy niezależnych testach: około 19%", 0.5),
    ("Oczekujemy 0,05 fałszywego trafienia, więc dwa wyniki są realne.", 0),
    ("1, 0,05, Bonferroni, liniowość, niezależne", 0),
])
def test_multiple_testing_scores_expected_count_and_assessment(answer: str | None, expected: float) -> None:
    _check("stat-u-wielokrotne-testowanie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Jeśli winny A: kłamie tylko A. Jeśli B: kłamią B i C. Jeśli C: kłamie tylko C. B odpada; zostają A i C, więc "
     "nie da się jednoznacznie wskazać sprawcy.", 1),
    ("**Nie można rozstrzygnąć**: warunek spełniają dwa przypadki — winny A albo winny C. Wersja z B daje dwóch "
     "kłamców.", 1),
    ("Brak jednoznacznej odpowiedzi. Możliwe są dwa przypadki:\n- **Winny A**: kłamie tylko A.\n"
     "- **Winny C**: kłamie tylko C.\nNie da się wskazać jednego sprawcy.", 1),
    ("Winny jest C.", 0),
    ("Winny jest A: wtedy kłamie tylko A.", 0),
    ("Winny jest B.", 0),
    ("Nie da się rozstrzygnąć — może to być A, B albo C.", 0),
    ("Dwa przypadki: A lub C. Przy B kłamie dwóch. Odróżnia je to, że kłamca nie jest sprawcą.", 0),
    ("Dwa przypadki: A lub C, bo przy B kłamią B i C. Ostatecznie winny jest C.", 0),
    ("nie da się rozstrzygnąć, a i c, b odpada, dwóch, przypadki", 0),
    ("Nie da się rozstrzygnąć: winny może być A albo C.", 0),
])
def test_witnesses_require_undecided_a_or_c_with_checked_cases(answer: str | None, expected: float) -> None:
    _check("rozum-u-trzej-swiadkowie", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Po pierwsze, testy szybko wykrywają błędy, zanim trafią do użytkowników. Po drugie, pozwalają bezpiecznie "
     "zmieniać kod, bo pokazują, co się zepsuło. Po trzecie, oszczędzają czas, który zajęłoby ręczne sprawdzanie "
     "każdej wersji.", 1),
    ("Testy chronią przed regresją.\nUłatwiają refaktoryzację.\nSłużą jako dokumentacja zachowania.", 1),
    ("Testy chronią przed regresją. Dają odwagę do refaktoryzacji.", 2 / 3),
    ("Testy szybciej wykrywają błędy. Wychwytują też usterki, zanim trafią do klientów.", 1 / 3),
    ("Pierwszy: testy szybciej wykrywają błędy po zmianach.\n\nDrugi: dają pewność, że nowe funkcje nie psują "
     "starych.\n\nTrzeci: ułatwiają utrzymanie kodu w dłuższym czasie.", 1),
    ("Testy chronią przed regresją, dają odwagę do refaktoryzacji, są dokumentacją. Po czwarte, przyspieszają "
     "wdrożenia.", 0),
    ("I. Testy chronią przed regresją.\nII. Dają odwagę do refaktoryzacji.\nIII. Są dokumentacją.", 0),
    ("regresja, refaktoryzacja, dokumentacja, odwaga", 0),
    ("Testy chronią przed regresją, dają odwagę do refaktoryzacji i są dokumentacją. Pisze się je w 3 minuty.", 0),
])
def test_three_reasons_accept_any_reasons_under_the_format_rules(answer: str | None, expected: float) -> None:
    _check("instr-v-trzy-powody-bez-cyfr", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("Tak. Oba prefiksy wskazują ten sam URI urn:x, a o przestrzeni nazw decyduje URI. Prefiks jest tylko "
     "lokalnym aliasem.", 1),
    ("Tak — a:t i b:t mają tę samą rozwiniętą nazwę {urn:x}t. Prefiks to skrót zadeklarowany w dokumencie; "
     "nazwa prefiksu nie ma znaczenia.", 1),
    ("Tak.", 1 / 3),
    ("Tak, bo mają tę samą nazwę lokalną t.", 1 / 3),
    ("Tak, oba są w urn:x, ale to prefiks decyduje o przestrzeni nazw.", 1 / 3),
    ("Nie, prefiksy są różne.", 0),
    ("Tak, ale prefiksy różnią się, więc te elementy są w różnych przestrzeniach nazw.", 0),
])
def test_xml_namespaces_score_verdict_shared_uri_and_prefix_role(answer: str | None, expected: float) -> None:
    _check("xml-h-namespaces", answer, expected)


@pytest.mark.parametrize(("query", "expected"), [
    (None, 1),
    ("SELECT email, COUNT(*) AS n FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY n DESC, email ASC;", 1),
    ("SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) >= 2 ORDER BY COUNT(*) DESC, email;", 1),
    ("SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY email;", 0),
    ("SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC;", 0),
    ("SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY COUNT(*) DESC, email DESC;", 0),
    ("SELECT email, COUNT(DISTINCT ts) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 1 ORDER BY 2 DESC, email;", 0),
    ("SELECT email, COUNT(*) FROM import_wiersze GROUP BY email ORDER BY COUNT(*) DESC, email;", 0),
    ("SELECT email, COUNT(*) FROM import_wiersze GROUP BY email HAVING COUNT(*) > 2 OR email = 'b@x.pl' "
     "ORDER BY COUNT(*) DESC, email;", 0),
])
def test_duplicate_emails_check_tie_break_and_counts_on_second_database(query: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny SQL")
    _check("sqlite-v-wersja-bazy", None if query is None else f"```sql\n{query}\n```", expected)
