"""Karty 51–60 rozszerzenia core-v1: próby wyprowadzone z poleceń."""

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
    assert score == expected, detail


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**163.20 PLN**", 1),
    ("Klient zapłaci 163,2 złotego, bo 240 × 0,8 × 0,85 = 163,20.", 1),
    ("240 × 0,8 = 192 zł; 192 × 0,85 = 163,20 zł.", 1),
    ("156 zł", 0),
    ("163,21 zł", 0),
    ("163,20 euro", 0),
    ("163,20", 0),
    ("Klient zapłaci 163,20 zł. Ostatecznie: 156 zł.", 0),
    ("Wynik: 156 zł (163,20 zł jest błędne).", 0),
])
def test_discount_checks_exact_final_price_in_zlotys(answer: str | None, expected: float) -> None:
    _check("mat-hard-1-zakup", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**Tak.** Skoro wszystkie koty mają ogony, dotyczy to też Filemona, który jest kotem.", 1),
    ("Tak, bo Filemon jest kotem, a każdy kot ma ogon.", 1),
    ("Tak", 0.5),
    ("Tak. Filemon jest kotem.", 0.5),
    ("Filemon jest kotem, więc skoro wszystkie koty mają ogony, ma ogon.", 0.5),
    ("Tak. Filemon jest kotem. Wszystkie koty mają ogony.", 0.5),
    ("Nie. Filemon jest kotem, a wszystkie koty mają ogony.", 0.5),
    ("Tak albo nie. Filemon ma psa.", 0),
    ("Nie, bo koty nie mają ogonów.", 0),
])
def test_cat_deduction_checks_the_verdict_and_one_sentence_reason(
    answer: str | None, expected: float,
) -> None:
    _check("basic-koty-ogon", answer, expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**She went to the store yesterday.**\n**Rule:** Yesterday marks a completed past event, so use the simple past.", 1),
    ("She went to the store yesterday.\nRule: Use the past simple with a definite past time.", 1),
    ("She went to the store yesterday.", 0.5),
    ("Rule: Use the simple past for an action completed yesterday.", 0.5),
    ("She has gone to the store yesterday.\nRule: Use the simple past with a finished time.", 0.5),
    ("She went to the store yesterday.\nRule: Use the past simple for actions happening now.", 0.5),
    ("She went to the store yesterday.\nUse the past simple for a finished action.", 0.5),
    ("She went to the store today.\nRule: Use the present perfect for yesterday.", 0),
    ("She went to the store yesterday or she has went.\nRule: past simple, finished, but use present perfect.", 0),
])
def test_english_tense_checks_two_formatted_requirements(answer: str | None, expected: float) -> None:
    _check("en-grammar-tense", answer, expected)


_JSON_DIAGNOSIS = "Walidator serwera nie honoruje schematu: identyfikator w cudzysłowie jest dozwolonym łańcuchem."
_JSON_CONTRACT = "Ustal typ identyfikatora jako string w schemacie i waliduj ten sam typ na serwerze."


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (f"{_JSON_DIAGNOSIS} {_JSON_CONTRACT}", 1),
    ("Kod serwera jest niezgodny z kontraktem, bo string jest dozwolony. Zachowaj unię number/string "
     "w schemacie i zaimplementuj walidację obu typów.", 1),
    (_JSON_DIAGNOSIS, 0.5),
    (_JSON_CONTRACT, 0.5),
    (f"Błąd jest w kliencie, bo string jest niedozwolony. {_JSON_CONTRACT}", 0.5),
    (f"{_JSON_DIAGNOSIS} Zmień typ tylko w dokumentacji.", 0.5),
    ("Typ, alternatywa, integer, normalizacja, walidator.", 0),
    ("Serwer poprawnie odrzuca string. Klient powinien zawsze usuwać cudzysłowy bez zmiany kontraktu.", 0),
])
def test_json_identifier_scores_diagnosis_and_compatible_contract(
    answer: str | None, expected: float,
) -> None:
    _check("json-u-liczba-a-lancuch", answer, expected)


_MONEY_LOOP = """from decimal import Decimal, ROUND_HALF_UP

def sum_money(values):
    total = Decimal("0.00")
    for value in values:
        total += Decimal(str(value).strip())
    return str(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
"""
_MONEY_FORMAT = """import decimal

def sum_money(values):
    return f"{sum(map(decimal.Decimal, values), decimal.Decimal(0)):.2f}"
"""
_MONEY_ROUND = """from decimal import Decimal as D

def sum_money(values):
    return str(round(sum((D(v) for v in values), D(0)), 2))
"""
_MONEY_EXACT = "sum((Decimal(v) for v in values), Decimal('0'))"
_MONEY_BASE = f"""from decimal import Decimal

def sum_money(values):
    return str({_MONEY_EXACT}.quantize(Decimal('0.01')))
"""


@pytest.mark.parametrize(("code", "expected"), [
    pytest.param(None, 1, id="reference"),
    pytest.param(_MONEY_LOOP, 1, id="loop-half-up"),
    pytest.param(_MONEY_FORMAT, 1, id="decimal-format-spec"),
    pytest.param(_MONEY_ROUND, 1, id="decimal-round"),
    pytest.param(_MONEY_BASE.replace(f"str({_MONEY_EXACT}.quantize(Decimal('0.01')))",
                                     "str(Decimal(format(sum(map(float, values)), '.2f')))"),
                 0, id="float-sum-wrapped-in-decimal"),
    pytest.param(_MONEY_BASE.replace("Decimal(v) for", "Decimal(float(v)) for"), 0, id="each-amount-through-float"),
    pytest.param(_MONEY_BASE.replace(f"str({_MONEY_EXACT}.quantize(Decimal('0.01')))",
                                     f"'%.2f' % float({_MONEY_EXACT})"),
                 0, id="float-before-formatting"),
    pytest.param(_MONEY_BASE.replace(".quantize(Decimal('0.01'))", ""), 0, id="no-two-places"),
    pytest.param(_MONEY_BASE.replace("return str(", "return ("), 0, id="returns-decimal"),
])
def test_money_sum_keeps_cents_exact_and_two_places(code: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny kodu")
    _check("edge-float-sum", None if code is None else f"```python\n{code}\n```", expected)


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("P = 5/36", 1),
    ("**P = 10/72**", 1),
    (r"P = \frac{5}{36}", 1),
    ("P(suma = 8) = 5/36 ≈ 13,89%", 1),
    ("P = 5/36, czyli ok. 13,9%", 1),
    ("P = 0,139", 1),
    ("Prawdopodobieństwo wynosi 5/36 (5 sprzyjających z 36).", 1),
    ("P = 1/6", 0),
    ("P = 5/36 albo 1/6", 0),
    ("P = 5/36. Ostatecznie P = 1/9", 0),
    ("P = 5/36 ≈ 0,15", 0),
    ("P = 5/36 (czyli 1/6)", 0),
    ("P = 0,1388", 0),
    ("P = 0,14", 0),
    ("P = -5/36", 0),
    ("Nie 5/36, tylko P = 1/6", 0),
])
def test_dice_sum_eight_binds_one_exact_or_correctly_rounded_probability(
    answer: str | None, expected: float,
) -> None:
    _check("prob-sum-2-kostki", answer, expected)


_PREMISE_VERDICT = "Błąd jest w założeniach, nie w logice."
_FIRST_PREMISE = "Przesłanka „każdy pracownik ma przełożonego” jest fałszywa, bo prezes jest pracownikiem bez przełożonego."


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (f"{_PREMISE_VERDICT} {_FIRST_PREMISE}", 1),
    ("Logika jest poprawna. Fałszywe jest pierwsze założenie — nie każdy pracownik ma przełożonego.", 1),
    ("Rozumowanie jest poprawne, ale przesłanki są sprzeczne z faktami: reguła „każdy pracownik ma "
     "przełożonego” ma wyjątek — prezesa.", 1),
    ("Błąd jest w **założeniach**. Wniosek wynika poprawnie, ale fałszywe jest założenie:\n\n"
     "> „Każdy pracownik ma przełożonego”.", 1),
    (_PREMISE_VERDICT, 0.5),
    (f"Błąd jest w logice. {_FIRST_PREMISE}", 0.5),
    ("Błąd jest w założeniach. Fałszywa jest druga przesłanka: „Jeśli ktoś ma przełożonego, to nie jest prezesem”.", 0.5),
    (f"{_PREMISE_VERDICT} {_FIRST_PREMISE} Fałszywa jest też druga przesłanka.", 0.5),
    ("Błąd jest w logice: wniosek nie wynika z przesłanek.", 0),
    ("Przesłanki są poprawne, błędne jest wnioskowanie.", 0),
    ("Błąd jest i w logice, i w założeniach; druga przesłanka jest fałszywa.", 0),
    ("Przesłanki, fakty, formalnie, sprzeczność, prezes, odrzucić.", 0),
])
def test_president_rule_scores_premise_verdict_and_refuted_premise(
    answer: str | None, expected: float,
) -> None:
    _check("wniosk-u-regula-prawdziwa-ale-niespojna", answer, expected)


_PARTS = "szybki: przymiotnik, wczoraj: przysłówek, dwa: liczebnik"


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    ("**szybki:** przymiotnik, **wczoraj:** przysłówek, **dwa:** liczebnik", 1),
    ("- szybki: przymiotnik\n- wczoraj: przysłówek czasu\n- dwa: liczebnik główny", 1),
    ("szybki: przymiotnik (określa kota); wczoraj: przysłówek; dwa: liczebnik.", 1),
    (_PARTS.replace("wczoraj: przysłówek", "wczoraj: rzeczownik"), 2 / 3),
    (_PARTS.replace("szybki: przymiotnik", "szybki: przymiotnik albo przysłówek"), 2 / 3),
    (_PARTS.replace("szybki: przymiotnik", "szybki: przymiotnik nie"), 2 / 3),
    (_PARTS.replace("wczoraj: przysłówek", "wczoraj: przysłówek (albo rzeczownik)"), 2 / 3),
    (_PARTS + ", szybki: rzeczownik", 2 / 3),
    ("szybki: przysłówek, wczoraj: przymiotnik, dwa: liczebnik", 1 / 3),
    ("szybki: przymiotnikowy, wczoraj: czasownik, dwa: rzeczownik", 0),
    ("przymiotnik, przysłówek, liczebnik", 0),
])
def test_parts_of_speech_score_each_labelled_word(answer: str | None, expected: float) -> None:
    _check("pl-czesci-mowy", answer, expected)


_CSV_RECORD = '"Mówi ""cześć"" i wychodzi"'
_CSV_RULE = "Całe pole ujmujemy w cudzysłowy, a każdy cudzysłów w środku podwajamy."


@pytest.mark.parametrize(("answer", "expected"), [
    (None, 1),
    (f"```csv\n{_CSV_RECORD}\n```\nReguła: jeśli pole zawiera cudzysłów, całe pole trzeba objąć "
     'cudzysłowami, a każdy cudzysłów wewnątrz wartości podwoić: `"` → `""`.', 1),
    (f'Wartość "Mówi "cześć" i wychodzi" zapisujemy jako {_CSV_RECORD}: pole otaczamy cudzysłowami, '
     'a każdy wewnętrzny `"` zapisujemy jako `""`.', 1),
    (f"{_CSV_RECORD}\n{_CSV_RULE} Nie używamy backslasha; jeśli nie podwoisz cudzysłowu, parser "
     "zakończy pole za wcześnie.", 1),
    (_CSV_RECORD, 0.5),
    (_CSV_RULE, 0.5),
    (f'Wartość "Mówi "cześć" i wychodzi" zapisujemy jako {_CSV_RECORD}.', 0.5),
    (f'{_CSV_RECORD}\nTo samo inaczej: "Mówi "cześć" i wychodzi".\n{_CSV_RULE}', 0.5),
    (f"{_CSV_RECORD}\nPole ujmujemy w cudzysłowy, nie podwajamy cudzysłowów.", 0.5),
    (f"{_CSV_RECORD}\nCudzysłowy wewnątrz pola usuwamy, a pole ujmujemy w cudzysłów i podwajamy go.", 0.5),
    ('"Mówi \\"cześć\\" i wychodzi" — cudzysłów w środku poprzedzamy backslashem, pole ujmujemy w cudzysłowy.', 0),
    ('Mówi ""cześć"" i wychodzi — podwajamy cudzysłowy, nie trzeba otaczać pola.', 0),
    (f'Źle: {_CSV_RECORD}. Dobrze: "Mówi "cześć" i wychodzi". Pole ujmujemy w cudzysłowy, nie podwajamy.', 0),
    ("Cudzysłów, podwojenie, cytowanie, RFC 4180.", 0),
])
def test_csv_quote_scores_exact_record_and_quoting_rule(answer: str | None, expected: float) -> None:
    _check("csv-h-quote-escape", answer, expected)


_RUNNING = ("SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY ts) AS stan "
            "FROM operacje ORDER BY konto, ts")


@pytest.mark.parametrize(("query", "expected"), [
    (None, 1),
    (_RUNNING, 1),
    ("SELECT o.konto, o.ts, (SELECT SUM(p.kwota) FROM operacje p WHERE p.konto = o.konto AND p.ts <= o.ts) "
     "AS stan FROM operacje o ORDER BY o.konto, o.ts", 1),
    ("SELECT a.konto, a.ts, SUM(b.kwota) AS stan FROM operacje a JOIN operacje b "
     "ON b.konto = a.konto AND b.ts <= a.ts GROUP BY a.id ORDER BY a.konto, a.ts", 1),
    ("SELECT konto, ts, SUM(kwota) OVER (PARTITION BY konto ORDER BY id) AS stan "
     "FROM operacje ORDER BY konto, id", 0),
    ("SELECT o.konto, o.ts, (SELECT SUM(DISTINCT p.kwota) FROM operacje p WHERE p.konto = o.konto "
     "AND p.ts <= o.ts) AS stan FROM operacje o ORDER BY o.konto, o.ts", 0),
    (_RUNNING.replace("SUM(kwota) OVER (PARTITION BY konto ORDER BY ts)",
                      "CAST(SUM(kwota) OVER (PARTITION BY konto ORDER BY ts) AS INTEGER)"), 0),
    (_RUNNING.replace("PARTITION BY konto ", ""), 0),
    (_RUNNING.replace("ORDER BY konto, ts", "ORDER BY id"), 0),
    (_RUNNING.replace("AS stan", "AS saldo"), 0),
    (_RUNNING.replace("ORDER BY ts)", "ORDER BY ts ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING)"), 0),
    ("SELECT 'A' AS konto, 10 AS ts, 100 AS stan UNION ALL SELECT 'A', 20, 70 UNION ALL SELECT 'A', 40, 90 "
     "UNION ALL SELECT 'A', 50, 30 UNION ALL SELECT 'B', 15, 50 UNION ALL SELECT 'B', 45, 45 "
     "UNION ALL SELECT 'B', 60, 55", 0),
])
def test_running_balance_checks_ts_order_partition_amounts_and_alias(query: str | None, expected: float) -> None:
    if require_host_isolation():
        pytest.skip("brak izolacji wymaganej do oceny SQL")
    _check("sqlite-u-model-danych-aplikacji", None if query is None else f"```sql\n{query}\n```", expected)
