"""test_1012_literal_true_is_executed_by_sdk — wyodrębnione z tests/test_msbuild_true_condition.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
from localbench.tasks import get_task
import os
import pytest
import subprocess
import shutil

DOTNET=shutil.which('dotnet') or '/home/user/.cache/dotnet/dotnet'


@pytest.mark.skipif(not Path(DOTNET).is_file(),reason='brak SDK dotnet')
@pytest.mark.parametrize('config',['Debug','Release'])
def test_literal_true_is_executed_by_sdk(tmp_path,config):
    xml=get_task('msbuild-target').solution.replace('Name="WypiszInfo"','Name="WypiszInfo" Condition="true"').replace('<Message ','<Message Condition="true" ')
    xml=xml.replace('</Project>','<Target Name="Build"/></Project>')
    project=tmp_path/'demo.proj';project.write_text(xml)
    env={**os.environ,'DOTNET_CLI_TELEMETRY_OPTOUT':'1','DOTNET_NOLOGO':'1','DOTNET_CLI_HOME':str(tmp_path)}
    p=subprocess.run([DOTNET,'msbuild',str(project),'-target:Build',f'-p:Configuration={config}','-v:minimal'],env=env,text=True,capture_output=True,timeout=20)
    assert p.returncode==0,(p.stdout,p.stderr)
    assert f'Konfiguracja: {config}' in p.stdout

