"""Sprawdzamy, że przeniesiony test 0670 wykrywa brak poziomu U w domenie dane."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import SimpleNamespace

import pytest


def test_0670_odrzuca_dane_bez_poziomu_u(monkeypatch):
    import localbench.tasks as registry

    # Świadoma atrapa: spełnia wszystkie inne wymagania bieżącego testu,
    # zaś dla domeny dane ma tylko poziomy H/V (4,5), bez U (6).
    available = {
        'logika': (5,6), 'matematyka': (5,6), 'rozumowanie': (5,6),
        'wnioskowanie': (4,5), 'dane': (4,5), 'statystyka': (5,6),
        'bledy': (4,5), 'anomalie': (4,5), 'wzorce': (5,),
    }
    monkeypatch.setattr(registry, 'get_tasks', lambda domains: [SimpleNamespace(level=x) for x in available[domains[0]]])
    path=Path(__file__).parent/'test_0670_hard_domains_have_high_level.py'
    spec=spec_from_file_location('syntetyczny_test_0670', path)
    module=module_from_spec(spec)
    spec.loader.exec_module(module)
    with pytest.raises(AssertionError, match='dane: brak zadań na poziomie 6'):
        module.test_hard_domains_have_high_level()
