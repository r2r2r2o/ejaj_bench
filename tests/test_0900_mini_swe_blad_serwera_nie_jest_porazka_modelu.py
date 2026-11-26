"""test_0900_mini_swe_blad_serwera_nie_jest_porazka_modelu — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
import os
import sys
import tempfile
from localbench.client import LLMError

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class _KlientPadajacy:
    """Serwer/model pada na KAŻDYM zapytaniu — błąd infrastruktury, nie odpowiedź."""

    use_v0 = False

    def __init__(self, komunikat: str = "Blad polaczenia: odmowa polaczenia") -> None:
        self.komunikat = komunikat

    def chat(self, *a, **k):
        from localbench.client import LLMError

        raise LLMError(self.komunikat)


def test_mini_swe_blad_serwera_nie_jest_porazka_modelu():
    """Wada #52: pad serwera w mini-SWE liczył się jak „model nic nie naprawił”.

    Zmierzone (przed naprawą), serwer padający od pierwszego kroku:

        run_swe -> solved: 0 / 1, pct: 0.0, niezmierzone: [], grade.zmierzone=True

    `run_repo` łapał `LLMError` jako `error`, ale i tak uruchamiał `grade_repo`
    na PUSTYM (nietkniętym) repozytorium — 4/6 testów przechodzi, bo nie dotyczą
    brakującej funkcji. Wynik wyglądał więc jak uczciwa porażka modelu, choć
    oceny pracy agenta w ogóle nie było. Ten sam błąd, który w warstwie jakości
    jest wyłączony z mianownika od #16–#25.

    Po naprawie: `total` liczy tylko OCENIONE repozytoria, a pominięte są
    wymienione z powodem (`infra_error_repos` / `infra_errors`).
    """
    import sys
    import os

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench import mini_swe
    from localbench.config import ModelConfig, Settings
    from localbench.mini_repos import get_repos

    repo = get_repos()[0]
    wynik = mini_swe.run_repo(_KlientPadajacy(), ModelConfig(name="m"),
                              repo, Settings(swe_budget_steps=2))

    # sedno wady: przy błędzie infrastruktury NIE MA oceny
    assert wynik["error"], "błąd klienta musi być odnotowany"
    assert wynik["error_infra"] is True
    assert wynik["grade"]["zmierzone"] is False, wynik["grade"]
    assert wynik["grade"]["tests_total"] == 0, wynik["grade"]
    assert wynik["passed"] is False

    # a cała warstwa: repozytoria pominięte nie wchodzą do mianownika
    calosc = mini_swe.run_swe(_KlientPadajacy(), ModelConfig(name="m"),
                              Settings(swe_budget_steps=1), repos=[repo.name])
    assert calosc["total"] == 0, calosc
    assert calosc["infra_error_repos"] == [repo.name], calosc
    assert repo.name in calosc["infra_errors"]
    # „0.00%” przy zerze ocenionych to nie wynik — raport musi pokazać „-”
    from localbench.report import console_summary, write_markdown

    dane = {"meta": {}, "models": [{"name": "m", "quality": None, "errors": [],
                                    "swe": calosc}]}
    import tempfile
    out = os.path.join(tempfile.mkdtemp(), "r.md")
    write_markdown(dane, out)
    tekst = open(out, encoding="utf-8").read()
    assert "Brak danych do werdyktu" in tekst, "przy 0 ocenionych repo nie ma zwycięzcy"
    assert "błąd infrastruktury" in tekst
    assert "| 1 | **m** | - | - |" in tekst, tekst[tekst.find("| # |"):][:300]
    assert console_summary(dane)

