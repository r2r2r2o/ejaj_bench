"""Wczytywanie i walidacja plików wyników dla report i answers."""
from __future__ import annotations

import json
import os
from itertools import chain
from pathlib import Path
import re

from .cli_types import _bezpieczny_klucz_polecenia


def _sprawdz_pola_odpowiedzi(results: dict, path: str) -> None:
    """Wąskie sprawdzenie wybranych pól przed zapisem pełnego answers."""
    for i, model in enumerate(results["models"]):
        quality = model.get("quality")
        records = quality.get("tasks") if isinstance(quality, dict) else None
        if not isinstance(records, list):
            continue
        for j, record in enumerate(records):
            if not isinstance(record, dict) or not record.get("key"):
                continue
            try:
                hash(record["key"])
            except TypeError as exc:
                raise ValueError(f"{path}: 'models[{i}].quality.tasks[{j}].key' "
                                 "ma nieobsługiwany typ") from exc
            answer = record.get("answer")
            if answer and not isinstance(answer, str):
                raise ValueError(f"{path}: 'models[{i}].quality.tasks[{j}].answer' "
                                 "ma nieobsługiwany typ")
            for field in ("score", "self_grade_pct", "self_grade_cumulative_pct"):
                value = record.get(field)
                if isinstance(value, int) and not isinstance(value, bool):
                    try:
                        float(value)
                    except OverflowError as exc:
                        raise ValueError(f"{path}: 'models[{i}].quality.tasks[{j}].{field}' "
                                         "nie mieści się w formacie liczbowym raportu") from exc


def _klucze_bledow(results: dict) -> tuple[list[str], int]:
    """Klucze do wskazania oraz liczba rekordów, dla których brak klucza."""
    keys: list[str] = []
    seen: set[str] = set()
    missing = 0
    for model in results.get("models") or []:
        quality = model.get("quality") if isinstance(model, dict) else None
        records = quality.get("tasks") if isinstance(quality, dict) else None
        if not isinstance(records, list):
            continue
        for rec in records:
            if not isinstance(rec, dict) or not rec.get("error"):
                continue
            key = rec.get("key")
            if not key:
                missing += 1
                continue
            if not _bezpieczny_klucz_polecenia(key):
                raise ValueError("klucz zadania ma nieobsługiwany typ lub znaki; "
                                 "polecenie nie zostanie wygenerowane. Sprawdź plik wyników.")
            if key not in seen:
                seen.add(key)
                keys.append(key)
    return keys, missing


def _sprawdz_niekolidujace_sciezki(paths: list[str], *, first_output: int = 1) -> None:
    """Odmów aliasów wyjść w chwili kontroli; wejścia mogą się powtarzać."""
    nazwy: set[str] = set()
    wezly: set[tuple[int, int]] = set()
    for index, raw in enumerate(paths):
        try:
            resolved = Path(raw).resolve(strict=False)
            nazwa = os.path.normcase(str(resolved))
            try:
                info = resolved.stat()
            except FileNotFoundError:
                info = None
            if info is not None and not info.st_ino:
                raise ValueError("brak tożsamości pliku")
            wezel = (info.st_dev, info.st_ino) if info is not None else None
        except (OSError, RuntimeError, TypeError, ValueError) as exc:
            raise ValueError("nie można sprawdzić ścieżek wejścia i wyjścia") from exc
        if index >= first_output and (nazwa in nazwy or (wezel is not None and wezel in wezly)):
            raise ValueError("kolizja ścieżek wejścia i wyjścia; użyj oddzielnych plików")
        nazwy.add(nazwa)
        if wezel is not None:
            wezly.add(wezel)


def _liczba_sygnalow_sse(results: object) -> int:
    """Liczba zapisanych rekordów B z dosłownym bool True, nie zdarzeń ani tasków."""
    if not isinstance(results, dict) or not isinstance(results.get("models"), list):
        return 0
    count = 0
    for model in results["models"]:
        quality = model.get("quality") if isinstance(model, dict) else None
        tasks = quality.get("tasks") if isinstance(quality, dict) else None
        if isinstance(tasks, list):
            count += sum(isinstance(r, dict) and r.get("channel_b_sse_error_event") is True
                         for r in tasks)
    return count


def _mianownik_niezgodny_z_planem(quality: dict) -> bool:
    """Wąski sygnał rozbieżności; False nie poświadcza poprawności planu."""
    plan = quality.get("planned_keys")
    expected = quality.get("expected_tasks")
    return (isinstance(plan, list) and bool(plan)
            and all(isinstance(k, str) and k for k in plan)
            and len(set(plan)) == len(plan)
            and isinstance(expected, int) and not isinstance(expected, bool)
            and expected >= 0 and expected != len(plan))


def _sprawdz_kontenery_merge(data: dict, path: str) -> None:
    """Wąska walidacja przed ekstrakcją deklaracji tożsamości z pliku merge."""
    for pole, rodzaj in (("models", list), ("meta", dict)):
        if pole in data and not isinstance(data[pole], rodzaj):
            raise ValueError(f"{path}: '{pole}' ma typ {type(data[pole]).__name__}, "
                             f"oczekiwano {'listy' if pole == 'models' else 'obiektu'}")
    for i, model in enumerate(data.get("models") or []):
        if isinstance(model, dict):
            config = model.get("config")
            if config is not None and not isinstance(config, dict):
                raise ValueError(f"{path}: 'models[{i}].config' nie jest obiektem ani null")
    meta = data.get("meta") or {}
    for pole in ("run_spec_ids", "run_specs"):
        wartosc = meta.get(pole)
        if wartosc is not None and not isinstance(wartosc, list):
            raise ValueError(f"{path}: 'meta.{pole}' ma typ {type(wartosc).__name__}, oczekiwano listy lub null")
        rodzaj = str if pole == "run_spec_ids" else dict
        if isinstance(wartosc, list) and any(not isinstance(x, rodzaj) for x in wartosc):
            raise ValueError(f"{path}: 'meta.{pole}' zawiera element nieobsługiwanego typu")


_SUROGAT = re.compile(r"[\ud800-\udfff]")


class _DuplicateJSONKey(ValueError):
    pass


def _wczytaj_json(path: str, *, unique_keys: bool = False) -> object:
    """Odczytaj JSON i odmów surogatów; nie waliduje schematu ani rozmiaru."""
    def unique_object(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise _DuplicateJSONKey("powtórzony klucz obiektu JSON")
            obj[key] = value
        return obj

    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh, object_pairs_hook=unique_object) if unique_keys else json.load(fh)
    except (OSError, UnicodeDecodeError) as exc:
        raise ValueError(f"nie mogę odczytać {path}: {type(exc).__name__}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"{path} nie jest poprawnym JSON-em: {exc}") from exc
    except _DuplicateJSONKey as exc:
        raise ValueError(f"{path}: powtórzony klucz obiektu JSON") from exc
    except (RecursionError, ValueError) as exc:
        raise ValueError(f"{path}: nie można zdekodować JSON-u (limit lub złożoność danych)") from exc
    pending = [iter((data,))]
    while pending:
        try:
            value = next(pending[-1])
        except StopIteration:
            pending.pop()
            continue
        if isinstance(value, str):
            if _SUROGAT.search(value):
                raise ValueError(f"{path}: JSON zawiera niepołączony surogat Unicode")
        elif isinstance(value, dict):
            pending.append(chain.from_iterable(value.items()))
        elif isinstance(value, list):
            pending.append(iter(value))
    return data


def _wczytaj_wynik(path: str) -> dict:
    """Waliduj dokument wyników dla report/answers; nie bada wszystkich pól."""
    if not os.path.exists(path):
        raise ValueError(f"nie ma pliku {path}")
    data = _wczytaj_json(path)
    if not isinstance(data, dict):
        raise ValueError(f"{path} zawiera {type(data).__name__}, oczekiwano obiektu z 'models'")
    if "meta" in data and not isinstance(data["meta"], dict):
        raise ValueError(f"{path}: 'meta' ma typ {type(data['meta']).__name__}, oczekiwano obiektu")
    if "models" not in data:
        raise ValueError(f"{path}: brak wymaganej listy 'models'")
    if not isinstance(data["models"], list):
        raise ValueError(f"{path}: 'models' ma typ {type(data['models']).__name__}, oczekiwano listy")
    # Kazdy element musi byc OBIEKTEM. `models: ["tekst"]` dawalo
    # `AttributeError: 'str' object has no attribute 'get'` w `_entry_layers`,
    # w `report.write_markdown` i w `answers_report.build_rows` — surowym
    # tracebackiem i rc=1, bez wskazania pliku. Ten sam warunek jest w `merge`.
    zle = [i for i, m in enumerate(data.get("models") or []) if not isinstance(m, dict)]
    if zle:
        raise ValueError(f"{path}: 'models[{zle[0]}]' ma typ "
                         f"{type(data['models'][zle[0]]).__name__}, oczekiwano obiektu "
                         f"(błędnych wpisów: {len(zle)})")
    # Wada #49: warstwy też muszą być OBIEKTAMI. `merge`, `resume` i `answers
    # --errors-only` mają to sprawdzenie od §B.4.5, ale `report` i `answers`
    # (pełny) nie — plik z `"quality": "to nie obiekt"` dawał surowy
    # `AttributeError: 'str' object has no attribute 'get'` z wnętrza
    # `report.write_markdown` (rc=1, bez wskazania pliku), a `answers` radośnie
    # „udawał”, że wpis nie ma zadań (cichy zły wynik zamiast odmowy).
    zle_warstwy = [(m.get("name"), warstwa) for m in data["models"]
                   for warstwa in ("quality", "swe", "speed")
                   if m.get(warstwa) is not None and not isinstance(m.get(warstwa), dict)]
    if zle_warstwy:
        nazwa, warstwa = zle_warstwy[0]
        raise ValueError(f"{path}: '{warstwa}' nie jest obiektem w wpisie {nazwa!r} "
                         f"(błędnych warstw: {len(zle_warstwy)})")
    return data


