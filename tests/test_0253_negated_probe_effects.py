"""test_0253_negated_probe_effects — wyodrębnione z tests/test_audit_k8s_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('desc',[
 'readiness: nie odcina ruchu. liveness: powoduje restart kontenera.',
 'readiness: odcina ruch w Service. liveness: nie powoduje restartu kontenera.',
])
def test_negated_probe_effects(desc):
 t=get_task('k8s-deployment-yaml');manifest=t.solution.split('```')[1]
 assert _evaluate(t,'```'+manifest+'```\n'+desc)[0]==0

