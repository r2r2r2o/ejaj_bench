"""Kontrakt wersji interpretera; bez uruchamiania starszych interpreterów lub WSL."""
from pathlib import Path
import os
import runpy
import subprocess
import sys
import tomllib
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parent.parent


def test_metadata_i_ruff_ustawiaja_python_313():
    config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert config["project"]["requires-python"] == ">=3.13"
    assert config["tool"]["ruff"]["target-version"] == "py313"
    assert (ROOT / ".python-version").read_text(encoding="utf-8").strip() == "3.13"


@pytest.mark.parametrize("version,allowed", [((3, 11, 9), False), ((3, 12, 9), False),
                                            ((3, 13, 0), True), ((3, 14, 0), True)])
def test_import_sprawdza_minimum_bez_ograniczenia_nowszych(monkeypatch, version, allowed):
    monkeypatch.setattr(sys, "version_info", version)
    if allowed:
        assert runpy.run_path(str(ROOT / "localbench" / "__init__.py"))["__version__"]
    else:
        with pytest.raises(RuntimeError, match="3\\.13 lub nowszego"):
            runpy.run_path(str(ROOT / "localbench" / "__init__.py"))


@pytest.mark.parametrize("version,allowed", [("3.12.9", False), ("3.13.0", True),
                                            ("3.14.0", True)])
def test_pomocnicza_kontrola_wsl_minimum(version, allowed):
    from tools.uruchom_wsl import check_wsl

    replies = [subprocess.CompletedProcess([], 0, f"Python {version}\n".encode()),
               subprocess.CompletedProcess([], 0, b"--landlock-access --seccomp-filter")]
    with patch("tools.uruchom_wsl.subprocess.run", side_effect=replies):
        errors = check_wsl(["wsl.exe", "--exec"], "python3")
    assert (not errors) == allowed
    if not allowed:
        assert "3.13+" in errors[0]


@pytest.mark.parametrize("version,allowed", [((3, 12, 9), False), ((3, 13, 0), True),
                                            ((3, 14, 0), True)])
def test_przygotuj_narzedzia_sprawdza_minimum(monkeypatch, version, allowed):
    from tools import przygotuj_narzedzia as tool

    monkeypatch.setattr(sys, "version_info", version)
    monkeypatch.setattr(sys, "argv", ["przygotuj_narzedzia.py", "--sprawdz"])
    monkeypatch.setattr(tool, "stan", lambda: {})
    monkeypatch.setattr(tool, "raport", lambda _: None)
    monkeypatch.setattr(tool, "raport_izolacji", lambda: None)
    if allowed:
        assert tool.main() == 0
    else:
        with pytest.raises(SystemExit) as exc:
            tool.main()
        assert exc.value.code == 2


def test_launcher_windows_odmawia_starego_interpretera_przed_uruchomieniem_wsl(monkeypatch):
    from tools import uruchom_wsl

    monkeypatch.setattr(sys, "version_info", (3, 12, 9))
    monkeypatch.setattr(uruchom_wsl.subprocess, "check_output",
                        lambda *args, **kwargs: pytest.fail("nie powinien uruchomić WSL"))
    with pytest.raises(SystemExit) as exc:
        uruchom_wsl.windows_main(["--", "run"])
    assert exc.value.code == 2


@pytest.mark.skipif(os.name == "nt", reason="test skryptu bash")
@pytest.mark.parametrize("valid", [False, True])
def test_run_all_wybiera_jawny_interpreter_przed_doctor(tmp_path, valid):
    fake = tmp_path / "python z odstępem"
    log = tmp_path / "invocations"
    fake.write_text('#!/bin/sh\nif [ "$1" = "-c" ]; then exit ' +
                    ('0' if valid else '1') +
                    '; fi\nprintf "%s\\n" "$*" >> "$FAKE_LOG"\n', encoding="utf-8")
    fake.chmod(0o755)
    p = subprocess.run(["bash", str(ROOT / "run_all.sh"), "--fake-option"],
                       env={**os.environ, "PYTHON": str(fake), "FAKE_LOG": str(log)},
                       capture_output=True, text=True, timeout=10)
    if valid:
        assert p.returncode == 0, p.stderr
        commands = log.read_text(encoding="utf-8").splitlines()
        assert len(commands) == 2
        assert commands[0] == "-m localbench doctor --fake-option"
        assert commands[1].startswith("-m localbench run ") and commands[1].endswith("--fake-option")
    else:
        assert p.returncode == 1 and "3.13" in p.stderr
        assert not log.exists()


@pytest.mark.skipif(os.name == "nt", reason="test skryptów bash")
@pytest.mark.parametrize("script,args", [("tools/demo_offline.sh", []),
                                         ("tools/gates.sh", ["--quick"])])
def test_skrypty_odmawiaja_starego_pythona_przed_startem(script, args, tmp_path):
    fake = tmp_path / "old-python"
    fake.write_text('#!/bin/sh\nexit 1\n', encoding="utf-8")
    fake.chmod(0o755)
    demo_config = ROOT / "models.demo.yaml"
    before = demo_config.read_bytes()
    env = {**os.environ, "PYTHON": str(fake)}
    env.pop("LOCALBENCH_UNSAFE_EXEC", None)
    p = subprocess.run(["bash", str(ROOT / script), *args], env=env,
                       capture_output=True, text=True, timeout=10)
    assert p.returncode == 1 and "3.13" in p.stderr
    assert "Startuje mock-serwery" not in p.stdout and "AST:" not in p.stdout
    assert demo_config.read_bytes() == before


def test_windows_launchery_sprawdzaja_minimum_i_maja_crlf():
    for path in (ROOT / "Uruchom-Windows.bat", ROOT / "autobench.bat",
                 ROOT / "tools" / "Uruchom-Windows.bat", ROOT / "tools" / "szukaj_python.bat"):
        raw = path.read_bytes()
        assert raw.count(b"\n") == raw.count(b"\r\n")
        assert b"sys.version_info < (3, 13)" in raw
        assert b"py -3.13" in raw
