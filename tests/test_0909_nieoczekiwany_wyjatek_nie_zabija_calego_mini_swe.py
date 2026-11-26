"""test_0909_nieoczekiwany_wyjatek_nie_zabija_calego_mini_swe — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import Settings
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_nieoczekiwany_wyjatek_nie_zabija_calego_mini_swe():
    """Wada #61: wyjątek inny niż `LLMError` przerywał CAŁY przebieg mini-SWE.

    Pętla agenta łapała wyłącznie `LLMError`. `RuntimeError` z klienta (np. zły
    JSON z serwera) leciał do `run_swe`, więc jedno repozytorium z trzech
    wywalało wynik wszystkich — a ranking dostawał zero punktów jak za słaby
    model. Dodatkowo `grade` było przypisane tylko w dwóch gałęziach `try`,
    więc każda inna ścieżka kończyła się `NameError: grade`.

    Po naprawie: błąd trafia do wyniku jako infrastruktura (`error_infra`),
    repozytorium wypada z mianownika, a pozostałe się liczą.
    """
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench import mini_swe

    class Klient:
        n = 0

        def chat(self, *a, **kw):
            Klient.n += 1
            if Klient.n == 1:
                raise mini_swe.LLMError("pad serwera")
            if Klient.n == 2:
                raise RuntimeError("zły JSON z serwera")     # NIE LLMError
            raise mini_swe.LLMError("pad serwera")

    class Settings:
        swe_budget_steps = 1
        temperature = 0.2
        seed = 1
        swe_test_timeout_s = 30

    model = type("M", (), {"served_model_name": "m"})()
    out = mini_swe.run_swe(Klient(), model, Settings())      # wcześniej: RuntimeError

    assert out["total"] == 0, out                            # wszystko wypadło z mianownika
    assert len(out["infra_error_repos"]) == 3, out
    assert "zły JSON" in out["infra_errors"]["password-policy"], out["infra_errors"]
    assert "pad serwera" in out["infra_errors"]["slugify"], out["infra_errors"]

