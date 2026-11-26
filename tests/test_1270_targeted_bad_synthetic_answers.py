"""test_1270_targeted_bad_synthetic_answers — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

@pytest.mark.parametrize('key,answer', [
 ('linux-potok', "awk '{print $1}' access.log | sort | uniq -c | sort -nr | head -5"),
 ('linux-grep-rygory', 'grep -i -B 2 ERROR app.log'),
 ('linux-grep-c', "grep -c ERROR app.log # ^ = początek linii"),
 ('linux-awk-sum', '''awk -F';' 'NR>1{s+=$2} END{printf "SUMA: %.2f\\n",s}' sales.csv'''),
 ('linux-systemd', '[Service]\nExecStart=/bin/false\nUser=root\nRestart=always\nMemoryMax=2M'),
 ('msbuild-target', '<Target Name="Inny" BeforeTargets="Build"><Message Importance="low" Text="$(Configuration)" /></Target>'),
 ('msbuild-dotnet-cli', 'dotnet new console -o app\ndotnet add app package Other --version 9\ndotnet build app -c Debug\ndotnet test app'),
])
def test_targeted_bad_synthetic_answers(key, answer):
    score, detail = _evaluate(get_task(key), answer)
    assert score < 1, detail

