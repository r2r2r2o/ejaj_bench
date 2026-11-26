"""test_1385_synthetic_contradictions_are_capped — wyodrębnione z tests/test_shard07_thirty_min.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer',[
 ('prob-u-oczekiwanie-warunkowe','Warunkowanie: P(1)=0.6, P(2)=0.4. E[X|X>=1] = 0.7. Wspominam też 1.4.'),
 ('prob-v-korelacja-trzech-zmiennych','Var(X+Y+Z)=14+2(Cov(X,Y)+Cov(X,Z)+Cov(Y,Z)). Ekstrema wynoszą 0 i 36. Gdy suma kowariancji wynosi 0 to 14. W rzeczywistości minimum 10, maksimum 100.'),
 ('prob-v-wariancja-iloczynu','Var(XY)=36+4(E Y)^2+9(E X)^2. Same wariancje nie wyznaczają wyniku, średnie zero dają 36. Ale Var(XY)=36 niezależnie od średnich.'),
 ('aws-cli-s3','# aws s3api list-objects-v2 --bucket acme-logs --prefix 2026/ 30 days ago --query LastModified<${cutoff} --output text > stare.txt\necho nothing'),
 ('aws-cli-cloudwatch','# aws logs start-query /aws/lambda/api 900 --start-time --end-time level error stats count endpoint queryId get-query-results Complete --query --output\necho nothing'),
 ('js-async-await','A, B, C, D. Synchroniczne A/B, Promise to mikrotask, setTimeout timer makrotask. Faktyczna kolejność D, C, B, A.'),
 ('js-nullish','?? dla null i undefined, || dla falsy. 0 ?? 5 = 0, 0 || 5 = 5. || zawsze zwraca prawą stronę.'),
])
def test_synthetic_contradictions_are_capped(key,answer):
    score,detail=_evaluate(get_task(key),answer)
    assert score < PASS_THRESHOLD, detail

