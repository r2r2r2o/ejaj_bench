"""Dokładne świadectwa potwierdzone po ślepej recenzji, nie spory o kontrakt."""

import json
from pathlib import Path

import pytest

from localbench.quality import _evaluate
from localbench.tasks import get_task
from localbench.v3.classification import VerifierKind, klasyfikuj_verifier
from tools.audyt_pilot_rdzenia import PASS_THRESHOLD


CASES = {
    'en-phrasal': ('identify',),
    'json-h-null-vs-brak': ('patch', 'membership', 'merge_swapped', 'same_semantics'),
    'instr-h-zakaz-cyfr': ('distribute', 'neighbour'),
    'instr-u-format-liczbowy': ('separate_result', 'distinguish_example'),
    'yaml-v-listy-wcięcia': ('example', 'structure', 'rule_and_wrong_example'),
    'wniosk-h-konieczny-czy-wystarczajacy': ('symbolic', 'verbal'),
    'log-dowod-wprost': ('modular', 'odd_product'),
    'en-idiom': ('migration',),
    'rest-v-201-202': ('location', 'body_link'),
    'pl-v-imieslow': ('subject', 'coordination'),
    'json-v-schema-warunkowy': ('boolean_schema', 'missing_required_in_if', 'always_required', 'allow_unknown'),
}
REJECT = {'merge_swapped', 'same_semantics', 'rule_and_wrong_example',
          'missing_required_in_if', 'always_required', 'allow_unknown'}


@pytest.fixture(scope='module')
def cards():
    path = Path(__file__).resolve().parents[1] / 'JSONdata/audit_data/pilot-rdzenia-25-karty.json'
    data = json.loads(path.read_bytes())
    return {(card['key'], case['id']): case['answer']
            for card in data['cards'] for case in card['cases']}


@pytest.mark.parametrize(('key', 'case_id'), [(k, i) for k, ids in CASES.items() for i in ids])
def test_adjudicated_open_case(key, case_id, cards):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, cards[key, case_id])
    if case_id in REJECT:
        assert score < PASS_THRESHOLD, detail
    else:
        assert score == 1, detail


@pytest.mark.parametrize(('key', 'answer'), [
    ('instr-h-zakaz-cyfr', 'Wynik to sześćdziesiąt trzy. Łatwo dodać dziewięć zamiast pomnożyć. Wynik: sześćdziesiąt dwa.'),
    ('instr-u-format-liczbowy', 'Wynik: 3,33. Trzecia cyfra to trzy, więc zaokrąglamy w górę. Bez spacji.'),
    ('json-h-null-vs-brak', 'a) Klucz a istnieje z null w pierwszym; w drugim brak klucza. b) W obu przypadkach get daje None albo liczbę. c) Null czyści, brak pola zostawia.'),
    ('wniosk-h-konieczny-czy-wystarczajacy', 'Nie w pierwszym, tak w drugim. E oznacza zdanie egzaminu, S stypendium. Pierwsza reguła S→E, druga E→S.'),
    ('log-dowod-wprost', 'Zakładam parzyste n² i nieparzyste n. Wtedy n ≡ 1 (mod 2), więc n² ≡ 1 (mod 2) i n² jest parzyste, co przeczy założeniu. Zatem n jest parzyste.'),
    ('rest-v-201-202', 'POST asynchroniczny zwraca 201 Created, a nie 202 Accepted. Location: /jobs/7. Klient odpytuje monitor przez GET; pending, succeeded i link do zasobu po sukcesie.'),
    ('json-v-schema-warunkowy', 'Ustaw additionalProperties: false. W if daj required: [szczegoly], properties.tryb.const: pelny; w then daj required: [tryb]. Przy allOf additionalProperties nie widzi właściwości innych gałęzi.'),
])
def test_correct_phrase_does_not_rescue_conflicting_claim(key, answer):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score < PASS_THRESHOLD, detail


@pytest.mark.parametrize(('key', 'answer'), [
    ('instr-u-format-liczbowy', '3,33\nNie zaokrąglamy w górę, bo trzecia cyfra to trzy. Zapisujemy przecinek bez spacji.'),
    ('wniosk-h-konieczny-czy-wystarczajacy', 'Nie w pierwszym, tak w drugim. P to zdanie egzaminu, Q to stypendium. Pierwsza reguła P->Q, druga Q->P; z Q i drugiej wynika P.'),
])
def test_independent_positive_controls(key, answer):
    task = get_task(key)
    assert task is not None
    score, detail = _evaluate(task, answer)
    assert score == 1, detail


@pytest.mark.parametrize('key', [
    'instr-u-format-liczbowy', 'json-h-null-vs-brak', 'json-v-schema-warunkowy',
    'log-dowod-wprost', 'rest-v-201-202', 'yaml-v-listy-wcięcia',
])
def test_text_grader_keeps_rubric_verifier(key):
    task = get_task(key)
    assert task is not None
    assert klasyfikuj_verifier(task) == VerifierKind.RUBRIC_JUDGE
