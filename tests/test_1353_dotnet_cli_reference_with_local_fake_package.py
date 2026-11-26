"""test_1353_dotnet_cli_reference_with_local_fake_package — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.tasks import get_task
import pytest
import subprocess
import zipfile
import shutil
import os

DOTNET = shutil.which('dotnet') or '/home/user/.cache/dotnet/dotnet'


pytestmark = pytest.mark.skipif(not Path(DOTNET).is_file(), reason='brak lokalnego SDK dotnet')


def env(tmp_path):
    return {**os.environ, 'DOTNET_CLI_TELEMETRY_OPTOUT':'1', 'DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1',
            'DOTNET_NOLOGO':'1', 'DOTNET_CLI_HOME':str(tmp_path), 'NUGET_PACKAGES':str(tmp_path/'packages'),
            'PATH':str(Path(DOTNET).parent)+os.pathsep+os.environ.get('PATH','')}


def test_dotnet_cli_reference_with_local_fake_package(tmp_path):
    feed=tmp_path/'feed';feed.mkdir()
    package=feed/'Newtonsoft.Json.13.0.3.nupkg'
    with zipfile.ZipFile(package,'w') as z:
        z.writestr('Newtonsoft.Json.nuspec','''<?xml version="1.0"?><package><metadata><id>Newtonsoft.Json</id><version>13.0.3</version><authors>Fixture</authors><description>Local offline test only; not real package</description></metadata></package>''')
        z.writestr('lib/netstandard2.0/_._','')
    (tmp_path/'NuGet.Config').write_text(f'<configuration><packageSources><clear/><add key="fixture" value="{feed}" /></packageSources></configuration>')
    commands=get_task('msbuild-dotnet-cli').solution.splitlines()
    assert len(commands)==4
    for command in commands:
        result=subprocess.run(['bash','-c',command],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=60)
        assert result.returncode==0,(command,result.stdout,result.stderr)
    csproj=(tmp_path/'app'/'app.csproj').read_text()
    assert 'Newtonsoft.Json' in csproj and '13.0.3' in csproj
    assert (tmp_path/'app'/'bin'/'Release').is_dir()

