"""test_1340_msbuild_choose_respects_order_and_overrides — wyodrębnione z tests/test_shard07_followup.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from localbench.tasks import get_task
from localbench.quality import _evaluate

def score(key, answer):
    return _evaluate(get_task(key), answer)[0]


def test_msbuild_choose_respects_order_and_overrides():
    good='''<Project><Choose><When Condition="'$(Configuration)' == 'Debug'"><PropertyGroup><DefineConstants>TRACE;DEBUG</DefineConstants><Optimize>false</Optimize></PropertyGroup></When><Otherwise><PropertyGroup><Optimize>true</Optimize><DebugType>none</DebugType></PropertyGroup></Otherwise></Choose></Project>'''
    assert score('msbuild-config',good)==1
    base=get_task('msbuild-config').solution
    bad=base.replace('</Project>', '''<Choose><When Condition="'$(Configuration)' == 'Release'"><PropertyGroup><DebugType>portable</DebugType></PropertyGroup></When></Choose></Project>''')
    assert score('msbuild-config',bad)<1

