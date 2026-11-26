"""test_1002_invalid_structure_not_accepted — wyodrębnione z tests/test_msbuild_structure_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.scoring import PASS_THRESHOLD
from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

BAD=[
 '<Bogus/>',
 '<Target Name="X" Bogus="1" />',
 '<ItemGroup><Bogus/></ItemGroup>',
 '<PropertyGroup Bogus="1"><Dummy>1</Dummy></PropertyGroup>',
]


def candidate(extra):
 return get_task('msbuild-config').solution.replace('</Project>',extra+'</Project>')


@pytest.mark.parametrize('extra',BAD)
def test_invalid_structure_not_accepted(extra):
 score,detail=_evaluate(get_task('msbuild-config'),candidate(extra))
 assert score < PASS_THRESHOLD, detail

