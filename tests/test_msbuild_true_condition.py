"""Wąski przypadek Condition=true w targetach MSBuild."""
import os,shutil,subprocess
from pathlib import Path
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task

@pytest.mark.parametrize('target_cond',['true','True','TRUE'])
@pytest.mark.parametrize('message_cond',['true','True'])
def test_literal_true_target_and_message_conditions_are_accepted(target_cond,message_cond):
    xml=get_task('msbuild-target').solution.replace('Name="WypiszInfo"',f'Name="WypiszInfo" Condition="{target_cond}"').replace('<Message ',f'<Message Condition="{message_cond}" ')
    score,detail=_evaluate(get_task('msbuild-target'),xml)
    assert score==1,detail

@pytest.mark.parametrize('where',['target','dependency'])
def test_true_condition_on_error_is_still_unconditional(where):
    xml=get_task('msbuild-target').solution
    if where=='target':
        xml=xml.replace('<Message ','<Error Condition="true" Text="fatal"/><Message ')
    else:
        xml=xml.replace('AfterTargets="Build"','AfterTargets="Build" DependsOnTargets="Prep"')
        xml=xml.replace('</Project>','<Target Name="Prep"><Error Condition="true" Text="fatal"/></Target></Project>')
    score,detail=_evaluate(get_task('msbuild-target'),xml)
    assert effective_score(score)==0,detail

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
