"""Deterministyczny przekrój syntetycznych scaleń bez modeli i sieci."""
import json
import random

from localbench import cli, quality, sandbox_stamp


def test_pokrycie_i_wybor_rekordu_w_25_syntetycznych_scaleniach(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    randomizer = random.Random(2911202660)
    for case in range(25):
        base_models, patch_models, expected = [], [], {}
        for name in ('A', 'B'):
            n = randomizer.randint(2, 8)
            plan = [f'{name}-{i}' for i in range(n)]
            def record(key):
                return {'key': key, 'score': randomizer.choice([0, .25, .5, 1]),
                        'level': randomizer.randint(1, 6), 'domain': 'fictitious',
                        'error': randomizer.choice([False, False, True])}
            chosen_base = randomizer.sample(plan, randomizer.randint(1, n))
            chosen_patch = randomizer.sample(plan, randomizer.randint(0, n))
            base_tasks = [record(key) for key in chosen_base]
            patch_tasks = [record(key) for key in chosen_patch]
            base_models.append({'name': name, 'quality': {'run_spec_id': f'spec-{name}',
                               'planned_keys': plan, 'tasks': base_tasks}})
            patch_models.append({'name': name, 'quality': {'run_spec_id': f'spec-{name}',
                                'planned_keys': plan, 'tasks': patch_tasks}})
            selected = {item['key']: item for item in base_tasks}
            for item in patch_tasks:
                previous = selected.get(item['key'])
                if previous is None or (previous.get('error') and not item.get('error')):
                    selected[item['key']] = item
            expected[name] = (plan, selected)
        base, patch, out = [tmp_path / f'{case}-{n}.json' for n in ('base', 'patch', 'out')]
        base.write_text(json.dumps({'models': base_models}))
        patch.write_text(json.dumps({'models': patch_models}))
        result_code = cli.main(['resume', str(base), str(patch), '--out', str(out)])
        assert result_code == 0, capsys.readouterr().out
        result = json.loads(out.read_text())
        for model in result['models']:
            plan, selected = expected[model['name']]
            q = model['quality']
            assert {item['key']: item for item in q['tasks']} == selected
            numerator = sum(not item.get('error') for item in selected.values())
            assert q['coverage_pct'] == round(100 * numerator / len(plan), 2)
            assert q['expected_tasks'] == q['planned_tasks'] == len(plan)
            assert q['not_sent_tasks'] is None
            assert q['coverage_policy']['version'] == 'declared-plan-v1'
            summary = quality.summarize(list(selected.values()))
            assert (q['score'], q['max'], q['pct']) == (summary['score'], summary['max'], summary['pct'])
        capsys.readouterr()
