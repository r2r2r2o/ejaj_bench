"""test_1271_msbuild_config_reordered_xml — wyodrębnione z tests/test_shard07_additional.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.quality import _evaluate
from localbench.tasks import get_task

def test_msbuild_config_reordered_xml():
    answer = '''<Project><PropertyGroup Condition="'$(Configuration)' == 'Release'"><DebugType>none</DebugType><Optimize>true</Optimize></PropertyGroup><PropertyGroup Condition="'$(Configuration)' == 'Debug'"><Optimize>false</Optimize><DefineConstants>TRACE;DEBUG</DefineConstants></PropertyGroup></Project>'''
    score, detail = _evaluate(get_task('msbuild-config'), answer)
    assert score == 1, detail

