"""test_0252_duplicate_key_rejected — wyodrębnione z tests/test_audit_k8s_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_duplicate_key_rejected():
 t=get_task('k8s-deployment-yaml')
 assert _evaluate(t,t.solution.replace('replicas: 3','replicas: 1\n  replicas: 3'))[0]==0

