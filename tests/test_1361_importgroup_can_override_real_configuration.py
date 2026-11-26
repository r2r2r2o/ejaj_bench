"""test_1361_importgroup_can_override_real_configuration — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.tasks import get_task
import json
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


def test_importgroup_can_override_real_configuration(tmp_path):
    (tmp_path/'override.props').write_text('<Project><PropertyGroup><Optimize>false</Optimize><DebugType>portable</DebugType></PropertyGroup></Project>')
    xml=get_task('msbuild-config').solution.replace('</Project>', '<ImportGroup><Import Project="override.props" /></ImportGroup></Project>')
    p=tmp_path/'imported.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Release','-getProperty:Optimize,DebugType'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30,check=True)
    props=json.loads(result.stdout)['Properties']
    assert props['Optimize']=='false' and props['DebugType']=='portable'

