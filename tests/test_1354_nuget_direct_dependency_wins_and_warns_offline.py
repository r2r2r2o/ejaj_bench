"""test_1354_nuget_direct_dependency_wins_and_warns_offline — wyodrębnione z tests/test_shard07_msbuild_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import json
import pytest
import subprocess
import shutil
import zipfile
import os

DOTNET = shutil.which('dotnet') or '/home/user/.cache/dotnet/dotnet'


pytestmark = pytest.mark.skipif(not Path(DOTNET).is_file(), reason='brak lokalnego SDK dotnet')


def env(tmp_path):
    return {**os.environ, 'DOTNET_CLI_TELEMETRY_OPTOUT':'1', 'DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1',
            'DOTNET_NOLOGO':'1', 'DOTNET_CLI_HOME':str(tmp_path), 'NUGET_PACKAGES':str(tmp_path/'packages'),
            'PATH':str(Path(DOTNET).parent)+os.pathsep+os.environ.get('PATH','')}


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

