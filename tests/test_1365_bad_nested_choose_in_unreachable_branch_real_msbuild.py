"""test_1365_bad_nested_choose_in_unreachable_branch_real_msbuild — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.tasks import get_task
import pytest
import subprocess
import shutil
import os

DOTNET = shutil.which('dotnet') or '/home/user/.cache/dotnet/dotnet'


pytestmark = pytest.mark.skipif(not Path(DOTNET).is_file(), reason='brak lokalnego SDK dotnet')


def env(tmp_path):
    return {**os.environ, 'DOTNET_CLI_TELEMETRY_OPTOUT':'1', 'DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1',
            'DOTNET_NOLOGO':'1', 'DOTNET_CLI_HOME':str(tmp_path), 'NUGET_PACKAGES':str(tmp_path/'packages'),
            'PATH':str(Path(DOTNET).parent)+os.pathsep+os.environ.get('PATH','')}


def test_bad_nested_choose_in_unreachable_branch_real_msbuild(tmp_path):
    extra='''<Choose><When Condition="'$(Configuration)' == 'Debug'"/><When Condition="'$(Configuration)' == 'Debug'"><Choose/></When></Choose>'''
    xml=get_task('msbuild-config').solution.replace('</Project>',extra+'</Project>')
    p=tmp_path/'nested-invalid.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Debug','-getProperty:Optimize'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0, result.stdout+result.stderr

