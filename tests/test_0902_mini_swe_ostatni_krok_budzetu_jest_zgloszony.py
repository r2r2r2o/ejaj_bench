"""test_0902_mini_swe_ostatni_krok_budzetu_jest_zgloszony — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import ModelConfig, Settings
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_mini_swe_ostatni_krok_budzetu_jest_zgloszony():
    """Wada #55: po ostatnim kroku budżetu agent nie dostawał żadnej informacji.

    Pętla kończyła się po cichu: akcje z ostatniego kroku zostały wykonane,
    ale `finished=False` i brak wpisu w `trace` wyglądały, jakby agent sam
    się poddał. Teraz ostatni krok dopisuje jawny komunikat o wyczerpaniu budżetu.
    """
    import json
    import os
    import sys

    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from localbench import mini_swe
    from localbench.client import LLMResponse
    from localbench.config import ModelConfig, Settings
    from localbench.mini_repos import get_repos

    class KlientAkcji:
        use_v0 = False

        def __init__(self) -> None:
            self.kroki = 0

        def chat(self, *a, **k):
            self.kroki += 1
            tresc = '```action\n' + json.dumps({"action": "list_files"}) + '\n```'
            return LLMResponse(text=tresc, finish_reason="stop", wall_s=0.01)

    klient = KlientAkcji()
    wynik = mini_swe.run_repo(klient, ModelConfig(name="m"), get_repos()[0],
                              Settings(swe_budget_steps=2))
    assert klient.kroki == 2, klient.kroki
    assert wynik["finished"] is False
    ostatni = wynik["trace"][-1]["results"][-1]
    assert "BUDŻET WYCZERPANY" in ostatni, ostatni
    # …ale zwykły krok (nieostatni) NIE dostaje tego komunikatu
    assert not any("BUDŻET WYCZERPANY" in r for r in wynik["trace"][0]["results"])

