"""test_1358_unconditional_error_before_message_stops_real_target — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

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


def test_unconditional_error_before_message_stops_real_target(tmp_path):
    xml=get_task('msbuild-target').solution.replace('<Message','<Error Text="FATAL_BEFORE_MESSAGE" /><Message').replace('</Project>','<Target Name="Build" /></Project>')
    p=tmp_path/'bad-target.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-target:Build','-p:Configuration=Release','-v:minimal'],
                          cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0 and 'FATAL_BEFORE_MESSAGE' in result.stdout+result.stderr
    assert 'Konfiguracja: Release' not in result.stdout+result.stderr

