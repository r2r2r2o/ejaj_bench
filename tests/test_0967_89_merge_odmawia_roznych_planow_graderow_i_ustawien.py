"""test_0967_89_merge_odmawia_roznych_planow_graderow_i_ustawien — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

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


def _89_merge(monkeypatch, tmp_path, tag, *pliki, flagi=()):
    """`merge` w procesie (bez 20 s na subprocess), z wyciszonym manifestem."""
    from localbench import cli
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *a, **k: None)
    out_md, out_json = tmp_path / f"{tag}.md", tmp_path / f"{tag}.json"
    rc = cli.main(["merge", *pliki, "--out", str(out_md),
                   "--json-out", str(out_json), *flagi])
    dane = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else None
    return rc, dane, out_md


def test_89_merge_odmawia_roznych_planow_graderow_i_ustawien(tmp_path, monkeypatch, capsys):
    """Zweryfikowane pliki też nie są porównywalne, gdy różni się choć 1 wymiar."""
    warianty = {
        "inny spec_id": dict(sid=_B89),
        "inny plan": dict(plan=["k1", "k2", "k3"]),
        "inny grader": dict(grader="grader-v9"),
        "inne ustawienia": dict(temperature=0.7),
        "inny schemat": dict(schema=1),
        "inny zestaw zadan": dict(skroty=("set-2", "content-2", "rubric-2")),
    }
    for i, (opis, zmiany) in enumerate(warianty.items()):
        a = _89_v2(tmp_path, f"a{i}.json")
        b = _89_v2(tmp_path, f"b{i}.json", **zmiany)
        rc, dane, _ = _89_merge(monkeypatch, tmp_path, f"konflikt{i}", a, b)
        assert rc == 2 and dane is None, f"{opis}: merge powinien odmówić"
        tekst = capsys.readouterr().out
        assert "MERGE FAIL-CLOSED" in tekst and "--allow-mixed" in tekst, opis
        rc, dane, _ = _89_merge(monkeypatch, tmp_path, f"konflikt{i}_ok", a, b,
                                flagi=("--allow-mixed",))
        assert rc == 0, f"{opis}: jawna zgoda musi działać"
        mi = dane["meta"]["merge_identity"]
        assert mi["status"] == "mixed" and mi["allow_mixed"] is True
        assert mi["wyjatki"], f"{opis}: wyjątek nieudokumentowany"

