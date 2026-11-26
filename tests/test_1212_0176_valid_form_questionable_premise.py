"""test_1212_0176_valid_form_questionable_premise — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0176_valid_form_questionable_premise():
    task = get_task('wnios-falszywa-dychotomia')
    for p in (False, True):
        for q in (False, True):
            assert not ((p or q) and not p and not q)
    answer = ('Wniosek logicznie wynika z podanych przesłanek: P lub Q oraz nie P daje Q '
              '(sylogizm alternatywny). Wątpliwe jest założenie zawarte w pierwszej przesłance: '
              'brak innych sposobów uratowania projektu. Jeśli istnieją inne opcje, jest to '
              'fałszywa dychotomia i przesłanka jest nieuzasadniona; to błąd jej treści, '
              'a nie niepoprawny schemat wnioskowania.')
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5

