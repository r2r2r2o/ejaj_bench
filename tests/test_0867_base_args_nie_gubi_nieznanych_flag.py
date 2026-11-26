"""test_0867_base_args_nie_gubi_nieznanych_flag — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_base_args_nie_gubi_nieznanych_flag():
    """Flagi z `--base-args`, których `parse_flags()` nie zna, MUSZĄ przeżyć.

    Wada #18 (zmierzona): parser brał tylko 7 znanych opcji
    (`-ngl -ncmoe -fa -b -ub -c -t`), a resztę **po cichu wyrzucał**.
    `--base-args "-ngl 99 --no-mmap"` dawało plan `-ngl 99`, a `-ngl 99 -ctk q8_0
    -ctv q8_0 -c 8192` gubiło kwantyzację KV cache — czyli serwer startował
    z innymi parametrami niż użytkownik podał, bez żadnego ostrzeżenia.
    """
    from localbench.server_ctl import parse_flags

    # 1) flaga bez wartosci
    p = parse_flags("-ngl 99 --no-mmap")
    assert "--no-mmap" in p.as_text(), p.as_text()
    assert p.ngl == 99

    # 2) flaga z wartoscia (kwantyzacja KV cache — realna, czesto uzywana)
    p = parse_flags("-ngl 99 -ctk q8_0 -ctv q8_0 -c 8192")
    tekst = p.as_text()
    assert "-ctk q8_0" in tekst, tekst
    assert "-ctv q8_0" in tekst, tekst
    assert p.ctx == 8192

    # 3) nieznana flaga BEZ wartosci nie moze "zjednac" nastepnej znanej flagi
    p = parse_flags("-ngl 99 --flash-attn -t 6")
    assert "--flash-attn" in p.as_text(), p.as_text()
    assert p.threads == 6, f"-t 6 zostalo zjedzone przez nieznana flage: {p.as_text()}"
    assert "-t 6" in p.as_text()

    # 4) wartosc, ktora nie jest liczba, nie znika (llama-server sam zglasza blad)
    p = parse_flags("-ngl 99 -t abc")
    assert "-t abc" in p.as_text(), p.as_text()

    # 5) nic z wejscia nie ginie — wlasnosc dla kilku zestawow
    for wejscie in ("-ngl 99 -ncmoe 40 -fa 1 -b 4096 -ub 2048 -c 49152 -t 6 --no-mmap",
                    "-ngl 99 -ctk q8_0 -ctv q8_0 -c 8192",
                    "-ngl 99 --flash-attn -t abc",
                    "-ngl 99 -fa 1"):
        wyjscie = set(parse_flags(wejscie).as_text().split())
        assert set(wejscie.split()) <= wyjscie, f"{wejscie!r} -> zgubione {set(wejscie.split()) - wyjscie}"

    # 6) model gesty tez zachowuje nieznane flagi (derive_params nie gubi `extra`)
    from localbench import server_ctl

    class _Model:
        is_moe = False
        n_layers = 32
        size_gb = 7.0
        derived = {"ctx_train": 32768}

    params = server_ctl.derive_params(_Model(), "-ngl 99 --no-mmap")
    assert "--no-mmap" in params.as_text(), params.as_text()
    # ...i nie kopiuje przypadkiem flag MoE do modelu gestego
    assert "-ncmoe" not in params.as_text()

