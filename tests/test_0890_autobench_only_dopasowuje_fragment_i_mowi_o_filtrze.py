"""test_0890_autobench_only_dopasowuje_fragment_i_mowi_o_filtrze — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import subprocess
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _gguf(path, kvs, tensors=0, version=3):
    with open(path, "wb") as fh:
        fh.write(b"GGUF" + struct.pack("<I", version) + struct.pack("<Q", tensors) + struct.pack("<Q", len(kvs)))
        for kv in kvs:
            fh.write(kv)
        fh.write(b"\x00" * 256)


def test_autobench_only_dopasowuje_fragment_i_mowi_o_filtrze(tmp_path):
    """Wada #42: `autobench --only` wymagał DOKŁADNEJ nazwy, a błąd obwiniał katalog.

    Zmierzone: katalog z `Mistral-7B.Q4_K_M.gguf` (plik poprawny, bez `--only`
    widoczny jako „Mistral-7B”):

        --only Mistral   -> „BŁĄD: Nie znaleziono żadnych plików .gguf w podanym katalogu.”
        --only Mistrall  -> to samo

    Plik istnieje, a komunikat mówi o KATALOGU zamiast o FILTRZE — z takiego
    komunikatu nie da się wywnioskować, że chodzi o literówkę w nazwie.

    UWAGA do pomiaru: w pierwszym odczycie zapisałem „rc = 0”, bo mierzyłem kod
    wyjścia PO POTOKU (`| tail`), czyli kod `tail`. Zmierzone bez potoku: rc było
    poprawne (2). Test pilnuje rc=2, ale nie twierdzi, że było inne.
    """
    import struct
    import subprocess
    import sys
    import os

    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _s(t):
        b = t.encode()
        return struct.pack("<Q", len(b)) + b

    def _kvs(k, v):
        return _s(k) + struct.pack("<I", 8) + _s(v)

    def _kvu(k, v):
        return _s(k) + struct.pack("<I", 4) + struct.pack("<I", v)

    def _gguf(path):
        kv = [_kvs("general.architecture", "llama"), _kvu("llama.block_count", 32),
              _kvu("llama.context_length", 32768)]
        path.write_bytes(b"GGUF" + struct.pack("<I", 3) + struct.pack("<Q", 0)
                         + struct.pack("<Q", len(kv)) + b"".join(kv) + b"\x00" * 64)

    _gguf(tmp_path / "Mistral-7B.Q4_K_M.gguf")
    _gguf(tmp_path / "Qwen3-30B.Q5_K_M.gguf")

    def _run(*args):
        return subprocess.run([sys.executable, "-m", "localbench", "autobench",
                               "--models-dir", str(tmp_path), "--layers", "speed",
                               "--dry-run", *args],
                              capture_output=True, text=True, cwd=root)

    # 1) fragment nazwy wystarcza
    r = _run("--only", "Mistral")
    assert r.returncode == 0, f"rc={r.returncode}\n{r.stdout[-400:]}"
    assert "Mistral-7B" in r.stdout and "Qwen3" not in r.stdout, r.stdout[-400:]

    # 2) wielkość liter nie ma znaczenia
    r = _run("--only", "mistral")
    assert "Mistral-7B" in r.stdout, r.stdout[-300:]

    # 3) literówka: komunikat o FILTRZE + lista dostępnych + rc=2
    r = _run("--only", "Mistrall")
    assert r.returncode == 2, f"rc={r.returncode} (błąd filtra musi być kodem 2)"
    assert "nie pasuje do --only" in r.stdout, r.stdout[-300:]
    assert "Mistral-7B" in r.stdout and "Qwen3-30B" in r.stdout, \
        "komunikat nie pokazuje, co jest w katalogu"
    assert "Nie znaleziono żadnych plików" not in r.stdout, \
        "komunikat nadal obwinia katalog"

    # 4) dokładna nazwa i pełna nazwa pliku dalej działają (kompatybilność)
    for arg in ("Mistral-7B", "Mistral-7B.Q4_K_M.gguf"):
        r = _run("--only", arg)
        assert r.returncode == 0 and "Mistral-7B" in r.stdout, f"{arg}: {r.stdout[-300:]}"

