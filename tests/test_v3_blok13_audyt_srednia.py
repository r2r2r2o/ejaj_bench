"""A394: średnia i progi w raporcie nie mogą ukrywać wad ani Infinity."""
import json
from pathlib import Path
import pytest
from tools import v3_audyt


def fail_on_constant(x):
    raise ValueError('niestandardowa stala w JSON: '+x)


@pytest.mark.parametrize('variant', ['mean_inf','mean_bool','mean_wrong','threshold_inf'])
def test_metadane_trudnosci_wadliwe(variant, monkeypatch, tmp_path, capsys, v3_notes_documents):
    monkeypatch.setenv('LOCALBENCH_V3', '1')
    path=v3_notes_documents/'ocena_trudnosci.json'; original=Path.read_text
    data=json.loads(original(path,encoding='utf8'))
    if variant=='mean_inf': data['meta']['statystyki']['srednia']=float('inf')
    elif variant=='mean_bool': data['meta']['statystyki']['srednia']=True
    elif variant=='mean_wrong': data['meta']['statystyki']['srednia']=0.99
    else: data['meta']['mapowanie']['progi'][-1]=float('inf')
    # Syntaktycznie prawidlowe JSON, ktore po konwersji float moze stac sie inf.
    fake=json.dumps(data,ensure_ascii=False).replace('Infinity','1e400')
    def mocked(self,*args,**kwargs):
        return fake if self==path else original(self,*args,**kwargs)
    monkeypatch.setattr(Path,'read_text',mocked)
    output=tmp_path/'out.json'; code=v3_audyt.main(output=output,block=13,notes=v3_notes_documents)
    capsys.readouterr()
    report=json.loads(original(output,encoding='utf8'),parse_constant=fail_on_constant)
    check=next(c for c in report['checks'] if c['nazwa']=='trudnosc_float_B_do_U')
    assert code==1 and not check['ok']
