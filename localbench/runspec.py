"""Effective RunSpec (płytki frozen) + wersjonowany schemat wyniku (#86).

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

* **pełny `RunSpec`** może być zapisany w `runspec-<id>.json`; obiekt jest
  zamrożony płytko, a zapis może się nie powieść,
* **checkpoint i `meta`** niosą `spec_id` (skrót rdzenia, bez `states`),
  listę `planned_keys`, jawne `states` i `schema_version` tam, gdzie obecne,
* `resume` porównuje `spec_id` i **odmawia** scalenia różnych przebiegów.

`spec_id` to SHA-256 kanonicznego JSON-a pól rdzenia: wersji, scoring,
modelu, ustawień, planu i promptów. `states` nie jest w rdzeniu. Hash nie
obejmuje wszystkich możliwych czynników pomiaru, nie jest podpisem i nie
zapewnia niezmienności obiektów ani zgodności późniejszego wykonania z planem.
Wynik automatycznej detekcji endpointu klienta nie jest częścią obecnego RunSpec;
równe ID nie poświadcza tej samej ścieżki transportu. Różnych identyfikatorów
nie wolno po cichu scalać, a zgodność identyfikatorów sama nie dowodzi
tożsamości warunków.

Provenance: RunSpec zapisuje planowane prompty z chwili jego utworzenia,
nie odtwarza ich przy odczycie z aktualnego rejestru. Nie potwierdza niezależnie,
że każda zaplanowana treść została później rzeczywiście wysłana do modelu.
"""
from __future__ import annotations

import copy
import dataclasses
import hashlib
import json
import os
from typing import Any

SCHEMA_VERSION = 2
GRADER_VERSION = "runtime-preflight-v2"  # RPC i pozostałe rubryki wersjonuje tasks_version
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


# (#89) Jedna definicja dla RunSpecu, runnera i autobencha — ALIAS, nie kopia.
from .config import settings_snapshot                      # noqa: E402,F401


def model_identity(model) -> dict[str, Any]:
    """Tożsamość modelu bez osobnego pola ``api_key``.

    Pozostałe pola, w tym ``base_url`` i ``server_args``, nie są redagowane
    i mogą zawierać dane wrażliwe. Ich ochrona wymaga osobnej polityki;
    nie należy interpretować pominięcia ``api_key`` jako pełnej redakcji.
    """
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
    każde dokładałoby 18 s liczenia 1786 sygnatur. Pierwszy snapshot pozostaje
    w pamięci procesu także po zmianie ewaluatora lub środowiska: zgodność
    `rubric_hash` i `spec_id` nie dowodzi identycznej funkcji oceniania.
    Także ponowne obliczenie manifestu bada skończone sondy, nie pełną funkcję.
    """
    from .isolated_worker import WORKER_NPROC_BASE, worker_slots
    from .tasks_version import compute_manifest
    from .v3.spec import INTERFACE_VERSION
    m = compute_manifest()
    ident = [
        ("task_count", m["task_count"]),
        ("interface_version", INTERFACE_VERSION),
        ("content_hash", m["content_hash"]),
        ("rubric_hash", m["rubric_hash"]),
        ("set_hash", m["set_hash"]),
        ("set_label", m["set_label"]),
        ("grader_version", GRADER_VERSION),
    ]
    # Liczba równoległych robotów izolowanych zmienia zachowanie oceny kodu
    # (limit wątków robota = 64 × liczba slotów), więc musi być widoczna w
    # tożsamości. Wartość DOMYŚLNA celowo NIE dopisuje niczego: inaczej samo
    # wprowadzenie suwaka unieważniłoby każdy zapisany `spec_id` i replay,
    # mimo że nikt nie zmienił zachowania. Suwak włączony -> tożsamość się
    # przesuwa, zgodnie z tezą repo.
    slots = worker_slots()
    if slots != 1:
        ident.append(("worker_slots", slots))
        ident.append(("worker_nproc", WORKER_NPROC_BASE * slots))
    return tuple(ident)


def _copy_builtin_containers(value: Any) -> Any:
    """Kopiuje wbudowane dict/list/tuple; obce obiekty pozostają referencjami.

    JSON z `default=str` dopuszcza obiekty niekopiowalne (np. lock). Wpisanie
    ich do memo zapobiega wywołaniu dowolnego `__deepcopy__`. Ta kopia nie jest
    głębokim zamrożeniem takich obiektów ani ochroną przed mutacją samego spec.
    """
    memo: dict[int, Any] = {}
    visited: set[int] = set()
    stack = [value]
    immutable = (str, bytes, int, float, bool, type(None))
    while stack:
        obj = stack.pop()
        ident = id(obj)
        if ident in visited:
            continue
        visited.add(ident)
        if type(obj) is dict:
            stack.extend(obj.keys())
            stack.extend(obj.values())
        elif type(obj) in (list, tuple):
            stack.extend(obj)
        elif type(obj) not in immutable:
            memo[ident] = obj
    return copy.deepcopy(value, memo)


@dataclasses.dataclass(frozen=True)
class RunSpec:
    """Plan przebiegu: frozen jest płytkie, zagnieżdżonych pól nie mutować."""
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
        """Eksport bez aliasów wbudowanych kontenerów; obce obiekty bez kopii."""
        return _copy_builtin_containers({
            "schema_version": self.schema_version,
            "spec_id": self.spec_id,
            "app_version": self.app_version,
            "scoring": dict(self.scoring),
            "model": dict(self.model),
            "settings": dict(self.settings),
            "planned_keys": list(self.planned_keys),
            "prompts": self.prompts,
            "states": list(self.states),
        })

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
    """Buduje RunSpec z listy zadań planowanych do wysłania.

    `tasks` musi być już po filtrach i ewentualnym `interleave()`.
    `planned_keys` opisuje kolejność planu, nie dowodzi faktycznej kolejności
    nadania w równoległości ani tego, że wszystkie zadania zostały wysłane.
    """
    from . import __version__
    from .tasks import build_user_prompt
    from .v3.spec import TaskSpec, channel_a_schema

    scoring = dict(_manifest_snapshot())
    ident = model_identity(model)
    ustawienia = settings_snapshot(
        settings, cs_compile=bool(cs_compile), max_tokens_cap=int(max_tokens_cap),
        concurrency=int(concurrency), shuffle=bool(shuffle),
        shuffle_seed=shuffle_seed,
    )
    prompty: dict[str, dict[str, Any]] = {}
    for t in tasks:
        _v3_spec = TaskSpec.from_task(t)
        prompty[t.key] = {
            "system": t.system,
            "user": build_user_prompt(t),
            "max_tokens": effective_max_tokens(t, settings, max_tokens_cap),
            "temperature": getattr(settings, "temperature", None),
            "seed": getattr(settings, "seed", None),
            "stop": list(t.stop) if getattr(t, "stop", None) else None,
            "json_schema": getattr(t, "json_schema", None),
            # v3: jawny kontrakt danych. Bez `expected` i bez tokenów odpowiedzi.
            "v3": {
                **_v3_spec.to_public_dict(),
                "channel_a_schema": channel_a_schema(_v3_spec),
            },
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


def verify_runspec_integrity(document: Any) -> dict[str, Any]:
    """Diagnostycznie odtwarza hash zapisany przez `build_runspec`.

    Dopasowanie wykrywa przypadkowe zmiany rdzenia, NIE potwierdza pochodzenia
    ani autentyczności (hash może być podmieniony razem z treścią). Pola poza
    rdzeniem, np. `states`, nie są przez `spec_id` chronione. Nie decyduje o
    resume ani rankingu i nigdy nie wyprowadza brakujących danych z rejestru.
    """
    fields = ("schema_version", "app_version", "scoring", "model", "settings",
              "planned_keys", "prompts")
    if not isinstance(document, dict):
        return {"status": "nieznany", "powod": "RunSpec nie jest obiektem"}
    if type(document.get("schema_version")) is not int or document["schema_version"] != SCHEMA_VERSION:
        return {"status": "nieznany", "powod": "nieobslugiwana lub brak wersji RunSpec"}
    missing = [name for name in (*fields, "spec_id") if name not in document]
    if missing:
        return {"status": "nieznany", "powod": "brak wymaganych pol", "brakujace": missing}
    saved = document["spec_id"]
    if (not isinstance(saved, str) or len(saved) != 64
            or any(c not in "0123456789abcdef" for c in saved)):
        return {"status": "nieznany", "powod": "niepoprawny spec_id"}
    if (not isinstance(document["app_version"], str)
            or not all(isinstance(document[k], dict) for k in ("scoring", "model", "settings", "prompts"))
            or not isinstance(document["planned_keys"], list)):
        return {"status": "nieznany", "powod": "niepoprawne typy pol rdzenia"}
    try:
        core = {name: document[name] for name in fields}
        encoded = json.dumps(core, sort_keys=True, ensure_ascii=False, default=str)
        actual = hashlib.sha256(encoded.encode("utf-8")).hexdigest()
    except (TypeError, ValueError, OverflowError, UnicodeError, RecursionError):
        return {"status": "nieznany", "powod": "rdzenia nie mozna skanonizowac"}
    return {"status": "zgodny" if actual == saved else "niezgodny",
            "niechronione_pola": sorted(str(k) for k in document if k not in (*fields, "spec_id")),
            "uwaga": "zgodnosc hash nie dowodzi autentycznosci ani warunkow pomiaru"}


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
    """Zapis tylko zgodnego snapshotu JSON; nie jest podpisem ani fsync.

    Materializacja raz przed weryfikacją eliminuje ponowne wywołania `str()`
    obcych obiektów podczas zapisu. Mutacje po zapisie oraz wyścig podczas
    tworzenia snapshotu nadal wymagają osobnej kontroli; `states` nie jest
    częścią hashowanego rdzenia. Błąd przygotowania migawki nie nadpisuje
    pliku; inny writer może zapisać tę samą ścieżkę niezależnie.
    """
    from .result_store import zapisz_runspec
    try:
        serialized = json.dumps(spec.as_dict(), ensure_ascii=False, default=str)
        snapshot = json.loads(serialized.encode("utf-8").decode("utf-8"))
        if verify_runspec_integrity(snapshot).get("status") != "zgodny":
            return False
    except Exception:  # noqa: BLE001 — nie ujawniamy treści obiektów/wyjątków
        return False
    return zapisz_runspec(snapshot, path)


def runspec_path_for(checkpoint_path: str, spec: RunSpec) -> str:
    from .result_store import sciezka_runspec
    return sciezka_runspec(checkpoint_path, spec.spec_id)


def runspec_path_in_dir(outdir: str, spec: RunSpec) -> str:
    """(#89) Pełny RunSpec w katalogu wyników NIEZALEŻNIE od checkpointu."""
    from .result_store import sciezka_runspec_w_katalogu
    return sciezka_runspec_w_katalogu(outdir, spec.spec_id)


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
