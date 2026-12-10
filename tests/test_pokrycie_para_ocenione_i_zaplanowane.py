"""Strażnik punktu 3 kontraktu: wynik idzie w parze z liczbą ocenionych i zaplanowanych.

Stan niepełny musi być OZNACZONY jako niepełny, a nie sprzedany jako porównywalny
ranking (docs/walidacja-rdzenia.md, pkt 3). Pierwszy test odtwarza pomiar
przytoczony w kontrakcie; reszta pilnuje, żeby żadne miejsce pokazujące procent
nie zgubiło mianownika.
"""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest

from localbench.pokrycie import (BAZA_NIEZNANA, BAZA_PLAN, BAZA_ZAPISANE,
                                 PROG_POKRYCIA, baza_pokrycia, etykieta_stanu,
                                 para_ocenione_zaplanowane, stan_pokrycia)
from localbench.scoring import score_pct, summarize


def _zadania(oceny: list) -> list[dict]:
    """Rekordy o równych wagach (ten sam poziom) — żeby procent był czytelny."""
    return [{"key": f"t{i}", "domain": "math", "level": 2, "score": s,
             "error": False, "detail": "ok"} for i, s in enumerate(oceny)]


# ------------------------------------------------------- sam pomiar z kontraktu
def test_ten_sam_wynik_dwa_rozne_zdania_bez_mianownika():
    """Dwa zadania (1 i 0) dają 50%; po oznaczeniu drugiego jako awarię — 100%.

    To cytat z pkt 3, zmierzony tu od nowa na prawdziwym `score_pct`. Obie liczby
    są prawdziwe. Różnicę widać dopiero po parze ocenione/zaplanowane.
    """
    dwa = _zadania([1.0, 0.0])
    assert score_pct(dwa) == 50.0

    awaria = _zadania([1.0, 0.0])
    awaria[1]["error"] = True
    awaria[1]["detail"] = "POMINIĘTO: INFRASTRUKTURA: brak kompilatora"
    assert score_pct(awaria) == 100.0

    pelne = summarize(dwa, planned=2)
    sciete = summarize(awaria, model_errors=0, infra_skips=1, planned=2)
    assert (pelne["answered_tasks"], pelne["expected_tasks"]) == (2, 2)
    assert (sciete["answered_tasks"], sciete["expected_tasks"]) == (1, 2)
    # Awaria infrastruktury NIE jest błędem modelu — inaczej 100% znaczyłoby
    # „model nie zawiódł”, a nie „nie mieliśmy czym sprawdzić odpowiedzi”.
    assert sciete["model_errors"] == 0
    assert sciete["infra_skips"] == 1


# ------------------------------------------------------------ mianownik po imieniu
def test_baza_pokrycia_rozroznia_plan_od_zapisanych():
    """Bez `planned` 100% znaczy tylko „każda znana odpowiedź ma ocenę"."""
    z_planem = summarize(_zadania([1.0]), planned=1)
    assert z_planem["coverage_basis"] == BAZA_PLAN
    assert z_planem["coverage_pct"] == 100.0
    assert z_planem["coverage_state"] == "pelne"

    # Ten sam zestaw rekordów, tylko nikt nie powiedział, ile było zaplanowane.
    # Wcześniej `coverage_pct == 100,00` wyglądało identycznie jak wyżej.
    bez_planu = summarize(_zadania([1.0]))
    assert bez_planu["coverage_basis"] == BAZA_ZAPISANE
    assert bez_planu["coverage_pct"] == 100.0
    assert bez_planu["coverage_state"] == "nieznane"


def test_prag_progu_jest_wspolny_i_ostry():
    """Granica progu: dokładnie `PROG_POKRYCIA` jest pełne, odrobinę niżej nie."""
    for pct, oczekiwane in ((PROG_POKRYCIA, "pelne"),
                            (PROG_POKRYCIA - 0.01, "niepelne"),
                            (0.0, "niepelne")):
        assert stan_pokrycia({"coverage_basis": BAZA_PLAN, "coverage_pct": pct}) == oczekiwane


@pytest.mark.parametrize("dokument, oczekiwana_baza", [
    ({}, BAZA_NIEZNANA),
    ({"coverage_policy": {"basis": "declared_planned_keys"}}, BAZA_PLAN),
    ({"coverage_policy": {"basis": "coś-innego"}}, BAZA_NIEZNANA),
    ({"coverage_basis": BAZA_PLAN}, BAZA_PLAN),
    ({"coverage_basis": "fałszywa-baza"}, BAZA_NIEZNANA),
])
def test_dokument_starszy_nie_wymyśli_planu(dokument, oczekiwana_baza):
    """Pole powstało później — dokument bez niego nie może ogłaszać pełnego pokrycia."""
    assert stan_pokrycia({**dokument, "coverage_pct": 100.0}) == (
        "pelne" if oczekiwana_baza == BAZA_PLAN else "nieznane")


@pytest.mark.parametrize("dokument", [None, "to nie jest dict", 7, [1, 2]])
def test_dokument_nie_do_interpretacji_nie_wygrywa(dokument):
    """Śmieci w dokumencie nie mogą wyprodukować `pelne` i nie mogą wywrócić raportu."""
    assert stan_pokrycia(dokument) == "nieznane"
    assert para_ocenione_zaplanowane(dokument) == (None, None)
    assert baza_pokrycia(dokument) == BAZA_NIEZNANA


def test_para_nie_zgaduje_gdy_pola_nie_ma():
    assert para_ocenione_zaplanowane({"answered_tasks": 3, "expected_tasks": 5}) == (3, 5)
    assert para_ocenione_zaplanowane({"coverage_pct": 100.0}) == (None, None)
    assert para_ocenione_zaplanowane({"answered_tasks": -1, "expected_tasks": 5}) == (None, 5)
    assert para_ocenione_zaplanowane({"answered_tasks": "dużo", "expected_tasks": 5}) == (None, 5)
    assert para_ocenione_zaplanowane(None) == (None, None)
    assert etykieta_stanu("pelne") == ""
    assert etykieta_stanu("niepelne") == "NIEPEŁNY"
    assert etykieta_stanu("nieznane") == "mianownik bez planu"


# ------------------------------------------------------------------------- resume
def test_adoptuj_pokrycie_mianuje_mianownik_planem():
    """Jedyne miejsce, które ma prawo ogłosić `pelne`/`niepelne`: znany plan."""
    from localbench.resume_coverage import apply_coverage

    podsumowanie = {"score": 1.0, "max": 1.0, "pct": 100.0}
    apply_coverage(podsumowanie, [{"error": False}, {"error": True}], ["a", "b", "c"])
    assert podsumowanie["coverage_basis"] == BAZA_PLAN
    assert podsumowanie["coverage_pct"] == round(100.0 * 1 / 3, 2)
    assert podsumowanie["coverage_state"] == "niepelne"


# ----------------------------------------------------------------------- raport
def _dokument_jakosci(pct: float, ocen: int, plan: int,
                      baza: str = BAZA_PLAN, nazwa: str = "m") -> dict:
    return {"meta": {"stamp": "t"}, "models": [{
        "name": nazwa,
        "quality": {"pct": 80.0, "score": 4.0, "max": 5.0,
                    "coverage_pct": pct, "answered_tasks": ocen, "expected_tasks": plan,
                    "coverage_basis": baza},
        "swe": {}}]}


def _markdown(dokument: dict, tmp_path: Path, nazwa: str = "r.md") -> str:
    from localbench.report import write_markdown

    return Path(write_markdown(dokument, str(tmp_path / nazwa))).read_text(encoding="utf-8")


def test_raport_markdown_para_i_oznaczenie(tmp_path):
    treść = _markdown(_dokument_jakosci(50.0, 5, 10), tmp_path)
    assert "Pokrycie (ocen./plan.)" in treść, "nagłówek kolumny nie obiecuje pary"
    assert "50.00% 5/10" in treść, "brak pary ocenione/zaplanowane w tabeli"
    assert "NIEPEŁNY" in treść
    assert "mianownik bez planu" not in treść

    pełne = _markdown(_dokument_jakosci(100.0, 10, 10), tmp_path, "pelne.md")
    assert "100.00% 10/10" in pełne
    assert "NIEPEŁNY" not in pełne, "wynik pełny oznaczony jako niepełny"


def test_raport_werdykt_ma_parę_i_adnotację(tmp_path):
    treść = _markdown(_dokument_jakosci(60.0, 3, 5), tmp_path, "werdykt.md")
    assert "ocenionych 3/5" in treść, "werdykt bez pary"
    assert "wynik NIEPEŁNY" in treść

    bez_planu = _dokument_jakosci(100.0, 3, 3, baza=BAZA_ZAPISANE)
    tekst = _markdown(bez_planu, tmp_path, "bez-planu.md")
    assert "pokrycie NIEZNANE" in tekst, "procent z samych zapisanych bez ostrzeżenia"


def test_raport_konsola_wymienia_niepełne_wiersze():
    from localbench.report import console_summary

    tekst = console_summary(_dokument_jakosci(50.0, 5, 10))
    assert "NIEPEŁNE POKRYCIE" in tekst
    assert "#1 m 5/10 (50.00%, NIEPEŁNY)" in tekst, tekst

    # Bez niepełnych żaden dopisek się nie pojawia — nie straszymy, gdy nie trzeba.
    assert "NIEPEŁNE POKRYCIE" not in console_summary(_dokument_jakosci(100.0, 10, 10))


def test_warstwy_sie_nie_mieszają(tmp_path):
    """mini-SWE i speed nie wchodzą do procentu jakości — para jest osobna dla warstw."""
    from localbench.report import _komorka_swe

    swe = {"pct": 100.0, "solved": 2, "total": 2, "planned_repos": 5,
           "scored_repos": 2, "tests_pct": 50.0, "tests_passed": 1, "tests_total": 2}
    dokument = {"meta": {"stamp": "t"}, "models": [{
        "name": "m",
        "quality": {"pct": 80.0, "score": 4.0, "max": 5.0, "coverage_pct": 100.0,
                    "answered_tasks": 10, "expected_tasks": 10, "coverage_basis": BAZA_PLAN},
        "swe": swe,
        "speed": {"summary": {"decode_tps": 40.0, "prefill_tps": 500.0, "ttft_s": 0.1}},
    }]}

    assert _komorka_swe(swe) == "100.00% 2/2 · plan 5 · NIEPEŁNY"
    assert _komorka_swe({"pct": 100.0, "solved": 3, "total": 3, "planned_repos": 3}) == "100.00% 3/3"
    assert _komorka_swe({"pct": 0.0, "solved": 0, "total": 0}) == "-"

    treść = _markdown(dokument, tmp_path, "warstwy.md")
    assert "zaplanowanych 5" in treść
    # Jakość pozostaje własną liczbą: nie rośnie ani nie znika od mini-SWE.
    assert "80.00%" in treść


# ------------------------------------------------------------------------ audyt
def _dokument_liczników(stan: str | None, pct: float = 40.0,
                        baza: str | None = BAZA_PLAN) -> dict:
    jakość = {"answered_tasks": 4, "expected_tasks": 10, "coverage_pct": pct,
              "tasks": [{"key": "t"}]}
    if baza is not None:
        jakość["coverage_basis"] = baza
    if stan is not None:
        jakość["coverage_state"] = stan
    return {"models": [{"name": "m", "quality": jakość}]}


def test_audyt_lapie_stan_sprzeczny_z_własnym_procentem():
    """Plik nie może twierdzić `pelne` przy własnych licznikach na 40%."""
    from tools.audits.coverage_counter_audit import audit_coverage_counters

    spójny = audit_coverage_counters(_dokument_liczników("niepelne"))
    assert spójny["liczniki"]["niezgodny_stan"] == 0
    assert spójny["status"] == "ograniczony"

    sprzeczny = audit_coverage_counters(_dokument_liczników("pelne"))
    assert sprzeczny["liczniki"]["niezgodny_stan"] == 1
    assert sprzeczny["status"] == "sygnaly"

    # Pełne pokrycie bez nazwanego mianownika to też sprzeczność: `pelne` bez
    # prawa, bo skąd procent, tego plik nie mówi.
    bez_bazy = audit_coverage_counters(_dokument_liczników("pelne", pct=100.0, baza=None))
    assert bez_bazy["liczniki"]["niezgodny_stan"] == 1

    # dokument starszy niż pole nie dostaje sygnału za jego brak
    stary = audit_coverage_counters(_dokument_liczników(None))
    assert stary["liczniki"]["niezgodny_stan"] == 0


# --------------------------------------------------------------------- mini-SWE
def _repo(nazwa: str):
    return SimpleNamespace(name=nazwa)


def _wynik_repo(nazwa: str, *, passed: bool, infra: bool) -> dict:
    return {"repo": nazwa, "passed": passed, "finished": True, "finish_summary": "",
            "steps_used": 1, "steps_budget": 5, "tokens_out": 0, "wall_s": 0.0,
            "grade": {"passed": passed, "tests_passed": 1 if passed else 0,
                      "tests_failed": 0 if passed else 1, "tests_total": 1,
                      "zmierzone": True, "output": "", "grade_wall_s": 0.0},
            "error": "awaria" if infra else None, "error_infra": infra, "trace": []}


def test_mini_swe_summary_ma_parę(monkeypatch):
    """Warstwa mini-SWE: ile repo wybrano, a ile wróciło z oceną."""
    from localbench import mini_swe
    from localbench.config import ModelConfig, Settings

    monkeypatch.setattr(mini_swe, "get_repos",
                        lambda repos=None: [_repo("a"), _repo("b"), _repo("c")])
    monkeypatch.setattr(
        mini_swe, "run_repo",
        lambda client, model, repo, settings, max_steps=None, verbose=False:
        _wynik_repo(repo.name, passed=repo.name == "a", infra=repo.name == "c"))

    wynik = mini_swe.run_swe(client=None, model=ModelConfig(name="m"), settings=Settings())
    assert wynik["planned_repos"] == 3
    assert wynik["scored_repos"] == 2 == wynik["total"], "mianownik wyniku bez zmian (wada #52)"
    assert wynik["coverage_pct"] == round(100.0 * 2 / 3, 2)
    assert wynik["coverage_state"] == "niepelne"
    assert wynik["pct"] == 50.0, "procent liczony z ocenionych — bez zmian"
    assert wynik["infra_error_repos"] == ["c"], "awaria infrastruktury nie jest porażką modelu"


def test_mini_swe_pusty_wybor_to_nie_zero_pokrycia(monkeypatch):
    """Zero repozytoriów to brak pomiaru, nie „pokrycie 0%”."""
    from localbench import mini_swe
    from localbench.config import ModelConfig, Settings

    monkeypatch.setattr(mini_swe, "get_repos", lambda repos=None: [])
    wynik = mini_swe.run_swe(client=None, model=ModelConfig(name="m"), settings=Settings())
    assert wynik["planned_repos"] == 0
    assert wynik["coverage_pct"] is None
    assert wynik["coverage_state"] == "nieznane"
