"""test_1592_inference_generic_value_and_dispose_exception — wyodrębnione z tests/test_shard08_vb_runtime.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""

import copy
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


def test_inference_generic_value_and_dispose_exception(tmp_path):
 code='''Option Strict On
Option Infer On
Imports System
Imports System.Collections.Generic
Structure S
 Public Value As Integer
End Structure
Class Broken
 Implements IDisposable
 Public Sub Dispose() Implements IDisposable.Dispose
  Throw New InvalidOperationException("dispose")
 End Sub
End Class
Module Program
 Sub Main()
  Dim x = 42
  Console.WriteLine("type=" & x.GetType().FullName)
  Dim xs As New List(Of S) From {New S With {.Value=7}}
  Dim copy = xs(0)
  copy.Value = 9
  Console.WriteLine("list=" & xs(0).Value.ToString())
  Try
   Using b As New Broken()
    Throw New Exception("body")
   End Using
  Catch ex As Exception
   Console.WriteLine("caught=" & ex.Message)
  End Try
 End Sub
End Module
'''
 p,env=build(tmp_path,code)
 assert p.returncode==0,p.stdout+p.stderr
 r=subprocess.run([DOTNET,'run','--no-build','--project','witness.vbproj'],cwd=tmp_path,env=env,text=True,capture_output=True,timeout=30)
 assert r.returncode==0,r.stdout+r.stderr
 assert r.stdout.splitlines()==['type=System.Int32','list=7','caught=dispose']

