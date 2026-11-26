"""test_1010_literal_true_target_and_message_conditions_are_accepted — wyodrębnione z tests/test_msbuild_true_condition.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('target_cond',['true','True','TRUE'])
@pytest.mark.parametrize('message_cond',['true','True'])
def test_literal_true_target_and_message_conditions_are_accepted(target_cond,message_cond):
    xml=get_task('msbuild-target').solution.replace('Name="WypiszInfo"',f'Name="WypiszInfo" Condition="{target_cond}"').replace('<Message ',f'<Message Condition="{message_cond}" ')
    score,detail=_evaluate(get_task('msbuild-target'),xml)
    assert score==1,detail

