"""SCHEDULING — wybór zadań, kolejność i zamrożony plan (#88, P2).

Ocena: „quality.py combines grading dispatch, **scheduling**, persistence,
summaries and progress output" i „gradually extract scheduling/storage/
presentation ... while preserving working behavior".

Wyodrębniam wyłącznie **przygotowanie planu**: filtry rejestru, `interleave()`
(kolejność WYSYŁANIA), model ETA i zamrożony `RunSpec` z jawnymi stanami.
Pętla wykonania (serial/parallel, checkpoint po zadaniu, cancel) zostaje w
`quality.run_quality()` — to orchestracja, nie planowanie.

Kod jest przeniesiony bez zmiany logiki. W szczególności `concurrency` MUSI
być znormalizowane przed wywołaniem, bo wchodzi do `spec_id` (#86): przebieg
z `--jobs 3` nie jest porównywalny z `--jobs 1`.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class Plan:
    """Niezmienny w trakcie przebiegu zestaw faktów o tym, CO mierzymy."""
    tasks: list
    eta: Any                      # EtaModel
    spec: Any                     # runspec.RunSpec (frozen)
    states: dict[str, str]
    runspec_path: str | None
    total: int


def przygotuj_plan(*, model, settings, categories: list[str] | None,
                   keys: list[str] | None, domains: list[str] | None,
                   cs_compile: bool, max_tokens_cap: int, concurrency: int,
                   shuffle: bool, shuffle_seed: int | None,
                   checkpoint_path: str | None,
                   runspec_dir: str | None = None) -> Plan:
    """Buduje plan DOKŁADNIE tak, jak dotąd robił to `run_quality()`.

    Kolejność `tasks` to kolejność zapytań do serwera — po filtrach i po
    `interleave()`, nie kolejność rejestru. `states` startuje z `pending`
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

    # ── #86: JEDEN zamrożony RunSpec dla całego przebiegu ──
    # Powstaje z listy PO interleave, więc zawiera dokładną kolejność wysyłania,
    # dokładne prompty/limity i pełną tożsamość modelu + konfiguracji.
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
    if runspec_path:
        # Pełny RunSpec (~1,5 MB przy 1786 zadaniach) zapisujemy RAZ, nie po
        # każdym zadaniu — checkpoint niesie tylko `run_spec_id`.
        save_runspec(spec, runspec_path)

    return Plan(tasks=tasks, eta=eta, spec=spec, states=states,
                runspec_path=runspec_path, total=len(tasks))
