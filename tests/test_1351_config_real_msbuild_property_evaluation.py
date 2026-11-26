"""test_1351_config_real_msbuild_property_evaluation — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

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


def test_config_real_msbuild_property_evaluation(tmp_path):
    p=tmp_path/'config.proj'
    p.write_text(get_task('msbuild-config').solution)
    for configuration, expected in [('Debug',('DEBUG','false')),('Release',('','true'))]:
        result=subprocess.run([DOTNET,'msbuild',str(p),f'-p:Configuration={configuration}',
                               '-getProperty:DefineConstants,Optimize,DebugType'],
                              cwd=tmp_path, env=env(tmp_path), text=True, capture_output=True, timeout=30, check=True)
        props=json.loads(result.stdout)['Properties']
        assert props['DefineConstants']==expected[0]
        assert props['Optimize']==expected[1]
        if configuration=='Release': assert props['DebugType']=='none'

