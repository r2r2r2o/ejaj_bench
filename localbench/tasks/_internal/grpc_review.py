"""Wybrane kontrole sprzeczności w odpowiedziach gRPC; bez pretensji do pełnej semantyki."""
import re
from localbench.util import fold_diacritics
from localbench.static_eval import must_have


def wrap(base, case):
    def ev(text, reference=''):
        score, detail = base(text, reference)
        body = fold_diacritics(text or '').lower()
        bad = False
        if case == 'limit':
            bad = bool(re.search(r'\b(?:4\s*mib|4\s*mb|4194304)\b[^.;\n]{0,100}\bzarowno\b[^.;\n]{0,80}\bodbi(?:or|oru)\w*[^.;\n]{0,80}\bwysyl\w*', body) or
                       re.search(r'podniesieni\w*\s+tylko\s+jedn\w*\s+nic\s+nie\s+da', body))
        elif case == 'flow':
            bad = bool(re.search(r'\bnie\s+ma\s+automatyczn\w*\s+kontroli\s+(?:tempa|przeplywu)', body) or
                       re.search(r'\b(?:protokol|klient|serwer)\s+musi\s+(?:zawierac|stosowac|wysylac)\s+potwierdzeni\w*', body))
        elif case == 'deadline':
            bad = bool(re.search(r'\bnie\s+przenosi\s+sie\s+sam\b', body) and not re.search(r'\b(?:w\s+niektorych|zalez\w*\s+od|w\s+c\+\+)\b', body))
        return (min(score,.5), 'wybrane sprzeczne twierdzenie | '+detail) if bad else (score, detail)
    _req = getattr(base, 'requires', None)
    if _req is not None:
        ev.requires = _req
    return ev


def flow_eval():
    base = must_have([
        ['flow control', 'kontrolę przepływu', 'kontrola przepływu', 'kontrole przeplywu', 'backpressure'],
        ['czeka', 'wstrzym', 'write', 'await', 'gotowość', 'gotowosc'],
        ['serwer', 'nadawc', 'producent'],
        ['klient', 'odbiorc', 'konsument'],
        ['ogranicz', 'ograniczon', 'bez nieograniczonego', 'bounded'],
        ['kolejk', 'bufor', 'w locie'],
    ])
    return wrap(base,'flow')
