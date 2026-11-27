"""P4: tabela „Dziedziny (posortowane po ocenie malejąco)”.

Dwie wady zgłoszone z Windows/WSL:
  1. sortowanie szło po `-score/n` (surowych punktach ważonych na zadanie),
     a kolumna pokazuje PROCENT ważony (`score/mozliwe`). Domena samych U
     z 90% wygrywała z domeną samych B ze 100%, bo U ma wagę 4.0.
  2. stałe szerokości (`{dom:<17}`, `{tok wyj:>8}`, `{czas:>7}`) rozjeżdżały
     kolumny, gdy nazwa domeny, liczba tokenów albo czas były dłuższe.
"""
from __future__ import annotations

import re


DLUGA = "bardzo-dluga-nazwa-dziedziny-z-wsl"   # 35 znaków > dawne 17


def _rekord(key, domena, level, score, tok_out, wall):
    return {"key": key, "domain": domena, "level": level, "score": score,
            "decode_tps": 12.5, "tokens_in": 100, "tokens_out": tok_out,
            "wall_s": wall, "ttft_s": 0.25}


def _sekcja(out: str, od: str, do: str) -> list[str]:
    linie = out.splitlines()
    i = next(i for i, l in enumerate(linie) if od in l)
    j = next(j for j, l in enumerate(linie) if j > i and do in l)
    return [l for l in linie[i + 1:j] if l.strip()]


def test_dziedziny_sa_posortowane_po_wyswietlanej_ocenie(capsys):
    from localbench.quality import _print_run_summary

    _print_run_summary([
        # 90% ważone, ale 1.8 pkt/zadanie — dawny klucz stawiał TO nad 100%
        _rekord("u1", DLUGA, 6, 0.9, 12_345_678, 360_000),
        _rekord("u2", DLUGA, 6, 0.9, 1, 1),
        # 100% ważone, 1.0 pkt/zadanie
        _rekord("b1", "krotka", 1, 1.0, 10, 2),
        # 50% ważone
        _rekord("m1", "srednia", 3, 0.5, 20, 3),
    ], 10.0)
    out = capsys.readouterr().out

    tabela = _sekcja(out, "Dziedziny (posortowane", "Poziomy trudności")
    assert len(tabela) == 4, tabela          # nagłówek + 3 domeny
    naglowek, wiersze = tabela[0], tabela[1:]

    assert "dziedzina" in naglowek
    assert DLUGA in out                      # nazwa nie jest ucinana
    assert [next((d for d in ("krotka", DLUGA, "srednia") if d in w), "?")
            for w in wiersze] == ["krotka", DLUGA, "srednia"]

    procenty = [float(re.search(r"(\d+\.\d+)%", w).group(1)) for w in wiersze]
    assert procenty == sorted(procenty, reverse=True), procenty
    assert procenty == [100.0, 90.0, 50.0], procenty

    # długa nazwa, 8-cyfrowe tokeny i „100h 00m” nie rozjeżdżają kolumn
    assert len({len(w) for w in tabela}) == 1, [len(w) for w in tabela]


def test_tabela_poziomow_tez_ma_rowne_kolumny(capsys):
    from localbench.quality import _print_run_summary

    _print_run_summary([
        _rekord("u1", DLUGA, 6, 0.9, 12_345_678, 360_000),
        _rekord("b1", "krotka", 1, 1.0, 10, 2),
    ], 10.0)
    out = capsys.readouterr().out
    linie = out.splitlines()
    i = next(i for i, l in enumerate(linie) if "Poziomy trudności" in l)
    tabela = [l for l in linie[i + 1:] if l.strip() and not l.strip().startswith("═")]
    assert len(tabela) >= 3
    assert len({len(w) for w in tabela}) == 1, [len(w) for w in tabela]
    assert "ultra hard" in out
