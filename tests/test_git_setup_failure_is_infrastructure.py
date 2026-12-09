"""Awaria `setup` w `git_eval` to INFRASTRUKTURA, nie zero modelu.

Komendy `setup` budują repozytorium-fixture i są własnością HARNESSU — nie
zależą od odpowiedzi modelu. Dotąd `rc != 0` na tym etapie zwracało
`0.0, "BŁĄD HARNESSU (setup): …"`, czyli awaria środowiska była liczona jako
zła odpowiedź i wchodziła do mianownika. To przeczy polityce z README
(„Brak potrzebnego narzędzia to pominięcie infrastrukturalne”) oraz
`localbench/infra.py`. Kontrast: porażka komend z odpowiedzi modelu musi nadal
być oceną, nie pominięciem.
"""
import subprocess

import pytest


def _worker_zawsze_pada(monkeypatch, stderr: str = "git: nie można utworzyć bazy indeksu"):
    from localbench import sandbox

    monkeypatch.setattr(sandbox, "require_host_isolation", lambda: None)
    monkeypatch.setattr(sandbox, "worker_run",
                        lambda *a, **kw: subprocess.CompletedProcess(a[0], 1, "", stderr))


def test_awaria_setup_repozytoria_jest_pominieciem(monkeypatch):
    from localbench.tasks._internal.ext import git_eval
    from localbench.infra import GradingInfrastructure, is_infra_error

    _worker_zawsze_pada(monkeypatch)
    ewaluator = git_eval(["git init -q", "git commit -q --allow-empty -m base"],
                         ["git status"], ["rc:0"])
    with pytest.raises(GradingInfrastructure) as excinfo:
        ewaluator("git init -q\ngit status", "")
    assert "BŁĄD HARNESSU (setup)" in str(excinfo.value)
    assert is_infra_error(excinfo.value), "setup harnessu musi wypaść z mianownika"
