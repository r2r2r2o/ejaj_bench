"""test_0033_curl_rejects_wrong_parts — wyodrębnione z tests/test_audit_curl_tar.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('answer',[
 "curl --json '{\"name\":\"Bob\"}' https://api.example.com/users",
 "curl --json '{\"name\":\"Ala\"}' https://other.example/users",
 "curl -X GET --json '{\"name\":\"Ala\"}' https://api.example.com/users",
 "curl -d '{\"name\":\"Ala\"}' https://api.example.com/users",
 "curl --json '{\"name\":\"Ala\"}' -H 'Content-Type: text/plain' https://api.example.com/users",
])
def test_curl_rejects_wrong_parts(answer):
 assert _evaluate(get_task('tool-curl-json'),answer)[0]==0

