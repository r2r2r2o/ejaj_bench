"""Nieszkodliwe atrapy odpowiedzi /props, bez sieci i modeli."""
import pytest
import requests

from localbench import autobench


class Response:
    def __init__(self, body, ok=True):
        self.body = body
        self.ok = ok
        self.status_code = 200 if ok else 500
    def json(self):
        return self.body


@pytest.mark.parametrize('body', [None, [], 'text', 5, True,
                                 {'model_path': None}, {'model_path': 42},
                                 {'model_path': ['A.gguf']}])
def test_niepoprawny_props_jest_nieznany_i_nie_przerywa(monkeypatch, body):
    monkeypatch.setattr(requests, 'get', lambda *a, **kw: Response(body))
    assert autobench._server_has_model('http://fake', '/models/A.gguf') is None


def test_props_http_error_jest_nieznany(monkeypatch):
    monkeypatch.setattr(requests, 'get', lambda *a, **kw:
                        Response({'model_path': '/models/A.gguf'}, ok=False))
    assert autobench._server_has_model('http://fake', '/models/A.gguf') is None


def test_poprawny_props_i_awaria_sieci(monkeypatch):
    monkeypatch.setattr(requests, 'get', lambda *a, **kw:
                        Response({'model_path': '/models/A.gguf'}))
    assert autobench._server_has_model('http://fake', '/models/A.gguf') is True
    assert autobench._server_has_model('http://fake', '/models/B.gguf') is False
    def fail(*a, **kw): raise requests.ConnectionError('fikcja')
    monkeypatch.setattr(requests, 'get', fail)
    assert autobench._server_has_model('http://fake', '/models/A.gguf') is None
