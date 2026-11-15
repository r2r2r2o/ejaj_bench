"""MERGE / RESUME helpers (#88, P2) — czysta logika scalania.

Wydzielone z `cli.py` DOSŁOWNIE, bez zmiany zachowania: tożsamość modelu przy
scalaniu, reguła „pomiary nigdy się nie mieszają", odświeżenie wersji zestawu,
zakres czasu i warunki w `meta`, lista warstw wpisu.

`cli.py` zachowuje te same nazwy jako aliasy, więc `monkeypatch.setattr(cli,
"_odswiez_wersje_zestawu", ...)` w testach #86/#87 nadal działa: `cmd_resume`
i `cmd_merge` wołają nazwy ze swojego globals, nie z tego modułu.
"""
from __future__ import annotations

import json
import os


def _klucz_modelu(entry: dict) -> tuple:
    """Tożsamość modelu przy scalaniu: nazwa + adres serwera.

    Sama `name` nie wystarcza: dwa różne serwery mogą wystawić model o tej samej
    nazwie (np. `bielik` na porcie 8080 i na 8081) — to NIE jest ten sam model
    i nie wolno ich scalić. Gdy `config` nie ma, zostaje sama nazwa.
    """
    base = ((entry.get("config") or {}).get("base_url")) or ""
    return (str(entry.get("name") or "").strip().lower(), str(base).strip().rstrip("/").lower())


def _scal_wpisy(merged: list[dict], wpisy: list[dict]) -> tuple[int, int]:
    """Dokłada wpisy do listy, łącząc te same modele z różnych przebiegów.

    Reguła: **pomiary nigdy się nie mieszają**. Warstwa, którą wpis już ma, zostaje
    nietknięta — nawet jeśli nowy plik ma dla niej inny wynik. Scalenie dwóch
    różnych pomiarów tej samej warstwy dałoby liczbę, której nie zmierzył żaden
    przebieg. Uzupełniane są tylko warstwy PUSTE, czyli dokładnie ten przypadek,
    dla którego `merge` istnieje: osobno puszczona wydajność, osobno jakość.

    Zwraca (liczba nowych wpisów, liczba uzupełnionych warstw).
    """
    indeks = {_klucz_modelu(m): m for m in merged}
    nowych = 0
    uzupelnionych = 0
    for wpis in wpisy:
        klucz = _klucz_modelu(wpis)
        cel = indeks.get(klucz)
        if cel is None:
            indeks[klucz] = wpis
            merged.append(wpis)
            nowych += 1
            continue
        for warstwa in ("speed", "quality", "swe"):
            if not cel.get(warstwa) and wpis.get(warstwa):
                cel[warstwa] = wpis[warstwa]
                uzupelnionych += 1
        # `errors` z przebiegu, w którym warstwa padła, przestaje być aktualne,
        # gdy inny przebieg tę warstwę policzył. Bez tego werdykt pokazywałby
        # „BŁĄD" mimo kompletu danych.
        if not cel.get("errors") and wpis.get("errors"):
            cel["errors"] = list(wpis["errors"])
        for pole in ("config", "timings", "source", "path", "quant", "file"):
            if not cel.get(pole) and wpis.get(pole):
                cel[pole] = wpis[pole]
    return nowych, uzupelnionych


def _odswiez_wersje_zestawu(dokument: dict, pliki: list[str]) -> None:
    """Wpisz do `meta` AKTUALNĄ wersję zestawu i oznacz rozjazd wobec źródeł.

    Scalenie (`resume`) i łączenie (`merge`) biorą `meta` z pliku bazowego.
    Bez odświeżenia wynik twierdzi, że zmierzono go zestawem, którego już nie ma —
    a to najgorszy rodzaj cichej nieprawdy, bo wygląda na poprawną metadaną.
    """
    import json as _json

    try:
        from .tasks_version import compute_manifest, oznacz_rozjazd
    except Exception:
        return

    meta = dokument.setdefault("meta", {})
    try:
        manifest = compute_manifest()
    except Exception as exc:          # wersjonowanie nie może wywalić scalania
        meta["tasks_version_error"] = f"{type(exc).__name__}: {exc}"[:200]
        return

    meta.update({
        "tasks_count": manifest["task_count"],
        "tasks_content_hash": manifest["content_hash"],
        "tasks_rubric_hash": manifest["rubric_hash"],
        "tasks_set_hash": manifest["set_hash"],
        "tasks_set_label": manifest["set_label"],
    })

    # Rozjazd liczony wobec KAŻDEGO źródła — scalenie plików z różnych wydań
    # zestawu jest czasem konieczne, ale musi być widoczne w wyniku.
    rozjazdy = {}
    for sciezka in pliki:
        try:
            with open(sciezka, encoding="utf-8") as fh:
                d = _json.load(fh)
        except Exception:
            continue
        r = oznacz_rozjazd(d, manifest)
        if r.get("zmienil_sie"):
            rozjazdy[os.path.basename(sciezka)] = r.get("powod") or "inny zestaw"
    if rozjazdy:
        meta["tasks_drift"] = rozjazdy


def _scal_metadane(wszystkie: list[dict], pierwsza: dict) -> dict:
    """Scala `meta` z wielu plików: zakres czasu zamiast daty z pliku #1.

    Reguła: `started` = najwcześniejszy, `finished` = najpóźniejszy. Przy jednym
    pliku wynik jest identyczny jak wcześniej (kompatybilność). `host` i `settings`
    NIE są uśredniane ani podmieniane — jeśli pliki się różnią, wstawiamy jawne
    ostrzeżenie, bo uśredniona temperatura albo „wolniejsza maszyna” byłyby
    liczbami, których nikt nie zmierzył.
    """
    meta = dict(pierwsza)
    starty = [m.get("started") for m in wszystkie if isinstance(m.get("started"), str)]
    konce = [m.get("finished") for m in wszystkie if isinstance(m.get("finished"), str)]
    if starty:
        meta["started"] = min(starty)
    if konce:
        meta["finished"] = max(konce)
    if len(wszystkie) > 1:
        def _warianty(pole):
            wart = [json.dumps(m.get(pole), sort_keys=True, ensure_ascii=False)
                    for m in wszystkie if m.get(pole) is not None]
            return sorted(set(wart))

        hosty = _warianty("host")
        ustawienia = _warianty("settings")
        if len(hosty) > 1:
            meta["host"] = {"platform": "różne maszyny w scalonych plikach"}
            meta["host_variants"] = len(hosty)
        if len(ustawienia) > 1:
            meta["settings_variants"] = len(ustawienia)
            # zostawiamy ustawienia z pliku #1, ale raport ma o tym powiedzieć
            meta["settings_note"] = (f"scalono {len(ustawienia)} różne zestawy ustawień "
                                     f"(temperatura/seed mogą się różnić między plikami)")
    return meta


def _entry_layers(entry: dict) -> list[str]:
    return [
        layer
        for layer, key in (("speed", "speed"), ("quality", "quality"), ("swe", "swe"))
        if entry.get(key)
    ]


