"""Kontrola wybranych błędów składniowych bez twierdzenia o kompilacji C#."""
import importlib.util
from pathlib import Path
from localbench.tasks import get_task
from localbench.quality import _evaluate

s=importlib.util.spec_from_file_location('localbench.tasks._wpf_probe',Path(__file__).resolve().parents[1]/'localbench/tasks/_wpf_review.py')
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)

def test_lambda_selected_cases():
    t=get_task('winforms-zdarzenie-click');orig=t.evaluator
    try:
        t.evaluator=m.click(orig)
        for text in ['przycisk.Click += (s, e) => { przycisk.Text = "Kliknięto"; };',
                     'przycisk.Click += (s, e) => {};',
                     'przycisk.Click += (_, _) => {};',
                     'przycisk.Click += (s, e) => this.Close();',t.solution]:
            assert _evaluate(t,text)[0]==1,(text,_evaluate(t,text))
        for text in ['przycisk.Click += (s, e) =>', 'przycisk.Click += (s, e) => ;',
                     'przycisk.Click += (s, s) => {};']:
            assert _evaluate(t,text)[0]<2/3,(text,_evaluate(t,text))
        assert _evaluate(t,t.prompt)[0]<.5
    finally: t.evaluator=orig
