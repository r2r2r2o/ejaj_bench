"""test_0966_89_merge_odmawia_mieszania_v2_z_historycznym — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

import os
import sys
import json
from localbench.config import Settings

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


_A89, _B89 = "a" * 64, "b" * 64


def _89_zapisz(tmp_path, nazwa, dokument):
    p = tmp_path / nazwa
    p.write_text(json.dumps(dokument, ensure_ascii=False), encoding="utf-8")
    return str(p)


def _89_v2(tmp_path, nazwa, *, sid=_A89, plan=None, grader="rpc-danych-v1",
           temperature=0.0, schema=2, skroty=("set-1", "content-1", "rubric-1"),
           model="m", pct=61.5):
    """Plik `bench-*.json` z PEŁNĄ, zweryfikowaną tożsamością przebiegu (#86)."""
    from localbench.config import Settings, settings_snapshot
    plan = list(plan or ["k1", "k2"])
    ust = settings_snapshot(Settings())
    ust["temperature"] = temperature
    ref = {"run_spec_id": sid, "schema_version": schema,
           "planned_count": len(plan), "grader_version": grader,
           "tasks_set_label": "ts-test"}
    q = {"pct": pct, "score": pct / 100 * 16, "max": 16.0,
         "coverage_pct": 100.0, "by_category": {}, "by_domain": {}, "tasks": [],
         "schema_version": schema, "run_spec_id": sid,
         "planned_keys": plan, "states": {k: "scored" for k in plan},
         "run_spec_ref": ref}
    meta = {"app": "localbench", "schema_version": schema,
            "settings": ust, "settings_schema": 1,
            "run_spec_ids": [sid], "run_specs": [ref],
            "tasks_set_hash": skroty[0], "tasks_content_hash": skroty[1],
            "tasks_rubric_hash": skroty[2], "layers": ["quality"]}
    return _89_zapisz(tmp_path, nazwa, {
        "meta": meta,
        "models": [{"name": model, "config": {"base_url": "http://x:1"},
                    "quality": q}],
    })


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


def test_89_merge_odmawia_mieszania_v2_z_historycznym(tmp_path, monkeypatch, capsys):
    """#86 zablokował to w `resume`; #89 blokuje też w `merge`."""
    nowy = _89_v2(tmp_path, "nowy.json")
    stary = _89_legacy(tmp_path, "stary.json")
    rc, dane, _ = _89_merge(monkeypatch, tmp_path, "mieszanie", nowy, stary)
    assert rc == 2 and dane is None
    assert "historycznym plikiem bez RunSpecu" in capsys.readouterr().out
    rc, dane, _ = _89_merge(monkeypatch, tmp_path, "mieszanie_ok", nowy, stary,
                            flagi=("--allow-legacy",))
    assert rc == 0 and dane["meta"]["merge_identity"]["allow_legacy"] is True

