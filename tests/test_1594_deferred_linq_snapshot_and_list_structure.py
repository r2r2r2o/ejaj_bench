"""test_1594_deferred_linq_snapshot_and_list_structure — wyodrębnione z tests/test_shard08_vb_runtime.py (podział P5: jeden test = jeden plik).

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


def test_deferred_linq_snapshot_and_list_structure(tmp_path):
 code='''Option Strict On
Imports System
Imports System.Collections.Generic
Imports System.Linq
Module Program
 Sub Main()
  Dim xs As New List(Of Integer) From {1, 2, 3}
  Dim query = xs.Where(Function(n) n > 1)
  Dim snapshot = query.ToList()
  xs.Add(4)
  Console.WriteLine("deferred=" & String.Join(",",query))
  Console.WriteLine("snapshot=" & String.Join(",",snapshot))
 End Sub
End Module
'''
 p,env=build(tmp_path,code);assert p.returncode==0,p.stdout+p.stderr
 r=subprocess.run([DOTNET,'run','--no-build','--project','witness.vbproj'],cwd=tmp_path,env=env,text=True,capture_output=True,timeout=30)
 assert r.returncode==0,r.stdout+r.stderr
 assert r.stdout.splitlines()==['deferred=2,3,4','snapshot=2,3']

