"""Zaufane referencje MSBuild w lokalnym SDK; bez sieci i bez kodu kandydata."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import zipfile

import pytest
from localbench.tasks import get_task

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


def test_target_real_aftertargets(tmp_path):
    xml=get_task('msbuild-target').solution.replace('</Project>','<Target Name="Build" /></Project>')
    p=tmp_path/'target.proj'; p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-target:Build','-p:Configuration=Release','-v:minimal'],
                          cwd=tmp_path, env=env(tmp_path), text=True, capture_output=True, timeout=30, check=True)
    assert 'Konfiguracja: Release' in result.stdout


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


def _package(feed, name, version, dependencies=''):
    with zipfile.ZipFile(feed/f'{name}.{version}.nupkg','w') as z:
        z.writestr(f'{name}.nuspec',f'''<?xml version="1.0"?><package><metadata><id>{name}</id><version>{version}</version><authors>Fixture</authors><description>Offline test</description>{dependencies}</metadata></package>''')
        z.writestr('lib/netstandard2.0/_._','')


def test_nuget_direct_dependency_wins_and_warns_offline(tmp_path):
    feed=tmp_path/'feed';feed.mkdir()
    _package(feed,'FixtureB','1.0.0');_package(feed,'FixtureB','2.0.0')
    _package(feed,'FixtureA','1.0.0','<dependencies><group targetFramework="netstandard2.0"><dependency id="FixtureB" version="[2.0.0,)" /></group></dependencies>')
    (tmp_path/'NuGet.Config').write_text(f'<configuration><packageSources><clear/><add key="fixture" value="{feed}" /></packageSources></configuration>')
    (tmp_path/'Demo.csproj').write_text('''<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net10.0</TargetFramework></PropertyGroup><ItemGroup><PackageReference Include="FixtureA" Version="1.0.0" /><PackageReference Include="FixtureB" Version="1.0.0" /></ItemGroup></Project>''')
    args=[DOTNET,'restore','Demo.csproj','--configfile',str(tmp_path/'NuGet.Config')]
    first=subprocess.run(args,cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=60)
    assert 'NU1605' in first.stdout+first.stderr,(first.returncode,first.stdout,first.stderr)
    second=subprocess.run(args+['-p:NoWarn=NU1605'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=60)
    assert second.returncode==0,(second.stdout,second.stderr)
    assets=json.loads((tmp_path/'obj'/'project.assets.json').read_text())
    assert 'FixtureB/1.0.0' in assets['libraries'] and 'FixtureB/2.0.0' not in assets['libraries']


def test_target_condition_false_suppresses_real_message(tmp_path):
    xml='''<Project><Target Name="WypiszInfo" AfterTargets="Build" Condition="'x' == 'y'"><Message Importance="high" Text="Konfiguracja: $(Configuration)" /></Target><Target Name="Build" /></Project>'''
    p=tmp_path/'target-dead.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-target:Build','-p:Configuration=Release','-v:minimal'],
                          cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30,check=True)
    assert 'Konfiguracja: Release' not in result.stdout


def test_build_output_option_does_not_select_project(tmp_path):
    (tmp_path/'app').mkdir()
    (tmp_path/'app'/'app.csproj').write_text('<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net10.0</TargetFramework></PropertyGroup></Project>')
    result=subprocess.run([DOTNET,'build','-o','app','-c','Release'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0 and 'MSB1003' in (result.stdout+result.stderr)


def test_choose_override_changes_real_msbuild_property(tmp_path):
    source=get_task('msbuild-config').solution.replace('</Project>', '''<Choose><When Condition="'$(Configuration)' == 'Release'"><PropertyGroup><DebugType>portable</DebugType></PropertyGroup></When></Choose></Project>''')
    p=tmp_path/'choose.proj';p.write_text(source)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Release','-getProperty:DebugType'],
                          cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30,check=True)
    assert result.stdout.strip()=='portable'


def test_unconditional_error_before_message_stops_real_target(tmp_path):
    xml=get_task('msbuild-target').solution.replace('<Message','<Error Text="FATAL_BEFORE_MESSAGE" /><Message').replace('</Project>','<Target Name="Build" /></Project>')
    p=tmp_path/'bad-target.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-target:Build','-p:Configuration=Release','-v:minimal'],
                          cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0 and 'FATAL_BEFORE_MESSAGE' in result.stdout+result.stderr
    assert 'Konfiguracja: Release' not in result.stdout+result.stderr


def test_target_nested_in_item_group_is_rejected_by_real_msbuild(tmp_path):
    xml=get_task('msbuild-target').solution.replace('<Project>','<Project><ItemGroup>').replace('</Project>','</ItemGroup><Target Name="Build" /></Project>')
    p=tmp_path/'nested.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-target:Build'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0, result.stdout+result.stderr


def test_missing_target_dependency_prevents_real_message(tmp_path):
    xml=get_task('msbuild-target').solution.replace('AfterTargets="Build"','AfterTargets="Build" DependsOnTargets="NoSuchTarget"').replace('</Project>','<Target Name="Build" /></Project>')
    p=tmp_path/'missing.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-target:Build','-p:Configuration=Release'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0 and 'NoSuchTarget' in result.stdout+result.stderr
    assert 'Konfiguracja: Release' not in result.stdout+result.stderr


def test_importgroup_can_override_real_configuration(tmp_path):
    (tmp_path/'override.props').write_text('<Project><PropertyGroup><Optimize>false</Optimize><DebugType>portable</DebugType></PropertyGroup></Project>')
    xml=get_task('msbuild-config').solution.replace('</Project>', '<ImportGroup><Import Project="override.props" /></ImportGroup></Project>')
    p=tmp_path/'imported.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Release','-getProperty:Optimize,DebugType'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30,check=True)
    props=json.loads(result.stdout)['Properties']
    assert props['Optimize']=='false' and props['DebugType']=='portable'


def test_reversed_and_inverse_config_conditions_real_msbuild(tmp_path):
    source=get_task('msbuild-config').solution
    variants=[source.replace("'$(Configuration)' == 'Debug'", "'Debug' == '$(Configuration)'").replace("'$(Configuration)' == 'Release'", "'Release' == '$(Configuration)'"),
              source.replace("'$(Configuration)' == 'Debug'", "'$(Configuration)' != 'Release'").replace("'$(Configuration)' == 'Release'", "'$(Configuration)' != 'Debug'")]
    for i,xml in enumerate(variants):
        p=tmp_path/f'variant-{i}.proj';p.write_text(xml)
        for config,expected in [('Debug','false'),('Release','true')]:
            result=subprocess.run([DOTNET,'msbuild',str(p),f'-p:Configuration={config}','-getProperty:Optimize'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30,check=True)
            assert result.stdout.strip()==expected


def test_mismatched_config_condition_quotes_real_msbuild_error(tmp_path):
    xml=get_task('msbuild-config').solution.replace("'$(Configuration)' == 'Debug'", "'$(Configuration)&quot; == 'Debug'")
    p=tmp_path/'bad-quotes.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Debug','-getProperty:Optimize'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode!=0 and 'error' in (result.stdout+result.stderr).lower()


@pytest.mark.parametrize('invalid',[
 '<Choose/>',
 '<Choose><Otherwise/></Choose>',
 '<Choose><Otherwise/><Otherwise/></Choose>',
 '<Choose><Otherwise/><When Condition="\'$(Configuration)\' == \'Debug\'"/></Choose>',
])
def test_bad_choose_rejected_by_real_msbuild(tmp_path,invalid):
    xml=get_task('msbuild-config').solution.replace('</Project>',invalid+'</Project>')
    p=tmp_path/'bad-choose.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Debug','-getProperty:Optimize'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0, result.stdout+result.stderr


def test_bad_nested_choose_in_unreachable_branch_real_msbuild(tmp_path):
    extra='''<Choose><When Condition="'$(Configuration)' == 'Debug'"/><When Condition="'$(Configuration)' == 'Debug'"><Choose/></When></Choose>'''
    xml=get_task('msbuild-config').solution.replace('</Project>',extra+'</Project>')
    p=tmp_path/'nested-invalid.proj';p.write_text(xml)
    result=subprocess.run([DOTNET,'msbuild',str(p),'-p:Configuration=Debug','-getProperty:Optimize'],cwd=tmp_path,env=env(tmp_path),capture_output=True,text=True,timeout=30)
    assert result.returncode != 0, result.stdout+result.stderr
