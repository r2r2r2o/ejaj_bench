"""Eksperymentalny raport powtórzeń; nie zmienia głównego rankingu.

Wejście (tylko ukończone pomiary, nie generuje replik):
  {"models": [{"name": "A", "quality": {"tasks": [
      {"key": "k", "level": 1, "replicas": [
          {"replica_id": "seed-1", "score": 0.5}, ...]}]}} , ...]}

Co najmniej dwie repliki na task i model. Tryb `paired_id` to decyzja projektu
z góry: repliki muszą mieć te same identyfikatory w parze modeli. `independent`
nie zakłada takiego parowania. Brak prób wcale nie jest zerem.

Oddzielne bootstrapy: tasków, dekodowań dla ustalonych tasków oraz oba naraz.
Przedziały nie są czystą addytywną dekompozycją wariancji; odpowiedź modelu
może nie spełniać niezależności, a modelowania dekodowania nie skalibrowano
na niezależnym panelu. Funkcja NIE jest domyślnym rankingiem ani A/B produkcyjnym.
"""
from __future__ import annotations

import math
import random
import statistics
from typing import Any

from localbench.scoring import weight_factor


class _InputError(ValueError):
    """Kontrolowany błąd bez nieufnych danych w komunikacie."""


def _valid_score(v: Any) -> float:
    if isinstance(v, bool):
        raise _InputError("bool nie jest score")
    try:
        x = float(v)
    except (TypeError, ValueError, OverflowError) as exc:
        raise _InputError("niepoprawny score repliki") from exc
    if not math.isfinite(x) or not 0.0 <= x <= 1.0:
        raise _InputError("score repliki poza [0,1] lub niefinitywny")
    return x


def _task_records(model: dict) -> dict[str, tuple[int, list[tuple[str | None, float]]]]:
    quality = model.get("quality")
    rows = quality.get("tasks") if isinstance(quality, dict) else None
    if not isinstance(rows, list):
        raise _InputError("brak listy quality.tasks")
    result: dict[str, tuple[int, list[tuple[str | None, float]]]] = {}
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("key"), str) or not row["key"]:
            raise _InputError("brak lub niepoprawny klucz taska")
        key = row["key"]
        if key in result:
            raise _InputError("duplikat taska")
        if row.get("error"):
            raise _InputError("bledny rekord taska")
        raw = row.get("level")
        try:
            level = int(raw)
            if isinstance(raw, bool) or float(raw) != level or not 1 <= level <= 6:
                raise ValueError
        except (ValueError, TypeError, OverflowError) as exc:
            raise _InputError("niepoprawny level taska") from exc
        reps = row.get("replicas")
        if not isinstance(reps, list) or len(reps) < 2:
            raise _InputError("wymagane >=2 repliki na task")
        values = []
        for rep in reps:
            if not isinstance(rep, dict):
                raise _InputError("niepoprawna replika taska")
            # Jawny błąd repliki nie jest ukończonym pomiarem, nawet gdy
            # zawiera score (np. domyślne zero po timeout). Bez odbijania
            # zawartości błędu, która może zawierać dane poufne.
            if rep.get("error"):
                raise _InputError("replika z bledem: raport niedostepny")
            ident = rep.get("replica_id")
            if ident is not None and not isinstance(ident, (str, int)):
                raise _InputError("niepoprawny identyfikator repliki")
            values.append((None if ident is None else str(ident), _valid_score(rep.get("score"))))
        ids = [k for k, _ in values if k is not None]
        if len(ids) != len(set(ids)):
            raise _InputError("duplikat identyfikatora repliki")
        result[key] = (level, values)
    return result


def _identity_types(model: dict) -> dict[str, dict[str, type]]:
    """Typy surowych ID po walidacji `_task_records`; bez utrwalania ID w raporcie."""
    return {
        row["key"]: {str(rep["replica_id"]): type(rep["replica_id"])
                     for rep in row["replicas"] if rep.get("replica_id") is not None}
        for row in model["quality"]["tasks"]
    }


def _interval(samples: list[float]) -> list[float]:
    samples.sort()
    n = len(samples)
    return [round(samples[int(.025*n)], 2), round(samples[min(n-1, math.ceil(.975*n)-1)], 2)]


class ReplicateComparisonReporter:
    """Reporter dla jawnie zebranych replik; żadne zadania nie są uruchamiane."""

    def __init__(self, *, pair: tuple[str, str] | None = None,
                 pairing: str = "independent", bootstrap_reps: int = 1200,
                 seed: int = 17):
        if pairing not in {"independent", "paired_id"}:
            raise ValueError("pairing musi byc independent albo paired_id")
        if isinstance(bootstrap_reps, bool) or not isinstance(bootstrap_reps, int) or bootstrap_reps < 100:
            raise ValueError("wymagane >=100 probek bootstrap")
        self.pair, self.pairing, self.bootstrap_reps, self.seed = pair, pairing, bootstrap_reps, seed

    def aggregate(self, results: dict) -> dict:
        try:
            return self._aggregate(results)
        except _InputError as exc:
            # Komunikaty _InputError są stałe i nie zawierają danych wejściowych.
            return {"dostepne": False, "powod": str(exc), "repliki_wymagane": True}
        except (ValueError, TypeError, KeyError):
            # Nieoczekiwany wyjątek może zawierać dane z wejścia lub ścieżkę.
            return {"dostepne": False, "powod": "niepoprawne dane lub blad przetwarzania",
                    "repliki_wymagane": True}

    def _aggregate(self, results: dict) -> dict:
        if not isinstance(results, dict):
            raise _InputError("wynik musi byc obiektem")
        models = results.get("models")
        if not isinstance(models, list) or len(models) < 2 or not all(isinstance(m, dict) for m in models):
            raise _InputError("wymagane co najmniej dwa modele")
        names = [str(m.get("name") or "") for m in models]
        if not all(names) or len(set(names)) != len(names):
            raise _InputError("nazwy modeli musza byc niepuste i unikalne")
        if self.pair is None:
            if len(models) != 2:
                raise _InputError("wiecej niz dwa modele: wymagana jawna para")
            a, b = models
        else:
            if (not isinstance(self.pair, (list, tuple)) or len(self.pair) != 2
                    or self.pair[0] == self.pair[1] or any(x not in names for x in self.pair)):
                raise _InputError("niepoprawna para")
            a, b = (models[names.index(x)] for x in self.pair)
        left, right = _task_records(a), _task_records(b)
        keys = sorted(set(left) & set(right))
        if len(keys) < 2:
            raise _InputError("wymagane >=2 wspolne taski z replikami")
        tasks = []
        # Identyfikatory nadal sa parowane stara regula str(); typy sluza
        # wylacznie ostrzezeniu, bez publikowania surowych ID.
        types_a = _identity_types(a) if self.pairing == "paired_id" else {}
        types_b = _identity_types(b) if self.pairing == "paired_id" else {}
        id_pairs = id_different_types = id_booleans = 0
        for key in keys:
            level_a, aa = left[key]
            level_b, bb = right[key]
            if level_a != level_b:
                raise _InputError("niezgodny level taska")
            if self.pairing == "paired_id":
                ma, mb = dict(aa), dict(bb)
                if None in ma or None in mb or set(ma) != set(mb):
                    raise _InputError("paired_id wymaga tych samych identyfikatorow")
                ids = sorted(ma)
                id_pairs += len(ids)
                id_different_types += sum(types_a[key][i] is not types_b[key][i] for i in ids)
                id_booleans += sum(int(types_a[key][i] is bool) + int(types_b[key][i] is bool)
                                   for i in ids)
                av, bv = [ma[i] for i in ids], [mb[i] for i in ids]
            else:
                av, bv = [x for _, x in aa], [x for _, x in bb]
            tasks.append((weight_factor(level_a), av, bv))
        n = len(tasks)
        base = [statistics.fmean(a) - statistics.fmean(b) for _, a, b in tasks]
        weights = [w for w, _, _ in tasks]

        def ratio(indices: list[int], values: list[float]) -> float:
            return 100.0 * sum(weights[i] * v for i, v in zip(indices, values)) / sum(weights[i] for i in indices)

        def resample_decode(i: int, rnd: random.Random) -> float:
            _, av, bv = tasks[i]
            if self.pairing == "paired_id":
                inds = [rnd.randrange(len(av)) for _ in av]
                return statistics.fmean(av[j] - bv[j] for j in inds)
            return (statistics.fmean(av[rnd.randrange(len(av))] for _ in av)
                    - statistics.fmean(bv[rnd.randrange(len(bv))] for _ in bv))

        rnd = random.Random(self.seed)
        indices_all = list(range(n))
        task_only, decode_only, both = [], [], []
        for _ in range(self.bootstrap_reps):
            sampled = [rnd.randrange(n) for _ in range(n)]
            task_only.append(ratio(sampled, [base[i] for i in sampled]))
            decode_only.append(ratio(indices_all, [resample_decode(i, rnd) for i in indices_all]))
            both.append(ratio(sampled, [resample_decode(i, rnd) for i in sampled]))
        ci_task = _interval(task_only)
        ci_decode = _interval(decode_only)
        ci_both = _interval(both)
        # Uwaga: przedział hierarchiczny jest jedynie eksploracyjny; nie zezwala
        # na ranking w głównej ścieżce bez planu i walidacji niezależności.
        return {
            "dostepne": True, "para": [a["name"], b["name"]],
            "n_tasks": n, "tylko_a": len(set(left)-set(right)), "tylko_b": len(set(right)-set(left)),
            "delta_pp": round(ratio(indices_all, base), 2),
            "ci_task_only": ci_task, "ci_decode_only": ci_decode,
            "ci_task_i_decode": ci_both, "bootstrap_reps": self.bootstrap_reps,
            "seed": self.seed, "pairing": self.pairing,
            "repliki_min_a": min(len(x[1]) for x in tasks),
            "repliki_min_b": min(len(x[2]) for x in tasks),
            "complete_case": True, "remisy_w_mianowniku": True,
            "publishable": False, "status": "eksploracyjny_nie_glowny_ranking",
            "coverage_status": "niezweryfikowane_dla_rzeczywistych_danych",
            "diagnostyka_tozsamosci_replik": {
                "status": "sprawdzono_typy" if self.pairing == "paired_id" else "nie_dotyczy",
                "pary_id": id_pairs if self.pairing == "paired_id" else None,
                "rozne_typy": id_different_types if self.pairing == "paired_id" else None,
                "bool_id": id_booleans if self.pairing == "paired_id" else None,
                "ostrzezenie": bool(id_different_types or id_booleans),
                "zastrzezenie": ("zgodnosc nazw i typow nie dowodzi tozsamosci pomiaru; "
                                  "parowanie nadal uzywa normalizacji str()"),
            },
            "uwagi": ["plan parowania i niezaleznosc replik musza byc uzasadnione",
                      "W independent odwrocenie kolejnosci modeli przy tym samym seed moze "
                      "zmienic konce skonczonych przedzialow Monte Carlo; zgodnosc nie dowodzi "
                      "pokrycia. Nie wybieraj paired_id bez uzasadnionego parowania.",
                      "task-only i task-i-decode losuja pojedyncze taski; zaleznosc miedzy taskami "
                      "moze zanizac niepewnosc. Decode-only przyjmuje ustalone taski. "
                      "Brak wykazanej zaleznosci nie gwarantuje poprawnego CI.",
                      "przedzialy nie sa addytywna dekompozycja wariancji",
                      "task-i-decode moze w niektorych modelach ponownie uwzgledniac szum replik "
                      "juz widoczny miedzy srednimi taskow, dajac zbyt szeroki przedzial; "
                      "kierunek bledu pokrycia zalezy od zalozen i danych",
                      "przy trzech replikach syntetyczny decode-only pokryl prawde tylko w 88.1%",
                      "brakujace taski moga obciazac complete-case"],
        }
