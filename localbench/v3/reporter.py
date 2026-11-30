"""Raport pod cel nadrzędny: Δ + 95% CI + MDE, ogółem i per grupa.

Zasady z propozycji:
  * remisy ZOSTAJĄ w mianowniku (stabilizują skalę);
  * nie selekcjonujemy zadań po wynikach ocenianych modeli;
  * nie sortujemy/rankujemy grup, których CI zawiera 0;
  * brak panelu >=8 modeli jest jawny: `uncalibrated`, `a¯=0.0`,
    `frozen_hash=uncalibrated` — żadne `a_i`/`D_i` nie udaje faktu.
"""
from __future__ import annotations

import math
import random
import statistics
from fractions import Fraction
from typing import Any

from localbench.scoring import weight_factor
# B13: import na poziomie modulu (bez cyklu: scoring juz laduje tasks),
# a nie ukryty w funkcji. Blad lookupu jest raportowany, nie polknięty.
from localbench.tasks import get_task

from .config import v3_status
from .spec import CAPABILITY_GROUPS, capability_group

_CAPABILITY_GROUP_NAMES = frozenset(name for name, _ in CAPABILITY_GROUPS)


def _grupa_deklarowana(rekord: dict):
    """B63: grupa z ZAPISANEGO rekordu (`capability_group`), jeśli wiarygodna.

    Zwraca (grupa, "deklaracja"|"nieznana_deklaracja") lub (None, None), gdy
    rekord nie deklaruje grupy. Nieznana deklaracja NIE wraca cicho do
    rejestru — to byłby maskujący regres B63.
    """
    surowa = rekord.get("capability_group") if isinstance(rekord, dict) else None
    if not isinstance(surowa, str) or not surowa.strip():
        return None, None
    g = surowa.strip()
    if g in _CAPABILITY_GROUP_NAMES:
        return g, "deklaracja"
    return "nieznana", "nieznana_deklaracja"

BOOTSTRAP_REPS = 1200
MIN_BOOTSTRAP_TAIL = 20  # minimum w każdej skorygowanej części ogona
MIN_GROUP_N = 60
MDE_ADNOTACJA_PP = 15.0
CI_OSTRZEZENIE = (
    "Pokrycie percentylowego bootstrapu nie zostalo zwalidowane dla rzeczywistych "
    "przebiegow; w wybranych syntetycznych asymetrycznych rozkladach zerowych "
    "jego czestosc blednych wnioskow byla znacznie wyzsza od nominalnej. "
    "Bonferroni sam nie naprawia wadliwego pokrycia. Bootstrap losuje pojedyncze "
    "pary zadan; zaleznosc miedzy zadaniami moze zanizac niepewnosc i MDE. "
    "Dopuszczenie rankingu oznacza tylko spelnienie aktualnej bramki, a nie dowod poprawnego "
    "pokrycia ani przewagi."
)


MDE_OSTRZEZENIE = (
    "MDE jest przybliżeniem wyliczonym z wariancji obserwowanej próbki "
    "i założeń wzoru, nie gwarantuje osiągnięcia mocy 80%. Zerowe MDE "
    "może oznaczać brak zaobserwowanej zmienności, nie idealną czułość. "
    "Przy jednej replice nie szacuje osobno wariancji dekodowania i nie "
    "uwzględnia nieznanej zależności między zadaniami."
)

CI_RODZINA_OSTRZEZENIE = (
    "Ogół i grupy nie tworzą wspólnej rodziny 95%: korekta grupowa "
    "nie obejmuje osobnego przedziału ogółem. Łączne wnioski wymagają "
    "uprzednio ustalonej rodziny i poprawnych indywidualnych przedziałów."
)

SELEKCJA_OSTRZEZENIE = (
    "Flaga selekcja_po_wynikach=False opisuje tylko brak dodatkowego wyboru "
    "według wielkości lub znaku score przez reporter na poprawnych parach. "
    "Nie jest dowodem wcześniejszego ustalenia planu, braku selekcji wejścia "
    "ani wyboru pary przed obejrzeniem wyników; historia nie jest weryfikowana. "
    "Filtrowanie complete-case i konfliktów może wpływać na porównanie."
)


def _ostrzezenie_male_n(n: Any) -> str | None:
    """Sygnał opisowy; próg grup nie jest automatyczną bramką ogółu."""
    if type(n) is int and 0 <= n < MIN_GROUP_N:
        return (f"Ogół ma tylko {n} par, mniej niż próg {MIN_GROUP_N} stosowany "
                "dla grup. To ostrzeżenie nie zmienia istniejącej bramki; "
                "sam próg nie gwarantuje poprawnego CI ani przewagi.")
    return None


def _uwaga_liczebnosc(n: Any) -> str:
    warning = _ostrzezenie_male_n(n)
    if warning:
        return "**Mała próba:** " + warning + "  "
    if type(n) is not int or n < 0:
        return "**Liczebność:** nieznana lub niepoprawna liczba par.  "
    return "**Liczebność:** osiągnięcie progu grupowego nie gwarantuje poprawności CI.  "


def _records_with_diagnostics(model: dict) -> tuple[dict[str, dict], dict]:
    """Wyłącznie kompletne, poprawne rekordy; duplikaty odrzucane w całości.

    Nie zastępujemy brakującego, NaN ani niepoprawnego score zerem: to nie
    jest wynik modelu. Wykorzystanie par complete-case może prowadzić do
    obciążenia — liczby wykluczeń pozostają widoczne w raporcie.
    """
    q = model.get("quality") if isinstance(model, dict) else None
    records = q.get("tasks") if isinstance(q, dict) else None
    records = records if isinstance(records, list) else []
    counts: dict[str, int] = {}
    for r in records:
        if isinstance(r, dict) and isinstance(r.get("key"), str) and r["key"]:
            key = r["key"]
            counts[key] = counts.get(key, 0) + 1
    duplicates = {k for k, n in counts.items() if n > 1}
    diag = {"rekordy_wejscia": len(records), "bledne_rekordy": 0,
            "rekordy_error": 0, "duplikaty_klucze": len(duplicates),
            "poprawne_unikalne": 0}
    out: dict[str, dict] = {}
    for r in records:
        if not isinstance(r, dict) or not isinstance(r.get("key"), str) or not r["key"]:
            diag["bledne_rekordy"] += 1
            continue
        key = r["key"]
        if key in duplicates:
            continue
        if r.get("error"):
            diag["rekordy_error"] += 1
            continue
        try:
            raw = r.get("score")
            if isinstance(raw, bool):
                raise ValueError("bool to nie wynik")
            score = float(raw)
            lvl_raw = r.get("level")
            if isinstance(lvl_raw, bool):
                raise ValueError("bool to nie poziom")
            level = int(lvl_raw)
            if not math.isfinite(score) or not 0.0 <= score <= 1.0:
                raise ValueError("wynik poza zakresem")
            if not 1 <= level <= 6 or float(lvl_raw) != level:
                raise ValueError("niepoprawny poziom")
        except (TypeError, ValueError, OverflowError):
            diag["bledne_rekordy"] += 1
            continue
        out[key] = r
    diag["poprawne_unikalne"] = len(out)
    return out, diag


def _records(model: dict) -> dict[str, dict]:
    return _records_with_diagnostics(model)[0]


def _score(r: dict) -> float:
    # Wynik został już zweryfikowany przez _records_with_diagnostics.
    return float(r["score"])


def _completion_bounds_union(ra: dict[str, dict], rb: dict[str, dict]) -> dict:
    """Przybliżone granice dla UNII poprawnych rekordów, nie CI.

    Dla wyniku brakującego przyjmujemy jedynie [0,1], wagę z obecnego rekordu.
    Zadania nieobecne w obu źródłach nie są tu uwzględnione; to nie granice
    dla pełnego planu. Konflikt poziomów uniemożliwia ustalenie wagi zadania.
    Niczego nie imputujemy do score, Δ ani rankingu.
    """
    keys = sorted(set(ra) | set(rb))
    common = {"n_unii": len(keys), "jednostka": "pp",
              "zakres": "unia_poprawnych_rekordow_nie_pelny_plan",
              "uwaga": "granice uzupelnien, nie CI; zadania brakujace u obu pominiete"}
    if not keys:
        return {**common, "dolna": None, "gorna": None, "powod": "brak rekordow"}
    lower = upper = denom = Fraction(0)
    for key in keys:
        a, b = ra.get(key), rb.get(key)
        if a and b and int(a["level"]) != int(b["level"]):
            return {**common, "dolna": None, "gorna": None,
                    "powod": "konflikt poziomow: waga nieznana"}
        row = a if a is not None else b
        # Dokładne wartości binarnych floatów po tej samej konwersji co scorer.
        # Dzięki temu mnożenie i dzielenie nie przeskakuje granicy 0.01 pp.
        weight = Fraction.from_float(weight_factor(row["level"]))
        av = Fraction.from_float(_score(a)) if a is not None else None
        bv = Fraction.from_float(_score(b)) if b is not None else None
        if a is not None and b is not None:
            lo = hi = av - bv
        elif a is not None:
            lo, hi = av - 1, av
        else:
            lo, hi = -bv, 1 - bv
        denom += weight
        lower += weight * lo
        upper += weight * hi
    # Całkowita liczba setnych pp: odpowiednio floor i ceil bez błędów float.
    lo_scaled, hi_scaled = 10000 * lower / denom, 10000 * upper / denom
    lo_cents = lo_scaled.numerator // lo_scaled.denominator
    hi_cents = -((-hi_scaled.numerator) // hi_scaled.denominator)
    lo_pp = max(-10000, lo_cents) / 100
    hi_pp = min(10000, hi_cents) / 100
    return {**common, "dolna": lo_pp, "gorna": hi_pp, "powod": None}


def _delta_ci(pairs: list[tuple[dict, dict]], reps: int = BOOTSTRAP_REPS,
              seed: int = 17, alpha: float = 0.05) -> dict:
    """Bootstrap par tasków i SE ilorazu ważonego, nie samego licznika.

    Wagi są częścią mianownika: wpływ obserwacji i to
    w_i * (różnica_i - średnia_ważona). Odchylenie w_i * różnica_i
    zawyża SE dla stałej różnicy i nie uwzględnia losowości mianownika.
    Resampling i SE traktują pary jako osobne jednostki; zależność między
    zadaniami może zaniżyć niepewność i MDE. Jedna para nie pozwala
    oszacować niepewności.
    """
    if reps < 2:
        raise ValueError("bootstrap wymaga co najmniej dwoch probek")
    if not 0 < alpha < 1:
        raise ValueError("alpha musi byc w (0, 1)")
    n = len(pairs)
    common = {"n": n, "repliki": 1, "bootstrap_reps": reps, "alpha": alpha}
    if not n:
        return {**common, "delta": None, "ci": [None, None], "mde_pp": None,
                "szerokosc_pp": None, "informacja_pct": None,
                "publishable": False, "powod_braku_rankingu": "brak par"}
    w = [weight_factor(a.get("level")) for a, _ in pairs]
    roznice = [_score(a) - _score(b) for a, b in pairs]
    sw = sum(w)
    ratio = sum(wi * di for wi, di in zip(w, roznice)) / sw
    delta = 100.0 * ratio
    rozne = sum(1 for d in roznice if d != 0)
    info = round(100.0 * rozne / n, 1)
    if n < 2:
        return {**common, "delta": round(delta, 2), "ci": [None, None],
                "szerokosc_pp": None, "mde_pp": None, "informacja_pct": info,
                "publishable": False, "powod_braku_rankingu": "mniej niz dwie pary"}
    # Delta method dla ważonego ilorazu: Var(w_i * (d_i - delta)) /
    # (n * E[w_i]**2). Sample stdev, bo oszacowujemy wariancję populacji.
    influences = [wi * (di - ratio) for wi, di in zip(w, roznice)]
    se = 100.0 * statistics.stdev(influences) / (math.sqrt(n) * (sw / n))
    norm = statistics.NormalDist()
    # 2.8 zachowujemy dla podstawowego 95% CI; skorygowane grupy używają
    # odpowiedniego kwantyla alfa (Bonferroni) przy tej samej mocy 80%.
    factor = 2.8 if math.isclose(alpha, 0.05) else (norm.inv_cdf(1-alpha/2) + norm.inv_cdf(0.8))
    mde = factor * se
    rnd = random.Random(seed)
    boot: list[float] = []
    for _ in range(reps):
        idx = [rnd.randrange(n) for _ in range(n)]
        den = sum(w[i] for i in idx)
        boot.append(100.0 * sum(w[i] * roznice[i] for i in idx) / den)
    boot.sort()
    lo = boot[min(reps - 1, int(alpha * reps / 2))]
    hi = boot[max(0, min(reps - 1, math.ceil((1 - alpha / 2) * reps) - 1))]
    # Bootstrap empiryczny degeneruje przy stałych różnicach. Nie twierdzimy,
    # że przedział o zerowej szerokości dowodzi przewagi w populacji tasków.
    degeneracja = math.isclose(lo, hi, abs_tol=1e-12)
    # Nie publikujemy także wtedy, gdy zaokrąglony, WIDOCZNY CI zawiera 0.
    # Nie może być sprzeczności między tabelą i decyzją o rankingu.
    lo_public, hi_public = round(lo, 2), round(hi, 2)
    publishable = (not degeneracja and (lo > 0 or hi < 0)
                   and (lo_public > 0 or hi_public < 0))
    powod = ("zdegenerowany bootstrap" if degeneracja else
             "CI zawiera 0 po zaokragleniu" if not publishable else None)
    return {**common, "delta": round(delta, 2), "ci": [lo_public, hi_public],
            "szerokosc_pp": round(hi - lo, 2), "mde_pp": round(mde, 2),
            "informacja_pct": info, "publishable": publishable,
            "powod_braku_rankingu": powod, "bootstrap_zdegenerowany": degeneracja}


class GroupResolver:
    """B13: rozwiązywanie grup z jawną diagnostyką zamiast `except Exception`.

    Diagnostyka może zawierać surowe klucze, domeny i tekst wyjątków;
    traktuj je jako potencjalnie wrażliwe dane, nie jako bezpieczny eksport.
    """

    def __init__(self) -> None:
        self.unknown_keys: list[str] = []
        self.errors: list[str] = []

    def grupa(self, key: str) -> str:
        if not isinstance(key, str) or not key:
            self.unknown_keys.append(str(key))
            return "nieznana"
        try:
            task = get_task(key)
        except (KeyError, ValueError, TypeError) as exc:
            self.errors.append(f"{key}: {type(exc).__name__}: {exc}")
            return "nieznana"
        if task is None:
            self.unknown_keys.append(key)
            return "nieznana"
        domain = str(getattr(task, "domain", "") or "")
        group = capability_group(domain)
        if group == "nieznana":
            self.errors.append(f"{key}: nieznana domena: {domain!r}")
        return group


def _grupa(key: str) -> str:
    """Zachowana dla kompatybilności; bez diagnostyki (używana tylko w testach)."""
    return GroupResolver().grupa(key)


def _recorded_protocol(model: dict) -> str:
    """Tylko deklaracja z danych przebiegu; nie zgaduj z bieżącego ENV."""
    quality = model.get("quality") if isinstance(model.get("quality"), dict) else {}
    saved = quality.get("v3") if isinstance(quality.get("v3"), dict) else {}
    protocol = saved.get("protocol")
    enabled = saved.get("two_channel_enabled")
    valid = {"two-channel-default": True, "legacy-single-channel": False}
    if not isinstance(protocol, str) or protocol not in valid:
        return "nieznany"
    if enabled is not None and (type(enabled) is not bool or enabled != valid[protocol]):
        return "sprzeczne_metadane"
    return protocol


def _protocol_diagnostics(model: dict) -> dict:
    """Porównuje DEKLARACJE, bez wnioskowania o faktycznym pomiarze.

    W `V3RunPolicy` False jest też wartością początkową przy błędzie,
    więc błędny rekord nie dowodzi trybu legacy. Uczciwie pozostawiamy go
    w kategorii nieznanej; nie zmieniamy filtrowania, score ani rankingu.
    """
    quality = model.get("quality") if isinstance(model.get("quality"), dict) else {}
    rows = quality.get("tasks") if isinstance(quality.get("tasks"), list) else []
    counts = {"v3_true": 0, "v3_false": 0, "nieznane": 0}
    for row in rows:
        if not isinstance(row, dict) or row.get("error") or row.get("v3_error"):
            counts["nieznane"] += 1
            continue
        value = row.get("v3_enabled")
        if value is True:
            counts["v3_true"] += 1
        elif value is False:
            counts["v3_false"] += 1
        else:
            counts["nieznane"] += 1
    protocol = _recorded_protocol(model)
    mismatch = (counts["v3_false"] if protocol == "two-channel-default" else
                counts["v3_true"] if protocol == "legacy-single-channel" else None)
    return {**counts, "sprzeczne_z_deklaracja": mismatch,
            "uwaga": "porownanie deklaracji, nie dowod historii ani autentycznosci"}


def _ostrzezenie_protokolu_porownania(a: dict, b: dict) -> str:
    """Stały opis wyłącznie deklaracji, bez werdyktu o rzeczywistej historii."""
    pa, pb = _recorded_protocol(a), _recorded_protocol(b)
    if "sprzeczne_metadane" in (pa, pb):
        opis = "Co najmniej jedna deklaracja protokołu jest sprzeczna."
    elif "nieznany" in (pa, pb):
        opis = "Co najmniej jedna deklaracja protokołu jest nieznana."
    elif pa != pb:
        opis = "Deklaracje protokołów w podsumowaniach modeli są różne."
    else:
        opis = "Deklaracje protokołów w podsumowaniach modeli są zgodne."
    return (opis + " Deklaracje nie dowodzą rzeczywistego przebiegu ani "
            "porównywalności warunków.")


RANKING_LIMIT = ("Wyniki są tylko opisowe: porównanie nie weryfikuje pochodzenia "
                 "danych, zgodności protokołu, planu i warunków ani kalibracji CI.")


def _descriptive_comparison(summary: dict) -> None:
    # Dotychczasowa bramka liczbowa, łącznie z warunkami grupy, to nie
    # kwalifikacja do publikacji. Żaden czytnik nie potwierdza wszystkich
    # wymaganych przesłanek, również przy merge_identity=verified.
    summary["statistical_gate_passed"] = summary["publishable"]
    summary["publishable"] = False
    if not summary["powod_braku_rankingu"]:
        summary["powod_braku_rankingu"] = "tylko opisowe"


class ComparisonReporter:
    """Jawna para; dla >2 modeli nigdy nie wybiera automatycznie pierwszych."""

    def __init__(self, pair: tuple[str, str] | None = None):
        self.pair = pair

    def aggregate(self, results: dict) -> dict:
        raw_models = results.get("models") if isinstance(results, dict) else None
        try:
            iterator = iter(raw_models or ())
        except TypeError:
            iterator = iter(())
        models = [m for m in iterator
                  if isinstance(m, dict) and isinstance(m.get("quality"), dict)
                  and isinstance(m["quality"].get("tasks"), list)]
        names = [str(m.get("name") or "") for m in models]
        runtime = v3_status()
        base = {
            "dostepne_modele": names,
            # Ustawienia biezacego renderera to NIE protokol zapisanego runu.
            "konfiguracja_renderera": runtime,
            "protokol_w_danych": {str(m.get("name") or ""): _recorded_protocol(m)
                                  for m in models},
            "diagnostyka_protokolu": {str(m.get("name") or ""): _protocol_diagnostics(m)
                                      for m in models},
            # Stan dotyczy OBLICZENIA porownania, nie historii pliku.
            "calibration_status": "uncalibrated",
            "panel_frozen_hash": "uncalibrated",
            "ci_pokrycie": "niewalidowane",
            "ostrzezenie_ci": CI_OSTRZEZENIE,
            "ostrzezenie_mde": MDE_OSTRZEZENIE,
        }
        if len(models) < 2:
            return {"dostepne": False,
                    "powod": "wymagane co najmniej dwa modele z warstwa quality", **base}
        if not all(names) or len(set(names)) != len(names):
            return {"dostepne": False,
                    "powod": "nazwy modeli musza byc niepuste i unikalne", **base}
        if self.pair is None:
            if len(models) > 2:
                return {"dostepne": False,
                        "powod": "wiecej niz dwa modele: wymagana jawna, wczesniej ustalona para "
                                 "(--compare-pair MODEL_A MODEL_B); nie wykonano automatycznej selekcji "
                                 "ani korekty miedzy parami",
                        **base}
            a, b = models
        else:
            if (not isinstance(self.pair, (tuple, list)) or len(self.pair) != 2
                    or self.pair[0] == self.pair[1] or any(x not in names for x in self.pair)):
                return {"dostepne": False, "powod": "niepoprawna lub niejednoznaczna para modeli", **base}
            a, b = (models[names.index(x)] for x in self.pair)
        ra, da = _records_with_diagnostics(a)
        rb, db = _records_with_diagnostics(b)
        shared = sorted(set(ra) & set(rb))
        conflicts = [k for k in shared if int(ra[k]["level"]) != int(rb[k]["level"])]
        conflict_set = set(conflicts)
        keys = [k for k in shared if k not in conflict_set]
        granice_unii = _completion_bounds_union(ra, rb)
        parowanie = {
            "granice_uzupelnien_unia": granice_unii,
            "a": da, "b": db,
            "tylko_a": len(set(ra) - set(rb)), "tylko_b": len(set(rb) - set(ra)),
            "rozne_poziomy": len(conflicts), "przyklady_roznych_poziomow": conflicts[:10],
            "pary": len(keys), "complete_case": True,
        }
        if not keys:
            return {"dostepne": False, "powod": "brak poprawnych wspolnych par taskow",
                    "para": [a["name"], b["name"]], "parowanie": parowanie, **base}
        pairs = [(ra[k], rb[k]) for k in keys]
        ogolem = _delta_ci(pairs, reps=BOOTSTRAP_REPS * 2)
        _descriptive_comparison(ogolem)
        resolver = GroupResolver()
        grupy_pary: dict[str, list[tuple[dict, dict]]] = {}
        pochodzenie = {"deklaracja": 0, "deklaracja_jednostronna": 0, "rejestr": 0,
                       "nieznana_deklaracja": 0, "sprzeczne_deklaracje": 0}
        for k, (x, y) in zip(keys, pairs):
            # B63: najpierw deklaracje zapisane w rekordach obu przebiegów.
            ga, sa = _grupa_deklarowana(x)
            gb, sb = _grupa_deklarowana(y)
            if ga is not None and gb is not None:
                if ga == gb:
                    if sa == "deklaracja":
                        pochodzenie["deklaracja"] += 1
                        grupa = ga
                    else:
                        pochodzenie["nieznana_deklaracja"] += 1
                        grupa = "nieznana"
                else:
                    # Dwa przebiegi deklarują różne grupy dla tego samego
                    # zadania: para nie ma jednej wspólnej grupy; wykluczamy
                    # z porównań grupowych (ogół pozostaje bez zmian).
                    pochodzenie["sprzeczne_deklaracje"] += 1
                    grupa = None
            elif ga is not None or gb is not None:
                g, s = (ga, sa) if ga is not None else (gb, sb)
                if s == "deklaracja":
                    pochodzenie["deklaracja_jednostronna"] += 1
                    grupa = g
                else:
                    pochodzenie["nieznana_deklaracja"] += 1
                    grupa = "nieznana"
            else:
                pochodzenie["rejestr"] += 1
                grupa = resolver.grupa(k)
            if grupa is None:
                continue
            grupy_pary.setdefault(grupa, []).append((x, y))
        # Rodzina dziewięciu ustalonych grup (+ nieznana, jeśli wystąpi).
        # To korekta tylko MIĘDZY GRUPAMI JEDNEJ PARY; nie między parami modeli.
        rodzina = len(CAPABILITY_GROUPS) + int("nieznana" in grupy_pary)
        grupy = []
        for nazwa in sorted(grupy_pary):
            alpha_group = 0.05 / rodzina
            reps_group = max(BOOTSTRAP_REPS, math.ceil(2 * MIN_BOOTSTRAP_TAIL / alpha_group))
            g = _delta_ci(grupy_pary[nazwa], reps=reps_group, alpha=alpha_group)
            if g["n"] < MIN_GROUP_N or nazwa == "nieznana":
                g["publishable"] = False
                g["powod_braku_rankingu"] = ("nieznana grupa" if nazwa == "nieznana"
                                               else f"za malo danych (n<{MIN_GROUP_N})")
            _descriptive_comparison(g)
            g.update({
                "grupa": nazwa, "a_bar": 0.0,
                "za_malo_danych": g["n"] < MIN_GROUP_N,
                "mde_adnotacja": (g["mde_pp"] is not None
                                  and g["mde_pp"] > MDE_ADNOTACJA_PP),
                "zakaz_rankingu": not g["publishable"],
                "rodzina_grup": rodzina, "korekta": "bonferroni",
            })
            grupy.append(g)
        nieznane_n = len(grupy_pary.get("nieznana", []))
        if pochodzenie["rejestr"]:
            ostrzezenie_pochodzenia_grup = (
                "Przypisanie grup pochodzi częściowo z bieżącego rejestru i mapowania "
                f"({pochodzenie['rejestr']}/{len(pairs)} par bez deklaracji w rekordach); "
                "historyczna zgodność nie została zweryfikowana."
            )
        else:
            ostrzezenie_pochodzenia_grup = (
                "Grupy pochodzą z zapisanych rekordów (capability_group); bieżący rejestr "
                "nie uczestniczył w przypisaniu; historyczna zgodność z planem wydania "
                "nie jest dowiedziona."
            )
        ostrzezenie_pochodzenie = _ostrzezenie_nieznane(nieznane_n)
        return {
            "dostepne": True, "para": [a["name"], b["name"]], "ogolem": ogolem,
            "ranking_status": "descriptive_only",
            "ranking_note": RANKING_LIMIT,
            "ostrzezenie_protokolu_porownania": _ostrzezenie_protokolu_porownania(a, b),
            "ostrzezenie_male_n": _ostrzezenie_male_n(ogolem["n"]),
            "pary_nieznana_grupa": nieznane_n,
            "ostrzezenie_pochodzenie": ostrzezenie_pochodzenie,
            "ostrzezenie_pochodzenia_grup": ostrzezenie_pochodzenia_grup,
            "grupy_pochodzenie": pochodzenie,
            "sprzeczne_deklaracje_grup": pochodzenie["sprzeczne_deklaracje"],
            "grupy": grupy, "grupy_liczba": len(grupy),
            "min_zadan_w_grupie": min((g["n"] for g in grupy), default=0),
            "klucze_bez_zadania": resolver.unknown_keys[:10],
            "bledy_lookupu_grup": resolver.errors[:10],
            "parowanie": parowanie, "remisy_w_mianowniku": True,
            # Zgodność wsteczna: flaga opisuje WYŁĄCZNIE tę funkcję na
            # przekazanych parach; wcześniejsza selekcja jest nieznana.
            "selekcja_po_wynikach": False,
            "selekcja_wejscia_status": "niezweryfikowana",
            "ostrzezenie_selekcji": SELEKCJA_OSTRZEZENIE,
            "korekta_grup": {"metoda": "bonferroni", "rodzina": rodzina, "alpha_rodzinne": 0.05},
            "ostrzezenie_rodzina_ci": CI_RODZINA_OSTRZEZENIE,
            "korekta_miedzy_parami": "brak; jedna wczesniej wybrana para",
            **base,
        }


def comparison_report(results: dict, pair: tuple[str, str] | None = None) -> dict:
    return ComparisonReporter(pair=pair).aggregate(results)


def _fmt(v: Any, suffix: str = "") -> str:
    return "—" if v is None else f"{v}{suffix}"


def _ostrzezenie_nieznane(n: int) -> str | None:
    if not n:
        return None
    return (f"Wynik ogólny obejmuje {n} par z nieznaną grupą; "
            "przynależność do planu i pochodzenie tych zadań nie zostały potwierdzone. "
            "Nie zmienia to obliczenia statystyki ogólnej.")


def comparison_markdown(results: dict, pair: tuple[str, str] | None = None,
                        *, precomputed: dict | None = None) -> str:
    r = precomputed if precomputed is not None else comparison_report(results, pair=pair)
    if not r.get("dostepne"):
        if len(r.get("dostepne_modele", [])) < 2:
            return ""
        return ("### 1a. Porównanie modeli\n\n**Nie wykonano porównania:** "
                + r.get("powod", "brak danych") + ".\n")
    o = r["ogolem"]
    # Stare precomputed raporty nie mają jeszcze diagnostyki granic/protokołów.
    bounds = r.get("parowanie", {}).get("granice_uzupelnien_unia") or {}
    note = r.get("ostrzezenie_protokolu_porownania")
    if not isinstance(note, str) or not note:
        note = ("Diagnoza deklaracji protokołów jest nieznana; deklaracje nie "
                "dowodzą rzeczywistego przebiegu ani porównywalności warunków.")
    lines = [
        "### 1a. Porównanie modeli (cel nadrzędny: Δ + 95% CI + MDE)",
        "",
        f"**Para:** `{r['para'][0]}` vs `{r['para'][1]}`  ",
        f"**Status rankingu:** {RANKING_LIMIT}  ",
        f"**Protokół zapisany w danych:** `{r['para'][0]}`: "
        f"`{r['protokol_w_danych'][r['para'][0]]}`; `{r['para'][1]}`: "
        f"`{r['protokol_w_danych'][r['para'][1]]}`. Brak oznacza nieznany, "
        "nie aktualne ustawienie środowiska. To deklaracja, nie niezależny dowód; "
        "scalenie lub wznowienie mogło ją nadpisać.  ",
        f"**Porównywalność protokołu:** {note}  ",
        f"**Deklaracje rekordów:** sprzecznych deklaracji z podsumowaniem A/B: "
        f"{_fmt(r.get('diagnostyka_protokolu', {}).get(r['para'][0], {}).get('sprzeczne_z_deklaracja'))}/"
        f"{_fmt(r.get('diagnostyka_protokolu', {}).get(r['para'][1], {}).get('sprzeczne_z_deklaracja'))}; "
        "brak sprzeczności nie potwierdza autentyczności.  ",
        f"**Metoda tego porównania:** `{r['calibration_status']}` — nie korzysta "
        f"z panelu; `a¯ = 0.0`, `frozen_hash = {r['panel_frozen_hash']}`.  ",
        "**Remisy zostają w mianowniku.** Wynik dotyczy tylko poprawnych, "
        "wspólnych par (complete-case); brakujące dane mogą zniekształcać porównanie. "
        "Spełnienie bramki statystycznej nie znosi zakazu rankingu.",
        f"**Parowanie:** {r['parowanie']['pary']} wspólnych; tylko A/B: "
        f"{r['parowanie']['tylko_a']}/{r['parowanie']['tylko_b']}; "
        f"niezgodny poziom: {r['parowanie']['rozne_poziomy']}; "
        f"niepoprawne/duplikaty/błędy A: {r['parowanie']['a']['bledne_rekordy']}/"
        f"{r['parowanie']['a']['duplikaty_klucze']}/{r['parowanie']['a']['rekordy_error']}; "
        f"B: {r['parowanie']['b']['bledne_rekordy']}/"
        f"{r['parowanie']['b']['duplikaty_klucze']}/{r['parowanie']['b']['rekordy_error']}.  ",
        f"**Granice uzupełnień w unii poprawnych rekordów:** "
        f"[{_fmt(bounds.get('dolna'))}, {_fmt(bounds.get('gorna'))}] pp "
        "(to nie CI ani cały plan; brakujące u obu nie są uwzględnione).  ",
        (
            "**Pochodzenie grup:** " + r["ostrzezenie_pochodzenia_grup"] + "  "
            if isinstance(r.get("ostrzezenie_pochodzenia_grup"), str) and r.get("grupy_pochodzenie")
            else "**Pochodzenie grup:** przypisanie według bieżącego rejestru; "
                 "historyczna zgodność nie została zweryfikowana.  "
        ),
        f"**Grupy:** korekta Bonferroniego, rodzina {r['korekta_grup']['rodzina']}; "
        "ogółem osobno 95%. Korekta zakłada poprawne pokrycie przedziałów "
        "grupowych; sama go nie gwarantuje. Brak korekty między parami modeli: "
        "para powinna być wybrana przed obejrzeniem wyników.  ",
        "**Wspólna rodzina:** " + CI_RODZINA_OSTRZEZENIE + "  ",
        # Także dla starszych precomputed raportów, które nie mają nowych pól.
        "**Selekcja wejścia:** " + SELEKCJA_OSTRZEZENIE + "  ",
        _uwaga_liczebnosc(o.get("n")),
        "**Ograniczenie bootstrapu:** " + CI_OSTRZEZENIE,
        "**Ograniczenie MDE:** " + MDE_OSTRZEZENIE,
        "",
        "| Zakres | n | Δ | CI (ogółem 95%, grupy skorygowane) | MDE | ranking dopuszczony? | informacja_pct |",
        "|---|---:|---:|---|---:|---|---:|",
        f"| OGÓŁEM | {o['n']} | {_fmt(o['delta'], ' pp')} | "
        f"[{_fmt(o['ci'][0])}, {_fmt(o['ci'][1])}] | {_fmt(o['mde_pp'], ' pp')} | "
        "nie — zakaz rankingu | "
        f"{_fmt(o['informacja_pct'], '%')} |",
    ]
    # Stare precomputed mogą nie mieć nowej diagnostyki; odtwórz ją tylko
    # z już zapisanej grupy, nie uruchamiając ponownie porównania.
    nieznane_n = next((g.get("n", 0) for g in r["grupy"]
                       if g.get("grupa") == "nieznana"), 0)
    warning = _ostrzezenie_nieznane(nieznane_n)
    if warning:
        lines.insert(lines.index("**Ograniczenie bootstrapu:** " + CI_OSTRZEZENIE),
                     "**Ostrzeżenie o pochodzeniu:** " + warning + "  ")
    for g in r["grupy"]:
        adnotacje = []
        if g["za_malo_danych"]:
            adnotacje.append(f"za mało danych (n<{MIN_GROUP_N})")
        if g["mde_adnotacja"]:
            adnotacje.append("MDE > 15 pp")
        if g.get("powod_braku_rankingu"):
            adnotacje.append(g["powod_braku_rankingu"])
        note = (" — " + ", ".join(adnotacje)) if adnotacje else ""
        lines.append(
            f"| {g['grupa']}{note} | {g['n']} | {_fmt(g['delta'], ' pp')} | "
            f"[{_fmt(g['ci'][0])}, {_fmt(g['ci'][1])}] | {_fmt(g['mde_pp'], ' pp')} | "
            "nie | "
            f"{_fmt(g['informacja_pct'], '%')} |")
    lines += [
        "",
        "`MDE`: SE ilorazu ważonego, α=0.05 dla ogółu, "
        "skorygowane α dla grup, współczynnik przy założonej mocy 0.80. "
        "`repliki=1` — wariancja dekodowania nie jest w CI. Bootstrap: "
        f"ogółem {o['bootstrap_reps']} próbek, grupy ≥{MIN_BOOTSTRAP_TAIL} "
        "próbek w każdym skorygowanym ogonie, seed 17.",
        "",
    ]
    return "\n".join(lines)
