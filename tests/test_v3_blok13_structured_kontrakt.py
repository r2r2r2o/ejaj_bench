"""A405: dokumentujemy granicę bezpośredniego API, nie zmieniamy scorerów."""
import json
from pathlib import Path
from dataclasses import replace
from localbench.v3.spec import TaskSpec,VerifierKind
from localbench.v3.verifiers import StructuredVerifier
from localbench.v3.self_grade import _channel_a_valid


def test_bezposredni_verifier_to_nie_walidator_kontraktu_kanalu_a():
 spec=TaskSpec(key='fiction',domain='fiction',level=1,prompt='p',verifier_kind=VerifierKind.STRUCTURED,
               answer_schema={'typ':'string','wynik_pole':'wynik'},expected='ok')
 v=StructuredVerifier()
 for answer in ('{"wynik":"zle","wynik":"ok","pewnosc":0.9}',
                '{"wynik":"ok","pewnosc":0.9,"dodatkowe":1}'):
  assert v.verify(spec,answer).score==1
  assert not _channel_a_valid(answer,'wynik','string')
 assert v.verify(replace(spec,expected=None),'{"wynik":null}').score==1
 assert v.verify(replace(spec,expected='???'),'{"wynik":"!!!"}').score==1


def test_readme_wyjasnia_granice_structured_verifiera():
 text=(Path(__file__).resolve().parents[1]/'README.md').read_text(encoding='utf8')
 assert 'Bezpośredni `StructuredVerifier.verify` nie jest walidatorem schematu kanału A' in text
 assert 'brak referencji lub pusta normalizacja' in text
 assert 'nie zastępuje oceny swobodnej odpowiedzi B' in text
