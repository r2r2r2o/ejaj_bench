"""Kontrakt pkt 2: globalny hash rejestru (pochodzenie) rozdzielony od tożsamości zestawu.

Stanowisko z `docs/walidacja-rdzenia.md`:

    „W wyniku rozdzielić globalny hash rejestru (pochodzenie) od identyfikatora
    i liczebności zestawu użytego w RunSpecie. Zmiana wyłącznie eksperymentu nie
    powinna zmieniać tożsamości rdzenia; zmiana jego członkostwa, kolejności,
    treści, użytej rubryki lub polityki musi być wykrywalna. Nie wyłączać
    wersjonowania współdzielonego kodu oceny. Sprawdzić `report`, `resume`
    i `merge`, nie tylko CLI."

Pierwotny eksperyment z dokumentu: plan dla `instr-json`, mutacja TYLKO w
pamięci niewybranego `logika-sylogizm`, przeliczenie manifestu. Efektywny
prompt, model i ustawienia bez zmian — a mimo to przesuwały się
`content_hash` i `spec_id`. Te kontrole pilnują, żeby to nie wróciło, i
jednocześnie żeby rozdzielenie nie stało się dziurą: członek zestawu, jego
treść, rubryka i polityka nadal muszą być wykrywalne.
"""
from __future__ import annotations

import copy
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from localbench import runspec as rs  # noqa: E402
from localbench.config import ModelConfig, Settings  # noqa: E402
from localbench.tasks import get_task  # noqa: E402

PLAN = ("instr-json", "logika-sylogizm")


def rejestr(zmien=None, *, etykieta="ts-aaaa", tresc_globalna="a" * 64,
            rubric_globalna="b" * 64):
    """Syntetyczna migawka rejestru: trzy zadania, w tym jeden eksperyment.

    `zmien` to `{klucz: {content|rubric: nowy_skrót}}` — symuluje zmianę w
    katalogu bez przepisywania plików zadań.
    """
    sygn = {
        "instr-json":       {"content": "1" * 64, "rubric": "A" * 64},
        "logika-sylogizm":  {"content": "2" * 64, "rubric": "B" * 64},
        "zadanie-spolne":   {"content": "3" * 64, "rubric": "C" * 64},
    }
    for klucz, pola in (zmien or {}).items():
        sygn.setdefault(klucz, {"content": "0" * 64, "rubric": "0" * 64}).update(pola)
    from localbench.tasks_version import hash_zestawu
    return {"task_count": len(sygn), "content_hash": tresc_globalna,
            "rubric_hash": rubric_globalna,
            "set_hash": hash_zestawu("fikcyjny-katalog", len(sygn)),
            "set_label": etykieta,
            "tasks": sygn}


def buduj(klucze=PLAN):
    return rs.build_runspec(
        model=ModelConfig(name="m", base_url="http://127.0.0.1:8080"),
        settings=Settings(), tasks=[get_task(k) for k in klucze],
        cs_compile=False, max_tokens_cap=2400, concurrency=1,
        shuffle=False, shuffle_seed=42)


@pytest.fixture
def bez_cache(monkeypatch):
    """Migawka rejestru jest cachowana — każdy test musi Startować czysto."""
    rs.czysc_migawke_rejestru()
    yield monkeypatch
    rs.czysc_migawke_rejestru()


# ---------------------------------------------------------------- pkt 2: sedno


def test_zmiana_zadania_spoza_planu_nie_przesuwa_spec_id(bez_cache):
    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    przed = buduj()

    # Eksperyment z dokumentu: zmieniamy treść zadania, którego w planie NIE MA,
    # i przeliczamy skróty globalne — bo tak robi `compute_manifest()`.
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr(
        zmien={"zadanie-spolne": {"content": "9" * 64}},
        tresc_globalna="f" * 64, etykieta="ts-bbbb"))
    rs.czysc_migawke_rejestru()
    po = buduj()

    assert przed.scoring["plan_set_hash"] == po.scoring["plan_set_hash"], (
        "tożsamość ZESTAWU UŻYTEGO zmieniła się od eksperymentu — pkt 2 nie działa")
    assert przed.spec_id == po.spec_id, (
        "`spec_id` przebiegu rdzenia przesunął się bez żadnej decyzji pomiarowej")
    assert przed.registry["content_hash"] != po.registry["content_hash"], (
        "test nie udowodnił niczego: globalny skrót nawet się nie zmienił")
    assert po.registry["set_label"] == "ts-bbbb", (
        "pochodzenie zniknęło z wyniku — rozdzielenie nie może oznaczać utraty")


def test_zmiana_czlonkostwa_tresci_i_rubryki_w_planie_jest_wykrywalna(bez_cache):
    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    bazowy = buduj()
    assert bazowy.spec_id

    przypadki = {
        "treść zadania w planie": rejestr(zmien={"instr-json": {"content": "9" * 64}}),
        "rubryka zadania w planie": rejestr(zmien={"logika-sylogizm": {"rubric": "9" * 64}}),
        "usunięcie zadania z rejestru": {**rejestr(),
                                         "tasks": {k: v for k, v in rejestr()["tasks"].items()
                                                   if k != "instr-json"}},
    }
    for opis, migawka in przypadki.items():
        monkeypatch.setattr(rs, "_registry_snapshot", lambda m=migawka: m)
        rs.czysc_migawke_rejestru()
        if opis.startswith("usunięcie"):
            # Fail-closed: brak sygnatury członka planu NIE może dać tożsamości.
            with pytest.raises(KeyError, match="poza rejestrem"):
                buduj()
            continue
        assert buduj().spec_id != bazowy.spec_id, f"hash NIE widzi: {opis}"


def test_kolejnosc_planu_widoczna_w_spec_id_ale_nie_w_identycznosci_zbioru(bez_cache):
    """Zestaw to zbiór; kolejność to plan. Oba są w tożsamości, ale osobno."""
    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    a = buduj(PLAN)
    b = buduj(tuple(reversed(PLAN)))
    assert a.scoring["plan_set_hash"] == b.scoring["plan_set_hash"]
    assert a.planned_keys != b.planned_keys
    assert a.spec_id != b.spec_id, "kolejność planu musi zmieniać identyfikator przebiegu"


def test_polityka_oceniania_nadal_wersjonuje_wspołdzony_kod(bez_cache):
    """pkt 2 wprost: „nie wyłączać wersjonowania współdzielonego kodu oceny"."""
    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    pierwotny = rs.GRADER_VERSION
    try:
        rs.GRADER_VERSION = "inna-polityka-v9"
        assert buduj().scoring["grader_version"] == "inna-polityka-v9"
        assert buduj().scoring["interface_version"]
    finally:
        rs.GRADER_VERSION = pierwotny
        rs.czysc_migawke_rejestru()


def test_liczebnosc_zestawu_jest_w_tozsamosci_a_nie_tylko_w_liscie(bez_cache):
    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    pelny = buduj(PLAN)
    okrojony = buduj(PLAN[:1])
    assert pelny.scoring["planned_task_count"] == 2
    assert okrojony.scoring["planned_task_count"] == 1
    assert okrojony.spec_id != pelny.spec_id


def test_pusty_plan_i_duplikaty_odmawiaja(bez_cache):
    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    with pytest.raises(ValueError, match="pusty plan"):
        rs.tozsamosc_zestawu(())
    with pytest.raises(ValueError, match="duplikaty"):
        rs.tozsamosc_zestawu(("instr-json", "instr-json"))


# ------------------------------------------------- prawdziwy rejestr (bez sond)


def test_na_prawdziwym_rejestrze_pochodzenie_i_zestaw_to_dwa_rowne_twierdzenia():
    """Bez monkeypatcha: to, co naprawdę liczy produkcyjne `build_runspec`."""
    zadania = [get_task("instr-json"), get_task("logika-sylogizm")]
    spec = rs.build_runspec(model=ModelConfig(name="m"), settings=Settings(),
                            tasks=zadania, cs_compile=False, max_tokens_cap=2400,
                            concurrency=1, shuffle=False, shuffle_seed=42)
    manifest = rs._registry_snapshot()

    assert spec.registry["content_hash"] == manifest["content_hash"]
    assert spec.registry["task_count"] == manifest["task_count"] == 1786
    assert spec.scoring["planned_task_count"] == 2
    # Skróty muszą się różnić — w przeciwnym razie „rozdzielenie" jest tylko
    # zmianą nazwy pola, a nie rozdzieleniem tożsamości.
    assert spec.scoring["plan_content_hash"] != spec.registry["content_hash"]
    assert spec.scoring["plan_set_label"].startswith("ps-")
    assert spec.registry["set_label"].startswith("ts-")
    # Niechronione przez `spec_id` — i nazwane po imieniu, nie zatajone.
    from localbench.runspec import verify_runspec_integrity
    wynik = verify_runspec_integrity(spec.as_dict())
    assert wynik["status"] == "zgodny"
    assert "registry" in wynik["niechronione_pola"]


# ------------------------------------------------------------------ merge


def _wynik(spec, *, etykieta, pochodzenie):
    """Fikcyjny plik wynikowy z danym pochodzeniem rejestru w `meta`."""
    return {"meta": {"tasks_set_label": etykieta,
                     "tasks_set_hash": pochodzenie,
                     "tasks_content_hash": pochodzenie[:64],
                     "tasks_rubric_hash": pochodzenie[::-1][:64]},
            "models": [{"name": "m", "quality": {
                "run_spec_id": spec.spec_id,
                "schema_version": spec.schema_version,
                "planned_keys": list(spec.planned_keys),
                "run_spec_ref": spec.ref(),
                "tasks": [{"key": k, "score": 0.5, "level": 1}
                          for k in spec.planned_keys]}}]}


def test_merge_nie_odmawia_przy_roznym_pochodzeniu_a_tym_samym_zespole(bez_cache):
    from localbench.merge_utils import sprawdz_tozsamosc_merge, tozsamosc_pliku

    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    a = _wynik(buduj(), etykieta="ts-aaaa", pochodzenie="a" * 64)
    b = _wynik(buduj(), etykieta="ts-bbbb", pochodzenie="b" * 64)

    migawki = [tozsamosc_pliku("A.json", a), tozsamosc_pliku("B.json", b)]
    wynik = sprawdz_tozsamosc_merge(migawki=migawki)
    assert wynik["status"] == "verified", wynik
    assert wynik["pochodzenie_rejestru_rozbiezne"] is True, (
        "rozjazd pochodzenia musi być ZAPISANY, nawet gdy nie blokuje")


def test_merge_odmawia_przy_roznym_zespole_użytym_w_planie(bez_cache):
    from localbench.merge_utils import MergeIdentityError, sprawdz_tozsamosc_merge
    from localbench.merge_utils import tozsamosc_pliku

    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    a = _wynik(buduj(PLAN), etykieta="ts-aaaa", pochodzenie="a" * 64)
    b = _wynik(buduj(PLAN[:1]), etykieta="ts-aaaa", pochodzenie="a" * 64)
    migawki = [tozsamosc_pliku("A.json", a), tozsamosc_pliku("B.json", b)]
    with pytest.raises(MergeIdentityError, match="ZESTAW UŻYTY W PLANIE"):
        sprawdz_tozsamosc_merge(migawki=migawki)


# ----------------------------------------------------------------- raport


def test_raport_mowi_ile_zadan_policzono_a_nie_ile_ich_jest_w_katalogu(bez_cache):
    from localbench.report import render_markdown

    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    spec = buduj()
    dane = {"meta": {"version": "test", "layers": ["quality"], "started": "x", "finished": "y",
                     "tasks_set_label": "ts-katalog", "tasks_count": 1786,
                     "tasks_content_hash": "a" * 64, "tasks_rubric_hash": "b" * 64},
            "models": [{"name": "m", "quality": {
                "run_spec_id": spec.spec_id, "run_spec_ref": spec.ref(),
                "planned_keys": list(spec.planned_keys), "summary": {},
                "tasks": [{"key": k, "score": 0.5, "level": 1, "domain": "fake"}
                          for k in spec.planned_keys]}}]}

    md = render_markdown(dane)
    assert "**Katalog pytań (pochodzenie):**" in md, "pochodzenie nie opisane wprost"
    assert "**Zestaw w planie:**" in md, (
        "raport znowu pokazuje tylko katalog 1786 zadań — a liczby policzono z 2")
    assert "2 zadań" in md.split("**Zestaw w planie:**")[1].splitlines()[0]


def test_raport_ostrzega_gdy_wpis_nosia_rozne_zestawy(bez_cache):
    from localbench.report import render_markdown

    monkeypatch = bez_cache
    monkeypatch.setattr(rs, "_registry_snapshot", lambda: rejestr())
    dwa = buduj(PLAN)
    jeden = buduj(PLAN[:1])
    model = lambda spec, nazwa: {"name": nazwa, "quality": {
        "run_spec_id": spec.spec_id, "run_spec_ref": spec.ref(),
        "planned_keys": list(spec.planned_keys), "summary": {},
        "tasks": [{"key": k, "score": 0.5, "level": 1, "domain": "fake"}
                  for k in spec.planned_keys]}}
    dane = {"meta": {"version": "test", "layers": ["quality"], "started": "x", "finished": "y"},
            "models": [model(dwa, "A"), model(jeden, "B")]}
    md = render_markdown(dane)
    assert "wariantów" in md and "różnych zestawów" in md


def test_raport_dokumentu_bez_plan_set_hash_mowi_o_liczebnosci_bez_tozsamosci(bez_cache):
    """Schema 2 / plik bez RunSpecu: pokazać liczbę planu, nie udawać `plan_set_hash`."""
    from localbench.report import render_markdown

    klucze = ["instr-json", "logika-sylogizm"]
    dane = {"meta": {"version": "test", "layers": ["quality"], "started": "x", "finished": "y",
                     "tasks_set_label": "ts-katalog", "tasks_count": 1786},
            "models": [{"name": "m", "quality": {
                "planned_keys": klucze, "summary": {},
                "tasks": [{"key": k, "score": 0.5, "level": 1, "domain": "fake"}
                          for k in klucze]}}]}
    md = render_markdown(dane)
    linia = md.split("**Zestaw w planie:**")[1].splitlines()[0]
    assert "2 zadań" in linia, f"liczebność planu zniknęła: {linia}"
    assert "bez tożsamości zestawu" in linia and "run_spec_id" in linia
