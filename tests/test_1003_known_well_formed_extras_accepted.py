"""test_1003_known_well_formed_extras_accepted — wyodrębnione z tests/test_msbuild_structure_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task
import pytest

def candidate(extra):
 return get_task('msbuild-config').solution.replace('</Project>',extra+'</Project>')


@pytest.mark.parametrize('extra',[
 '<PropertyGroup Label="Extra"><Dummy>1</Dummy></PropertyGroup>',
 '<ItemGroup><MyFile Include="abc.txt" /></ItemGroup>',
 '<Target Name="X" BeforeTargets="Build" Label="extra" />',
 '<ProjectExtensions><Custom>data</Custom></ProjectExtensions>',
 '<ProjectExtensions><Target Bogus="allowed-user-xml" /></ProjectExtensions>',
 '<ProjectExtensions><Choose/><Import Project="not-an-msbuild-import"/></ProjectExtensions>',
])
def test_known_well_formed_extras_accepted(extra):
 score,detail=_evaluate(get_task('msbuild-config'),candidate(extra))
 assert score==1,detail

