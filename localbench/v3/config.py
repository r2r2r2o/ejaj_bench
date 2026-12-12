"""Konfiguracja warstwy v3.

Produkcja: `LOCALBENCH_V3` domyślnie = 1 (dwukanałowo + samoocena).
Pytest: `tests/conftest.py` ustawia 0, żeby archiwalne testy nie robiły
trzech dodatkowych wywołań modelu na zadanie. Nowe testy v3 włączają
warstwę jawnie przez `monkeypatch.setenv`.
"""
from __future__ import annotations

import os

DEFAULT_V3 = "1"
ENV_V3 = "LOCALBENCH_V3"
SELF_GRADE_ANSWER_TOKENS = 180
SELF_GRADE_DEFAULT_REASONING_BUDGET = 512


def v3_enabled() -> bool:
    return os.environ.get(ENV_V3, DEFAULT_V3).strip().lower() not in {
        "0", "false", "no", "off", "",
    }


def v3_protocol() -> str:
    return "two-channel-default" if v3_enabled() else "legacy-single-channel"


def v3_status() -> dict:
    return {
        "interface_version": "task-spec-v3",
        "protocol": v3_protocol(),
        "two_channel_enabled": v3_enabled(),
        "self_grade_enabled": v3_enabled(),
        "self_grade_weight_in_ranking": 0.0,
        "calibration_status": "uncalibrated",
        "panel_frozen_hash": "uncalibrated",
    }
