"""Sygnał opisowy, nie decyzja o przecieku i nie część scoringu."""
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
import pytest
from localbench.v3.numeric_overlap import numeric_overlap
from localbench.v3.spec import TaskSpec, VerifierKind
from localbench.v3.leakage import leakage_probe


@pytest.fixture(autouse=True)
def enable_v3(monkeypatch):
    monkeypatch.setenv('LOCALBENCH_V3','1')


@pytest.mark.parametrize('text,expected,count',[
 ('Wynik: 42.',42,1),('Dane: 42; nie jest 42.',42,2),
 ('wynik −14.',-14,1),('wynik −14.',14,0),('4.2e1',42,1),
 ('wynik 0,5.',.5,1),('log2(32)',2,0),('ż42',42,0),
 ('Wynik to 84/2',42,0),('czterdzieści dwa',42,0),
])
def test_waski_slownik_bez_semantyki(text,expected,count):
    assert numeric_overlap(text,expected)=={'status':'ograniczony','liczba':count}


@pytest.mark.parametrize('text,expected',[
 ('tekst',None),('tekst',True),('tekst',float('nan')),('tekst',float('inf')),
 ('tekst',10**4500),('a'*100001,1),('1'*101,1),
], ids=['missing','bool','nan','inf','huge-int','long-text','long-number'])
def test_unknown_bez_wartosci_wejsciowych(text,expected):
    assert numeric_overlap(text,expected)=={'status':'nieznany','liczba':None}


def sample(prompt,expected):
    return TaskSpec(key='fikcyjny',domain='matematyka',level=1,prompt=prompt,
                    verifier_kind=VerifierKind.STRUCTURED,
                    answer_schema={'typ':'number'},leakage_shape='liczba',
                    expected=None,numeric_expected=expected)


def test_sygnal_dodatni_nie_zmienia_czysty_i_nie_ujawnia_liczby():
    spec=sample('Dane: 91234567.',91234567)
    result=leakage_probe(spec)
    assert result['czysty'] is True
    assert result['zbieznosc_numeryczna']=={'status':'ograniczony','liczba':1}
    public=replace(spec,leakage=result).to_public_dict()['leakage']
    assert public['zbieznosc_numeryczna']=={'status':'ograniczony','liczba':1}
    assert '91234567' not in repr(public)
    assert spec.leakage=={}


def test_zero_pominiete_a_unknown_jawny_w_publikacji():
    for expected,state in [(42,'ograniczony'),(None,'nieznany')]:
        spec=sample('Podaj liczbę.',expected)
        raw=leakage_probe(spec)
        pub=replace(spec,leakage=raw).to_public_dict()['leakage']
        assert raw['zbieznosc_numeryczna']['status']==state
        if state=='ograniczony':assert 'zbieznosc_numeryczna' not in pub
        else:assert pub['zbieznosc_numeryczna']=={'status':'nieznany','liczba':None}


def test_publiczny_ksztalt_nie_kopiuje_obcych_tresci():
    spec=sample('Podaj liczbę.',42)
    leak=leakage_probe(spec)
    leak['zbieznosc_numeryczna']={'status':'ograniczony','liczba':1,'sekret':'FAKE_SECRET'}
    published=replace(spec,leakage=leak).to_public_dict()['leakage']['zbieznosc_numeryczna']
    assert published=={'status':'ograniczony','liczba':1}
    for bad in ({'status':'FAKE_SECRET','liczba':1}, {'status':'ograniczony','liczba':True},
                {'status':'ograniczony','liczba':100001}, ['FAKE_SECRET']):
        leak['zbieznosc_numeryczna']=bad
        published=replace(spec,leakage=leak).to_public_dict()['leakage']['zbieznosc_numeryczna']
        assert published=={'status':'nieznany','liczba':None}


def test_surowy_sygnal_w_rekordzie_nie_jest_w_wiadomosciach_kanalu_a():
    from localbench.v3.self_grade import run_channel_a

    class Client:
        def __init__(self):
            self.messages = None
            self.schema = None
        def reset_context(self):
            return {}
        def chat(self, model, messages, **kwargs):
            self.messages, self.schema = messages, kwargs['json_schema']
            return SimpleNamespace(text='{"wynik":1,"pewnosc":0.5}')

    spec=sample('Dane: 91234567.',91234567)
    client=Client()
    out=run_channel_a(client,SimpleNamespace(name='fikcyjny'),SimpleNamespace(seed=17),spec,'Nie znam odpowiedzi.')
    assert out['channel_a_leakage']['zbieznosc_numeryczna']=={'status':'ograniczony','liczba':1}
    assert out['channel_a_leakage_clean'] is True
    assert '91234567' not in repr(client.messages)
    assert 'zbieznosc_numeryczna' not in repr(client.messages)
    assert '91234567' not in repr(client.schema)
    assert 'zbieznosc_numeryczna' not in repr(client.schema)


def test_dokumentacja_ogranicza_wniosek():
    text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8')
    assert 'zbieznosc_numeryczna' in text
    assert 'nie dowodzi wycieku' in text
    assert 'nie zmienia `czysty`' in text
