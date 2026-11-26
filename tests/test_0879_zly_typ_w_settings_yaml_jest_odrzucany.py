"""test_0879_zly_typ_w_settings_yaml_jest_odrzucany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import load_settings
import os
import pytest
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zly_typ_w_settings_yaml_jest_odrzucany(tmp_path):
    """`settings.yaml` ze złym typem: BŁĄD z nazwą klucza, nie cichy zły przebieg.

    Wada #29 (zmierzona): YAML `timeout_s: 'abc'` daje STRING, a `load_settings()`
    robiło `setattr` bez sprawdzenia typu. Skutek: cały przebieg padał na

        rozgrzewka nieudana: Timeout value connect was abc, but it must be an int,
        float or None

    z `rc=0` i statusem „BŁĄD" w raporcie — bez żadnej wzmianki, że przyczyną jest
    konfiguracja. `max_tokens_quality: -5` przechodziło i po cichu obcinało KAŻDĄ
    odpowiedź (`min(base, -5)`), a `concurrency: 'dwa'` wywalało się dopiero
    w `run_quality`.

    Drugi warunek: zapis tekstowy POPRAWNEJ liczby (`'900'`) ma działać —
    YAML potrafi zwrócić string i to nie jest błąd użytkownika.
    """
    from localbench.config import ConfigError, load_settings

    def _settings(tresc):
        p = tmp_path / "s.yaml"
        p.write_text(tresc + "\n", encoding="utf-8")
        return load_settings(str(p))

    # 1) zle typy odrzucone z nazwa klucza w komunikacie
    for tresc, klucz in (("timeout_s: 'abc'", "timeout_s"),
                         ("concurrency: 'dwa'", "concurrency"),
                         ("temperature: 'cieplo'", "temperature"),
                         ("results_dir: 123", "results_dir")):
        with pytest.raises(ConfigError) as err:
            _settings(tresc)
        assert klucz in str(err.value), f"{tresc}: {err.value}"

    # 2) wartosci poza sensem odrzucone (ujemny limit = po cichu obcina odpowiedzi)
    for tresc in ("max_tokens_quality: -5", "max_tokens_cap: 0", "timeout_s: 0"):
        with pytest.raises(ConfigError):
            _settings(tresc)

    # 3) zapis tekstowy POPRAWNEJ liczby dziala i daje int
    s = _settings("timeout_s: '900'\nconcurrency: '2'\ntemperature: '0.5'")
    assert s.timeout_s == 900 and isinstance(s.timeout_s, int)
    assert s.concurrency == 2 and isinstance(s.concurrency, int)
    assert s.temperature == 0.5

    # 4) plik nie-mapy i puste pole obowiazkowe
    with pytest.raises(ConfigError):
        _settings("- a\n- b")
    with pytest.raises(ConfigError):
        _settings("timeout_s: null")

    # 5) brak pliku / None = domyslne, bez wyjatku
    assert load_settings(None).timeout_s == 900

