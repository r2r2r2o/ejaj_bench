"""test_0965_89_merge_odmawia_dwoch_historycznych_pomiarow — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import json

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _89_zapisz(tmp_path, nazwa, dokument):
    p = tmp_path / nazwa
    p.write_text(json.dumps(dokument, ensure_ascii=False), encoding="utf-8")
    return str(p)


def _89_legacy(tmp_path, nazwa, *, model="m", pct=50.0):
    """Historyczny artefakt sprzed #86: quality bezRunSpecu."""
    return _89_zapisz(tmp_path, nazwa, {
        "meta": {"layers": ["quality"]},
        "models": [{"name": model, "config": {"base_url": "http://x:1"},
                    "quality": {"pct": pct, "score": pct / 100 * 16,
                                "max": 16.0, "by_category": {}, "tasks": []}}],
    })


def _89_merge(monkeypatch, tmp_path, tag, *pliki, flagi=()):
    """`merge` w procesie (bez 20 s na subprocess), z wyciszonym manifestem."""
    from localbench import cli
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *a, **k: None)
    out_md, out_json = tmp_path / f"{tag}.md", tmp_path / f"{tag}.json"
    rc = cli.main(["merge", *pliki, "--out", str(out_md),
                   "--json-out", str(out_json), *flagi])
    dane = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else None
    return rc, dane, out_md


def test_89_merge_odmawia_dwoch_historycznych_pomiarow(tmp_path, monkeypatch, capsys):
    """FAIL-CLOSED: dwa pliki quality bez RunSpecu nie udają jednego pomiaru."""
    a = _89_legacy(tmp_path, "a.json")
    b = _89_legacy(tmp_path, "b.json", model="inny")
    rc, dane, out_md = _89_merge(monkeypatch, tmp_path, "odmowa", a, b)
    assert rc == 2 and dane is None and not out_md.exists(), \
        "odmowa nie może zostawić skażonego raportu"
    tekst = capsys.readouterr().out
    assert "MERGE FAIL-CLOSED" in tekst and "a.json" in tekst and "b.json" in tekst
    assert "--allow-legacy" in tekst

    rc, dane, out_md = _89_merge(monkeypatch, tmp_path, "zgoda", a, b,
                                 flagi=("--allow-legacy",))
    assert rc == 0 and dane["meta"]["merge_identity"]["status"] == "legacy"
    assert dane["meta"]["merge_identity"]["quality_files"] == 2
    assert "Tożsamość przebiegów" in out_md.read_text(encoding="utf-8")
    assert "UWAGA: scalenie bez pełnej weryfikacji" in capsys.readouterr().out

