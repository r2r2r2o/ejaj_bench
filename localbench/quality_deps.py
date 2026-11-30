"""Rozpoznawanie brakujących zależności środowiska gradera."""
from __future__ import annotations

# Moduły, których brak jest winą ŚRODOWISKA, nie modelu. Model napisał poprawny
# kod (zmierzone: `dane-pandas-*` — kod używał pandas zgodnie z promptem i test_code),
# a ocena wyniosła 0, bo na maszynie nie było pakietu. To ten sam fałszywy zer,
# co `preexec_fn` w B.2k2. Lista obejmuje biblioteki, które zadania WPROST każą
# użyć (`test_code` importuje je samodzielnie).
_ZALEZNOSCI_SRODOWISKA = (
    "pandas", "numpy", "scipy", "matplotlib", "sklearn", "sympy", "requests",
    "yaml", "lxml", "bs4", "sqlalchemy", "pytest", "regex",
)


def _brak_zaleznosci(output: str) -> str | None:
    """Nazwa modułu, którego brakuje w ŚRODOWISKU (nie w odpowiedzi modelu)."""
    import re as _re

    m = _re.search(r"ModuleNotFoundError: No module named '([\w.]+)'", output or "")
    if not m:
        return None
    modul = m.group(1).split(".")[0]
    return modul if modul in _ZALEZNOSCI_SRODOWISKA else None


