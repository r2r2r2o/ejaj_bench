"""test_0880_zly_typ_w_models_yaml_jest_odrzucany — wyodrębnione z tests/test_localbench.py (podział P5: jeden test = jeden plik).

Kod przepisany verbatim; współdzielone helpery/stałe modułu zostały skopiowane.
"""
from __future__ import annotations

from localbench.config import load_models
import os
import pytest
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_zly_typ_w_models_yaml_jest_odrzucany(tmp_path):
    """`models.yaml` ze złym typem: BŁĄD z numerem modelu, nie `AttributeError`.

    Wada #30 (zmierzona):
      * `base_url: 8080` (bez `http://`, bez cudzysłowów) to w YAML-u LICZBA.
        `--dry-run` pokazywał plan i kończył `rc=0`, a prawdziwy przebieg padał
        `AttributeError: 'int' object has no attribute 'rstrip'` przy budowie
        `LLMClient` — komunikat nie wspominał o `models.yaml`;
      * `skip_quality: 'tak'` / `'false'` — niepusty string jest w Pythonie PRAWDĄ,
        więc model z `'false'` był po cichu **pomijany** w obu warstwach;
      * `api_key: 123` — liczba zamiast tekstu, przechodziła bez słowa.

    Port bez schematu (`base_url: 8080`) NIE jest błędem — to naturalny zapis
    „chcę lokalny serwer na tym porcie". Uzupełniamy `http://127.0.0.1:`.
    """
    from localbench.config import ConfigError, load_models

    def _models(tresc):
        p = tmp_path / "models.yaml"
        p.write_text(tresc, encoding="utf-8")
        return load_models(str(p))

    # 1) port bez schematu: przyjmowany i uzupelniany
    m = _models("models:\n  - name: m\n    base_url: 8080\n")[0]
    assert m.base_url == "http://127.0.0.1:8080", m.base_url

    # 2) zle adresy odrzucone, z numerem modelu w komunikacie
    for tresc, fragment in (("models:\n  - name: m\n    base_url: ''\n", "base_url"),
                            ("models:\n  - name: m\n    base_url: example.com\n", "http://")):
        with pytest.raises(ConfigError) as err:
            _models(tresc)
        assert fragment in str(err.value), str(err.value)
        assert "Model #1" in str(err.value), str(err.value)

    # 3) bool jako TEKST: `'false'` nie jest fałszem — wymagamy true/false
    for tresc in ("models:\n  - name: m\n    skip_quality: 'tak'\n",
                  "models:\n  - name: m\n    skip_swe: 'false'\n"):
        with pytest.raises(ConfigError) as err:
            _models(tresc)
        assert "true/false" in str(err.value), str(err.value)

    # 4) tekst zamiast liczby w polu tekstowym
    with pytest.raises(ConfigError):
        _models("models:\n  - name: m\n    api_key: 123\n")

    # 5) poprawne wpisy dalej dzialaja (bool, tekst, port)
    ms = _models("models:\n  - name: a\n    skip_quality: true\n    server_args: '-ngl 99'\n"
                 "  - name: b\n    base_url: https://host:8081\n")
    assert ms[0].skip_quality is True and ms[0].server_args == "-ngl 99"
    assert ms[1].base_url == "https://host:8081"

    # 6) projektowe pliki modeli musza sie dalej ladowac
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for nazwa in ("models.yaml", "models.demo.yaml", "models.lmstudio.yaml", "models.real.yaml"):
        sciezka = os.path.join(root, nazwa)
        if os.path.exists(sciezka):
            assert load_models(sciezka), nazwa

