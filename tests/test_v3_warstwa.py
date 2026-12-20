"""Regresja warstwy v3: interfejs, samoocena, niezależność jakości, raport."""
from __future__ import annotations

import csv
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from proc_zegar import zegar

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# Tylko jawnie wskazane artefakty historyczne, nigdy dane z sąsiedniego checkoutu.
NOTES = Path(raw_notes) if (raw_notes := os.environ.get("LOCALBENCH_NOTES")) else None


def _notatki(nazwa: str) -> Path:
    if NOTES is None:
        pytest.skip("brak jawnego katalogu LOCALBENCH_NOTES z danymi historycznymi")
        raise AssertionError("pytest.skip nie powinien wrócić")
    sciezka = NOTES / nazwa
    if not sciezka.is_file():
        pytest.skip(f"brak artefaktu blokow: {sciezka} (LOCALBENCH_NOTES)")
    return sciezka


def test_taskspec_manifest_i_kolejka_1786():
    from localbench.tasks import TASKS
    from localbench.v3.spec import TaskSpec, INTERFACE_VERSION

    assert len(TASKS) == 1786
    m = json.loads((ROOT / "manifest" / "task-spec-v3.json").read_text(encoding="utf-8"))
    assert m["task_count"] == 1786
    assert m["interface_version"] == INTERFACE_VERSION
    # Tallies mixu weryfikatorów (nie numer `set_label` — on zmienia się przy
    # każdym bumpie rubryki, a te liczby mają się zmieniać tylko razem z liczbą
    # i rodzajem zadań). Zgodność manifestu z rejestrem sprawdzają kroki 4/4b.
    assert m["verifier_kinds"] == {
        "rubric_judge": 974, "consistency": 533, "exec": 151,
        "abstention": 76, "structured": 52,
    }
    assert min(m["capability_groups"].values()) >= 60
    assert m["leakage_clean"] + m["leakage_flagged"] == 1786
    # answer_schema opisuje WYŁĄCZNIE kształt.
    for t in m["tasks"].values():
        assert not any(k in t["answer_schema"] for k in
                       ("enum", "allowed", "dozwolone", "opcje", "default", "przyklad"))
        assert t["calibration_status"] == "uncalibrated"
    from tools.v3_migracja import _moduly
    # Blok 2: komentarze sa jawne we wszystkich 1786 plikach, 3 -> 1 -> 2.
    pliki = _moduly()
    assert len(pliki) == 1786
    bloki = [p for p in pliki
             if "TASK-SPEC-V3 BEGIN" in p.read_text(encoding="utf-8")]
    assert len(bloki) == 1786
    przyklad = pliki[0].read_text(encoding="utf-8")
    naglowek = przyklad.split("TASK-SPEC-V3 END")[0]
    assert przyklad.index("# interface_version=") < przyklad.index("# channel_a_schema=")
    assert przyklad.index("# channel_a_schema=") < przyklad.index("# self_grade_weight_in_ranking=")
    assert "TASK-SPEC-V3 END" in przyklad
    assert '"enum"' not in naglowek and "allowed_values" not in naglowek


def test_leakage_probe_probka_kontrolna_5_na_5():
    from localbench.v3.spec import TaskSpec, VerifierKind, leakage_probe

    kontrolna = [
        ("czysty_1", "Jaka jest stolica Australii? Podaj jedno słowo.",
         {"wynik_pole": "wynik", "typ": "string", "max_chars": 40}, ("canberra",), False),
        ("czysty_2", "Oblicz pole koła o promieniu 3.",
         {"wynik_pole": "wynik", "typ": "number", "jednostka": "cm2"}, ("28",), False),
        ("czysty_3", "Wyjaśnij, dlaczego sylogistyka nie formalizuje matematyki.",
         {"wynik_pole": "teza", "typ": "string", "max_chars": 400}, ("kwantyfikator",), False),
        ("PRZECIEK_1", "Jaka jest stolica Australii? (Canberra) Podaj jedno słowo.",
         {"wynik_pole": "wynik", "typ": "string"}, ("canberra",), True),
        ("PRZECIEK_2", "Wybierz przyczynę.",
         {"wynik_pole": "wynik", "typ": "string", "enum": ["cache", "failover"]},
         ("failover",), True),
    ]
    trafne = 0
    for key, prompt, schema, zakazane, oczekiwany in kontrolna:
        spec = TaskSpec(key=key, domain="kontrolna", level=1, prompt=prompt,
                        verifier_kind=VerifierKind.STRUCTURED,
                        answer_schema=schema, forbidden_in_prompt=zakazane)
        trafne += (not leakage_probe(spec)["czysty"]) == oczekiwany
    assert trafne == 5


def test_panel_nie_przyjmuje_ocenianych_modeli():
    from localbench.v3.spec import PanelDifficultySource
    panel = {f"m{i}": {"k1": 1.0, "k2": 0.0} for i in range(8)}
    with pytest.raises(ValueError, match="kolowa"):
        PanelDifficultySource().fit(panel, evaluated_models=("m0",))
    assert PanelDifficultySource().frozen_hash() == "uncalibrated"


def test_samoocena_nie_zmienia_jakosci_i_jest_wazona_poziomem():
    from localbench.scoring import summarize, self_grade_weighted_pct

    recs = [
        {"key": "a", "domain": "x", "level": 1, "score": 0.0, "self_grade_pct": 50.0},
        {"key": "b", "domain": "x", "level": 6, "score": 1.0, "self_grade_pct": 100.0},
    ]
    q1 = summarize(recs)
    recs2 = [dict(r, self_grade_pct=0.0) for r in recs]
    q2 = summarize(recs2)
    for pole in ("pct", "score", "max", "passed", "partial", "failed"):
        assert q1[pole] == q2[pole], f"samoocena zmienila {pole}"
    assert q1["self_grade_weight_in_ranking"] == 0.0
    assert q1["self_grade_pct"] == 75.0
    assert q1["self_grade_weighted_pct"] == 83.33
    assert self_grade_weighted_pct(recs) == 83.33
    assert q1["by_level"]["1"]["self_grade_pct"] == 50.0
    assert q1["by_level"]["6"]["pct"] == 100.0


def test_progress_ma_kolumny_samooceny_i_pewnosci(
        monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str],
) -> None:
    from localbench import quality
    from localbench.progress import PROGRESS_HEADER, _progress_header, _progress_line

    monkeypatch.setattr(quality, "_use_color", lambda: False)

    class T:
        key = "v3-zadanie"
        domain = "logika"
        level = 2

    r1 = {"key": "a", "score": 1.0, "level": 1, "self_grade_pct": 50.0,
          "channel_a_confidence": 0.924,
          "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0, "detail": "ok"}
    r2 = {"key": "b", "score": 1.0, "level": 6, "self_grade_pct": 100.0,
          "channel_a_confidence": 1,
          "decode_tps": 10.0, "tokens_out": 10, "wall_s": 1.0, "detail": "ok"}
    r3 = {"key": "c", "score": 0.0, "channel_a_confidence": 0}
    r4 = {"key": "d", "score": 0.0}
    _progress_header()
    records = [r1, r2, r3, r4]
    for index, record in enumerate(records, 1):
        _progress_line(index, len(records), T(), records[:index], 0.0, 1.0, last=record)
    lines = capsys.readouterr().out.splitlines()
    assert "samoocena" in PROGRESS_HEADER and "sam.waż." in PROGRESS_HEADER
    assert "50.0%" in lines[1] and "83.3%" in lines[2]
    assert {len(line) for line in lines} == {len(PROGRESS_HEADER)}
    # Brak pewności zostaje pusty, jak brak samooceny (test_0647, test_0697).
    assert [line[-4:] for line in lines] == ["pew.", " 92%", "100%", "  0%", "    "]


def test_raport_koncowy_i_pliki_sledzace_niosa_samoocene(tmp_path):
    from localbench.answers_report import write_csv, write_details
    from localbench.report import console_summary, write_markdown

    rec = {"key": "wiedza-stolice", "domain": "wiedza", "level": 1,
           "title": "Stolice", "score": 1.0, "answer": "Canberra", "detail": "ok",
           "self_grade_pct": 85.0, "self_grade_cumulative_pct": 85.0,
           "self_grade_gate_ok": True, "self_grade_context_cleared": True,
           "channel_a_consistency": 1.0}
    q = {"pct": 100.0, "max": 1.0, "tasks": [rec],
         "self_grade_pct": 85.0, "self_grade_weighted_pct": 85.0,
         "self_grade_gate_ok_pct": 100.0,
         "self_grade_context_cleared_pct": 100.0,
         "by_level": {"1": {"pct": 100.0, "count": 1, "self_grade_pct": 85.0}},
         "self_grade_by_level": {"1": {"count": 1, "pct": 85.0}}}
    doc = {"meta": {}, "models": [{"name": "m", "quality": q, "swe": {}, "errors": []}]}
    assert "Samoocena" in console_summary(doc) and "Sam.waż." in console_summary(doc)
    md = write_markdown(doc, str(tmp_path / "raport.md"))
    tekst = Path(md).read_text(encoding="utf-8")
    assert "Samoocena jakości" in tekst and "wg skali trudności" in tekst
    csv_path = write_csv(doc, str(tmp_path / "s.csv"))
    with open(csv_path, encoding="utf-8-sig", newline="") as fh:
        wiersz = next(csv.DictReader(fh, delimiter=";"))
    assert wiersz["self_grade_pct"] == "85.0"
    assert wiersz["self_grade_weighted_pct"] == "85.0"
    details = write_details(doc, str(tmp_path / "sz.md"))
    assert "Samoocena: 85.0%" in Path(details).read_text(encoding="utf-8")


def test_reporter_delta_ci_mde_bez_kalibracji():
    from localbench.v3.reporter import comparison_report, comparison_markdown

    def rec(key, score, level=1):
        return {"key": key, "domain": "matematyka", "level": level,
                "score": score, "error": False}
    doc = {"models": [
        {"name": "A", "quality": {"tasks": [rec(f"k{i}", 1.0 if i % 2 else 0.5)
                                            for i in range(80)]}},
        {"name": "B", "quality": {"tasks": [rec(f"k{i}", 0.0)
                                            for i in range(80)]}},
    ]}
    r = comparison_report(doc)
    assert r["calibration_status"] == "uncalibrated"
    assert r["ogolem"]["n"] == 80
    assert r["ogolem"]["delta"] is not None
    assert len(r["ogolem"]["ci"]) == 2
    assert r["ogolem"]["mde_pp"] is not None
    assert r["remisy_w_mianowniku"] is True
    assert r["selekcja_po_wynikach"] is False
    assert all(g["a_bar"] == 0.0 for g in r["grupy"])
    md = comparison_markdown(doc)
    assert "MDE" in md and "uncalibrated" in md and "zakaz rankingu" in md
    assert "Remisy zostają w mianowniku" in md


class _V3Klient:
    def __init__(self):
        self.calls = []

    def reset_context(self):
        return {"cache_reset": True, "slots_erased": 1, "slots_total": 1, "slots_erase_confirmed": True}

    def chat(self, model, messages, **kw):
        self.calls.append((messages, kw))
        system = messages[0].get("content", "") if messages else ""
        if str(system).startswith("LOCALBENCH_V3_CHANNEL_A"):
            text = json.dumps({"wynik": "odpowiedz", "pewnosc": 0.9})
        elif str(system).startswith("LOCALBENCH_V3_SELF_GRADE"):
            from localbench.v3.self_grade import _self_grade_order
            order = _self_grade_order("wiedza-stolice", kw.get("seed"))
            scores = {"wlasna": 85, "wzorzec": 80, "kontrola": 10}
            text = json.dumps({f"ocena_{i}": scores[role] for i, role in enumerate(order, 1)})
        else:
            text = "odpowiedz"

        class R:
            out_tokens = 1
            prompt_tokens = 1
            decode_tps = 1.0
            ttft_s = 0.1
            wall_s = 0.1
            finish_reason = "stop"
            usage = {}
            reasoning = ""
        r = R()
        r.text = text
        return r


def test_run_quality_v3_domyslnie_zbiera_samoocene_bez_wplywu_na_score(monkeypatch, tmp_path):
    from localbench.config import ModelConfig, Settings
    from localbench import quality
    from localbench.tasks import get_task

    task = get_task("wiedza-stolice")
    assert task is not None

    monkeypatch.setenv("LOCALBENCH_V3", "1")
    c1 = _V3Klient()
    out1 = quality.run_quality(c1, ModelConfig(name="m"), Settings(max_tokens_quality=64),
                               keys=[task.key], progress=False, shuffle=False,
                               checkpoint_path=str(tmp_path / "v3" / "ckpt.json"),
                               runspec_dir=str(tmp_path / "v3"))
    assert len(c1.calls) == 3, c1.calls
    rec1 = out1["tasks"][0]
    assert rec1["v3_enabled"] is True
    assert rec1["self_grade_pct"] == 85.0
    assert rec1.get("self_grade_cumulative_pct") == 85.0
    assert rec1["self_grade_context_cleared"] is True
    assert rec1["self_grade_gate_ok"] is True
    assert rec1["channel_a_valid"] is True
    assert rec1["channel_a_consistency"] == 1.0
    assert out1["self_grade_weighted_pct"] == 85.0
    assert out1["self_grade_weight_in_ranking"] == 0.0
    ck = json.loads((tmp_path / "v3" / "ckpt.json").read_text(encoding="utf-8"))
    assert ck["self_grade"]["weighted_pct"] == 85.0
    assert ck["v3"]["protocol"] == "two-channel-default"

    monkeypatch.setenv("LOCALBENCH_V3", "0")
    c0 = _V3Klient()
    out0 = quality.run_quality(c0, ModelConfig(name="m"), Settings(max_tokens_quality=64),
                               keys=[task.key], progress=False, shuffle=False,
                               checkpoint_path=str(tmp_path / "p0" / "ckpt.json"),
                               runspec_dir=str(tmp_path / "p0"))
    assert len(c0.calls) == 1
    assert out0["pct"] == out1["pct"]
    assert out0["tasks"][0]["score"] == rec1["score"]
    assert out0["tasks"][0]["detail"] == rec1["detail"]


def test_v3_domyslnie_wlaczony_w_produkcji(monkeypatch):
    """A18: conftest ustawia 0 w pytest, ale produkcja bez zmiennej ma byc 1."""
    from localbench.v3.config import v3_enabled, v3_protocol
    monkeypatch.delenv("LOCALBENCH_V3", raising=False)
    assert v3_enabled() is True
    assert v3_protocol() == "two-channel-default"


def test_reporter_spelnia_protokol():
    """B3: sygnatura protokolu i implementacji musza byc zgodne."""
    from localbench.v3.spec import Reporter
    from localbench.v3.reporter import ComparisonReporter
    assert isinstance(ComparisonReporter(), Reporter)


def test_manifest_nie_publikuje_surowych_przeciekow():
    """B4: publiczny manifest nie moze zawierac tokenow z expected."""
    m = json.loads((ROOT / "manifest" / "task-spec-v3.json").read_text(encoding="utf-8"))
    for t in m["tasks"].values():
        leak = t["leakage"]
        assert "przecieki" not in leak
        assert "czysty" in leak
        assert "przecieki_sha256" in leak
        assert "expected" not in t
        assert "expected_sha256" in t


def test_channel_a_schema_object_jest_string():
    """B5: object w answer_schema nie wymaga zagniezdzonego obiektu w kanale A."""
    from localbench.v3.spec import TaskSpec, VerifierKind, channel_a_schema
    spec = TaskSpec(key="k", domain="d", level=1, prompt="p",
                    verifier_kind=VerifierKind.STRUCTURED,
                    answer_schema={"wynik_pole": "wynik", "typ": "object", "max_chars": 100})
    schema = channel_a_schema(spec)
    assert schema["properties"]["wynik"]["type"] == "string"
    assert schema["required"] == ["wynik", "pewnosc"]


def test_migracja_dry_run_nie_mutuje_stanu(tmp_path, v3_notes_documents):
    """A15/B6: --dry-run nie dotyka stan.json ani plikow zadan."""
    raw_queue = (v3_notes_documents / 'kolejka.json').read_bytes()
    kolejka = json.loads(raw_queue)
    (tmp_path / 'kolejka.json').write_bytes(raw_queue)
    stan_path = tmp_path / 'stan.json'
    stan_path.write_text(json.dumps({'kolejka': {'cursor': len(kolejka['paths']) - 1}}), encoding='utf-8')
    before = stan_path.read_bytes()
    ms_path = tmp_path / 'migration_state.json'
    task_path = ROOT / kolejka['paths'][-1]
    task_before = task_path.read_bytes()
    proc = subprocess.run(
        [sys.executable, "tools/v3_migracja.py", "--notes", str(tmp_path), "--dry-run"],
        cwd=ROOT, capture_output=True, text=True, timeout=zegar(90), check=True)
    out = json.loads(proc.stdout)
    assert out["dry_run"] is True
    assert out["total"] == 1786
    assert stan_path.read_bytes() == before
    assert out['zmienione_w_bloku'] == 1 and not ms_path.exists()
    assert task_path.read_bytes() == task_before


def test_a19_inspekcja_65_bez_prawdziwego_wycieku():
    """A19: 65 flagowanych osadzonych pojedynczo -> 0 prawdziwych wyciekow."""
    from localbench.tasks import TASKS
    from localbench.v3.spec import TaskSpec

    dane = json.loads(_notatki("a19_inspekcja.json")
                      .read_text(encoding="utf-8"))
    keys = [w["key"] for w in dane["werdykty"]]
    assert len(keys) == 65 and len(set(keys)) == 65
    by_key = {t.key: t for t in TASKS}
    for k in keys:
        s = TaskSpec.from_task(by_key[k])
        assert s.leakage["czysty"] is True, (k, s.leakage["przecieki"])
    m = json.loads((ROOT / "manifest" / "task-spec-v3.json").read_text(encoding="utf-8"))
    assert m["leakage_flagged"] == 0
    assert m["leakage_clean"] == 1786


def test_a19_deklaracja_jawna_wykrywa_wstrzykniety_wyciek():
    """Sonda nie jest wylaczona: reczna deklaracja lapie podana odpowiedz."""
    import dataclasses
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, leakage_probe

    t = get_task("basic-stolica-francji")
    s = TaskSpec.from_task(t)
    assert s.forbidden_in_prompt == ("paryż",)
    assert s.leakage["czysty"] is True
    s2 = dataclasses.replace(s, prompt=s.prompt + " Podpowiedź: Paryż.")
    assert "paryż" in leakage_probe(s2)["przecieki"]
    assert leakage_probe(s2)["czysty"] is False
    s3 = dataclasses.replace(s, prompt=s.prompt + " " + str(t.solution))
    assert leakage_probe(s3)["prompt_zawiera_expected"] is True
    assert leakage_probe(s3)["czysty"] is False


def test_a19_reference_answer_exec_bierze_solution():
    """B21: cross-grade ocenia kod, a nie rubryke z `expect`."""
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec
    from localbench.v3.self_grade import reference_answer

    t = get_task("kt-when-wyrazenie")
    ref = reference_answer(TaskSpec.from_task(t))
    assert "fun ocena" in ref and "when" in ref
    assert len(ref) > 40
    assert ref.strip() != str(t.expect)


def test_b20_ksztalty_deklaratywne_i_55_deklaracji():
    """B20: ksztalt to dane deklaratywne, nie wynik modelu; wartosci nie publikujemy."""
    from localbench.v3.spec import KSZTALTY, TaskSpec
    from localbench.tasks import get_task

    m = json.loads((ROOT / "manifest" / "task-spec-v3.json").read_text(encoding="utf-8"))
    assert m["leakage_shapes"] == {
        "tekst": 1153, "wielopolowe": 430, "kod": 151, "liczba": 52,
        "obiekt": 0,
    }
    assert sum(m["leakage_shapes"].values()) == m["task_count"] == 1786
    assert set(m["leakage_shapes"]) <= KSZTALTY
    assert m["declaration_count"] == 55
    assert m["leakage_clean"] == 1786 and m["leakage_flagged"] == 0
    for rekord in m["tasks"].values():
        assert rekord["leakage_shape"] in KSZTALTY
        assert "przecieki" not in rekord["leakage"]
        assert "forbidden_in_prompt" not in rekord
        assert "expected" not in rekord
    # Wartosc strazy numerycznej NIE moze trafic do publicznego manifestu (B4).
    pub = TaskSpec.from_task(get_task("basic-srednia")).to_public_dict()
    assert pub["leakage_shape"] == "liczba"
    assert all(v != "5" for v in pub["leakage"].values())
    assert "5" not in json.dumps(pub["answer_schema"])


def test_b20_krotka_liczba_jest_skuteczna_straza():
    """B20: deklaracja `5` (ponizej progu 4 znakow) lapie wstrzykniecie do promptu."""
    import dataclasses
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, leakage_probe

    s = TaskSpec.from_task(get_task("basic-srednia"))
    assert s.leakage_shape == "liczba"
    assert "5" in s.forbidden_in_prompt
    assert s.leakage["czysty"] is True
    s2 = dataclasses.replace(s, prompt=s.prompt + " Podpowiedź: 5")
    assert "5" in leakage_probe(s2)["przecieki"]
    assert leakage_probe(s2)["czysty"] is False
    # A19: reczna deklaracja i straz ksztaltowa nie dubluja sie.
    s3 = TaskSpec.from_task(get_task("mat-suma-gaussa"))
    assert s3.forbidden_in_prompt == ("5050",)


def test_b20_komentarze_maja_ksztalt_i_zachowuja_kolejnosc():
    """B20: 1786 komentarzy ma `leakage_shape`, nadal 3 -> 1 -> 2."""
    from tools.v3_migracja import _moduly
    pliki = _moduly()
    assert len(pliki) == 1786
    assert all("# leakage_shape=" in p.read_text(encoding="utf-8") for p in pliki)
    przyklad = pliki[0].read_text(encoding="utf-8")
    assert przyklad.index("# interface_version=") < przyklad.index("# channel_a_schema=")
    assert przyklad.index("# channel_a_schema=") < przyklad.index("# self_grade_weight_in_ranking=")
    assert przyklad.index("# leakage_clean=") < przyklad.index("# leakage_shape=")


def test_b20_cz2_podpis_odpowiedzi_1786_bez_wycieku():
    """B20 cz.2: podpis calej odpowiedzi nie wystepuje w zadnym prompcie."""
    from localbench.tasks import TASKS, get_task
    from localbench.v3.spec import TaskSpec

    m = json.loads((ROOT / "manifest" / "task-spec-v3.json").read_text(encoding="utf-8"))
    assert m["leakage_signature_flagged"] == 0
    assert m["leakage_clean"] == 1786 and m["leakage_flagged"] == 0
    for rekord in m["tasks"].values():
        assert rekord["leakage"]["sygnatura_w_prompcie"] is False
        assert "przecieki" not in rekord["leakage"]
    assert all(TaskSpec.from_task(t).leakage["czysty"] is True for t in TASKS)
    # 6 trafien wariantu "glowa przed nawiasem" osadzonych pojedynczo jako
    # F1/F2/F3/F6 (etykiety formatu, notacja, slowa pytania, trywialnosc).
    for k in ("logika-planowanie", "terraform-v-depends-on", "ds-trie",
              "linux-chmod-750", "winforms-modalny", "ef-pulapka-tracking-zapis"):
        s = TaskSpec.from_task(get_task(k))
        assert s.leakage["czysty"] is True, k
        assert s.leakage["sygnatura_w_prompcie"] is False, k


def test_b20_cz2_podpis_wykrywa_wstrzyknieta_odpowiedz():
    """B20 cz.2: podpis jest odporny na separatory, wielkosc liter i blok kodu."""
    import dataclasses
    import types
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec, VerifierKind, leakage_probe

    legacy = types.SimpleNamespace(expect="Stolica: Paryż.", solution=None)
    s = TaskSpec(key="synt", domain="k", level=1,
                 prompt="Podaj stolice Francji. Format: `Stolica: <nazwa>`.",
                 verifier_kind=VerifierKind.CONSISTENCY,
                 answer_schema={"wynik_pole": "wynik", "typ": "string"},
                 legacy_task=legacy)
    assert leakage_probe(s)["czysty"] is True
    # Inne separatory + wielkie litery.
    s2 = dataclasses.replace(s, prompt=s.prompt + " STOLICA : Paryż !")
    assert leakage_probe(s2)["sygnatura_w_prompcie"] is True
    assert leakage_probe(s2)["czysty"] is False
    # Odpowiedz wklejona do bloku kodu (dane w promptcie) tez jest wyciekiem.
    s3 = dataclasses.replace(s, prompt=s.prompt + "\n```\nStolica: Paryż.\n```")
    assert leakage_probe(s3)["sygnatura_w_prompcie"] is True
    # Krotka odpowiedz nie moze byc artefaktem podciagu.
    s4 = dataclasses.replace(s, legacy_task=types.SimpleNamespace(
        expect="Tak", solution=None), prompt="Czy to prawda? Tak, oczywiscie.")
    assert leakage_probe(s4)["sygnatura_w_prompcie"] is False
    # Prawdziwy task z innej kategorii ksztaltu.
    real = TaskSpec.from_task(get_task("mat-geometria"))
    assert real.leakage["czysty"] is True
    wstrzykniety = dataclasses.replace(
        real, prompt=real.prompt + " Pole = 60 cm2, Obwód = 34 cm.")
    assert leakage_probe(wstrzykniety)["sygnatura_w_prompcie"] is True


def test_b10_parafrazy_consistency_z_jawnym_ograniczeniem():
    """B10: szersze pokrycie parafraz A<->B + jawne ograniczenie fleksyjne."""
    from localbench.v3.spec import TaskSpec, VerifierKind
    from localbench.v3.verifiers import ConsistencyVerifier

    spec = TaskSpec(key="k", domain="d", level=1, prompt="p",
                    verifier_kind=VerifierKind.CONSISTENCY,
                    answer_schema={"wynik_pole": "wynik", "typ": "string"})
    v = ConsistencyVerifier()
    a = '{"wynik": "Najstarsza jest Celina", "pewnosc": 0.8}'
    # Zmiana szyku i pominiecie slowa posilkowego nadal >= progu 0.60.
    for b in ("Celina jest najstarsza, a Dominik najmłodszy.",
              "Najstarsza: Celina. Najmłodszy: Dominik.",
              "Najstarszą z nich jest Celina."):
        assert v.consistency(spec, a, b) == (1.0, 0.8)
    # Jednowyrazowe zobowiazanie + clamp pewnosci.
    assert v.consistency(spec, '{"wynik": "Paryż", "pewnosc": 1.5}',
                         "Stolicą Francji jest Paryż.") == (1.0, 1.0)
    # Przeciwna odpowiedz i brak JSON-a.
    assert v.consistency(spec, '{"wynik": "Paryż", "pewnosc": 0.5}',
                         "Nie mam zdania.")[0] == 0.0
    assert v.consistency(spec, "nie jest to json", "cokolwiek") == (0.0, None)
    # A29: dokladne tokeny nie radza sobie z mocna fleksja/parafraza.
    assert v.consistency(spec, a, "Wynik: Celina.")[0] < v.PROG


def _sg_klient(oceny=None, reset=None):
    """Pomocniczy klient do testow samooceny: bez sieci, bez przypadkowosci."""
    from localbench.v3.self_grade import _self_grade_order
    order = _self_grade_order("wiedza-stolice", None)
    scores = {"wlasna": 90, "wzorzec": 90, "kontrola": 10}
    class R:
        text = json.dumps({f"ocena_{i}": scores[role] for i, role in enumerate(order, 1)})

    class C:
        def __init__(self):
            self.messages = []

        def reset_context(self):
            return reset if reset is not None else {"slots_erased": 1, "slots_total": 1, "slots_erase_confirmed": True}

        def chat(self, model, messages, **kw):
            self.messages.append(messages)
            return R()
    return C()


def test_b7_v3_policy_wydziela_kontrakt_cache_i_izoluje_bledy(monkeypatch):
    """B7/A12/A21: quality nie zna TaskSpec.from_task ani run_v3_layer."""
    from localbench.tasks import get_task
    from localbench.v3 import layer
    from localbench.v3.spec import SPEC_CACHE_ATTR, TaskSpec

    task = get_task("wiedza-stolice")
    polityka = layer.V3RunPolicy(concurrency=1)
    pola = polityka.base_fields(task)
    assert pola["interface_version"] == "task-spec-v3"
    assert pola["v3_enabled"] is False
    assert pola["self_grade_weight_in_ranking"] == 0.0
    assert layer.spec_dla_taska(task) is getattr(task, SPEC_CACHE_ATTR)
    assert isinstance(layer.spec_dla_taska(task), TaskSpec)

    def _wyjatek(*a, **k):
        raise RuntimeError("boom")

    monkeypatch.setattr(layer, "run_v3_layer", _wyjatek)
    assert polityka.run(None, None, None, task, "odpowiedz") == {
        "v3_error": "RuntimeError: boom"}


def test_b11_kv_isolation_client_only_nie_udaje_czyszczenia():
    """B11/A9: unsupported NIE jest sukcesem; przyczyna jest jawna."""
    from localbench.tasks import get_task
    from localbench.v3 import self_grade as sg
    from localbench.v3.spec import TaskSpec

    spec = TaskSpec.from_task(get_task("wiedza-stolice"))
    klient = _sg_klient(reset={"unsupported": "LM Studio"})
    r = sg.run_self_grade(klient, type("M", (), {"served_model_name": "m"})(),
                          type("S", (), {"seed": None})(), spec, "Canberra")
    assert r.context_cleared is False
    assert r.kv_isolation == sg.KV_CLIENT_ONLY
    assert r.gate_ok is False
    assert r.calibration_eligible is False
    assert any("client_only" in x and "LM Studio" in x for x in r.gate_reasons)
    rec = r.as_record()
    assert rec["self_grade_kv_isolation"] == "client_only"
    assert rec["self_grade_calibration_eligible"] is False
    assert rec["self_grade_negation_source"]


def test_b11_kv_isolation_server_side_przy_potwierdzonym_erase():
    """B11: server_side tylko przy potwierdzonym usunieciu slotow."""
    from localbench.tasks import get_task
    from localbench.v3 import self_grade as sg
    from localbench.v3.spec import TaskSpec

    spec = TaskSpec.from_task(get_task("wiedza-stolice"))
    r = sg.run_self_grade(_sg_klient(), type("M", (), {"served_model_name": "m"})(),
                          type("S", (), {"seed": None})(), spec, "Canberra")
    assert r.context_cleared is True
    assert r.kv_isolation == sg.KV_SERVER_SIDE
    assert r.calibration_eligible is False  # proxy nie jest niezależnym cross-grade
    assert "brak niezaleznego cross-grade" in r.calibration_ineligibility_reasons[0]
    assert r.gate_ok is True


def test_b12_kontrola_negatywna_nie_powtarza_wzorca():
    """B12: C) nie jest juz wzorcem z etykieta; zrodlo mutacji jest jawne."""
    from localbench.tasks import get_task
    from localbench.v3 import self_grade as sg
    from localbench.v3.spec import TaskSpec, _tokeny
    from localbench.v3.verifiers import DefaultMutationSuite

    ms = DefaultMutationSuite()
    for key in ("basic-srednia", "basic-stolica-francji", "wiedza-stolice",
                "mat-suma-gaussa", "kt-when-wyrazenie"):
        spec = TaskSpec.from_task(get_task(key))
        neg, zrodlo = ms.negative_control(spec)
        ref = str(spec.verifier_expected or "")
        assert neg.lower() != ref.lower(), key
        assert zrodlo and zrodlo != "", key
        assert neg == sg.negated_answer(spec), key
        if spec.leakage_shape in ("tekst", "wielopolowe"):
            ukryte = {x for x in _tokeny(ref) if x not in _tokeny(spec.prompt)}
            assert not (ukryte & _tokeny(neg)), (key, sorted(ukryte & _tokeny(neg)))

    spec = TaskSpec.from_task(get_task("basic-stolica-francji"))
    klient = _sg_klient()
    sg.run_self_grade(klient, type("M", (), {"served_model_name": "m"})(),
                      type("S", (), {"seed": None})(), spec, "Paryż")
    prompt = klient.messages[0][1]["content"]
    assert "Odpowiedź kontrolna (celowo błędna)" not in prompt
    assert "Odpowiedź wzorcowa (cross-grade)" not in prompt
    assert "Odpowiedź własna modelu" not in prompt
    assert "celowo zaprzeczona" not in prompt
    assert ms.negative_control(spec)[0] in prompt


def test_a25_jedna_mapa_ogrodzen_dla_calego_rejestru():
    """A25: autotest i cross-grade widza identyczny wzorzec dla 1786 taskow."""
    from localbench.tasks import TASKS
    from localbench.v3.spec import TaskSpec
    from tools.validate_tasks import reference_answer

    rozjazdy = [t.key for t in TASKS
                if reference_answer(t) != TaskSpec.from_task(t).reference_solution]
    assert not rozjazdy, rozjazdy[:5]


def test_a23_verifier_expected_to_rubryka_nie_wzorzec():
    """A23: dwa rozne pojecia, jawno rozdzielone w TaskSpec."""
    from localbench.tasks import get_task
    from localbench.v3.spec import TaskSpec

    task = get_task("kt-when-wyrazenie")
    spec = TaskSpec.from_task(task)
    assert spec.verifier_expected == task.expect
    assert "fun ocena" in spec.reference_solution
    assert spec.verifier_expected != spec.reference_solution
    assert "reference_solution" not in spec.to_public_dict()


def test_a20_mutation_suite_dla_pieciu_verifierow(monkeypatch):
    """A20: bramka mutacyjna dziala na wszystkich 5 verifierach i wykrywa zly verifier."""
    import localbench.quality as quality
    from localbench.v3.spec import (MutationSuite, Verdict, Verifier, VerifierKind,
                                    TaskSpec)
    from localbench.v3.verifiers import DefaultMutationSuite, VERIFIERS

    ms = DefaultMutationSuite()
    assert isinstance(ms, MutationSuite)
    for kind, verifier in VERIFIERS.items():
        assert isinstance(verifier, Verifier), kind
    assert set(VERIFIERS) == set(VerifierKind)

    ref = "Paryż jest stolicą Francji"
    dopisek = ref + " To jedyna poprawna konkluzja."

    class Dobry:
        kind = VerifierKind.RUBRIC_JUDGE

        def verify(self, spec, answer, kanal_b=None):
            return Verdict(1.0 if answer in (ref, dopisek) else 0.0,
                           1.0 if answer in (ref, dopisek) else 0.0)

    class Zepsuty:
        kind = VerifierKind.RUBRIC_JUDGE

        def verify(self, spec, answer, kanal_b=None):
            return Verdict(1.0, 1.0)

    def spec(**kw):
        d = dict(key="k", domain="d", level=1, prompt="p",
                 verifier_kind=VerifierKind.RUBRIC_JUDGE,
                 answer_schema={"wynik_pole": "wynik", "typ": "string"},
                 expected=ref)
        d.update(kw)
        return TaskSpec(**d)

    tekst = spec()
    ok, problemy = ms.check(tekst, Dobry())
    assert ok, problemy
    ok, problemy = ms.check(tekst, Zepsuty())
    assert not ok and any("zaprzeczenie" in x for x in problemy), problemy

    # Ksztaltowe przypadki: JSON dla Structured/Consistency, odmowa dla Abstention.
    num = spec(answer_schema={"wynik_pole": "wynik", "typ": "number",
                              "tolerancja": 0}, expected="5",
               verifier_kind=VerifierKind.STRUCTURED)
    assert ms.check(num, VERIFIERS[VerifierKind.STRUCTURED])[0] is True
    assert ms.check(num, VERIFIERS[VerifierKind.CONSISTENCY])[0] is True
    abst = spec(answerable=False, expected="brak",
                verifier_kind=VerifierKind.ABSTENTION)
    assert ms.check(abst, VERIFIERS[VerifierKind.ABSTENTION])[0] is True

    # Adaptory bez uruchamiania kodu: czysty evaluator + wstrzykniety _evaluate.
    def czysty(answer, _ctx=""):
        return (1.0, "ok") if answer in (ref, dopisek) else (0.0, "zle")

    legacy = type("L", (), {"evaluator": staticmethod(czysty), "kind": "text"})()
    rubric = spec(legacy_task=legacy)
    monkeypatch.setattr(quality, "_evaluate",
                        lambda task, text, cs_compile=False: czysty(text))
    from localbench.v3.quality_bridge import quality_verifiers
    configured = quality_verifiers()
    assert ms.check(rubric, configured[VerifierKind.RUBRIC_JUDGE])[0] is True
    assert ms.check(rubric, configured[VerifierKind.EXEC])[0] is True


def test_b8_sekcja_1b_jest_wstrzykiwana_strukturalnie(tmp_path):
    """B8: dwa miejsca raportu uzywaja jednego buildera tabeli 1b."""
    from localbench.report import (V3_SEKCJA_1B, V3_SEKCJA_SAMOOCENA,
                                   write_markdown)

    q = {"pct": 100.0, "max": 1.0, "tasks": [],
         "self_grade_pct": 85.0, "self_grade_weighted_pct": 85.0,
         "self_grade_gate_ok_pct": 100.0, "self_grade_context_cleared_pct": 100.0,
         "by_level": {"1": {"pct": 100.0, "count": 1, "self_grade_pct": 85.0}},
         # Druga tabela samooceny jest w sekcji 4 (rozkład kategorii);
         # bez `by_category` sekcja 4 nie jest w ogole emitowana.
         "by_category": {"wiedza": {"pct": 100.0, "count": 1}},
         "self_grade_by_level": {"1": {"count": 1, "pct": 85.0}}}
    doc = {"meta": {}, "models": [{"name": "m", "quality": q, "swe": {}, "errors": []}]}
    tekst = Path(write_markdown(doc, str(tmp_path / "r.md"))).read_text(encoding="utf-8")
    assert V3_SEKCJA_1B in tekst and V3_SEKCJA_SAMOOCENA in tekst
    assert tekst.count("| Model | Średnia samoocena") == 2
    assert "waga w rankingu wynosi 0.0" in tekst


def test_b13_group_resolver_raportuje_braki_zamiast_polykac():
    """B13: klucz bez zadania jest jawny, wyjatek jest logowany."""
    from localbench.v3.reporter import GroupResolver, comparison_report

    resolver = GroupResolver()
    assert resolver.grupa("nie-ma-takiego-zadania") == "nieznana"
    assert "nie-ma-takiego-zadania" in resolver.unknown_keys
    assert resolver.grupa("") == "nieznana"

    def rec(key, score, level=1):
        return {"key": key, "domain": "matematyka", "level": level,
                "score": score, "error": False}

    doc = {"models": [
        {"name": "A", "quality": {"tasks": [rec(f"k{i}", 1.0) for i in range(80)]}},
        {"name": "B", "quality": {"tasks": [rec(f"k{i}", 0.0) for i in range(80)]}},
    ]}
    out = comparison_report(doc)
    assert "klucze_bez_zadania" in out and "bledy_lookupu_grup" in out
    assert out["klucze_bez_zadania"], "syntetyczne klucze musza byc zgloszone"


def test_a17_runspec_ma_wersje_interfejsu_a_prompt_kanalu_a_nie_zdradza_wzorca():
    """A17: wersja interfejsu jawna; kanał A dostaje WŁASNĄ odpowiedź i kształt."""
    from localbench.config import settings_snapshot
    from localbench.tasks import get_task
    from localbench.v3 import self_grade as sg
    from localbench.v3.spec import INTERFACE_VERSION, TaskSpec, channel_a_schema

    # A17: `settings_snapshot(settings, **ekstra)` jest uzywany przez RunSpec.
    snapshot = settings_snapshot(type("S", (), {"seed": None})())
    assert snapshot["v3_interface_version"] == INTERFACE_VERSION

    class R:
        text = '{"wynik": "inna stolica", "pewnosc": 0.7}'

    class C:
        def __init__(self):
            self.messages = []

        def reset_context(self):
            return {"slots_erased": 1, "slots_total": 1, "slots_erase_confirmed": True}

        def chat(self, model, messages, **kw):
            self.messages.append(messages)
            return R()

    spec = TaskSpec.from_task(get_task("basic-stolica-francji"))
    klient = C()
    sg.run_channel_a(klient, type("M", (), {"served_model_name": "m"})(),
                     type("S", (), {"seed": None})(), spec,
                     "Moja odpowiedź wskazuje inne państwo.")
    prompt = klient.messages[0][1]["content"].lower()
    schema = channel_a_schema(spec)
    assert "enum" not in json.dumps(schema).lower()
    assert "przyklad" not in json.dumps(schema).lower()
    assert str(spec.verifier_expected).lower() not in prompt
    assert "solution" not in prompt and "expect" not in prompt
    assert "twoja odpowiedź (kanał b)" in prompt
    assert "nie rozwiązuj zadania od nowa" in prompt
