"""Walidacja deklarowanego planu i wersjonowane pokrycie po resume.

To nie uwierzytelnia RunSpec ani modelu i nie weryfikuje merytorycznie ocen.
"""
from __future__ import annotations

import json
import math
from typing import Any


# Wersja POLITYKI POKRYCIA (jak liczyć procent pokrycia planu), nie wersji
# walidacji referencji. Zmiana w `_validate_ref` (pkt 2: pochodzenie rejestru
# nie jest już warunkiem zgodności) NIE przesuwa tego licznika, więc zostaje
# v1 — przeskoczenie oznaczałoby inną arytmetykę pokrycia, a tego nie zrobiliśmy.
POLICY_VERSION = "declared-plan-v1"

# `plan_set_*` to tożsamość ZESTAWU UŻYTEGO w planie — na ich sprzeczność
# odmawiamy. `registry_*`/`tasks_*` to POCHODZENIE (globalny skrót rejestru,
# kontrakt pkt 2): sprawdzamy typ, ale NIE porównujemy jako warunku zgodności.
# Inaczej dwa przebiegi tego samego planu rdzenia, zarejestrowane z innego
# stanu katalogu eksperymentów, byłyby odrzucane — dokładnie ta wada, którą
# pkt 2 usuwa. Nazwy `tasks_*` zostają dla dokumentów schema_version 2.
_KRYTYCZNE = (("schema_version", int), ("plan_set_label", str),
              ("plan_set_hash", str), ("grader_version", str))
_POCHODZENIE = (("registry_set_label", str), ("registry_set_hash", str),
                ("tasks_set_label", str), ("tasks_set_hash", str))


def _validate_ref(ref: Any, spec: str, count: int, path: str,
                  known_refs: dict[str, dict[str, Any]]) -> None:
    if (not isinstance(ref, dict) or ref.get("run_spec_id") != spec
            or type(ref.get("planned_count")) is not int or ref["planned_count"] != count):
        raise ValueError(f"{path}: niepoprawna lub sprzeczna referencja RunSpec")
    # Nie porównujemy ścieżek lokalnych. Uzupełnione pola o tym samym ID nie
    # mogą sobie przeczyć, także pomiędzy kolejnymi dokumentami. Brak/null nie
    # jest twierdzeniem; zgodne deklaracje nadal nie są uwierzytelnieniem.
    known = known_refs.setdefault(spec, {})
    for field, kind in _KRYTYCZNE:
        value = ref.get(field)
        if value is None:
            continue
        if type(value) is not kind or (kind is str and not value.strip()):
            raise ValueError(f"{path}: niepoprawne {field} w referencji RunSpec")
        if field in known and known[field] != value:
            raise ValueError(f"{path}: sprzeczne {field} w referencjach RunSpec")
        known[field] = value
    for field, kind in _POCHODZENIE:
        value = ref.get(field)
        if value is None:
            continue
        if type(value) is not kind or (kind is str and not value.strip()):
            raise ValueError(f"{path}: niepoprawne {field} w referencji RunSpec")
        # Bez sprawdzenia zgodności — i bez udawania, że go dokonaliśmy.
        known.setdefault(field, value)


def validate_document(document: dict, path: str, base: dict | None = None,
                      known_refs: dict[str, dict[str, Any]] | None = None) -> dict:
    """Sprawdź plany per model i rekordy. Łatka może objąć podzbiór bazy."""
    models = document.get("models")
    if not isinstance(models, list) or not models:
        raise ValueError(f"{path}: wymagane są modele z planem i RunSpec")
    result: dict[str, dict[str, Any]] = {}
    plans_by_id: dict[str, list[str]] = {}
    # Kopia: dokument odrzucony w połowie nie zmienia stanu wcześniejszych.
    refs = {key: dict(value) for key, value in (known_refs or {}).items()}
    for index, model in enumerate(models):
        prefix = f"{path}: models[{index}]"
        if not isinstance(model, dict):
            raise ValueError(f"{prefix}: wymagany obiekt modelu")
        name = model.get("name")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"{prefix}: wymagana niepusta tekstowa nazwa modelu")
        if name in result:
            raise ValueError(f"{prefix}: powtarzająca się nazwa modelu")
        q = model.get("quality")
        if not isinstance(q, dict):
            raise ValueError(f"{prefix}: wymagany obiekt quality")
        spec = q.get("run_spec_id")
        if not isinstance(spec, str) or not spec.strip():
            raise ValueError(f"{prefix}: wymagane deklarowane run_spec_id")
        plan = q.get("planned_keys")
        if (not isinstance(plan, list) or not plan
                or any(not isinstance(k, str) or not k.strip() for k in plan)):
            raise ValueError(f"{prefix}: wymagany niepusty plan kluczy")
        plan_set = set(plan)
        if len(plan_set) != len(plan):
            raise ValueError(f"{prefix}: powtarzające się klucze planu")
        if spec in plans_by_id and plans_by_id[spec] != plan:
            raise ValueError(f"{prefix}: ten sam RunSpec deklaruje różne plany")
        plans_by_id[spec] = plan
        if "run_spec_ref" in q and q["run_spec_ref"] is not None:
            _validate_ref(q["run_spec_ref"], spec, len(plan), prefix, refs)
        tasks = q.get("tasks")
        if not isinstance(tasks, list):
            raise ValueError(f"{prefix}: wymagana lista quality.tasks")
        seen: set[str] = set()
        for task in tasks:
            key = task.get("key") if isinstance(task, dict) else None
            if not isinstance(key, str) or not key.strip():
                raise ValueError(f"{prefix}: rekord bez prawidłowego klucza")
            if key not in plan_set:
                raise ValueError(f"{prefix}: rekord poza zadeklarowanym planem")
            if key in seen:
                raise ValueError(f"{prefix}: powtarzający się rekord zadania")
            seen.add(key)
            # Walidujemy także rekordy, które przegrałyby konflikt. Brak oceny
            # nie może zmienić błędu transportu w ocenioną odpowiedź z zerem.
            error = task.get("error", False)
            if type(error) is not bool:
                raise ValueError(f"{prefix}: error musi mieć typ boolean")
            score = task.get("score")
            if not error:
                if not isinstance(score, (int, float)) or isinstance(score, bool) or not 0 <= score <= 1:
                    raise ValueError(f"{prefix}: score musi być skończoną liczbą z zakresu 0–1")
            elif type(score) in (int, float, str):
                try:
                    numeric_score = float(score)
                except OverflowError as exc:
                    raise ValueError(f"{prefix}: score nie mieści się w formacie liczbowym") from exc
                except ValueError:
                    pass  # Score rekordu błędu jest pomijany przy obliczaniu pokrycia.
                else:
                    if not math.isfinite(numeric_score):
                        raise ValueError(f"{prefix}: score nie jest liczbą skończoną")
        if "total" in q and (type(q["total"]) is not int or q["total"] != len(plan)):
            raise ValueError(f"{prefix}: total jest niezgodne z planem")
        value = q.get("planned_tasks")
        if value is not None and (type(value) is not int or value != len(plan)):
            raise ValueError(f"{prefix}: planned_tasks jest niezgodne z planem")
        expected = q.get("expected_tasks")
        if expected is not None and (type(expected) is not int or not 0 <= expected <= len(plan)):
            raise ValueError(f"{prefix}: expected_tasks jest niezgodne z planem")
        aborted = q.get("aborted_tasks")
        if aborted is not None and (type(aborted) is not int or not 0 <= aborted <= len(plan)):
            raise ValueError(f"{prefix}: niepoprawne aborted_tasks")
        aborted_keys = q.get("aborted_keys")
        if aborted_keys is not None and (not isinstance(aborted_keys, list)
                or any(not isinstance(k, str) or k not in plan_set for k in aborted_keys)
                or len(set(aborted_keys)) != len(aborted_keys)):
            raise ValueError(f"{prefix}: niepoprawne aborted_keys")
        result[name] = {"id": spec, "plan": plan}
        if base is not None:
            earlier = base.get(name)
            if earlier is None:
                raise ValueError(f"{prefix}: model łatki nie występuje w bazie")
            if spec != earlier["id"] or plan != earlier["plan"]:
                raise ValueError(f"{prefix}: deklarowany RunSpec lub plan różni się od bazy")
    # Dodatkowe deklaracje, jeżeli są obecne, nie mogą przeczyć opisom modeli.
    meta = document.get("meta", {})
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: meta nie jest obiektem")
    ids = set(plans_by_id)
    if "run_spec_ids" in meta and meta["run_spec_ids"] is not None:
        values = meta["run_spec_ids"]
        if (not isinstance(values, list) or any(not isinstance(v, str) or not v for v in values)
                or set(values) != ids):
            raise ValueError(f"{path}: meta.run_spec_ids nie zgadza się z modelami")
    for loc, value in (("meta.run_spec_id", meta.get("run_spec_id")),
                       ("run_spec_id", document.get("run_spec_id"))):
        if value is not None and (not isinstance(value, str) or ids != {value}):
            raise ValueError(f"{path}: {loc} nie zgadza się z modelami")
    if "run_specs" in meta and meta["run_specs"] is not None:
        meta_refs = meta["run_specs"]
        if not isinstance(meta_refs, list):
            raise ValueError(f"{path}: meta.run_specs nie jest listą")
        for ref in meta_refs:
            spec = ref.get("run_spec_id") if isinstance(ref, dict) else None
            if not isinstance(spec, str) or spec not in plans_by_id:
                raise ValueError(f"{path}: nieznany RunSpec w meta.run_specs")
            _validate_ref(ref, spec, len(plans_by_id[spec]), path, refs)
    if known_refs is not None:
        known_refs.clear()
        known_refs.update(refs)
    return result


def validate_score_aggregates(summary: dict, model_name: str) -> None:
    """Odmów niefinitywnego wyniku scorera; nie waliduje wszystkich pól danych."""
    def check(value: Any, field: str) -> None:
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError(f"model {model_name!r}: agregat {field} nie jest skończony")

    for field in ("score", "max", "pct", "score_unweighted", "max_unweighted",
                  "pct_unweighted", "coding_pct", "language_pct"):
        check(summary.get(field), field)
    for group in ("by_domain", "by_level"):
        entries = summary.get(group) or {}
        # Scorer może przyjąć klucze domen 1 i "1" jako różne. JSON
        # zamienia obydwa na "1", tworząc plik z duplikatem, którego nasz
        # czytnik odmawia; sprawdzamy faktyczną konwersję kodera przed zapisem.
        encoded_keys: set[str] = set()
        for key, entry in entries.items():
            encoded = next(iter(json.loads(json.dumps({key: None}, ensure_ascii=False))))
            if encoded in encoded_keys:
                raise ValueError(f"model {model_name!r}: kolizja kluczy {group} po zapisie JSON")
            encoded_keys.add(encoded)
            for field in ("score", "max", "pct"):
                check(entry.get(field), f"{group}.{field}")


def preserve_ref_declarations(summary: dict, spec: str, plan: list[str],
                              known_refs: dict[str, dict[str, Any]]) -> None:
    """Przenieś wybrane zgodne deklaracje, nie ścieżki łatek ani autentyczność."""
    fields = known_refs.get(spec)
    if not fields:
        return
    original = summary.get("run_spec_ref")
    # validate_document potwierdził uprzednio dowolną nie-null referencję bazy.
    ref = dict(original) if isinstance(original, dict) else {
        "run_spec_id": spec, "planned_count": len(plan)
    }
    for field, value in fields.items():
        if ref.get(field) is None:
            ref[field] = value
    summary["run_spec_ref"] = ref
    summary["coverage_policy"]["reference_fields_basis"] = "compatible_unverified_input_declarations"


def apply_coverage(summary: dict, records: list[dict], plan: list[str]) -> None:
    """Zastąp tylko pochodne pola pokrycia; score i wybór rekordów bez zmian."""
    from .pokrycie import BAZA_PLAN, stan_pokrycia

    count = sum(not r.get("error") for r in records)
    summary["expected_tasks"] = len(plan)
    summary["planned_tasks"] = len(plan)
    summary["coverage_pct"] = round(100.0 * count / len(plan), 2)
    # Brak rekordu nie dowodzi, że zadanie nie zostało wysłane.
    summary["not_sent_tasks"] = None
    summary["coverage_policy"] = {
        "version": POLICY_VERSION,
        "basis": "declared_planned_keys",
        "numerator": "unique_records_without_truthy_error",
        "authenticated": False,
    }
    # Tutaj mianownik JEST deklaracją planu — jako jedyny taki przypadek ma
    # prawo ogłosić `pelne`/`niepelne`. Wszędzie indziej, jeśli `planned` nie
    # było znane, stan musi zostać `nieznane` (patrz `localbench/pokrycie.py`).
    summary["coverage_basis"] = BAZA_PLAN
    summary["coverage_state"] = stan_pokrycia(summary)
