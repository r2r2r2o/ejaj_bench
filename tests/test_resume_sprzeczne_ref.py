"""Dodatkowe jawne deklaracje RunSpec nie mogą się wzajemnie wykluczać."""
from copy import deepcopy
import json
import subprocess
import sys

import pytest
from proc_zegar import zegar


def model_ref():
    # `plan_set_*` = tożsamość ZESTAWU UŻYTEGO (porównywana). `tasks_set_label`
    # = POCHODZENIE katalogu (typ sprawdzany, zgodność NIE wymagana) — pole ze
    # schema_version 2, tolerowane, bo starsze dokumenty je niosą.
    return {"run_spec_id": "id-A", "planned_count": 2,
            "schema_version": 3, "tasks_set_label": "set-a", "grader_version": "grader-a",
            "plan_set_label": "ps-aaaa", "plan_set_hash": "a" * 64}


def document():
    ref = model_ref()
    return {"meta": {"run_spec_ids": ["id-A"], "run_specs": [deepcopy(ref)]},
            "models": [{"name": "A", "quality": {
                "run_spec_id": "id-A", "planned_keys": ["a", "b"],
                "run_spec_ref": ref,
                "tasks": [{"key": "a", "score": 1.0, "level": 1, "domain": "fake"}]}}]}


@pytest.mark.parametrize("field,value", [("schema_version", 999),
                                         ("plan_set_label", "ps-inny"),
                                         ("plan_set_hash", "b" * 64),
                                         ("grader_version", "grader-b")])
@pytest.mark.parametrize("where", ["meta", "patch"])
def test_sprzeczna_deklaracja_ref_odmowa_przed_zapisem(tmp_path, field, value, where):
    base = document()
    patch = deepcopy(base)
    if where == "meta":
        base["meta"]["run_specs"][0][field] = value
    else:
        patch["models"][0]["quality"]["run_spec_ref"][field] = value
        patch["meta"]["run_specs"][0][field] = value
    b, p, out, md = [tmp_path / n for n in ("base.json", "patch.json", "out.json", "out.md")]
    b.write_text(json.dumps(base)); p.write_text(json.dumps(patch))
    out.write_text("JSON_SAFE"); md.write_text("MD_SAFE")
    proc = subprocess.run([sys.executable, "-m", "localbench", "resume", str(b), str(p),
                           "--out", str(out), "--report", str(md)], capture_output=True, text=True,
                          timeout=zegar(30))
    assert proc.returncode == 2, (proc.stdout, proc.stderr)
    assert "BŁĄD" in proc.stdout and "Traceback" not in proc.stderr
    assert out.read_text() == "JSON_SAFE" and md.read_text() == "MD_SAFE"


@pytest.mark.parametrize("field", ["tasks_set_label", "registry_set_label"])
def test_rozne_pochodzenie_rejestru_przy_tym_samym_zespole_nie_odmawia(tmp_path, field):
    """Kontrakt pkt 2 w ścieżce resume.

    Dwa przebiegi tego samego planu rdzenia, zapisane z różnego stanu katalogu
    eksperymentów, mają różne POCHODZENIE rejestru i identyczny zestaw użyty.
    Wcześniejsza reguła („sprzeczne tasks_set_label") odrzucała taki merge, więc
    tożsamość globalnego rejestru decydowała o przebiegu, którego nie dotyczy.
    """
    base = document()
    patch = deepcopy(base)
    for ref in (patch["models"][0]["quality"]["run_spec_ref"], patch["meta"]["run_specs"][0]):
        ref[field] = "pochodzenie-inne-niz-w-bazie"
    b, p, out = [tmp_path / n for n in ("base.json", "patch.json", "out.json")]
    b.write_text(json.dumps(base)); p.write_text(json.dumps(patch))
    proc = subprocess.run([sys.executable, "-m", "localbench", "resume", str(b), str(p),
                           "--out", str(out)], capture_output=True, text=True, timeout=zegar(30))
    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    q = json.loads(out.read_text())["models"][0]["quality"]
    assert q["coverage_policy"]["authenticated"] is False


def test_brak_opcjonalnych_pol_i_roznice_sciezek_nie_sa_sprzecznoscia(tmp_path):
    base = document(); patch = deepcopy(base)
    base["models"][0]["quality"]["run_spec_ref"]["runspec_path"] = "/one/path"
    patch["models"][0]["quality"]["run_spec_ref"]["runspec_path"] = "/other/path"
    patch["models"][0]["quality"]["run_spec_ref"].pop("grader_version")
    patch["meta"]["run_specs"][0].pop("grader_version")
    b, p, out = [tmp_path / n for n in ("base.json", "patch.json", "out.json")]
    b.write_text(json.dumps(base)); p.write_text(json.dumps(patch))
    proc = subprocess.run([sys.executable, "-m", "localbench", "resume", str(b), str(p),
                           "--out", str(out)], capture_output=True, text=True, timeout=zegar(30))
    assert proc.returncode == 0, (proc.stdout, proc.stderr)
    q = json.loads(out.read_text())["models"][0]["quality"]
    assert q["coverage_policy"]["authenticated"] is False


def test_rozne_latki_nie_moga_sobie_przeczyc_gdy_baza_nie_podaje_pola():
    from localbench.resume_coverage import validate_document
    base = document()
    base['models'][0]['quality']['run_spec_ref'].pop('grader_version')
    base['meta']['run_specs'][0].pop('grader_version')
    known = {}
    plans = validate_document(base, 'base', known_refs=known)
    first = deepcopy(base)
    first['models'][0]['quality']['run_spec_ref']['grader_version'] = 'A'
    validate_document(first, 'patch1', plans, known)
    second = deepcopy(base)
    second['meta']['run_specs'][0]['grader_version'] = 'B'
    before = deepcopy(known)
    with pytest.raises(ValueError, match='grader_version'):
        validate_document(second, 'patch2', plans, known)
    assert known == before  # Odrzucony dokument nie zatruwa stanu walidatora.


def test_jednakowy_id_i_rozne_modele_wspoldziela_kontrolowane_deklaracje():
    from localbench.resume_coverage import validate_document
    doc = document()
    second = deepcopy(doc['models'][0]); second['name'] = 'B'
    second['quality']['run_spec_ref']['grader_version'] = 'inny'
    doc['models'].append(second)
    with pytest.raises(ValueError, match='grader_version'):
        validate_document(doc, 'doc')


@pytest.mark.parametrize('field,value', [
    ('schema_version', True), ('schema_version', '2'),
    ('tasks_set_label', []), ('tasks_set_label', '  '), ('grader_version', {}),
    # Tożsamość zestawu i pochodzenie — ta sama kontrola typu po obu stronach.
    ('plan_set_label', []), ('plan_set_label', ' '), ('plan_set_hash', 7),
    ('registry_set_label', ''), ('registry_set_hash', ['a'])])
def test_podane_pola_referencji_musza_miec_wlasciwy_typ(field, value):
    from localbench.resume_coverage import validate_document
    doc = document()
    doc['models'][0]['quality']['run_spec_ref'][field] = value
    with pytest.raises(ValueError, match=field):
        validate_document(doc, 'doc')


def test_null_jako_brak_informacji_nie_powoduje_falszywego_konfliktu():
    from localbench.resume_coverage import validate_document
    doc = document()
    doc['models'][0]['quality']['run_spec_ref']['grader_version'] = None
    known = {}
    validate_document(doc, 'doc', known_refs=known)
    assert known['id-A']['grader_version'] == 'grader-a'


def test_referencja_producenta_quality_i_checkpoint_sa_akceptowane(tmp_path, monkeypatch):
    """Rzeczywisty producent RunSpec/checkpoint, fikcyjny klient bez sieci."""
    from localbench import cli, quality, sandbox_stamp
    from localbench.config import ModelConfig, Settings

    class Response:
        text = '1'
        out_tokens = 1
        prompt_tokens = 1
        decode_tps = 1.0
        ttft_s = wall_s = 0.1
        finish_reason = 'stop'
        usage = {}
        reasoning = ''
        raw_meta = {}

    class Client:
        def reset_context(self):
            return {}

        def chat(self, *args, **kwargs):
            return Response()

    monkeypatch.setenv('LOCALBENCH_V3', '0')
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    checkpoint = tmp_path / 'checkpoint.json'
    q = quality.run_quality(Client(), ModelConfig(name='synthetic'), Settings(),
                            keys=['basic-dodawanie', 'basic-mnozenie'],
                            progress=False, shuffle=False, checkpoint_path=str(checkpoint),
                            runspec_dir=str(tmp_path))
    ref = q['run_spec_ref']
    assert ref['run_spec_id'] == q['run_spec_id']
    assert ref['schema_version'] == 3 and ref['grader_version']
    # pkt 2: referencja z prawdziwego producenta musi nieść tożsamość zestawu.
    assert ref['plan_set_label'] and len(ref['plan_set_hash']) == 64
    assert ref['registry_set_label']
    base = {'models': [{'name': 'synthetic', 'quality': q}],
            'meta': {'run_spec_ids': [q['run_spec_id']], 'run_specs': [deepcopy(ref)]}}
    source, out = tmp_path / 'base.json', tmp_path / 'merged.json'
    source.write_text(json.dumps(base))
    assert cli.main(['resume', str(source), str(checkpoint), '--out', str(out)]) == 0
    result = json.loads(out.read_text())['models'][0]['quality']
    assert result['run_spec_id'] == q['run_spec_id']
    assert result['coverage_policy']['authenticated'] is False
    assert result['score'] == quality.summarize(q['tasks'])['score']


def test_kolejne_wznowienia_zachowuja_i_porownuja_deklaracje_latek(tmp_path):
    """Pierwsza baza nie ma referencji, ale dwie łatki nie mogą sobie przeczyć."""
    base = document()
    base.pop('meta')
    base['models'][0]['quality'].pop('run_spec_ref')
    first = deepcopy(base)
    first['models'][0]['quality']['run_spec_ref'] = model_ref()
    second = deepcopy(first)
    second['models'][0]['quality']['run_spec_ref']['grader_version'] = 'inny-grader'
    b, a, z, once, out, md = [tmp_path / n for n in
        ('base.json', 'a.json', 'z.json', 'once.json', 'out.json', 'out.md')]
    for path, doc in ((b, base), (a, first), (z, second)):
        path.write_text(json.dumps(doc))
    cmd = [sys.executable, '-m', 'localbench', 'resume']
    one = subprocess.run([*cmd, str(b), str(a), '--out', str(once)],
                         capture_output=True, text=True, timeout=30)
    assert one.returncode == 0, (one.stdout, one.stderr)
    out.write_text('SAFE'); md.write_text('SAFE_MD')
    two = subprocess.run([*cmd, str(once), str(z), '--out', str(out), '--report', str(md)],
                         capture_output=True, text=True, timeout=30)
    assert two.returncode == 2, (two.stdout, two.stderr)
    assert 'grader_version' in two.stdout and 'Traceback' not in two.stderr
    assert out.read_text() == 'SAFE' and md.read_text() == 'SAFE_MD'


def test_podsumowanie_nie_kopiuje_sciezek_z_latek_i_nie_dopisuje_pustych_pol():
    from localbench.resume_coverage import apply_coverage, preserve_ref_declarations
    record = [{'key': 'x', 'score': 1}]
    q = {'run_spec_ref': {'run_spec_id': 'spec', 'planned_count': 2,
                          'runspec_path': '/base/path', 'grader_version': None}}
    apply_coverage(q, record, ['x', 'y'])
    known = {'spec': {'grader_version': 'g', 'schema_version': 2}}
    preserve_ref_declarations(q, 'spec', ['x', 'y'], known)
    assert q['run_spec_ref'] == {'run_spec_id': 'spec', 'planned_count': 2,
                                 'runspec_path': '/base/path', 'grader_version': 'g',
                                 'schema_version': 2}
    assert q['coverage_policy']['reference_fields_basis'] == 'compatible_unverified_input_declarations'
    assert q['coverage_policy']['authenticated'] is False
    untouched = {}
    apply_coverage(untouched, record, ['x', 'y'])
    preserve_ref_declarations(untouched, 'spec', ['x', 'y'], {})
    assert 'run_spec_ref' not in untouched
    assert 'reference_fields_basis' not in untouched['coverage_policy']


def test_meta_z_latek_przetrwa_dla_wszystkich_modeli_i_powtornego_resume(tmp_path, monkeypatch, capsys):
    from localbench import cli, sandbox_stamp
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    def model(name):
        return {'name': name, 'quality': {'run_spec_id': f'id-{name}', 'planned_keys': ['x'],
                'tasks': [{'key': 'x', 'domain': 'fake', 'level': 1, 'score': .5}]}}
    base = {'models': [model('A'), model('B')]}
    patch = deepcopy(base)
    patch['meta'] = {'run_specs': [
        {'run_spec_id': f'id-{name}', 'planned_count': 1, 'grader_version': 'grader-1',
         'runspec_path': f'/patch-only/{name}'} for name in ('A', 'B')]}
    b, p, once, later, out = [tmp_path / n for n in
                              ('base.json', 'patch.json', 'once.json', 'later.json', 'out.json')]
    b.write_text(json.dumps(base)); p.write_text(json.dumps(patch))
    assert cli.main(['resume', str(b), str(p), '--out', str(once)]) == 0
    merged = json.loads(once.read_text())
    for m in merged['models']:
        q = m['quality']; ref = q['run_spec_ref']
        assert ref == {'run_spec_id': f'id-{m["name"]}', 'planned_count': 1,
                       'grader_version': 'grader-1'}
        assert q['coverage_policy']['reference_fields_basis'] == 'compatible_unverified_input_declarations'
        assert q['score'] == .5
    conflict = {'models': [model('B')]}
    conflict['models'][0]['quality']['run_spec_ref'] = {
        'run_spec_id': 'id-B', 'planned_count': 1, 'grader_version': 'grader-2'}
    later.write_text(json.dumps(conflict)); out.write_text('SAFE')
    assert cli.main(['resume', str(once), str(later), '--out', str(out)]) == 2
    assert 'grader_version' in capsys.readouterr().out and out.read_text() == 'SAFE'


def test_kolejnosc_latek_nie_zmienia_spojnych_zachowanych_deklaracji(tmp_path, monkeypatch, capsys):
    """Zawężona niezmienność: identyczne rekordy, trzy różne pola referencji."""
    import itertools
    from localbench import cli, sandbox_stamp
    monkeypatch.setattr(cli, '_odswiez_wersje_zestawu', lambda *_: None)
    monkeypatch.setattr(sandbox_stamp, 'ensure_sandbox_status', lambda *_: None)
    base = document(); base.pop('meta'); base['models'][0]['quality'].pop('run_spec_ref')
    patches = []
    for key, value in [('schema_version', 2), ('grader_version', 'g'), ('tasks_set_label', 's')]:
        doc = deepcopy(base)
        doc['models'][0]['quality']['run_spec_ref'] = {
            'run_spec_id': 'id-A', 'planned_count': 2, key: value}
        patches.append(doc)
    bp = tmp_path / 'base.json'; bp.write_text(json.dumps(base))
    paths = []
    for i, patch in enumerate(patches):
        path = tmp_path / f'patch{i}.json'; path.write_text(json.dumps(patch)); paths.append(path)
    for i, ordered in enumerate(itertools.permutations(paths)):
        out = tmp_path / f'merged{i}.json'
        assert cli.main(['resume', str(bp), *map(str, ordered), '--out', str(out)]) == 0
        q = json.loads(out.read_text())['models'][0]['quality']
        assert q['run_spec_ref'] == {'run_spec_id': 'id-A', 'planned_count': 2,
                                     'schema_version': 2, 'grader_version': 'g',
                                     'tasks_set_label': 's'}
        assert q['coverage_pct'] == 50.0 and q['score'] == 1.0
        capsys.readouterr()
