"""test_1596_on_error_and_try_in_one_method_is_compile_error — wyodrębnione z tests/test_shard08_vb_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import pytest
import shutil
import os
import subprocess

DOTNET=shutil.which('dotnet') or '/home/user/.cache/dotnet/dotnet'


pytestmark=pytest.mark.skipif(not Path(DOTNET).is_file(),reason='brak lokalnego SDK dotnet')


PROJECT='''<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><OutputType>Exe</OutputType><TargetFramework>net10.0</TargetFramework><OptionStrict>On</OptionStrict><OptionInfer>On</OptionInfer><RootNamespace>Shard08</RootNamespace></PropertyGroup></Project>'''


def build(tmp_path,code):
 (tmp_path/'witness.vbproj').write_text(PROJECT)
 (tmp_path/'Program.vb').write_text(code)
 env={**os.environ,'DOTNET_CLI_TELEMETRY_OPTOUT':'1','DOTNET_NOLOGO':'1',
      'DOTNET_SKIP_FIRST_TIME_EXPERIENCE':'1','DOTNET_CLI_HOME':str(tmp_path),
      'TMPDIR':str(tmp_path), 'TMP':str(tmp_path), 'TEMP':str(tmp_path)}
 return subprocess.run([DOTNET,'build','witness.vbproj','-v:q','-p:RestoreIgnoreFailedSources=true'],cwd=tmp_path,env=env,text=True,capture_output=True,timeout=90),env


def test_on_error_and_try_in_one_method_is_compile_error(tmp_path):
 code='''Module Program
 Sub Main()
  On Error Resume Next
  Try
   Throw New System.Exception()
  Catch ex As System.Exception
  End Try
 End Sub
End Module
'''
 p,_=build(tmp_path,code)
 assert p.returncode!=0 and 'BC30544' in p.stdout+p.stderr

