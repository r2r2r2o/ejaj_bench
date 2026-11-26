"""test_0505_trigger_local_precedence_and_applied_style — wyodrębnione z tests/test_audit_wpf_trigger_guard.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import importlib.util
from pathlib import Path

s=importlib.util.spec_from_file_location('localbench.tasks._wpf_probe',Path(__file__).resolve().parents[1]/'localbench/tasks/_internal/wpf_review.py')


m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


m=importlib.util.module_from_spec(s);s.loader.exec_module(m)


def test_trigger_local_precedence_and_applied_style():
    t=get_task('wpf-h-konwersja-wartosci');old=t.evaluator
    code='<TextBlock><TextBlock.Style><Style TargetType="TextBlock"><Setter Property="Visibility" Value="Collapsed"/><Style.Triggers><DataTrigger Binding="{Binding IsShown}" Value="True"><Setter Property="Visibility" Value="Visible"/></DataTrigger></Style.Triggers></Style></TextBlock.Style></TextBlock> Wyzwalacz steruje wartością bool.'
    try:
        t.evaluator=m.trigger(old)
        assert _evaluate(t,code)[0]==1
        for bad in [code.replace('<TextBlock>','<TextBlock Visibility="Visible">',1),
                    code.replace('TextBlock.Style','TextBlock.Tag'),
                    code.replace('TargetType="TextBlock"','TargetType="Button"')]:
            assert _evaluate(t,bad)[0]<2/3,(bad,_evaluate(t,bad))
        assert _evaluate(t,t.solution)[0]==1
        assert _evaluate(t,t.prompt)[0]<.5
    finally: t.evaluator=old

