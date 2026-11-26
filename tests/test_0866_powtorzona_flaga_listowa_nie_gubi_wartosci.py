"""test_0866_powtorzona_flaga_listowa_nie_gubi_wartosci — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_powtorzona_flaga_listowa_nie_gubi_wartosci():
    """`--task a --task b` musi dać OBA zadania, nie tylko ostatnie.

    Wada #17 (zmierzona): wszystkie argumenty listowe w CLI były zadeklarowane
    jako `nargs="*"` bez `action="extend"`, a argparse przy powtórzonej opcji
    NADPISUJE poprzednią wartość. `localbench run --task mat-rownanie --task
    kod-fizzbuzz --task llm-tokenizacja` uruchamiał **jedno** zadanie
    („Wybrane zadania jakości: 1 z 1786”) i kończył się `rc=0` — bez ostrzeżenia,
    że dwa zadania zniknęły. Ten sam problem dotyczył `--layers`, `--domain`,
    `--only`, `--repos` i `--extra-server-args`.

    Dodatkowa pułapka pilnowana tutaj: `action="extend"` przy
    `default=["speed","quality","swe"]` doklejałby do wartości domyślnych, więc
    `--layers quality` dałoby trzy warstwy zamiast jednej. Dlatego `default=None`
    i ustawianie domyślnych warstw po parsowaniu.
    """
    import subprocess
    import sys
    import os

    from localbench.cli import LAYERS, build_parser

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # 1) parser: powtorzona flaga dokłada, nie nadpisuje
    parser = build_parser()

    def parse(argv):
        a = parser.parse_args(argv)
        if getattr(a, "layers", None) is None:      # to samo, co robi main()
            a.layers = list(LAYERS)
        return a

    a = parse(["run", "--task", "a", "--task", "b", "--task", "c"])
    assert a.task == ["a", "b", "c"], a.task
    # lista w JEDNEJ fladze tez dziala (dotychczasowy sposob uzycia)
    assert parse(["run", "--task", "a", "b"]).task == ["a", "b"]

    # 2) --layers: powtorzenie doklada, ale NIE dokleja do wartosci domyslnej
    assert parse(["run"]).layers == ["speed", "quality", "swe"]
    assert parse(["run", "--layers", "quality"]).layers == ["quality"]
    assert parse(["run", "--layers", "speed", "--layers", "quality"]).layers == ["speed", "quality"]
    assert parse(["autobench", "--models-dir", "/tmp"]).layers == ["speed", "quality", "swe"]
    assert parse(["autobench", "--models-dir", "/tmp", "--layers", "swe"]).layers == ["swe"]

    # 3) pozostale listy
    assert parse(["run", "--domain", "kod", "--domain", "matematyka"]).category == ["kod", "matematyka"]
    assert parse(["run", "--only", "m1", "--only", "m2"]).only == ["m1", "m2"]
    assert parse(["run", "--repos", "slugify", "--repos", "ledgerlite"]).repos == ["slugify", "ledgerlite"]
    assert parse(["autobench", "--models-dir", "/tmp", "--only", "a", "--only", "b"]).only == ["a", "b"]

    # 4) brak flagi != pusta flaga (None vs []) — filtr nieaktywny w obu, ale rozroznialny
    assert parse(["run"]).task is None
    assert parse(["run", "--task"]).task == []

    # 5) end-to-end przez prawdziwe CLI: trzy klucze = trzy zadania
    r = subprocess.run(
        [sys.executable, "-m", "localbench", "run", "--dry-run",
         "--task", "mat-rownanie", "--task", "kod-fizzbuzz", "--task", "llm-tokenizacja"],
        capture_output=True, text=True, cwd=root)
    assert r.returncode == 0, r.stderr[-400:]
    assert "Wybrane zadania jakości: 3 z" in r.stdout, r.stdout[:400]

