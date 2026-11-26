"""test_1356_build_output_option_does_not_select_project — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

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


def test_build_output_option_does_not_select_project(tmp_path):
    (tmp_path/'app').mkdir()
    (tmp_path/'app'/'app.csproj').write_text('<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net10.0</TargetFramework></PropertyGroup></Project>')
    result=subprocess.run([DOTNET,'build','-o','app','-c','Release'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0 and 'MSB1003' in (result.stdout+result.stderr)

