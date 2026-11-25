"""Wąska walidacja struktury MSBuild i osobni lokalni świadkowie SDK."""
import os
from pathlib import Path
import shutil
import subprocess
import pytest
from localbench.quality import _evaluate
from localbench.scoring import effective_score
from localbench.tasks import get_task

BAD=[
 '<Bogus/>',
 '<Target Name="X" Bogus="1" />',
 '<ItemGroup><Bogus/></ItemGroup>',
 '<PropertyGroup Bogus="1"><Dummy>1</Dummy></PropertyGroup>',
]

def candidate(extra):
 return get_task('msbuild-config').solution.replace('</Project>',extra+'</Project>')

@pytest.mark.parametrize('extra',BAD)
def test_invalid_structure_not_accepted(extra):
 score,detail=_evaluate(get_task('msbuild-config'),candidate(extra))
 assert effective_score(score)==0,detail

@pytest.mark.parametrize('extra',[
 '<PropertyGroup Label="Extra"><Dummy>1</Dummy></PropertyGroup>',
 '<ItemGroup><MyFile Include="abc.txt" /></ItemGroup>',
 '<Target Name="X" BeforeTargets="Build" Label="extra" />',
 '<ProjectExtensions><Custom>data</Custom></ProjectExtensions>',
 '<ProjectExtensions><Target Bogus="allowed-user-xml" /></ProjectExtensions>',
 '<ProjectExtensions><Choose/><Import Project="not-an-msbuild-import"/></ProjectExtensions>',
])
def test_known_well_formed_extras_accepted(extra):
 score,detail=_evaluate(get_task('msbuild-config'),candidate(extra))
 assert score==1,detail

@pytest.mark.parametrize('mutate',[
 lambda s:s.replace('<Project ', '<project ').replace('</Project>','</project>'),
 lambda s:s.replace('PropertyGroup','propertygroup'),
])
def test_structural_element_names_are_case_sensitive(mutate):
 xml=mutate(get_task('msbuild-config').solution)
 score,detail=_evaluate(get_task('msbuild-config'),xml)
 assert effective_score(score)==0,detail


def test_property_names_remain_case_insensitive():
 xml=get_task('msbuild-config').solution.replace('<Optimize>', '<optimize>').replace('</Optimize>','</optimize>')
 score,detail=_evaluate(get_task('msbuild-config'),xml)
 assert score==1,detail

@pytest.mark.parametrize('mutate',[
 lambda s:s.replace('<Project', '<project').replace('</Project>','</project>'),
 lambda s:s.replace('<Target','<target').replace('</Target>','</target>'),
])
def test_target_structural_element_names_are_case_sensitive(mutate):
 xml=mutate(get_task('msbuild-target').solution)
 score,detail=_evaluate(get_task('msbuild-target'),xml)
 assert effective_score(score)==0,detail


def test_target_message_task_name_can_be_lowercase():
 xml=get_task('msbuild-target').solution.replace('<Message','<message')
 score,detail=_evaluate(get_task('msbuild-target'),xml)
 assert score==1,detail

@pytest.mark.parametrize('mutate',[
 lambda s:s.replace('</Project>','<Bogus/></Project>'),
 lambda s:s.replace('Name="WypiszInfo"','Name="WypiszInfo" Bogus="1"'),
])
def test_target_rejects_invalid_project_or_target_attributes(mutate):
 xml=mutate(get_task('msbuild-target').solution)
 score,detail=_evaluate(get_task('msbuild-target'),xml)
 assert effective_score(score)==0,detail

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
