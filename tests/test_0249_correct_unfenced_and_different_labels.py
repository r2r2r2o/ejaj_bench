"""test_0249_correct_unfenced_and_different_labels — wyodrębnione z tests/test_audit_k8s_deployment.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_correct_unfenced_and_different_labels():
 t=get_task('k8s-deployment-yaml')
 alternate=t.solution.replace('```yaml\n','').replace('\n```','').replace('{app: app}', '{component: api}').replace('port: 8080','port: http')
 assert _evaluate(t,alternate)[0]==1

