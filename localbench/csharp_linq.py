"""Opcjonalne wykonawcze testy zadania cs-linq; wymagają .NET SDK.

Werdykt jest oparty na przykładach, nie stanowi ochrony przed świadomą
manipulacją procesem ani dowodu poprawności dla wszystkich wejść.
"""
from __future__ import annotations

import os
import glob
import json
import re
import shutil
import subprocess
import tempfile

from .isolated_worker import WorkerUnavailable
from .sandbox import _clean_env, _stamp_policy, require_host_isolation, worker_run


_HARNESS = r'''
using System;
using System.Linq;
using System.Reflection;
using System.Reflection.Emit;
using System.Collections.Generic;
public class Candidate {
__METHOD__
}
public static class Harness {
    // Czy IL samej metody odwołuje się do operatora Enumerable/Queryable?
    // To nie jest pełna analiza przepływu przez funkcje pomocnicze.
    private static bool UsesLinq(MethodInfo method) {
        var body = method.GetMethodBody();
        if (body == null) return false;
        var bytes = body.GetILAsByteArray();
        var codes = new Dictionary<ushort, OpCode>();
        foreach (var field in typeof(OpCodes).GetFields(BindingFlags.Public | BindingFlags.Static)) {
            var op = (OpCode)field.GetValue(null);
            codes[unchecked((ushort)op.Value)] = op;
        }
        int pos = 0;
        while (pos < bytes.Length) {
            ushort key = bytes[pos++];
            if (key == 0xfe) { if (pos >= bytes.Length) return false; key = (ushort)(0xfe00 | bytes[pos++]); }
            if (!codes.TryGetValue(key, out var op)) return false;
            int size;
            switch (op.OperandType) {
                case OperandType.InlineNone: size = 0; break;
                case OperandType.ShortInlineBrTarget: case OperandType.ShortInlineI: case OperandType.ShortInlineVar: size = 1; break;
                case OperandType.InlineVar: size = 2; break;
                case OperandType.InlineI8: case OperandType.InlineR: size = 8; break;
                case OperandType.InlineSwitch:
                    if (pos + 4 > bytes.Length) return false;
                    int count = BitConverter.ToInt32(bytes, pos);
                    if (count < 0 || count > (bytes.Length - pos - 4) / 4) return false;
                    size = 4 + count * 4; break;
                default: size = 4; break;
            }
            if (pos + size > bytes.Length) return false;
            if ((op == OpCodes.Call || op == OpCodes.Callvirt) && op.OperandType == OperandType.InlineMethod) {
                try {
                    var called = method.Module.ResolveMethod(BitConverter.ToInt32(bytes, pos));
                    if (called.DeclaringType == typeof(Enumerable) || called.DeclaringType == typeof(Queryable)) return true;
                } catch (ArgumentException) { }
            }
            pos += size;
        }
        return false;
    }
    public static int Main() {
        var method = typeof(Candidate).GetMethod("AverageEven", BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Static | BindingFlags.Instance, null, new[] { typeof(int[]) }, null);
        if (method == null || method.ReturnType != typeof(double) || !UsesLinq(method)) return 1;
        var instance = method.IsStatic ? null : new Candidate();
        int[][] values = { new int[]{}, new int[]{1,3,5}, new int[]{1,2,3,4},
            new int[]{-5,-4,-2,1,2}, new int[]{2,2,4}, new int[]{0},
            new int[]{int.MaxValue, int.MinValue, 2} };
        double[] want = { 0, 0, 3, -4.0/3.0, 8.0/3.0, 0, -1073741823 };
        for (int i = 0; i < values.Length; i++) {
            var result = (double)method.Invoke(instance, new object[]{values[i]});
            if (double.IsNaN(result) || double.IsInfinity(result) || Math.Abs(result - want[i]) > 1e-9) return 2;
        }
        Console.WriteLine("LINQ_CASES_OK");
        return 0;
    }
}
'''


def run_linq_cases(code: str, timeout_s: int = 120) -> dict:
    """Kompiluje metodę i uruchamia siedem przypadków we współdzielonym workerze."""
    refused = require_host_isolation()
    if refused:
        return refused
    dotnet = shutil.which("dotnet")
    if not dotnet:
        return {"passed": False, "blocked": True, "output": "brak .NET SDK w PATH"}
    dotnet = os.path.realpath(dotnet)
    root = os.path.dirname(dotnet)
    def versions(path):
        return sorted((p for p in glob.glob(path) if re.fullmatch(r"\d+\.\d+\.\d+", os.path.basename(p))),
                      key=lambda p: tuple(int(x) for x in os.path.basename(p).split('.')), reverse=True)
    sdks = versions(os.path.join(root, 'sdk', '*'))
    refs = versions(os.path.join(root, 'packs', 'Microsoft.NETCore.App.Ref', '*'))
    if not sdks or not refs:
        return {"passed": False, "blocked": True, "output": "brak pełnego .NET SDK lub pakietów referencyjnych"}
    major = os.path.basename(refs[0]).split('.')[0]
    refdir = os.path.join(refs[0], 'ref', f'net{major}.0')
    csc = os.path.join(sdks[0], 'Roslyn', 'bincore', 'csc.dll')
    references = sorted(glob.glob(os.path.join(refdir, '*.dll')))
    if not os.path.isfile(csc) or not references:
        return {"passed": False, "blocked": True, "output": "brak kompilatora Roslyn lub plików referencyjnych"}
    # Użytkownik może podać importy; są podnoszone poza klasę opakowującą.
    imports = re.findall(r'(?m)^\s*using\s+[\w.]+\s*;\s*$', code)
    method = re.sub(r'(?m)^\s*using\s+[\w.]+\s*;\s*$', '', code)
    source = '\n'.join(imports) + '\n' + _HARNESS.replace('__METHOD__', method)
    with tempfile.TemporaryDirectory(prefix="lb-csharp-linq-") as tmp:
        with open(os.path.join(tmp, "Harness.cs"), "w", encoding="utf-8") as fh:
            fh.write(source)
        with open(os.path.join(tmp, "Harness.runtimeconfig.json"), "w", encoding="utf-8") as fh:
            json.dump({"runtimeOptions": {"tfm": f"net{major}.0", "framework": {
                "name": "Microsoft.NETCore.App", "version": f"{major}.0.0"}}}, fh)
        env = _clean_env({"DOTNET_ROOT": root, "DOTNET_CLI_HOME": tmp, "HOME": tmp,
                          "DOTNET_SKIP_FIRST_TIME_EXPERIENCE": "1", "DOTNET_NOLOGO": "1",
                          "DOTNET_CLI_TELEMETRY_OPTOUT": "1", "NUGET_PACKAGES": os.path.join(tmp, '.nuget')})
        try:
            build = worker_run([dotnet, csc, '-nologo', '-noconfig', '-nostdlib+', '-target:exe',
                                '-out:' + os.path.join(tmp, 'Harness.dll'),
                                *('-reference:' + ref for ref in references), os.path.join(tmp, 'Harness.cs')],
                               cwd=tmp, timeout=timeout_s, env=env, readonly=(root,),
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if build.returncode:
                output = (build.stdout or '') + (build.stderr or '')
                return _stamp_policy({"passed": False, "output": "kompilacja: " + output[-600:]})
            run = worker_run([dotnet, os.path.join(tmp, 'Harness.dll')],
                             cwd=tmp, timeout=timeout_s, env=env, readonly=(root,),
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        except subprocess.TimeoutExpired:
            return _stamp_policy({"passed": False, "output": f"TIMEOUT C# po {timeout_s}s"})
        except (WorkerUnavailable, OSError) as exc:
            return {"passed": False, "blocked": True, "output": f"worker C#: {exc}"}
        output = ((run.stdout or '') + (run.stderr or '')).strip()
        passed = run.returncode == 0 and output == 'LINQ_CASES_OK'
        if passed:
            detail = '7 przypadków i wywołanie LINQ: OK'
        elif run.returncode == 1 and not output:
            detail = 'niewłaściwa sygnatura lub brak bezpośredniego wywołania LINQ'
        else:
            detail = f'błąd przypadków C# (kod {run.returncode}): {output[-400:]}'
        return _stamp_policy({"passed": passed, "output": detail})
