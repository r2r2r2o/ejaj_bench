"""test_0251_swapped_explanations — wyodrębnione z tests/test_audit_k8s_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_swapped_explanations():
 t=get_task('k8s-deployment-yaml'); yaml=t.solution.split('```')[1]
 answer='```'+yaml+'```\nreadinessProbe powoduje restart kontenera, a livenessProbe jedynie odcina ruch z Service.'
 assert _evaluate(t,answer)[0]==0

