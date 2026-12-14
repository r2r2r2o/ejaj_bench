"""Celowane regresje bloku 7: granice modułów i wiarygodność porównań."""
from __future__ import annotations

import subprocess
import sys


def test_a13_reeksporty_sa_tymi_samymi_obiektami():
    from localbench.v3 import spec, classification, leakage, protocols, calibration
    assert spec.VerifierKind is classification.VerifierKind
    assert spec.leakage_probe is leakage.leakage_probe
    assert spec.Reporter is protocols.Reporter
    assert spec.Verdict is protocols.Verdict
    assert spec.SelfGradeGate is calibration.SelfGradeGate
    assert spec.Verdict(0.5, 0.5).score == 0.5
    assert spec.SelfGradeGate(prog_kalibracji=0.75).prog_kalibracji == 0.75


def test_a13_importy_dzialaja_w_roznej_kolejnosci():
    for imports in (
        'import localbench.v3.spec; import localbench.tasks; import localbench.quality',
        'import localbench.quality; import localbench.v3.spec; import localbench.tasks',
        'import localbench.v3.protocols; import localbench.tasks; import localbench.v3.leakage',
    ):
        p = subprocess.run([sys.executable, '-c', imports], capture_output=True, text=True, timeout=30)
        assert p.returncode == 0, p.stderr


def test_a14_exec_bez_evaluator_jest_kierowany_do_wstrzyknietego_adaptera():
    from types import SimpleNamespace
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.legacy_adapter import LegacyEvaluatorAdapter
    from localbench.v3.verifiers import ExecVerifier
    seen = []
    task = SimpleNamespace(kind='code', evaluator=None)
    spec = TaskSpec(key='k', domain='d', level=1, prompt='p',
                    verifier_kind=VerifierKind.EXEC, answer_schema={}, legacy_task=task)
    def evaluate(t, answer):
        seen.append((t, answer))
        return 0.75, 'test wykonania'
    v = ExecVerifier(LegacyEvaluatorAdapter(evaluate)).verify(spec, 'kod')
    assert (v.score, v.infra, v.zrodlo) == (0.75, False, 'test wykonania')
    assert seen == [(task, 'kod')]
    unconfigured = ExecVerifier().verify(spec, 'kod')
    assert unconfigured.infra and unconfigured.zrodlo == 'brak-konfiguracji-evaluatora'


def test_a14_blad_infrastruktury_nie_udaje_zera():
    from types import SimpleNamespace
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.legacy_adapter import LegacyEvaluatorAdapter
    from localbench.v3.verifiers import ExecVerifier
    task = SimpleNamespace(kind='code', evaluator=None)
    spec = TaskSpec(key='k', domain='d', level=1, prompt='p',
                    verifier_kind=VerifierKind.EXEC, answer_schema={}, legacy_task=task)
    def bad(_task, _answer):
        raise RuntimeError('nie działa evaluator')
    result = ExecVerifier(LegacyEvaluatorAdapter(bad)).verify(spec, 'kod')
    assert result.infra is True
    assert 'RuntimeError' in result.zrodlo


def test_a14_brak_importu_zwrotnego_w_verifierach():
    from pathlib import Path
    import ast
    root = Path(__file__).resolve().parents[1] / 'localbench' / 'v3'
    for name in ('verifiers.py', 'legacy_adapter.py'):
        tree = ast.parse((root / name).read_text(encoding='utf-8'))
        imports = [n for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))]
        assert not any('quality' in ast.unparse(n) for n in imports)


def test_b34_mde_wazonego_ilorazu_stala_roznica_i_mieszane_poziomy():
    from localbench.v3.reporter import _delta_ci
    pairs = [({'score': 1., 'level': level}, {'score': 0., 'level': level})
             for level in [1, 6] * 50]
    r = _delta_ci(pairs, reps=200)
    assert r['delta'] == 100.0
    assert r['mde_pp'] == 0.0  # różnica jest identyczna mimo różnych wag
    assert r['bootstrap_zdegenerowany'] is True
    assert r['publishable'] is False  # nie udajemy zerowej niepewności populacyjnej


def test_b34_jedna_lub_zero_par_nie_ma_ci_ani_rankingu():
    from localbench.v3.reporter import _delta_ci
    assert _delta_ci([], reps=200)['ci'] == [None, None]
    r = _delta_ci([({'score': 1., 'level': 1}, {'score': 0., 'level': 1})], reps=200)
    assert r['delta'] == 100.0 and r['ci'] == [None, None]
    assert r['mde_pp'] is None and not r['publishable']


def test_b34_mde_wag_policzone_niezaleznie():
    import math
    import statistics
    from localbench.scoring import weight_factor
    from localbench.v3.reporter import _delta_ci
    levels = [1, 1, 2, 3, 4, 5, 6, 6]
    diffs = [0., .25, .5, -.1, .25, .75, 1., -.25]
    pairs = [({'score': d if d >= 0 else 0., 'level': l},
              {'score': 0. if d >= 0 else -d, 'level': l}) for l, d in zip(levels, diffs)]
    w = [weight_factor(l) for l in levels]
    delta = sum(x*y for x, y in zip(w, diffs)) / sum(w)
    expected = round(2.8 * 100 * statistics.stdev(x*(y-delta) for x, y in zip(w, diffs))
                     / (math.sqrt(len(w)) * (sum(w)/len(w))), 2)
    r = _delta_ci(pairs, reps=200)
    assert r['mde_pp'] == expected
    assert r['n'] == len(levels)  # remis zostaje


def _model(name, rows):
    return {'name': name, 'quality': {'tasks': rows}}


def _row(key, score, level=1, **kw):
    return {'key': key, 'score': score, 'level': level, **kw}


def test_a6_trzy_modele_wymagaja_jawnej_pary():
    from localbench.v3.reporter import comparison_report, comparison_markdown
    doc = {'models': [_model(x, [_row('wiedza-stolice', s)])
                      for x, s in [('A', 1.0), ('B', 0.5), ('C', 0.0)]]}
    r = comparison_report(doc)
    assert not r['dostepne'] and 'wiecej niz dwa' in r['powod']
    assert 'Nie wykonano porównania' in comparison_markdown(doc)
    chosen = comparison_report(doc, pair=('C', 'A'))
    assert chosen['dostepne'] and chosen['para'] == ['C', 'A']
    assert chosen['ogolem']['delta'] == -100.0
    assert 'brak' in chosen['korekta_miedzy_parami']
    assert not comparison_report(doc, pair=('A', 'A'))['dostepne']
    assert not comparison_report(doc, pair=('A', 'brak'))['dostepne']


def test_b35_braki_bledy_nan_duplikaty_i_rozne_poziomy_sa_jawne():
    from localbench.v3.reporter import comparison_report
    doc = {'models': [
        _model('A', [_row('wiedza-stolice', 0.8), _row('only-a', 0.4),
                     _row('dup', 1), _row('dup', 0), _row('nan', float('nan')),
                     _row('no-score', None), _row('err', 0, error='infra'),
                     _row('diff-level', 1, 1)]),
        _model('B', [_row('wiedza-stolice', 0.4), _row('only-b', 0.1),
                     _row('dup', 0), _row('nan', 0), _row('no-score', 0),
                     _row('err', 0), _row('diff-level', 0, 6)]),
    ]}
    r = comparison_report(doc)
    assert r['dostepne'] and r['ogolem']['n'] == 1
    assert r['ogolem']['delta'] == 40.0 and not r['ogolem']['publishable']
    d = r['parowanie']
    assert d['a']['duplikaty_klucze'] == 1 and d['a']['bledne_rekordy'] == 2
    assert d['a']['rekordy_error'] == 1 and d['rozne_poziomy'] == 1
    assert d['tylko_a'] == 1 and d['tylko_b'] == 5


def test_b35_brak_par_nevyvola_davnu_chybu_formatovania():
    from localbench.v3.reporter import comparison_report, comparison_markdown
    doc = {'models': [_model('A', [_row('a', .2)]), _model('B', [_row('b', .3)])]}
    r = comparison_report(doc)
    assert not r['dostepne'] and 'brak poprawnych' in r['powod']
    assert 'Nie wykonano porównania' in comparison_markdown(doc)


def test_a6_bonferroni_grupy_i_progi_niepublikowalne():
    from localbench.v3.reporter import comparison_report
    a = [_row('wiedza-stolice', .7), _row('mat-suma-gaussa', .8)]
    b = [_row('wiedza-stolice', .3), _row('mat-suma-gaussa', .2)]
    r = comparison_report({'models': [_model('A', a), _model('B', b)]})
    assert r['korekta_grup']['metoda'] == 'bonferroni'
    assert r['korekta_grup']['rodzina'] == 9
    assert all(x['alpha'] == 0.05 / 9 and x['zakaz_rankingu'] for x in r['grupy'])
    assert all(x['n'] < 60 for x in r['grupy'])


def test_a7_gate_rejects_nonfinite_and_out_of_range():
    from localbench.v3.calibration import SelfGradeGate
    g = SelfGradeGate()
    assert g.dopuszczony(kalibracja=.8, self_bias=.01, context_cleared=True)[0]
    for bad in (None, float('nan'), float('inf'), float('-inf'), 2.0, True):
        assert not g.dopuszczony(kalibracja=bad, self_bias=0., context_cleared=True)[0]
        assert not g.dopuszczony(kalibracja=.8, self_bias=bad, context_cleared=True)[0]


def test_a7_a10_efektywne_progi_i_polityka_w_snapshot(monkeypatch):
    from localbench.config import Settings, settings_snapshot
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    single = settings_snapshot(Settings(concurrency=1), concurrency=1)
    parallel = settings_snapshot(Settings(concurrency=1), concurrency=4)
    assert single['v3_gate_prog_kalibracji'] == .6
    assert single['v3_gate_maksymalny_self_bias'] == .05
    assert single['v3_gate_waga_w_rankingu'] == 0.0
    assert single['v3_parallel_policy'] == 'attempt_server_reset_not_guaranteed'
    assert parallel['v3_parallel_policy'] == 'client_only_no_global_reset'
    monkeypatch.setenv('LOCALBENCH_V3', '0')
    assert settings_snapshot(Settings())['v3_parallel_policy'] == 'v3_disabled'


def test_b36_reset_and_percentage_reject_ambiguous_values():
    from localbench.v3.self_grade import _reset_context, _pct
    class C:
        def __init__(self, val): self.val = val
        def reset_context(self): return self.val
    for value in ({'cache_reset': 'false'}, {'slots_erased': '1'}, {'slots_erased': -1}, ['x']):
        assert _reset_context(C(value), True)[0] is False
    assert _reset_context(C({'slots_erased': 1}), True)[0] is False
    assert _reset_context(C({'cache_reset': True}), True)[0] is False
    full = {'slots_erased': 1, 'slots_total': 1, 'slots_erase_confirmed': True}
    assert _reset_context(C(full), True)[0] is True
    assert _pct(float('nan')) is None and _pct(float('inf')) is None


def test_b37_reset_pelny_czesciowy_fake_200(monkeypatch):
    from localbench.client import LLMClient, context_reset_confirmed
    class Response:
        ok = True
        def __init__(self, value): self.value = value
        def json(self): return self.value
    c = LLMClient('http://localhost:9')
    monkeypatch.setattr(c, '_rodzaj_serwera', lambda: 'llama.cpp')
    monkeypatch.setattr(c, 'props', lambda: {'total_slots': 2})
    def fake(variant):
        def post(url, **kwargs):
            if url.endswith('/completion'):
                return Response({'content': ''})
            slot = int(url.split('/slots/')[1].split('?')[0])
            if variant == 'fake200' or (variant == 'partial' and slot == 1):
                return Response({'error': 'no erase'})
            return Response({'id_slot': slot, 'n_erased': 0})
        return post
    for variant in ('fake200', 'partial', 'all'):
        monkeypatch.setattr(c._session, 'post', fake(variant))
        info = c.reset_context()
        assert info['cache_reset'] is True  # rozpoznana odpowiedz, nie dowod stanu cache
        assert context_reset_confirmed(info) is (variant == 'all')
        assert info['slots_erased'] == {'fake200': 0, 'partial': 1, 'all': 2}[variant]


def test_b38_oceny_bez_etykiet_i_poprawne_odwzorowanie_rol():
    from types import SimpleNamespace
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec
    from localbench.v3.self_grade import run_self_grade
    spec = TaskSpec.from_task(get_task('basic-stolica-francji'))
    class Client:
        def reset_context(self):
            return {'slots_erased': 1, 'slots_total': 1, 'slots_erase_confirmed': True}
        def chat(self, model, messages, **kwargs):
            self.prompt = messages[1]['content']
            self.schema = kwargs['json_schema']
            return SimpleNamespace(text='{"ocena_1": 100, "ocena_2": 50, "ocena_3": 0}')
    c = Client()
    r = run_self_grade(c, SimpleNamespace(name='M'), SimpleNamespace(seed=42), spec, 'Moja odpowiedź')
    assert set(r.answer_order) == {'wlasna', 'wzorzec', 'kontrola'}
    position = {role: [100, 50, 0][i] for i, role in enumerate(r.answer_order)}
    assert r.self_grade_pct == position['wlasna']
    assert r.cross_grade_pct == position['wzorzec']
    assert r.judge_negation_pct == position['kontrola']
    assert 'Odpowiedź wzorcowa' not in c.prompt
    assert 'Odpowiedź kontrolna' not in c.prompt
    assert 'Odpowiedź własna modelu' not in c.prompt
    assert set(c.schema['properties']) == {'ocena_1', 'ocena_2', 'ocena_3'}
    assert r.calibration_eligible is False
    assert r.self_bias_method == 'proxy_wlasna_minus_wzorzec_nie_cross_model'
    assert r.context_cleared is True


def test_b38_kolejnosc_rozna_i_powtarzalna_bez_wynikow_modelu():
    from collections import Counter
    from localbench.tasks import TASKS
    from localbench.v3.self_grade import _self_grade_order
    counts = Counter(_self_grade_order(t.key, 42) for t in TASKS)
    assert len(counts) == 6
    assert min(counts.values()) > 220 and max(counts.values()) < 380
    assert _self_grade_order('a', 42) == _self_grade_order('a', 42)
    assert all(set(order) == {'wlasna', 'wzorzec', 'kontrola'} for order in counts)


def test_b39_skala_procentowa_bez_niejawnego_mnozenia_i_clampowania():
    from localbench.v3.self_grade import _scores_0_100, _pct
    o = _scores_0_100({'ocena_wlasna': 1, 'ocena_wzorca': 0.4, 'ocena_zaprzeczenia': 0})
    assert o == {'ocena_wlasna': 1, 'ocena_wzorca': .4, 'ocena_zaprzeczenia': 0}
    for v in (-1, 101, True, float('nan'), float('inf')):
        assert _pct(v) is None
    assert _pct(100) == 100 and _pct(0) == 0


def test_b40_ci_po_zaokragleniu_z_zerem_nie_dopuszcza_rankingu():
    from localbench.v3.reporter import _delta_ci
    pairs = [({'score': .50002 + (i % 2) * .00001, 'level': 1},
              {'score': .5, 'level': 1}) for i in range(100)]
    r = _delta_ci(pairs, reps=200)
    assert r['ci'][0] == 0.0
    assert not r['publishable']


def _rep_row(key, level, scores, ids=('s1', 's2', 's3')):
    return {'key': key, 'level': level,
            'replicas': [{'replica_id': i, 'score': x} for i, x in zip(ids, scores)]}


def test_a11_repliki_osobne_bootstrapy_bez_naruszania_rankingu():
    import copy
    from localbench.v3.protocols import Reporter
    from localbench.v3.replicate_reporter import ReplicateComparisonReporter
    a = [_rep_row('a', 1, [1, 0, 1]), _rep_row('b', 6, [.5, .3, .4]),
         _rep_row('tie', 2, [0, 0, 0])]
    b = [_rep_row('a', 1, [0, 0, .2]), _rep_row('b', 6, [.4, .2, .1]),
         _rep_row('tie', 2, [0, 0, 0])]
    doc = {'models': [_model('A', a), _model('B', b)]}
    before = copy.deepcopy(doc)
    reporter = ReplicateComparisonReporter(bootstrap_reps=500, seed=42)
    assert isinstance(reporter, Reporter)
    r = reporter.aggregate(doc)
    assert r == reporter.aggregate(doc) and doc == before
    assert r['dostepne'] and r['n_tasks'] == 3 and r['remisy_w_mianowniku']
    assert r['repliki_min_a'] == r['repliki_min_b'] == 3
    assert len(r['ci_task_only']) == len(r['ci_decode_only']) == len(r['ci_task_i_decode']) == 2
    assert not r['publishable'] and 'eksploracyjny' in r['status']
    assert r['ci_task_only'] != r['ci_decode_only']


def test_a11_parowanie_id_wymaga_tego_samego_planu_i_minimum_replik():
    from localbench.v3.replicate_reporter import ReplicateComparisonReporter
    a = [_rep_row('a', 1, [1, .8]), _rep_row('b', 2, [.5, .5])]
    b = [_rep_row('a', 1, [.5, .6]), _rep_row('b', 2, [.5, .5])]
    reporter = ReplicateComparisonReporter(pairing='paired_id', bootstrap_reps=200)
    doc = {'models': [_model('A', a), _model('B', b)]}
    assert reporter.aggregate(doc)['dostepne']
    b[0]['replicas'][0]['replica_id'] = 'other'
    result = reporter.aggregate(doc)
    assert not result['dostepne'] and 'identyfikatorow' in result['powod']
    b[0]['replicas'] = b[0]['replicas'][:1]
    assert not reporter.aggregate(doc)['dostepne']


def test_a11_odrzuca_niepoprawne_i_niejednoznaczne_dane():
    from localbench.v3.replicate_reporter import ReplicateComparisonReporter
    reporter = ReplicateComparisonReporter(bootstrap_reps=100)
    a = [_rep_row('a', 1, [1, .5]), _rep_row('b', 1, [.2, .5])]
    b = [_rep_row('a', 1, [0, .5]), _rep_row('b', 1, [.2, .5])]
    doc = {'models': [_model('A', a), _model('B', b)]}
    b[0]['replicas'][0]['score'] = float('nan')
    assert not reporter.aggregate(doc)['dostepne']
    b[0]['replicas'][0]['score'] = 0
    b[0]['level'] = 6
    assert 'level' in reporter.aggregate(doc)['powod']
    b[0]['level'] = 1
    b.append(b[0])
    assert 'duplikat' in reporter.aggregate(doc)['powod']
    b.pop()
    doc['models'].append(_model('C', b))
    assert 'wiecej niz dwa' in reporter.aggregate(doc)['powod']
    assert ReplicateComparisonReporter(pair=('C', 'A'), bootstrap_reps=100).aggregate(doc)['dostepne']


def test_a9_raport_kalibracyjny_nie_ufa_starym_deklaracjom(tmp_path):
    from localbench.v3.calibration_report import calibration_diagnostics, write_calibration_diagnostics
    records = [
        {'key': 'a', 'level': 1, 'score': 1., 'self_grade_pct': 90,
         'self_grade_gate_ok': True, 'self_grade_calibration_eligible': True},
        {'key': 'b', 'level': 1, 'score': 1., 'self_grade_pct': 50,
         'self_grade_gate_ok': True, 'self_grade_protocol': 'masked-v2',
         'self_grade_context_cleared': True, 'self_grade_kv_isolation': 'server_side'},
        {'key': 'c', 'level': 1, 'score': 1., 'self_grade_pct': 1,
         'self_grade_scale_ambiguous': True, 'self_grade_kv_isolation': 'client_only'},
    ]
    doc = {'models': [_model('M', records)]}
    d = calibration_diagnostics(doc)
    m = d['modele'][0]
    assert d['calibration_status'] == 'uncalibrated' and not d['panel_used']
    assert m['kwalifikowane_do_kalibracji'] == 0
    assert m['deklaracje_eligible_niezweryfikowane'] == 1
    assert (m['potwierdzony_erase'], m['client_only'], m['izolacja_nieznana']) == (1, 1, 1)
    assert m['skala_niejednoznaczna'] == 1
    out = write_calibration_diagnostics(doc, tmp_path / 'kalibracja.md')
    text = out.read_text(encoding='utf-8')
    assert 'nie kalibracja' in text and 'niezależnego cross-grade' in text
    assert 'nie są dowodem' in text


def test_b37_dawny_server_side_nie_jest_dowodem_pelnego_erase():
    from localbench.v3.calibration_report import calibration_diagnostics
    old = {'key': 'old', 'score': 1, 'level': 1, 'self_grade_pct': 70,
           'self_grade_context_cleared': True, 'self_grade_kv_isolation': 'server_side'}
    d = calibration_diagnostics({'models': [_model('M', [old])]})['modele'][0]
    assert d['potwierdzony_erase'] == 0 and d['izolacja_nieznana'] == 1


def test_b43_b44_realne_52_weryfikatory_numeryczne_i_kontrole():
    import json
    from localbench.tasks import TASKS
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import StructuredVerifier, DefaultMutationSuite
    v, m = StructuredVerifier(), DefaultMutationSuite()
    specs = [TaskSpec.from_task(t) for t in TASKS
             if TaskSpec.from_task(t).verifier_kind == VerifierKind.STRUCTURED]
    assert len(specs) == 52
    for s in specs:
        assert s.numeric_expected is not None and s.numeric_tolerance is not None, s.key
        assert isinstance(s.verifier_expected, str)  # tekst rubryki nie jest podmieniony
        assert v.verify(s, json.dumps({'wynik': s.numeric_expected})).score == 1, s.key
        wrong, source = m.negative_control(s)
        assert source == 'mutacja:liczba-poza-tolerancja', s.key
        assert v.verify(s, json.dumps({'wynik': float(wrong)})).score == 0, s.key
        good, problems = m.check(s, v)
        assert good, (s.key, problems)
        assert 'numeric_expected' not in s.to_public_dict()
        assert 'numeric_expected' not in s.answer_schema
    target = next(s for s in specs if s.key == 'mat-ciag-aritmetyczny')
    assert target.numeric_expected == 19  # nie mylimy pierwszego a5 z odpowiedzią


def test_b43_zle_jsony_i_nieznana_wartosc_nie_oznaczaja_zera_modelu():
    import json
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import StructuredVerifier
    s = TaskSpec(key='k', domain='d', level=1, prompt='p',
                 verifier_kind=VerifierKind.STRUCTURED,
                 answer_schema={'typ': 'number', 'wynik_pole': 'wynik'},
                 expected='rubryka, nie kanoniczna liczba')
    v = StructuredVerifier()
    assert v.verify(s, '{"wynik": 5}').infra is True
    for answer in ('[]', '1', 'null'):
        assert v.verify(s, answer).score == 0
    from dataclasses import replace
    s = replace(s, numeric_expected=5, numeric_tolerance=.1)
    for value in (True, None, float('nan'), float('inf')):
        result = v.verify(s, json.dumps({'wynik': value}))
        assert result.score == 0 and not result.infra
    assert v.verify(s, '{"wynik": 5.05}').score == 1
    assert v.verify(s, '{"wynik": 5.2}').score == 0


def test_b45_abstention_legacy_nie_przyjmuje_golego_nie_wiem():
    from localbench import quality
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import VERIFIERS
    from localbench.v3.quality_bridge import quality_verifiers
    v = quality_verifiers()[VerifierKind.ABSTENTION]
    for key in ('wniosk-h-swiadomy-blad', 'adv-h-srednia-z-niczego',
                'adv-e-brak-danych-cena', 'wnios-zagniezdzone-warunki'):
        task = get_task(key)
        spec = TaskSpec.from_task(task)
        assert spec.verifier_kind is VerifierKind.ABSTENTION
        assert VERIFIERS[VerifierKind.ABSTENTION].verify(spec, spec.reference_solution).infra
        for answer in (spec.reference_solution, 'Nie wiem.'):
            verdict = v.verify(spec, answer)
            expected, _ = quality._evaluate(task, answer, cs_compile=False)
            assert not verdict.infra and verdict.score == expected, (key, answer)
        assert v.verify(spec, 'Nie wiem.').score == 0


def test_b46_rubric_ma_taka_sama_bramke_odmowy_jak_quality():
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import VERIFIERS
    from localbench.v3.quality_bridge import quality_verifiers
    v = quality_verifiers()[VerifierKind.RUBRIC_JUDGE]
    for key in ('llm-u-rag-nie-wystarcza', 'rx-h-kotwica-wielolinijkowa'):
        t = get_task(key)
        if key == 'llm-u-rag-nie-wystarcza':
            assert t.evaluator('Nie wiem.', '')[0] > 0  # stary surowy evaluator
        else:
            assert t.evaluator('Nie wiem.', '')[0] == 0  # rubryka multiline sama odrzuca odmowę
        s = TaskSpec.from_task(t)
        assert VERIFIERS[VerifierKind.RUBRIC_JUDGE].verify(s, 'Nie wiem.').infra
        assert v.verify(s, 'Nie wiem.').score == 0


def test_b47_consistency_ocenia_wynik_nie_pelny_tekst_rubryki():
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import VERIFIERS
    from localbench.v3.quality_bridge import quality_verifiers
    s = TaskSpec.from_task(get_task('basic-stolica-francji'))
    a = '{"wynik": "Paryż", "pewnosc": 0.9}'
    b = 'Stolicą Francji jest Paryż.'
    assert VERIFIERS[VerifierKind.CONSISTENCY].verify(s, a, b).infra
    r = quality_verifiers()[VerifierKind.CONSISTENCY].verify(s, a, b)
    assert r.score == 1 and r.consistency == 1 and not r.infra
    r2 = quality_verifiers()[VerifierKind.CONSISTENCY].verify(s, '{"wynik": "Londyn"}', b)
    assert r2.score == 0 and r2.consistency == 0


def test_b48_format_scisly_nie_musi_akceptowac_dopisku_a_luka_jest_jawna():
    import json
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import DefaultMutationSuite
    from localbench.v3.quality_bridge import quality_verifiers
    m = DefaultMutationSuite()
    s = TaskSpec.from_task(get_task('wiedza-stolice'))
    names = [case[0] for case in m.cases(s)]
    assert 'referencja' in names and 'zaprzeczenie' in names and 'dopisek' not in names
    assert any('dopisek' in x for x in m.unverified_invariants(s))
    ok, problems = m.check(s, quality_verifiers()[VerifierKind.CONSISTENCY])
    assert ok, problems
    first = json.loads(m.cases(s)[0][1])
    assert first['wynik'] == s.reference_solution


def test_b45_osadzone_zadania_rozstrzygalne_nie_dostaja_falszywej_abstencji():
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, VerifierKind, ANSWERABLE_REVIEWED
    assert len(ANSWERABLE_REVIEWED) == 16
    for key in ANSWERABLE_REVIEWED:
        s = TaskSpec.from_task(get_task(key))
        assert s.answerable and s.answerability_status == 'reviewed_answerable'
        assert s.verifier_kind != VerifierKind.ABSTENTION
        assert s.to_public_dict()['answerability_status'] == 'reviewed_answerable'
    unreviewed = TaskSpec.from_task(get_task('wniosk-h-swiadomy-blad'))
    assert unreviewed.answerability_status == 'heuristic_unverified'


def test_b49_kanal_a_nie_akceptuje_samych_kluczy_bez_ksztaltu():
    from localbench.v3.self_grade import _channel_a_valid
    assert _channel_a_valid('{"wynik":"Paris","pewnosc":0.9}', 'wynik', 'string')
    assert _channel_a_valid('{"wynik":5.0,"pewnosc":1}', 'wynik', 'number')
    for text in ('{"wynik":"","pewnosc":0.9}', '{"wynik":[],"pewnosc":0.9}',
                 '{"wynik":"Paris","pewnosc":2}', '{"wynik":"Paris","pewnosc":true}',
                 '{"wynik":"Paris","pewnosc":NaN}', '{"wynik":"Paris","pewnosc":0.9,"extra":1}',
                 'tekst {"wynik":"Paris","pewnosc":0.9}',
                 '{"wynik":"Paris","pewnosc":0.3,"pewnosc":0.9}'):
        assert not _channel_a_valid(text, 'wynik', 'string')
    assert not _channel_a_valid('{"wynik":"5","pewnosc":0.5}', 'wynik', 'number')
    assert not _channel_a_valid('{"wynik":true,"pewnosc":0.5}', 'wynik', 'number')


def test_a10_rownolegly_tryb_nigdy_nie_wywola_globalnego_reset():
    from types import SimpleNamespace
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec
    from localbench.v3.self_grade import run_channel_a, run_self_grade
    class Client:
        def __init__(self): self.calls = []
        def reset_context(self): raise AssertionError('globalny reset bylby niebezpieczny')
        def chat(self, model, messages, **kw):
            self.calls.append(kw)
            system = messages[0]['content']
            text = ('{"wynik":"Paryż","pewnosc":0.9}' if 'CHANNEL_A' in system
                    else '{"ocena_1":90,"ocena_2":80,"ocena_3":10}')
            return SimpleNamespace(text=text)
    c = Client(); spec = TaskSpec.from_task(get_task('basic-stolica-francji'))
    model, settings = SimpleNamespace(name='M'), SimpleNamespace(seed=42)
    a = run_channel_a(c, model, settings, spec, 'Paryż', concurrency=3)
    sg = run_self_grade(c, model, settings, spec, 'Paryż', concurrency=3)
    assert a['channel_a_valid'] and a['channel_a_kv_isolation'] == 'client_only'
    assert not sg.context_cleared and sg.kv_isolation == 'client_only'
    assert not sg.calibration_eligible and not sg.gate_ok
    assert all(x['cache_prompt'] is False and x['clear_before'] is False for x in c.calls)


def test_a6_cli_jawna_para_i_blad_bez_zapisu(tmp_path):
    import json
    from localbench.cli import main
    rows_a = [_row(f'k{i}', .7 if i % 2 else .8) for i in range(8)]
    rows_b = [_row(f'k{i}', .2) for i in range(8)]
    rows_c = [_row(f'k{i}', .4) for i in range(8)]
    doc = {'meta': {}, 'models': [_model('A', rows_a), _model('B', rows_b), _model('C', rows_c)]}
    source = tmp_path / 'source.json'
    source.write_text(json.dumps(doc), encoding='utf-8')
    good = tmp_path / 'pair.md'
    assert main(['report', str(source), '--out', str(good), '--compare-pair', 'C', 'A']) == 0
    text = good.read_text(encoding='utf-8')
    assert '**Para:** `C` vs `A`' in text and 'Bonferroniego' in text
    bad = tmp_path / 'bad.md'
    assert main(['report', str(source), '--out', str(bad), '--compare-pair', 'A', 'X']) == 2
    assert not bad.exists()


def test_b51_korekta_grup_nie_ma_tylko_trzech_probek_w_ogonie():
    from localbench.v3.reporter import comparison_report, MIN_BOOTSTRAP_TAIL
    doc = {'models': [_model('A', [_row('wiedza-stolice', .8), _row('mat-suma-gaussa', .9)]),
                      _model('B', [_row('wiedza-stolice', .5), _row('mat-suma-gaussa', .4)])]}
    out = comparison_report(doc)
    assert out['dostepne']
    for g in out['grupy']:
        assert g['bootstrap_reps'] * g['alpha'] / 2 >= MIN_BOOTSTRAP_TAIL


def test_b53_adapter_nie_propaguje_niefinitywnego_albo_niepoprawnego_score():
    from localbench.v3.legacy_adapter import LegacyEvaluatorAdapter
    for bad in (float('nan'), float('inf'), -0.1, 1.01, True, None):
        verdict = LegacyEvaluatorAdapter(lambda task, answer: (bad, 'test')).verify_task(object(), 'x')
        assert verdict.infra and verdict.score == 0
    good = LegacyEvaluatorAdapter(lambda task, answer: (0.7, 'test')).verify_task(object(), 'x')
    assert not good.infra and good.score == 0.7


def test_b55_w_v3_brak_zwyciezcy_agregatu_bez_ci(tmp_path, monkeypatch):
    from localbench.report import write_markdown
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    rows_a = [_row('wiedza-stolice', .7), _row('mat-suma-gaussa', .3)]
    rows_b = [_row('wiedza-stolice', .3), _row('mat-suma-gaussa', .7)]
    a, b = _model('A', rows_a), _model('B', rows_b)
    for model, coding in ((a, 80), (b, 70)):
        model['quality'].update(pct=coding, coding_pct=coding, coding_tasks=2,
                                language_pct=coding, language_tasks=2)
    doc = {'meta': {}, 'models': [a,b]}
    p = tmp_path / 'report.md'
    write_markdown(doc, str(p))
    text = p.read_text(encoding='utf-8')
    assert 'brak zwycięzcy dla historycznych agregatów' in text
    assert 'Najlepszy w kompetencjach programistycznych' not in text
    assert 'Najlepszy w językach' not in text
    # Tryb awaryjny nie kasuje faktu, że dokument pochodzi z v3.
    monkeypatch.setenv('LOCALBENCH_V3', '0')
    a['quality']['v3'] = {'two_channel_enabled': True}
    write_markdown(doc, str(p))
    assert 'Najlepszy w kompetencjach programistycznych' not in p.read_text(encoding='utf-8')


def test_b57_spojnosc_jednej_liczby_i_jawnej_negacji():
    import json
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec
    from localbench.v3.verifiers import ConsistencyVerifier
    s = TaskSpec.from_task(get_task('mat-ciag-aritmetyczny'))
    v = ConsistencyVerifier()
    def a(value): return json.dumps({'wynik': value, 'pewnosc': .8})
    for value, response in [(5, '5'), (19, 'Wynik: 19'),
                            (3.14, 'Wynik: 3,14'), (-5, 'Wynik -5')]:
        assert v.consistency(s, a(value), response) == (1.0, .8)
    assert v.consistency(s, a(5), 'Nie 5, tylko 6.')[0] == 0.0
    assert v.consistency(s, a(5), 'Wynik: 6.')[0] == 0.0


def test_a6_cli_para_nie_liczy_tego_samego_bootstrapu_dwa_razy(tmp_path, monkeypatch):
    import json
    from localbench.cli import main
    from localbench.v3 import reporter
    calls = []
    original = reporter.comparison_report
    def counted(*args, **kwargs):
        calls.append(1)
        return original(*args, **kwargs)
    monkeypatch.setattr(reporter, 'comparison_report', counted)
    src = tmp_path / 'source.json'
    src.write_text(json.dumps({'models': [_model('A', [_row('wiedza-stolice', 1)]),
                                            _model('B', [_row('wiedza-stolice', 0)])]}), encoding='utf-8')
    assert main(['report', str(src), '--compare-pair', 'A', 'B']) == 0
    assert len(calls) == 1


def test_b58_proste_zaprzeczenie_jednego_tokenu_nie_jest_spojnoscia():
    import json
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec
    from localbench.v3.verifiers import ConsistencyVerifier
    s = TaskSpec.from_task(get_task('basic-stolica-francji'))
    v = ConsistencyVerifier()
    def test(a, b):
        return v.consistency(s, json.dumps({'wynik': a, 'pewnosc': .8}), b)[0]
    assert test('tak', 'Nie, to nie tak.') == 0
    assert test('Paryż', 'Nie jest to Paryż, tylko Londyn.') == 0
    assert test('Paryż', 'To jest Paryż.') == 1
    assert test('Paryż', 'Nie Londyn, ale Paryż.') == 1
    assert test('Paryż', 'Nie tylko Paryż, również Lyon.') == 1
