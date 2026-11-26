"""test_1048_0014_prompt_example_executes — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task

def test_0014_prompt_example_executes():
    task = get_task('prog-h-usuwanie-z-listy-w-petli')
    def example(xs):
        for x in xs:
            if x % 2 == 0:
                xs.remove(x)
        return xs
    assert example([2, 4, 6]) == [4]
    assert '[2, 4, 6]` wynik to `[4]' in task.prompt
    assert 'wynikiem jest [4]' in task.solution

