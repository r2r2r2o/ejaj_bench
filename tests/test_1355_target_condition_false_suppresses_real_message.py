"""test_1355_target_condition_false_suppresses_real_message — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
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


def test_target_condition_false_suppresses_real_message(tmp_path):
    xml='''<Project><Target Name="WypiszInfo" AfterTargets="Build" Condition="'x' == 'y'"><Message Importance="high" Text="Konfiguracja: $(Configuration)" /></Target><Target Name="Build" /></Project>'''
    p=tmp_path/'target-dead.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-target:Build','-p:Configuration=Release','-v:minimal'],
                          cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30,check=True)
    assert 'Konfiguracja: Release' not in result.stdout

