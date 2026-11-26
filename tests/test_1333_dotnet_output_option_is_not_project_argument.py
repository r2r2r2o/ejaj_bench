"""test_1333_dotnet_output_option_is_not_project_argument — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.tasks import get_task
from localbench.quality import _evaluate

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_dotnet_output_option_is_not_project_argument():
    t=get_task('msbuild-dotnet-cli')
    bad=t.solution.replace('dotnet build app -c Release','dotnet build -o app -c Release').replace('dotnet test app','dotnet test --output app')
    assert score(t.key,bad) < PASS_THRESHOLD
    good=t.solution.replace('dotnet build app -c Release','dotnet build --configuration Release app')
    assert score(t.key,good)==1

