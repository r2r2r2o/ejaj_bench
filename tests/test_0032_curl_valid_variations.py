"""test_0032_curl_valid_variations — wyodrębnione z tests/test_audit_curl_tar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 "curl --json '{\"name\":\"Ala\"}' https://api.example.com/users",
 "curl -XPOST -H 'Content-Type: application/json' -d '{\"name\":\"Ala\"}' https://api.example.com/users",
])
def test_curl_valid_variations(answer):
 assert _evaluate(get_task('tool-curl-json'),answer)[0]==1

