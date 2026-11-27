"""P2 #9/#10 (2026-11-26): jawny `sandbox_status` w każdym raporcie + akcje CI.

Cel #10: „albo konteneryzacja piaskownicy (powtarzalny kernel/flagi), albo
jawny `sandbox_status` w każdym raporcie, żeby przebiegi z różnych maszyn
miały ten sam mianownik". Wybrano drugą drogę. Te testy pilnują, żeby:

* każdy `meta` (runner/autobench/merge/resume), checkpoint, podsumowanie
  `quality` oraz oba raporty Markdown + CSV niosły status piaskownicy,
* `status_id` zależał od jądra/izolacji/trybu (inny = inna maszyna),
* `merge` odmawiał (fail-closed) zestawienia jakości z różną piaskownicą,
  a pliki sprzed #10 pozostały kompatybilne (``unknown``/neutralne),
* renderowanie raportu było CZYSTE (nie odpala sondy, nie kłamie o statusie),
* `.github/workflows/ci.yml` używał dokładnie `checkout@v5`/`setup-python@v6`.

Żaden test nie wymaga toolchainu ani sieci — sonda izolacji jest w testach
podmieniana stałym słownikiem (`monkeypatch`), więc są szybkie i powtarzalne.
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Stały, syntetyczny status — nie zależy od maszyny, na której idą testy.
ST_A = {
    "schema": 1, "status_id": "sbx-maszyna-A", "available": True,
    "os": "Linux", "arch": "x86_64", "kernel": "6.1", "kernel_version": "#1",
    "os_isolation": True, "memory_limit": True, "fs_isolation": True,
    "network_isolation": True, "isolated_python": True, "clean_env": True,
    "tmpdir_cwd": True, "git_allowlist": True, "host_security": True,
    "host_sentinel_verified": True, "exec_allowed": True, "exec_mode": "isolated",
    "unsafe_override": False, "honest_note": "izolacja zweryfikowana",
}
ST_B = dict(ST_A, status_id="sbx-maszyna-B", kernel="6.6", exec_mode="refused",
            host_security=False, exec_allowed=False)


def _stamp(monkeypatch, status=ST_A):
    """Podmień sondę na stały słownik (bez uruchamiania workera)."""
    from localbench import sandbox_stamp
    monkeypatch.setattr(sandbox_stamp, "sandbox_stamp", lambda: dict(status))
    return sandbox_stamp


# ────────────────────────────── #9: wersje akcji w CI ──────────────────────
def test_p2_ci_uzywa_checkout_v5_i_setup_python_v6():
    import yaml
    wf = yaml.safe_load((ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"))
    uzycia = [s.get("uses", "") for j in wf["jobs"].values()
              for s in j.get("steps", []) if isinstance(s, dict)]
    akcje_co = [u for u in uzycia if u.startswith("actions/checkout@")]
    akcje_sp = [u for u in uzycia if u.startswith("actions/setup-python@")]
    assert akcje_co and all(u == "actions/checkout@v5" for u in akcje_co), akcje_co
    assert akcje_sp and all(u == "actions/setup-python@v6" for u in akcje_sp), akcje_sp
    # `setup-node@v4` / `upload-artifact@v4` zostają — #9 dotyczy dwóch akcji.
    assert "actions/checkout@v4" not in uzycia
    assert "actions/setup-python@v5" not in uzycia


# ────────────────────────── status_id i czysty skrót ──────────────────────
def test_p2_status_id_zmienia_sie_gdy_kernel_lub_tryb():
    from localbench import sandbox_stamp as ss
    baz = {"kernel": "6.1", "os": "Linux", "arch": "x86_64",
           "exec_mode": "isolated", "host_security": True, "unsafe_override": False}
    assert ss._status_id(baz).startswith("sbx-")
    assert ss._status_id(dict(baz, kernel="6.6")) != ss._status_id(baz), "jądro nie weszło do skrótu"
    assert ss._status_id(dict(baz, exec_mode="unsafe")) != ss._status_id(baz), "tryb nie wszedł do skrótu"
    assert ss._status_id(dict(baz, honest_note="inny opis")) == ss._status_id(baz), \
        "wolny tekst NIE może udawać innej maszyny"


def test_p2_ensure_dopisuje_ale_nie_nadpisuje(monkeypatch):
    ss = _stamp(monkeypatch)
    m = {}
    assert ss.ensure_sandbox_status(m)["sandbox_status"]["status_id"] == "sbx-maszyna-A"
    m2 = {"sandbox_status": dict(ST_B)}
    ss.ensure_sandbox_status(m2)
    assert m2["sandbox_status"]["status_id"] == "sbx-maszyna-B", \
        "resume/merge nie mogą nadpisać statusu pliku źródłowego statusem bieżącej maszyny"


def test_p2_scal_statusy_i_status_id_z_dokumentu():
    from localbench import sandbox_stamp as ss
    # jeden wspólny zostaje; różne → divergent; żaden → unknown; część bez → divergent
    assert ss.scal_statusy([{"sandbox_status": ST_A}, {"sandbox_status": dict(ST_A)}])["status_id"] == "sbx-maszyna-A"
    div = ss.scal_statusy([{"sandbox_status": ST_A}, {"sandbox_status": ST_B}])
    assert div["divergent"] and div["variants"] == 2 and div["missing"] == 0
    assert ss.scal_statusy([{}, {}])["unknown"] is True
    assert ss.scal_statusy([{"sandbox_status": ST_A}, {}])["divergent"] is True
    # ekstrakcja z trzech kształtów pliku
    assert ss.status_id_z_dokumentu({"meta": {"sandbox_status": ST_A}}) == "sbx-maszyna-A"
    assert ss.status_id_z_dokumentu({"sandbox_status": ST_A}) == "sbx-maszyna-A"
    assert ss.status_id_z_dokumentu({"models": [{"quality": {"sandbox_status": ST_A}}]}) == "sbx-maszyna-A"
    assert ss.status_id_z_dokumentu({"meta": {}}) is None
    assert ss.status_id_z_dokumentu({"meta": {"sandbox_status": div}}) is None  # divergent → neutralne


# ────────────────────────── raporty Markdown + CSV ────────────────────────
def test_p2_raport_glowny_zawsze_pokazuje_status(tmp_path, monkeypatch):
    from localbench import sandbox_stamp as ss
    from localbench.report import write_markdown
    # CZYSTOŚĆ: nawet gdy sonda by wywaliła, renderowanie czyta tylko `meta`.
    monkeypatch.setattr(ss, "sandbox_stamp", lambda: (_ for _ in ()).throw(AssertionError("sonda nie wolno!")))
    doc = {"meta": {"sandbox_status": dict(ST_A)}, "models": []}
    write_markdown(doc, str(tmp_path / "r.md"))
    tekst = (tmp_path / "r.md").read_text(encoding="utf-8")
    assert "Status piaskownicy:" in tekst and "sbx-maszyna-A" in tekst and "6.1" in tekst
    # starszy format: jawne ostrzeżenie, nie cisza i nie kłamstwo
    write_markdown({"meta": {}, "models": []}, str(tmp_path / "r2.md"))
    t2 = (tmp_path / "r2.md").read_text(encoding="utf-8")
    assert "Status piaskownicy:" in t2 and "brak" in t2
    # tryb refused/unsafe → dodatkowe ostrzeżenie (wciąż bez sondy)
    write_markdown({"meta": {"sandbox_status": dict(ST_B)}, "models": []}, str(tmp_path / "r3.md"))
    assert "⚠️ Uwaga" in (tmp_path / "r3.md").read_text(encoding="utf-8")


def test_p2_raport_szczegolowy_i_csv_niosa_status(tmp_path):
    from localbench.answers_report import write_details, write_csv
    doc = {"meta": {"sandbox_status": dict(ST_A)},
           "models": [{"name": "m", "quality": {"tasks": []}}]}
    write_details(doc, str(tmp_path / "s.md"))
    assert "Status piaskownicy:" in (tmp_path / "s.md").read_text(encoding="utf-8")
    write_csv(doc, str(tmp_path / "s.csv"))
    naglowek = (tmp_path / "s.csv").read_text(encoding="utf-8-sig").splitlines()[0]
    assert "sandbox_status" in naglowek
    # brak statusu w starszym pliku też jest jawny w CSV (wiersz danych,
    # nie tylko nagłówek) — dlatego dajemy jeden rekord.
    wiersz = {"key": "k1", "domain": "git", "title": "t", "score": 1.0, "detail": "ok", "answer": "a"}
    write_csv({"meta": {}, "models": [{"name": "m", "quality": {"tasks": [wiersz]}}]},
              str(tmp_path / "s2.csv"))
    assert "brak-statusu" in (tmp_path / "s2.csv").read_text(encoding="utf-8-sig")


# ─────────────────── meta / checkpoint / podsumowanie quality ─────────────
def test_p2_autobench_meta_i_runner_zawieraja_status(monkeypatch):
    ss = _stamp(monkeypatch)
    from localbench import autobench
    from localbench.config import Settings
    m = autobench._meta("2026-11-26", ["quality"], Settings(), [])
    assert m["sandbox_status"]["status_id"] == "sbx-maszyna-A"
    # runner.run_all jest ciężki (wymaga klienta/modelu) — pilnujemy, że
    # wywołuje stemplowanie `meta` bezpośrednio w źródle (jak testy #88/#89).
    zrodlo = (ROOT / "localbench/runner.py").read_text(encoding="utf-8")
    assert "ensure_sandbox_status(results[\"meta\"])" in zrodlo


def test_p2_checkpoint_zapisuje_status(tmp_path):
    from localbench import result_store
    p = str(tmp_path / "checkpoint.json")
    assert result_store.zapisz_checkpoint(p, [], 0, "m", 0, 0, "", sandbox_status=dict(ST_A))
    dane = json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
    assert dane["sandbox_status"]["status_id"] == "sbx-maszyna-A"
    # kompatybilność wsteczna: bez parametru nie ma klucza (stary kształt)
    p2 = str(tmp_path / "stary.json")
    result_store.zapisz_checkpoint(p2, [], 0, "m", 0, 0, "")
    assert "sandbox_status" not in json.loads(pathlib.Path(p2).read_text(encoding="utf-8"))
    # quality.py przekazuje status do checkpointu i do podsumowania warstwy
    zrodlo = (ROOT / "localbench/quality.py").read_text(encoding="utf-8")
    assert "sandbox_status=_sandbox" in zrodlo
    assert '"sandbox_status": _sandbox' in zrodlo


# ────────────────────────── merge: wspólny mianownik ──────────────────────
_SID = "a" * 64


def _dokument(nazwa: pathlib.Path, sbx, *, legacy=False):
    from localbench.config import Settings, settings_snapshot
    ust = settings_snapshot(Settings())
    ref = {"run_spec_id": _SID, "schema_version": 2, "planned_count": 2,
           "grader_version": "rpc-danych-v1", "tasks_set_label": "ts-x"}
    q = {"pct": 60.0, "score": 9.6, "max": 16.0, "coverage_pct": 100.0,
         "by_category": {}, "by_domain": {}, "tasks": [], "schema_version": 2,
         "run_spec_id": _SID, "planned_keys": ["k1", "k2"],
         "states": {"k1": "scored", "k2": "scored"}, "run_spec_ref": ref}
    meta = {"app": "localbench", "schema_version": 2, "settings": ust,
            "settings_schema": 1, "run_spec_ids": [_SID], "run_specs": [ref],
            "tasks_set_hash": "s", "tasks_content_hash": "c",
            "tasks_rubric_hash": "r", "layers": ["quality"]}
    if not legacy:
        meta["sandbox_status"] = dict(sbx)
    nazwa.write_text(json.dumps({"meta": meta, "models": [
        {"name": "m", "config": {"base_url": "http://x:1"}, "quality": q}]},
        ensure_ascii=False), encoding="utf-8")
    return str(nazwa)


def _merge(monkeypatch, tmp_path, tag, *pliki, flagi=()):
    from localbench import cli
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *a, **k: None)
    out_md, out_json = tmp_path / f"{tag}.md", tmp_path / f"{tag}.json"
    rc = cli.main(["merge", *pliki, "--out", str(out_md), "--json-out", str(out_json), *flagi])
    dane = json.loads(out_json.read_text(encoding="utf-8")) if out_json.exists() else None
    return rc, dane, (out_md.read_text(encoding="utf-8") if out_md.exists() else "")


def test_p2_merge_odmawia_roznych_piaskownic(tmp_path, monkeypatch, capsys):
    a = _dokument(tmp_path / "a.json", ST_A)
    b = _dokument(tmp_path / "b.json", ST_B)
    rc, dane, _ = _merge(monkeypatch, tmp_path, "rozne", a, b)
    assert rc == 2 and dane is None, "merge nie może zestawiać jakości z różną piaskownicą"
    out = capsys.readouterr().out
    assert "MERGE FAIL-CLOSED" in out and "różny status piaskownicy" in out and "--allow-mixed" in out
    # jawna zgoda działa, ale wynik jest oznaczony jako rozbieżny
    rc2, dane2, md2 = _merge(monkeypatch, tmp_path, "rozne_ok", a, b, flagi=("--allow-mixed",))
    assert rc2 == 0 and dane2["meta"]["merge_identity"]["status"] == "mixed"
    assert dane2["meta"]["sandbox_status"]["divergent"] is True
    assert "RÓŻNE warunki izolacji" in md2, "raport musi mówić o braku wspólnego mianownika"


def test_p2_merge_jednakowa_piaskownica_i_legacy(tmp_path, monkeypatch):
    a = _dokument(tmp_path / "a.json", ST_A)
    c = _dokument(tmp_path / "c.json", dict(ST_A))
    rc, dane, _ = _merge(monkeypatch, tmp_path, "rowne", a, c)
    assert rc == 0 and dane["meta"]["sandbox_status"]["status_id"] == "sbx-maszyna-A"
    # pliki sprzed #10: brak statusu jest NEUTRALNY (kompatybilność wsteczna),
    # a wynik dostaje jawny wpis `unknown`, nie status bieżącej maszyny.
    l1 = _dokument(tmp_path / "l1.json", ST_A, legacy=True)
    l2 = _dokument(tmp_path / "l2.json", ST_A, legacy=True)
    rc2, dane2, _ = _merge(monkeypatch, tmp_path, "legacy", l1, l2, flagi=("--allow-mixed",))
    assert rc2 == 0 and dane2["meta"]["sandbox_status"].get("unknown") is True
    assert dane2["meta"]["sandbox_status"].get("status_id") is None


# ────────────────────────── resume: ostrzeżenie ───────────────────────────
class _Args:
    def __init__(self, base, patch, out):
        self.base, self.patch, self.out = base, patch, out
        self.report = None
        self.allow_legacy = False


def test_p2_resume_ostrzega_przy_latce_z_innej_maszyny(tmp_path, monkeypatch, capsys):
    from localbench import cli
    monkeypatch.setattr(cli, "_odswiez_wersje_zestawu", lambda *a, **k: None)
    baza = tmp_path / "bench.json"
    baza.write_text(json.dumps({
        "meta": {"sandbox_status": dict(ST_A)},
        "models": [{"name": "m", "quality": {"run_spec_id": _SID,
                   "planned_keys": ["k1"], "tasks": [{"key": "k1", "score": 1.0}]}}]},
    ), encoding="utf-8")
    ckpt = tmp_path / "checkpoint.json"
    ckpt.write_text(json.dumps({
        "format": 1, "schema_version": 2, "model": "m", "total": 1,
        "run_spec_id": _SID, "planned_keys": ["k1"],
        "states": {"k1": "scored"},
        "sandbox_status": dict(ST_B),  # łatka z INNEJ piaskownicy
        "tasks": [{"key": "k1", "domain": "git", "level": 1,
                   "score": 1.0, "detail": "ok"}],
    }), encoding="utf-8")
    out = str(tmp_path / "out.json")
    assert cli.cmd_resume(_Args(str(baza), [str(ckpt)], out)) == 0
    komunikat = capsys.readouterr().out
    assert "inna piaskownica" in komunikat and "sbx-maszyna-B" in komunikat, komunikat
    # plik wynikowy zachowuje status bazy (NIE nadpisuje maszyną łatki)
    wynik = json.loads(pathlib.Path(out).read_text(encoding="utf-8"))
    assert wynik["meta"]["sandbox_status"]["status_id"] == "sbx-maszyna-A"


def test_p2_brak_regresji_bramki_p0():
    """#10 nie może poluzować twardej bramki audytu ani wskrzesić archive/."""
    gates = (ROOT / "tools/gates.sh").read_text(encoding="utf-8")
    assert "zaprzeczenie_pct" in gates and "keyword_dump_mean" in gates
    assert "archive/legacy" not in (ROOT / "README.md").read_text(encoding="utf-8")
    assert (ROOT / "localbench/sandbox_stamp.py").is_file()
