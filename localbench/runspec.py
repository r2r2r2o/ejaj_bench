"""Immutable effective RunSpec + versioned result schema (#86).

Ocena zewnętrzna, P1:

    „Introduce one immutable effective RunSpec and versioned result schema:
    complete planned task IDs, model/config identity, exact submitted prompts
    and limits, evaluator/scoring version, and explicit pending/running/
    scored/error/skipped states. Preserve source provenance; do not infer it
    from display strings or current registry state."

    „Checkpoint schemas omit the planned task keys and important run identity
    (localbench/quality.py:1142-1150). Resume can also combine differently
    named single-model runs with a warning (localbench/cli.py:938-950)."

Dlaczego osobny plik
--------------------
`RunSpec` zawiera DOKŁADNE prompty dla każdego z 1786 zadań (~1,5 MB).
Checkpoint jest zapisywany po KAŻDYM zadaniu — powielanie tam całego planu
promptów oznaczałoby gigabajty I/O. Dlatego:

* **pełny, zamrożony `RunSpec`** ląduje RAZ w `runspec-<id>.json`,
* **checkpoint i `meta`** niosą `spec_id` (skrót całego obiektu), kompletną
  listę `planned_keys`, jawne `states` i `schema_version`,
* `resume` porównuje `spec_id` i **odmawia** scalenia różnych przebiegów.

`spec_id` to SHA-256 kanonicznego JSON-a wszystkich pól. Zmiana czegokolwiek,
co wpływa na pomiar (język zadania, limit, temperatura, model, kolejność,
wersja rubryk, grader) zmienia identyfikator — więc dwa pliki z różnym
`spec_id` NIE są tym samym pomiarem i nie wolno ich cicho łączyć.

Provenance: prompty są ZAPISANE, nie odtwarzane z aktualnego rejestru. Stary
plik wynikowy pozostaje czytelny nawet po zmianie `build_user_prompt()` czy
po dodaniu zadań — bo ma własną kopię tego, co wtedy wysłano do modelu.
"""
from __future__ import annotations

import dataclasses
import hashlib
import json
import os
from typing import Any

SCHEMA_VERSION = 2
GRADER_VERSION = "rpc-danych-v1"       # zgodne z tasks_version.sygnatura_zadania
STANY = ("pending", "running", "scored", "error", "skipped")


def effective_max_tokens(task, settings, max_tokens_cap: int) -> int:
    """JEDYNA definicja limitu wysyłanego do serwera.

    Wada #73: `_run_one_task` liczył to sam, a rekord zapisywał `task.max_tokens`
    (deklarację). RunSpec musi znać limit DOKŁADNIE taki sam, jaki pójdzie do
    `client.chat()` — inaczej „exact submitted limits" byłoby kłamstwem.
    """
    base = task.max_tokens if task.kind == "code" else max(task.max_tokens, 256)
    limit = min(base, max_tokens_cap)
    globalny = getattr(settings, "max_tokens_quality", None)
    if isinstance(globalny, int) and globalny > 0:
        limit = min(limit, globalny)
    return int(limit)


def settings_snapshot(settings, **ekstra) -> dict[str, Any]:
    """Zamrożony, sortowalny obraz ustawień. Bez `models` (zawiera api_key)."""
    out: dict[str, Any] = {}
    try:
        pola = dataclasses.fields(settings)
    except TypeError:
        pola = ()
    for f in pola:
        if f.name == "models":
            continue
        wartosc = getattr(settings, f.name, None)
        if isinstance(wartosc, (str, int, float, bool, type(None))):
            out[f.name] = wartosc
    for k, v in ekstra.items():
        if isinstance(v, (str, int, float, bool, type(None))):
            out[k] = v
    return dict(sorted(out.items()))


def model_identity(model) -> dict[str, Any]:
    """Tożsamość modelu BEZ sekretów (`api_key` nigdy nie trafia do wyniku)."""
    def _g(n, default=None):
        v = getattr(model, n, default)
        return v if isinstance(v, (str, int, float, bool, type(None))) else str(v)

    return {
        "name": _g("name"),
        "served_model_name": _g("served_model_name"),
        "base_url": _g("base_url"),
        "source": _g("source"),
        "file": _g("file"),
        "server_args": _g("server_args"),
        "skip_quality": _g("skip_quality"),
        "skip_swe": _g("skip_swe"),
    }


from functools import lru_cache


@lru_cache(maxsize=1)
def _manifest_snapshot() -> tuple[tuple[str, Any], ...]:
    """Wersja zestawu + grader. Cachowane: compute_manifest() trwa ~18 s.

    Zwracamy krotkę (hashable), żeby `lru_cache` działało między wywołaniami
    `build_runspec()`. `run_quality()` jest w testach wołane 9× — bez cache
    każde dokładałoby 18 s liczenia 1786 sygnatur.
    """
    from .tasks_version import compute_manifest
    m = compute_manifest()
    return (
        ("task_count", m["task_count"]),
        ("content_hash", m["content_hash"]),
        ("rubric_hash", m["rubric_hash"]),
        ("set_hash", m["set_hash"]),
        ("set_label", m["set_label"]),
        ("grader_version", GRADER_VERSION),
    )


@dataclasses.dataclass(frozen=True)
class RunSpec:
    """Zamrożony plan przebiegu. Nie wolno go mutować po utworzeniu."""
    schema_version: int
    spec_id: str
    app_version: str
    scoring: dict[str, Any]
    model: dict[str, Any]
    settings: dict[str, Any]
    planned_keys: tuple[str, ...]
    prompts: dict[str, dict[str, Any]]
    states: tuple[str, ...] = STANY

    def as_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "spec_id": self.spec_id,
            "app_version": self.app_version,
            "scoring": dict(self.scoring),
            "model": dict(self.model),
            "settings": dict(self.settings),
            "planned_keys": list(self.planned_keys),
            "prompts": self.prompts,
            "states": list(self.states),
        }

    def ref(self, path: str | None = None) -> dict[str, Any]:
        """Mały odsyłacz do meta / checkpointu (bez 1,5 MB promptów)."""
        out = {
            "schema_version": self.schema_version,
            "run_spec_id": self.spec_id,
            "planned_count": len(self.planned_keys),
            "tasks_set_label": self.scoring.get("set_label"),
            "grader_version": self.scoring.get("grader_version"),
        }
        if path:
            out["runspec_path"] = path
        return out


def build_runspec(*, model, settings, tasks, cs_compile: bool,
                  max_tokens_cap: int, concurrency: int = 1,
                  shuffle: bool = True, shuffle_seed: int | None = 42) -> RunSpec:
    """Buduje RunSpec z DOKŁADNIE tej listy zadań, która pójdzie do modelu.

    `tasks` musi być już po filtrach i po `interleave()` — kolejność w
    `planned_keys` to kolejność WYSYŁANIA, nie kolejność rejestru.
    """
    from . import __version__
    from .tasks import build_user_prompt

    scoring = dict(_manifest_snapshot())
    ident = model_identity(model)
    ustawienia = settings_snapshot(
        settings, cs_compile=bool(cs_compile), max_tokens_cap=int(max_tokens_cap),
        concurrency=int(concurrency), shuffle=bool(shuffle),
        shuffle_seed=shuffle_seed,
    )
    prompty: dict[str, dict[str, Any]] = {}
    for t in tasks:
        prompty[t.key] = {
            "system": t.system,
            "user": build_user_prompt(t),
            "max_tokens": effective_max_tokens(t, settings, max_tokens_cap),
            "temperature": getattr(settings, "temperature", None),
            "seed": getattr(settings, "seed", None),
            "stop": list(t.stop) if getattr(t, "stop", None) else None,
            "json_schema": getattr(t, "json_schema", None),
        }
    rdzen = {
        "schema_version": SCHEMA_VERSION,
        "app_version": __version__,
        "scoring": scoring,
        "model": ident,
        "settings": ustawienia,
        "planned_keys": [t.key for t in tasks],
        "prompts": prompty,
    }
    kanoniczny = json.dumps(rdzen, sort_keys=True, ensure_ascii=False, default=str)
    spec_id = hashlib.sha256(kanoniczny.encode("utf-8")).hexdigest()
    return RunSpec(
        schema_version=SCHEMA_VERSION, spec_id=spec_id, app_version=__version__,
        scoring=scoring, model=ident, settings=ustawienia,
        planned_keys=tuple(t.key for t in tasks), prompts=prompty,
    )


def initial_states(spec: RunSpec) -> dict[str, str]:
    return {k: "pending" for k in spec.planned_keys}


def state_for_record(rec: dict) -> str:
    """Jawny stan końcowy zadania — bez zgadywania po `detail` w raporcie."""
    detail = str(rec.get("detail", ""))
    if rec.get("_infra") == "toolchain" or detail.startswith("POMINIĘTO"):
        return "skipped"
    if rec.get("error"):
        return "error"
    return "scored"


def save_runspec(spec: RunSpec, path: str) -> bool:
    """Zapis ATOMOWY, raz na przebieg. Delegacja do warstwy storage (#87)."""
    from .result_store import zapisz_runspec
    return zapisz_runspec(spec.as_dict(), path)


def runspec_path_for(checkpoint_path: str, spec: RunSpec) -> str:
    from .result_store import sciezka_runspec
    return sciezka_runspec(checkpoint_path, spec.spec_id)


def load_runspec(path: str) -> dict | None:
    from .result_store import wczytaj_json
    d = wczytaj_json(path)
    return d if isinstance(d, dict) else None


def spec_ids_from_document(doc: dict) -> set[str]:
    """Wszystkie `spec_id` obecne w pliku wynikowym LUB checkpoincie.

    Obsługuje trzy kształty: nowy `meta.run_spec_ids`, `models[].quality.run_spec_id`
    i surowy checkpoint z `run_spec_id` na wierzchu. Zwraca pusty zbiór dla
    plików archiwalnych (sprzed #86) — `resume` traktuje je z ostrzeżeniem,
    nie odrzuca, żeby nie zepsuć starych wyników.
    """
    if not isinstance(doc, dict):
        return set()
    out: set[str] = set()
    meta = doc.get("meta")
    if isinstance(meta, dict):
        v = meta.get("run_spec_ids")
        if isinstance(v, (list, tuple)):
            out.update(str(x) for x in v if x)
        if isinstance(meta.get("run_spec_id"), str):
            out.add(meta["run_spec_id"])
    if isinstance(doc.get("run_spec_id"), str):
        out.add(doc["run_spec_id"])
    modele = doc.get("models")
    if isinstance(modele, list):
        for m in modele:
            if not isinstance(m, dict):
                continue
            q = m.get("quality")
            if isinstance(q, dict) and isinstance(q.get("run_spec_id"), str):
                out.add(q["run_spec_id"])
    return out
