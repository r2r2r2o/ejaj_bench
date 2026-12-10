"""Pula slotów izolowanego workera: suwak, budżet i tożsamość.

Te kontrole są celowo BEZ `toolchain` i BEZ piaskownicy. `RLIMIT_NPROC` jest
rozliczany na realne UID hosta, więc liczba slotów zmienia zachowanie oceny
zadań kodowych, a nie tylko szybkość. Jeśli poniższe asercje przestaną trzymać,
to znaczy, że izolacja została poluzowana albo zaostrzona bez ponownego pomiaru.

Uwaga o środowisku: migawka rejestru (`runspec._registry_snapshot()`) jest
`lru_cache`, więc testy muszą wykonać `runspec.czysc_migawke_rejestru()` przed i
po zmianie `LOCALBENCH_WORKER_SLOTS` — inaczej zobaczą stary cache, nie suwak.
"""
from __future__ import annotations

import ast
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench import isolated_worker as iw  # noqa: E402


def _cmd(slots_env: str, *, single_cpu: bool = False, cpu_index: int = -1):
    monkey = iw.WORKER_NPROC_BASE * int(slots_env)
    return iw._limited_command(["bash", "-c", "true"], (512, single_cpu),
                               nproc_limit=monkey, cpu_index=cpu_index)


def test_domyslnie_jeden_slot_bez_zmiany_zachowania(monkeypatch):
    """Wartość domyślna musi dawac dzisiejsze liczby: 1 robot, limit 64.

    `delenv` zamiast `skip`: bramka równoległa ustawia suwak jawnie, a wartość
    domyślna musi byc sprawdzona takze wówczas — inaczej test znika wlasnie
    w tym przebiegu, w którym ryzyko jest największe.
    """
    monkeypatch.delenv("LOCALBENCH_WORKER_SLOTS", raising=False)
    assert iw.worker_slots() == 1
    argv = iw._limited_command(["bash", "-c", "true"], (512, False))
    # argv: python -I -S -B -c LAUNCHER mem single nproc cpu cmd...
    assert argv[1:6] == ["-I", "-S", "-B", "-c", iw._LIMIT_LAUNCHER]
    assert argv[6] == "512" and argv[7] == "0"
    assert argv[8] == "64", "limit na workera przy jednym slocie to 64, nie inaczej"
    assert argv[9] == "-1"
    assert argv[10:] == ["bash", "-c", "true"]


@pytest.mark.parametrize("slots,nproc", [("1", 64), ("2", 128), ("4", 256)])
def test_limit_watkow_rosnie_razem_z_liczba_slotow(monkeypatch, slots, nproc):
    """Sens zmiany: 64 to dawka jednego robota, nie sufit calego UID.

    Bez tego związania dwa roboty konkurują o tę samą pulę 64 wątków i pierwszy
    fork powyżej progu dostaje EAGAIN — czyli INFRASTRUKTURA w trakcie oceny.
    """
    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", slots)
    assert iw.worker_slots() == int(slots)
    argv = _cmd(slots)
    assert argv[8] == str(nproc)
    assert iw.WORKER_NPROC_BASE * iw.worker_slots() == nproc


def test_przypiecie_cpu_przesuwa_sie_o_slot():
    """dwa roboty `single_cpu` nie moga stac w kolejce na tym samym rdzeniu."""
    argv = _cmd("2", single_cpu=True, cpu_index=1)
    assert argv[7] == "1" and argv[9] == "1"


@pytest.mark.parametrize("wartosc", ["abc", "", "0", "-1", "1.5"])
def test_wartosc_nieprawidlowa_odmawia_zamiast_cichego_domyslu(wartosc, monkeypatch):
    """Zaden z tych zapisow nie moze po cichu dac wartosci domyslnej."""
    from localbench.isolated_worker import WorkerUnavailable
    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", wartosc)
    with pytest.raises(WorkerUnavailable):
        iw.worker_slots()


def test_nieliczba_odmawia(monkeypatch):
    from localbench.isolated_worker import WorkerUnavailable
    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", "abc")
    with pytest.raises(WorkerUnavailable, match="LOCALBENCH_WORKER_SLOTS"):
        iw.worker_slots()


def test_zeroujemna_odmawia(monkeypatch):
    from localbench.isolated_worker import WorkerUnavailable
    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", "0")
    with pytest.raises(WorkerUnavailable, match=">= 1"):
        iw.worker_slots()


def test_powyzej_sufitu_odmawia(monkeypatch):
    from localbench.isolated_worker import WorkerUnavailable
    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", str(iw.MAX_WORKER_SLOTS + 1))
    with pytest.raises(WorkerUnavailable, match="przekracza"):
        iw.worker_slots()


def test_budzet_odmawia_gdy_64razy_slots_przekracza_limit(monkeypatch):
    """Suwak nie moze pozwolic na przekroczenie znanego budzetu procesow UID."""
    import resource
    from localbench.isolated_worker import WorkerUnavailable

    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", "4")
    monkeypatch.setattr(resource, "getrlimit",
                        lambda _what: (100, 100))
    monkeypatch.setattr(iw, "_read_first_int", lambda _path: None)
    with pytest.raises(WorkerUnavailable) as info:
        iw._check_nproc_budget(4)
    assert "256" in str(info.value) and "100" in str(info.value)


def test_budzet_przy_domyslnym_slocie_nie_jest_badany(monkeypatch):
    """Domyślne drzewo nie może zależeć od tego, czy host eksponuje pids.max."""
    import resource
    from localbench.isolated_worker import WorkerUnavailable

    def wybuch(*_a, **_k):
        raise AssertionError("sprawdzanie budzetu przy slots==1 jest zabronione")

    monkeypatch.setattr(resource, "getrlimit", wybuch)
    assert iw._check_nproc_budget(1) is None


_TWARDE = __import__("resource").getrlimit(__import__("resource").RLIMIT_NPROC)[1]

_LIMIT_WATKOW = "import resource; print(resource.getrlimit(resource.RLIMIT_NPROC)[0])"


def _uruchom_launcher(nproc_limit: int) -> str:
    import subprocess

    argv = iw._limited_command([sys.executable, "-c", _LIMIT_WATKOW], (512, False),
                               nproc_limit=nproc_limit)
    result = subprocess.run(argv, capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, (result.returncode, result.stderr[-400:])
    return result.stdout.strip()


@pytest.mark.skipif(sys.platform != "linux", reason="RLIMIT_NPROC to Linux")
@pytest.mark.parametrize("nproc", [64, 128, 256])
def test_launcher_ustawia_limit_watkow_z_argumentu(nproc):
    """Limit nie jest już stałą w kodzie — musi realnie docierać do robota.

    To jest cała dźwignia `LOCALBENCH_WORKER_SLOTS`: bez tej pary asercji
    można by podnieść liczby w `isolated_worker.py`, a robot i tak siedziałby
    na 64, czyli powstaloby równoległe glodowanie zamiast równoległości.
    """
    assert _uruchom_launcher(nproc) == str(nproc)


@pytest.mark.skipif(sys.platform != "linux" or _TWARDE == -1
                    or _TWARDE == __import__("resource").RLIM_INFINITY,
                    reason="host nie eksponuje twardego RLIMIT_NPROC")
def test_launcher_nie_podnosi_limitu_ponad_twardy_sufit_hosta():
    """`64 × N` nie moze sluzyc do podniesienia izolacji ponad to, na co zezwala jadro.

    Wartosc z argumentu jest przycinana do `min(argument, soft, hard)`, wiec
    absurdalna liczba daje sufity hosta, nie brak limitu.
    """
    assert _uruchom_launcher(2 ** 80) == str(_TWARDE)


@pytest.mark.skipif(sys.platform != "linux", reason="sched_setaffinity to Linux")
@pytest.mark.parametrize("cpu_index", [0, 1, 3])
def test_przypiecie_cpu_nie_szerzy_widocznosci_rdzeni_niezaleznie_od_slotu(cpu_index):
    """N robotów to N różnych rdzeni, ale KAŻDY robot wciąż widzi dokładnie jeden.

    To jest semantyka zadań opisujących liczbę rdzeni. Zmiana `cpu_index` na numer
    slotu przesunęła wybór rdzenia; gdyby przy okazji przesunęła ich liczbę,
    `nproc` w robocie przestałby być 1 i część zadań zaczęłaby mierzyć coś
    innego, bez jakiejkolwiek decyzji w rubryce.
    """
    import subprocess

    dozwolone = sorted(os.sched_getaffinity(0))
    argv = iw._limited_command(
        [sys.executable, "-c", "import os; print(sorted(os.sched_getaffinity(0)))"],
        (512, True), nproc_limit=iw.WORKER_NPROC_BASE, cpu_index=cpu_index)
    result = subprocess.run(argv, capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, (result.returncode, result.stderr[-400:])
    widoczne = ast.literal_eval(result.stdout.strip())
    assert len(widoczne) == 1, f"robot widzi {widoczne}, miało być jeden rdzeń"
    assert widoczne[0] in dozwolone, f"rdzeń {widoczne[0]} spoza dozwolonych {dozwolone}"
    assert widoczne[0] == dozwolone[cpu_index % len(dozwolone)], (
        f"slot {cpu_index} miał przypiąć {dozwolone[cpu_index % len(dozwolone)]}, "
        f"dostał {widoczne[0]} — rotacja nie działa, a to kolejka na jednym rdzeniu")


def test_tozsamosc_runspec_bez_suwalka_jest_niezmienna(monkeypatch):
    """Wprowadzenie suwaka NIE moze uniewaznic zapisanych `spec_id`."""
    from localbench import runspec as rs

    monkeypatch.delenv("LOCALBENCH_WORKER_SLOTS", raising=False)

    def fake_manifest():
        return {"task_count": 1786, "content_hash": "a" * 64,
                "rubric_hash": "b" * 64, "set_hash": "c" * 64, "set_label": "ts-fake",
                "tasks": {k: {"content": "d" * 64, "rubric": "e" * 64}
                          for k in ("wiedza-stolice", "mat-godzina")}}

    monkeypatch.setattr("localbench.tasks_version.compute_manifest", fake_manifest)
    rs.czysc_migawke_rejestru()
    try:
        ident = rs.scoring_przebiegu(("wiedza-stolice", "mat-godzina"))
        assert "worker_slots" not in ident and "worker_nproc" not in ident
        assert ident["planned_task_count"] == 2
    finally:
        rs.czysc_migawke_rejestru()


def test_wlaczony_suwak_przesuwa_tozsamosc(monkeypatch):
    """Zachowanie oceny kodu sie zmienia, wiec tozsamosc musi sie przesuwac."""
    from localbench import runspec as rs

    def fake_manifest():
        return {"task_count": 1786, "content_hash": "a" * 64,
                "rubric_hash": "b" * 64, "set_hash": "c" * 64, "set_label": "ts-fake",
                "tasks": {k: {"content": "d" * 64, "rubric": "e" * 64}
                          for k in ("wiedza-stolice", "mat-godzina")}}

    monkeypatch.setattr("localbench.tasks_version.compute_manifest", fake_manifest)
    monkeypatch.setenv("LOCALBENCH_WORKER_SLOTS", "2")
    rs.czysc_migawke_rejestru()
    try:
        ident = rs.scoring_przebiegu(("wiedza-stolice", "mat-godzina"))
        assert ident["worker_slots"] == 2
        assert ident["worker_nproc"] == 128
    finally:
        rs.czysc_migawke_rejestru()


@pytest.mark.skipif(os.name != "posix" or sys.platform != "linux",
                    reason="lease flock istnieje tylko na Linuksie")
@pytest.mark.skipif(bool(os.environ.get("PYTEST_XDIST_WORKER")),
                    reason="lease jest zasobem calego UID — pod xdistem inny worker "
                           "moglby trzymac slot, a to nie regresja tylko konkurencja")
def test_lease_trzyma_i_zwalnia_a_wiele_slotow_uzywa_roznych_zamkow():
    """Inwariant mechanizmu: zajety zamek nie jest wydawany drugi raz.

    Test celowo NIE odpala piaskownicy — flock dziala tak samo, a kontrola nie
    zalezy od dostepnosci izolacji.
    """
    from localbench.isolated_worker import WorkerUnavailable

    slots = iw.worker_slots()
    fd1, index1 = iw._acquire_slot(30)
    try:
        try:
            fd2, index2 = iw._acquire_slot(0)
        except WorkerUnavailable as exc:
            assert "brak wolnego slotu" in str(exc)
            assert slots == 1, f"przy {slots} slotach drugi zamek musi byc wolny"
        else:
            os.close(fd2)
            assert index2 != index1, "dwa lease na tym samym zamku = podwojne przydzialy"
    finally:
        os.close(fd1)
    fd3, _ = iw._acquire_slot(0)
    os.close(fd3)
