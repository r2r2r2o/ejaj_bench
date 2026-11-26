"""test_1357_choose_override_changes_real_msbuild_property — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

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


def test_choose_override_changes_real_msbuild_property(tmp_path):
    source=get_task('msbuild-config').solution.replace('</Project>', '''<Choose><When Condition="'$(Configuration)' == 'Release'"><PropertyGroup><DebugType>portable</DebugType></PropertyGroup></When></Choose></Project>''')
    p=tmp_path/'choose.proj';p.write_text(source)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Release','-getProperty:DebugType'],
                          cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30,check=True)
    assert result.stdout.strip()=='portable'

