"""B123: niezależne payloady fikcyjnych endpointów i uczciwe opisy izolacji."""
from types import SimpleNamespace

from localbench.client import LLMClient
from localbench.v3.self_grade import _reset_context


class FakeResponse:
    ok=True
    status_code=200
    text=''
    def json(self):
        return {'choices':[{'message':{'content':'ok'},'finish_reason':'stop'}],
                'usage':{'completion_tokens':1},'stats':{}}


class CaptureSession:
    def __init__(self):self.calls=[]
    def post(self,url,**kwargs):
        self.calls.append((url,kwargs));return FakeResponse()


def test_fikcyjne_endpointy_v0_i_v1_nie_maja_tego_samego_payloadu():
    client=LLMClient('http://fikcyjny.invalid');session=CaptureSession();client._session=session
    messages=[{'role':'user','content':'FIKCYJNA_TRESC'}]
    schema={'type':'object','properties':{}}
    client.chat('fikt',messages,stream=False,json_schema=schema,use_v0=False,cache_prompt=False)
    client.chat('fikt',messages,stream=False,json_schema=schema,use_v0=True,cache_prompt=False)
    (url1,v1),(url0,v0)=session.calls
    assert url1.endswith('/v1/chat/completions') and v1['json']['cache_prompt'] is False
    assert url0.endswith('/api/v0/chat/completions') and 'cache_prompt' not in v0['json']
    assert v1['json']['messages']==v0['json']['messages']==messages
    assert v1['json']['response_format']==v0['json']['response_format']
    # Obserwujemy wyłącznie payload klienta; nie potwierdzamy działania serwera.


def test_unsupported_nie_twierz_i_zapewnienie_o_wyslaniu_cache():
    client=LLMClient('http://fikcyjny.invalid');client._server_kind='openai'
    info=client.reset_context();note=info['unsupported'].lower()
    assert not info['slots_erase_confirmed']
    assert 'potwierdz' in note and 'z cache_prompt=false' not in note


def test_rownolegle_nie_obiecuje_cache_na_kazdym_endpoincie():
    ok,note=_reset_context(object(),False)
    assert not ok and 'endpoint' in note.lower() and 'brak potwierdzenia' in note.lower()


def test_doctor_nie_deklaruje_nieistnienia_endpointow_lub_uczciwosci(monkeypatch,capsys):
    import localbench.cli as cli
    import localbench.native as native
    import localbench.native_ext as native_ext
    model=SimpleNamespace(name='fiction',base_url='http://fikcyjny.invalid',api_key='x',served_model_name='fiction')
    class FakeClient:
        def __init__(self,*args,**kwargs):pass
        def health(self,wait_s):return 'ok'
        def server_info(self):return {}
        def reset_context(self):return {'slots_total':2,'slots_erased':1,'slots_erase_confirmed':False,'methods':['partial']}
        def chat(self,*args,**kwargs):return SimpleNamespace(text='pong',raw_meta={},decode_tps=None)
    monkeypatch.setattr(cli,'load_models',lambda _: [model])
    monkeypatch.setattr(cli,'load_settings',lambda _: SimpleNamespace(timeout_s=1))
    monkeypatch.setattr(cli,'LLMClient',FakeClient)
    monkeypatch.setattr(native,'toolchain_status',lambda:{})
    monkeypatch.setattr(native_ext,'toolchain_status',lambda:{})
    monkeypatch.setattr(native,'sprawdz_narzedzia_lokalne',lambda:{})
    args=SimpleNamespace(models_file='fake',settings_file='fake',only=None,json=False)
    cli.cmd_doctor(args)
    out=capsys.readouterr().out.lower()
    assert 'brak potwierdzenia' in out and 'zależ' in out
    assert 'serwer nie ma /slots' not in out and 'porównania między modelami pozostają uczciwe' not in out
