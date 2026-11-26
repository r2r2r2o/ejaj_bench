"""test_1332_target_dead_condition_and_override_are_not_passing — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
import pytest
from localbench.quality import _evaluate
from localbench.tasks import get_task

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


@pytest.mark.parametrize('answer', [
    '<Project><Target Name="WypiszInfo" AfterTargets="Build" Condition="false"><Message Importance="high" Text="$(Configuration)"/></Target></Project>',
    '<Project><Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" Text="$(Configuration)" Condition="false"/></Target></Project>',
    '<Project><Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" Text="$(Configuration)"/></Target><Target Name="WypiszInfo" BeforeTargets="Build" /></Project>',
    '<Garbage><Target Name="WypiszInfo" AfterTargets="Build"><Message Importance="high" Text="$(Configuration)"/></Target></Garbage>',
])
def test_target_dead_condition_and_override_are_not_passing(answer):
    assert score('msbuild-target',answer) < PASS_THRESHOLD

