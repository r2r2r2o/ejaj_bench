"""SCHEDULING — wybór zadań, kolejność i zamrożony plan (#88, P2).

Ocena: „quality.py combines grading dispatch, **scheduling**, persistence,
summaries and progress output" i „gradually extract scheduling/storage/
presentation ... while preserving working behavior".

Wyodrębniam wyłącznie **przygotowanie planu**: filtry rejestru, `interleave()`
(kolejność zaplanowana), model ETA i płytko zamrożony `RunSpec` z jawnymi
stanami. Przy równoległości faktyczna kolejność nadania może być inna, a po
przerwaniu część zadań może wcale nie zostać wysłana. Pętla wykonania
(serial/parallel, checkpoint po zadaniu, cancel) zostaje w `quality.run_quality()`.

`concurrency` musi być znormalizowane przed wywołaniem, bo wchodzi do
`spec_id` (#86); różne ustawienia mogą wpływać na warunki porównania.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Plan:
    """Plan i bieżące stany; pola i zagnieżdżone kontenery są mutowalne."""
    tasks: list
    eta: Any                      # EtaModel
    spec: Any                     # runspec.RunSpec (frozen)
    states: dict[str, str]
    runspec_path: str | None
    total: int
    # Na końcu, aby zachować dawny pozycyjny konstruktor Plan.
    # Zwrot funkcji zapisu, nie dowód trwałości ani autentyczności.
    runspec_zapis_ok: bool | None = None


def przygotuj_plan(*, model, settings, categories: list[str] | None,
                   keys: list[str] | None, domains: list[str] | None,
                   cs_compile: bool, max_tokens_cap: int, concurrency: int,
                   shuffle: bool, shuffle_seed: int | None,
                   checkpoint_path: str | None,
                   runspec_dir: str | None = None) -> Plan:
    """Buduje plan DOKŁADNIE tak, jak dotąd robił to `run_quality()`.

    Kolejność `tasks` to plan po filtrach i ewentualnym `interleave()`;
    w równoległości faktyczne nadanie może nastąpić inaczej. Nie wszystkie
    zaplanowane zadania muszą zostać wysłane. `states` startuje z `pending`
    dla każdego zaplanowanego klucza (#86).
    """
    from .plan import EtaModel, interleave
    from .runspec import (build_runspec, initial_states, runspec_path_for,
                          runspec_path_in_dir, save_runspec)
    from .tasks import get_tasks

    tasks = get_tasks(domains=domains or categories, keys=keys)
    if not tasks:
        raise ValueError("Brak zadan spelniajacych filtr.")

    # Rejestr leży dziedzinami, a koszt zadania waha się 12× (polski 1,2 s,
    # androidsdk 15 s). Bez przemieszania ETA zaniża na starcie, a przy
    # `--jobs N` obciążenie jest nierówne. `shuffle=False` zostawia
    # kolejność rejestracji (reprodukcja starych wyników i testy kolejności).
    if shuffle:
        tasks = interleave(tasks, seed=shuffle_seed)
    eta = EtaModel.build(tasks)

    # ── #86: JEDEN RunSpec dla całego przebiegu ──
    # Powstaje z listy PO interleave, utrwala planowaną kolejność i konfigurację.
    # Płytkie frozen i hash nie dowodzą zgodności późniejszego wykonania z planem.
    spec = build_runspec(
        model=model, settings=settings, tasks=tasks, cs_compile=cs_compile,
        max_tokens_cap=max_tokens_cap, concurrency=concurrency,
        shuffle=shuffle, shuffle_seed=shuffle_seed,
    )
    states = initial_states(spec)
    # (#89) PERSISTENCJA ODŁĄCZONA OD CHECKPOINTU. Priorytet ma sąsiad
    # checkpointu (#86, żeby `resume` nadal znajdowało plik w tym samym
    # miejscu), a gdy checkpointu nie ma — katalog wyników przekazany jawnie
    # przez `run_all()` / wywołującego `run_quality()`. Bez obu: brak pliku,
    # ale `spec_id` i `run_spec_ref` zostają w wyniku (bez I/O w testach).
    if checkpoint_path:
        runspec_path = runspec_path_for(checkpoint_path, spec)
    elif runspec_dir:
        runspec_path = runspec_path_in_dir(runspec_dir, spec)
    else:
        runspec_path = None
    zapis_ok = None
    if runspec_path:
        # Pełny RunSpec (~1,5 MB przy 1786 zadaniach) zapisujemy RAZ, nie po
        # każdym zadaniu — checkpoint niesie tylko `run_spec_id`.
        zapis_ok = save_runspec(spec, runspec_path) is True

    return Plan(tasks=tasks, eta=eta, spec=spec, states=states,
                runspec_path=runspec_path, total=len(tasks), runspec_zapis_ok=zapis_ok)
