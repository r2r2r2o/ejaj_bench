"""test_1009_invalid_structure_independently_rejected_by_sdk — wyodrębnione z tests/test_msbuild_structure_integrated.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import os
import pytest
import subprocess
import shutil
from localbench.tasks import get_task

BAD=[
 '<Bogus/>',
 '<Target Name="X" Bogus="1" />',
 '<ItemGroup><Bogus/></ItemGroup>',
 '<PropertyGroup Bogus="1"><Dummy>1</Dummy></PropertyGroup>',
]


def candidate(extra):
 return get_task('msbuild-config').solution.replace('</Project>',extra+'</Project>')


DOTNET=shutil.which('dotnet') or '/home/user/.cache/dotnet/dotnet'


@pytest.mark.skipif(not Path(DOTNET).is_file(),reason='brak SDK dotnet')
@pytest.mark.parametrize('extra',BAD)
def test_invalid_structure_independently_rejected_by_sdk(tmp_path,extra):
 p=tmp_path/'test.proj';p.write_text(candidate(extra))
 env={**os.environ,'DOTNET_CLI_TELEMETRY_OPTOUT':'1','DOTNET_NOLOGO':'1',
      'DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1','DOTNET_CLI_HOME':str(tmp_path)}
 result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Debug','-getProperty:Optimize'],
                       env=env,text=True,capture_output=True,timeout=20)
 assert result.returncode!=0,(result.stdout,result.stderr)
 assert 'error MSB' in (result.stdout+result.stderr)

