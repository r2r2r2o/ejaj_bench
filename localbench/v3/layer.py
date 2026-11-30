"""B7/A12/A21: JEDNA polityka uruchomienia warstwy v3.

`quality._run_one_task` nie powinien znać ani `TaskSpec.from_task`, ani
`run_v3_layer`, ani obsługi błędów warstwy dodatkowej. Ten moduł jest
cienką granicą (SRP/DIP) między liczeniem `score` a deklaratywnym
kontraktem danych:

  * `pola_deklaratywne()` -- kontrakt (3) widoczny w rekordzie,
  * `spec_dla_taska()`    -- A21: jeden `TaskSpec` na task (cache w rejestrze),
  * `V3RunPolicy.run()`   -- kanał A (1) i samoocena (2), izolacja błędów.

Kolejność 3 -> 1 -> 2 pozostaje obowiązkowa. Żadna funkcja tutaj nie
dotyka `score`, `pct`, `max`, `by_level` ani rankingu jakości.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .config import v3_enabled
from .self_grade import run_v3_layer
from .spec import SPEC_CACHE_ATTR, TaskSpec


def zapisz_spec(task: Any, spec: TaskSpec) -> None:
    """A21: rejestr publikuje gotowy spec; quality nie derivuje go 1786x."""
    setattr(task, SPEC_CACHE_ATTR, spec)


def spec_dla_taska(task: Any) -> TaskSpec:
    """Zwraca spec z cache albo buduje go raz i zapisuje na tasku.

    Cache jest ważny tylko wtedy, gdy wskazuje na TEN SAM obiekt zadania:
    `_internal.attach()` wywołuje `_zastosuj_spec_v3()` ponownie, więc
    nadpisuje cache nowym specem (verifier mógł się zmienić).
    """
    cached = getattr(task, SPEC_CACHE_ATTR, None)
    if (isinstance(cached, TaskSpec)
            and cached.legacy_task is task
            and cached.key == getattr(task, "key", None)):
        return cached
    spec = TaskSpec.from_task(task)
    try:
        zapisz_spec(task, spec)
    except (AttributeError, TypeError):  # obiekt z __slots__: bez cache, bez awarii
        pass
    return spec


def pola_deklaratywne(task: Any) -> dict:
    """Kontrakt danych (3) zapisywany w rekordzie jakości.

    `v3_enabled=False` jest wartością początkową: `run_v3_layer()` nadpisuje
    ją jawnym `True`/`False`. Gdy warstwa dodatkowa rzuci wyjątek, rekord
    zachowuje `v3_enabled=False` i dostaje `v3_error` — dokładnie tak jak
    przed wydzieleniem (brak cichej zmiany zachowania).
    """
    return {
        "interface_version": getattr(task, "interface_version", "task-spec-v3"),
        "verifier_kind": getattr(task, "verifier_kind", ""),
        "capability_group": getattr(task, "capability_group", ""),
        "calibration_status": getattr(task, "calibration_status", "uncalibrated"),
        "v3_enabled": False,
        "self_grade_pct": None,
        "self_grade_weight_in_ranking": 0.0,
    }


@dataclass(frozen=True)
class V3RunPolicy:
    """Jeden punkt wywołania warstwy v3 z `quality._run_one_task`."""

    concurrency: int = 1

    @property
    def enabled(self) -> bool:
        return v3_enabled()

    def base_fields(self, task: Any) -> dict:
        return pola_deklaratywne(task)

    def run(self, client: Any, model: Any, settings: Any, task: Any,
            kanal_b: str) -> dict:
        """3 -> 1 -> 2. Błąd warstwy dodatkowej NIE może zabić jakości."""
        try:
            spec = spec_dla_taska(task)
            return run_v3_layer(client, model, settings, spec,
                                kanal_b or "", concurrency=self.concurrency)
        except Exception as exc:  # noqa: BLE001 — warstwa dodatkowa nie może zabić jakości
            return {"v3_error": f"{type(exc).__name__}: {exc}"[:200]}
