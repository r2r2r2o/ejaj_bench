"""test_1220_0198_no_universal_first_match_wins — wyodrębnione z tests/test_review_regressions.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import json
from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_0198_no_universal_first_match_wins():
    import json
    from pathlib import Path
    task = get_task('wniosk-u-kolejnosc-regul')
    old = json.loads((Path(__file__).parent / 'shard04_reference_cases.json').read_text())[task.key]
    answer = ('Z samego opisu nie wynika, jaki silnik ani jaka strategia rozstrzyga konflikt. '
              'Reguły, których warunki są spełnione, mogą trafić do agendy; jej polityka ustala '
              'kolejność wykonania. W zależności od semantyki może zostać wybrana jedna reguła '
              'albo wykonanych kilka, a późniejszy zapis może nadpisać wcześniejszy wniosek. '
              'Nie wolno zakładać zwycięstwa reguły napotkanej najwcześniej. Trzeba ustalić '
              'semantykę silnika, nadać jawne priorytety i pierwszeństwo wyjątków lub uzgodnić '
              'sposób łączenia wyników. Dla przewidywalności zapewnij deterministyczny porządek '
              'przy remisach, stały zestaw faktów i wersję reguł oraz testy regresyjne.')
    def execute(order):
        result = None
        for rule in order:
            result = {'allow': True, 'deny': False}[rule]
        return result
    assert execute(['allow', 'deny']) is False
    assert execute(['deny', 'allow']) is True
    assert _evaluate(task, answer)[0] == 1
    assert _evaluate(task, task.solution)[0] == 1
    assert _evaluate(task, task.prompt)[0] < .5
    assert _evaluate(task, old)[0] < 2/3

