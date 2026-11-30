"""Wyłącznie fikcyjne markery; diagnostyka nie może ujawniać treści."""
import json
import subprocess
import sys
from pathlib import Path
import pytest
from tools.audyt_sygnaly_runspec import audit


def test_structural_signals_do_not_echo_marker_or_url():
    secret='FAKE_SECRET_82370'
    doc={'model':{'base_url':f'https://FAKE_LOGIN_834:{secret}@fake.invalid/v1?key={secret}#{secret}',
                  'server_args':f'--auth {secret}','api_key':secret}}
    r=audit(doc);out=json.dumps(r,ensure_ascii=False)
    assert r['status']=='sygnaly' and all(r['sygnaly'].values())
    assert secret not in out and 'fake.invalid' not in out and 'FAKE_LOGIN_834' not in out
    assert 'NIE dowodzi' in r['zastrzezenie']


def test_nonempty_benign_flags_are_signal_not_secret_finding():
    r=audit({'model':{'base_url':'https://example.invalid/v1','server_args':'--threads 4'}})
    assert r['status']=='sygnaly' and r['sygnaly']['server_args'] is True
    assert r['sygnaly']['userinfo'] is False and 'NIE dowodzi' in r['zastrzezenie']


def test_no_signals_is_not_safety_certification():
    r=audit({'model':{'base_url':'https://fake.invalid/v1','server_args':''}})
    assert r['status']=='ograniczony' and not any(r['sygnaly'].values())
    assert 'NIE dowodzi' in r['zastrzezenie']


@pytest.mark.parametrize('url', [None,'',42,'https://[broken','nonscheme','https://fake.invalid/\nsecret','https://fake.invalid:notaport'])
def test_unknown_url_must_not_be_reported_clean(url):
    r=audit({'model':{'base_url':url,'server_args':''}})
    assert r['status']=='niepelne' and r['sygnaly']['userinfo'] is None


def test_weird_types_are_unknown_not_safely_empty():
    r=audit({'model':{'base_url':'https://fake.invalid/v1','server_args':['opaque'],'api_key':True}})
    assert r['status']=='niepelne' and r['sygnaly']['server_args'] is None and r['sygnaly']['api_key'] is None


def test_cli_duplicate_json_does_not_echo_input_or_path(tmp_path):
    secret='FAKE_DUPLICATE_19028';p=tmp_path/(secret+'.json')
    content='{"'+secret+'":1,"'+secret+'":2}';p.write_text(content)
    cli=Path(__file__).resolve().parents[1]/'tools'/'audyt_sygnaly_runspec.py'
    proc=subprocess.run([sys.executable,str(cli),str(p)],text=True,capture_output=True)
    assert proc.returncode==2 and secret not in proc.stdout+proc.stderr
    assert json.loads(proc.stdout)['status']=='nieznany' and p.read_text()==content


def test_cli_rejects_float_overflow_even_outside_checked_fields(tmp_path):
    p=tmp_path/'synthetic.json'
    p.write_text('{"model":{"base_url":"https://fake.invalid","server_args":""},"extra":1e400}')
    cli=Path(__file__).resolve().parents[1]/'tools'/'audyt_sygnaly_runspec.py'
    proc=subprocess.run([sys.executable,str(cli),str(p)],text=True,capture_output=True)
    assert proc.returncode==2 and json.loads(proc.stdout)['status']=='nieznany'


def test_cli_does_not_echo_user_supplied_values(tmp_path):
    secret='FAKE_VALUE_18284';p=tmp_path/'synthetic.json'
    content=json.dumps({'model':{'base_url':f'https://x:{secret}@fake.invalid',
                                 'server_args':secret}});p.write_text(content)
    cli=Path(__file__).resolve().parents[1]/'tools'/'audyt_sygnaly_runspec.py'
    proc=subprocess.run([sys.executable,str(cli),str(p)],text=True,capture_output=True)
    assert proc.returncode==1 and secret not in proc.stdout+proc.stderr and p.read_text()==content
    assert json.loads(proc.stdout)['status']=='sygnaly'
