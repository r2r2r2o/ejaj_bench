"""test_1593_narrowing_depends_on_actual_string — wyodrębnione z tests/test_shard08_vb_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

from pathlib import Path
import pytest
import subprocess
import shutil
import os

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


def test_narrowing_depends_on_actual_string(tmp_path):
 code='''Option Strict Off
Imports System
Module Program
 Sub Main()
  For Each x As Object In New Object() {"42", "0", "abc"}
   Try
    Dim n As Integer = x
    Console.WriteLine("value=" & n.ToString())
   Catch ex As Exception
    Console.WriteLine("type=" & ex.GetType().Name)
   End Try
  Next
 End Sub
End Module
'''
 p,env=build(tmp_path,code);assert p.returncode==0,p.stdout+p.stderr
 r=subprocess.run([DOTNET,'run','--no-build','--project','witness.vbproj'],cwd=tmp_path,env=env,text=True,capture_output=True,timeout=30)
 assert r.returncode==0,r.stdout+r.stderr
 assert r.stdout.splitlines()==['value=42','value=0','type=InvalidCastException']

