"""P4: `--prepare` nie wypisuje już trzech linii ze ścieżkami narzędzi.

Zgłoszenie z Windows/WSL: po `PATH: ...` konsola dostawała jeszcze
`node:`, `kotlinc:`, `java:` — ta sama informacja, trzy linie szumu przy
każdym uruchomieniu. Sam `PATH:` zostaje (jest potrzebny do diagnozy).
"""
from __future__ import annotations

import pathlib


SKRYPT = pathlib.Path(__file__).resolve().parents[1] / "tools" / "uruchom_wsl.py"


def test_prepare_loguje_path_ale_nie_sciezki_narzedzi():
    zrodlo = SKRYPT.read_text(encoding="utf-8")

    # diagnostyka PATH zostaje
    assert "console.line(f\"PATH: {env['PATH']}\")" in zrodlo
    # pętla wypisująca `shutil.which(tool, ...)` znika
    assert 'for tool in ("node", "kotlinc", "java")' not in zrodlo
    assert "shutil.which(tool" not in zrodlo
    assert "BRAK'" not in zrodlo

    # żadna linia konsoli nie może już wypisywać pojedynczego narzędzia
    import ast
    drzewo = ast.parse(zrodlo)
    for wezel in ast.walk(drzewo):
        if (isinstance(wezel, ast.Call) and isinstance(wezel.func, ast.Attribute)
                and wezel.func.attr == "line" and wezel.args):
            argument = ast.unparse(wezel.args[0])
            assert "kotlinc" not in argument, argument
            assert "which(" not in argument, argument
